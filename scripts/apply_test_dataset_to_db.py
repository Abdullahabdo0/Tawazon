"""
apply_test_dataset_to_db.py
===========================
1. Sets models/workload_model.pkl to the retrained balanced model.
2. Backs up database files.
3. Filters users and assessments to ONLY the 160 balanced test employees.
4. Recalculates risk scores, levels, and SHAP top reasons using the new balanced model.
5. Syncs both root and backend workpulse.db copies.
"""

import os
import sys
import shutil
import sqlite3
import json
import joblib
import pandas as pd
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "backend"))

from risk import compute_risk
from explain import FEATURE_NAMES, FEATURE_LABELS, get_top_reasons

BALANCED_MODEL_SRC = os.path.join(ROOT, "models", "workload_model_balanced.pkl")
MAIN_MODEL_DST     = os.path.join(ROOT, "models", "workload_model.pkl")
TEST_DATA_PATH     = os.path.join(ROOT, "data", "test_balanced.csv")
DB_PATHS           = [
    os.path.join(ROOT, "workpulse.db"),
    os.path.join(ROOT, "backend", "workpulse.db")
]

def apply_update():
    print("=" * 65)
    print("  Applying Balanced Test Dataset (160 Employees) to System")
    print("=" * 65)

    # 1. Update main model file
    if os.path.exists(BALANCED_MODEL_SRC):
        shutil.copy(BALANCED_MODEL_SRC, MAIN_MODEL_DST)
        print(f"[1/4] Copied balanced model to main path: {MAIN_MODEL_DST}")
    else:
        print(f"[ERROR] Balanced model not found at {BALANCED_MODEL_SRC}")
        return

    model = joblib.load(MAIN_MODEL_DST)
    print(f"      Loaded model successfully: {type(model).__name__}")

    # 2. Read test dataset (160 employees)
    df_test = pd.read_csv(TEST_DATA_PATH)
    test_usernames = [str(x).lower() for x in df_test["employee_id"]]
    print(f"[2/4] Loaded {len(df_test)} test employees from {TEST_DATA_PATH}")

    # 3. Process each database
    for db_path in DB_PATHS:
        if not os.path.exists(db_path):
            continue

        print(f"\n[3/4] Updating Database: {db_path}")
        # Backup
        bak_path = db_path + ".bak"
        shutil.copy(db_path, bak_path)
        print(f"      Backup created: {bak_path}")

        conn = sqlite3.connect(db_path)
        c = conn.cursor()

        # Check existing
        c.execute("SELECT count(*) FROM users WHERE role = 'employee'")
        orig_users = c.fetchone()[0]
        print(f"      Current employee count: {orig_users}")

        # Delete users NOT in the test set (and NOT admin)
        placeholders = ','.join(['?'] * len(test_usernames))
        c.execute(f"""
            DELETE FROM users 
            WHERE role = 'employee' AND username NOT IN ({placeholders})
        """, test_usernames)
        deleted_users = c.rowcount
        print(f"      Removed {deleted_users} training/excess employees.")

        # Delete assessments for users that no longer exist
        c.execute("""
            DELETE FROM assessments 
            WHERE user_id NOT IN (SELECT id FROM users)
        """)
        deleted_assessments = c.rowcount
        print(f"      Cleaned up {deleted_assessments} non-test assessments.")

        # Now, recalculate predictions & scores for the remaining 160 test employees
        c.execute("""
            SELECT a.id, a.avg_daily_hours, a.overtime_hours_week, a.absence_days_month,
                   a.late_arrivals_month, a.tasks_assigned, a.vacation_days_last_year,
                   u.username, u.full_name
            FROM assessments a
            JOIN users u ON a.user_id = u.id
        """)
        rows = c.fetchall()
        print(f"      Recalculating predictions for {len(rows)} remaining assessments...")

        updates = []
        level_counts = {"Low": 0, "Medium": 0, "High": 0}

        for r in rows:
            a_id = r[0]
            feat_dict = {
                "avg_daily_hours": float(r[1]),
                "overtime_hours_week": float(r[2]),
                "absence_days_month": int(r[3]),
                "late_arrivals_month": int(r[4]),
                "tasks_assigned": int(r[5]),
                "vacation_days_last_year": int(r[6]),
            }
            # Batch proba for single row
            x_arr = np.array([[feat_dict[f] for f in FEATURE_NAMES]])
            prob = float(model.predict_proba(x_arr)[0, 1])
            score, level = compute_risk(prob)
            level_counts[level] += 1

            # Top reasons using SHAP
            reasons = get_top_reasons(model, feat_dict, top_n=3)

            updates.append((
                round(prob, 4),
                score,
                level,
                json.dumps(reasons),
                a_id
            ))

        c.executemany("""
            UPDATE assessments
            SET workload_probability = ?,
                risk_score = ?,
                level = ?,
                top_reasons = ?
            WHERE id = ?
        """, updates)

        conn.commit()

        # Verify final counts
        c.execute("SELECT count(*) FROM users WHERE role = 'employee'")
        final_users = c.fetchone()[0]
        c.execute("SELECT count(*) FROM assessments")
        final_assessments = c.fetchone()[0]
        c.execute("SELECT level, count(*) FROM assessments GROUP BY level")
        breakdown = dict(c.fetchall())

        conn.close()

        print(f"      Done! Users: {final_users} | Assessments: {final_assessments}")
        print(f"      Risk Levels in DB: {breakdown}")

    print("\n" + "=" * 65)
    print("  SUCCESS: System updated to balanced test dataset (160 employees)!")
    print("=" * 65)

if __name__ == "__main__":
    apply_update()
