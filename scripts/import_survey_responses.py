"""Import anonymised survey responses as assessed demo employees.

The source survey has no personal identifiers.  This importer therefore creates
clearly synthetic employee profiles, maps its six operational answers to the
six features expected by Tawazon's trained model, and stores one assessment for
each respondent.  It is safe to run again: existing ``survey_pXX`` usernames
are skipped rather than duplicated.

Usage (from the project root):
    python scripts/import_survey_responses.py "C:\\path\\to\\survey.xlsx"
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path
from typing import Dict

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from database import Assessment, SessionLocal, User, hash_password, init_db
from explain import get_top_reasons
from risk import compute_risk


MODEL_PATH = ROOT / "models" / "workload_model.pkl"
DEFAULT_PASSWORD = "Survey2026!"

# Midpoints are used so each response category can be consumed by the existing
# numerical model.  Unknown / not-applicable answers are imputed from the
# survey's observed median for that field below.
VALUE_MAPS: Dict[str, Dict[str, float]] = {
    "Average daily working hours": {
        "Less than 4 hours": 3.0,
        "4 to 6 hours": 5.0,
        "7 to 8 hours": 7.5,
        "9 to 10 hours": 9.5,
        "More than 10 hours": 11.0,
    },
    "Weekly overtime hours": {
        "No overtime": 0.0,
        "1 to 5 hours": 3.0,
        "6 to 10 hours": 8.0,
        "More than 10 hours": 12.0,
    },
    "Number of concurrent tasks": {
        "1 to 5 tasks": 3.0,
        "6 to 10 tasks": 8.0,
        "11 to 15 tasks": 13.0,
        "More than 15 tasks": 16.0,
    },
    "Days absent (last month)": {
        "Never absent": 0.0,
        "1 to 2 days": 1.5,
        "3 to 5 days": 4.0,
        "6 days or more": 6.0,
    },
    "Times late (last month)": {
        "Never late": 0.0,
        "1 to 2 times": 1.5,
        "3 to 5 times": 4.0,
        "6 times or more": 6.0,
    },
    "Annual leave days (last 12 months)": {
        "No leave taken": 0.0,
        "1 to 5 days": 3.0,
        "6 to 15 days": 10.0,
        "16 days or more": 20.0,
    },
}

FEATURE_COLUMNS = {
    "Average daily working hours": "avg_daily_hours",
    "Weekly overtime hours": "overtime_hours_week",
    "Number of concurrent tasks": "tasks_assigned",
    "Days absent (last month)": "absence_days_month",
    "Times late (last month)": "late_arrivals_month",
    "Annual leave days (last 12 months)": "vacation_days_last_year",
}

MODEL_FEATURES = [
    "avg_daily_hours",
    "overtime_hours_week",
    "absence_days_month",
    "late_arrivals_month",
    "tasks_assigned",
    "vacation_days_last_year",
]

FIRST_NAMES = {
    "Male": ["Ahmed", "Omar", "Youssef", "Karim", "Mostafa", "Mahmoud", "Ali"],
    "Female": ["Sara", "Mariam", "Nour", "Salma", "Laila", "Hana", "Aya"],
}
LAST_NAMES = ["Hassan", "Mahmoud", "Ibrahim", "Fathy", "Adel", "Khalil", "Samir"]


def _normalise(value: object) -> str:
    return str(value).strip().lstrip("-").strip()


def _medians(frame: pd.DataFrame) -> Dict[str, float]:
    medians: Dict[str, float] = {}
    for column, mapping in VALUE_MAPS.items():
        values = [mapping[_normalise(value)] for value in frame[column] if _normalise(value) in mapping]
        if not values:
            raise ValueError(f"No mappable answers found for '{column}'.")
        medians[column] = float(pd.Series(values).median())
    return medians


def _features(row: pd.Series, medians: Dict[str, float]) -> dict:
    result = {}
    for survey_column, feature_name in FEATURE_COLUMNS.items():
        answer = _normalise(row[survey_column])
        result[feature_name] = VALUE_MAPS[survey_column].get(answer, medians[survey_column])

    # The database schema uses integer values for these four count features.
    for feature in ("absence_days_month", "late_arrivals_month", "tasks_assigned", "vacation_days_last_year"):
        result[feature] = int(round(result[feature]))
    return result


def _demo_profile(participant_id: str, rng: random.Random) -> tuple[str, str, int, str]:
    gender = "Male" if rng.choice((True, False)) else "Female"
    full_name = f"{rng.choice(FIRST_NAMES[gender])} {rng.choice(LAST_NAMES)}"
    age = rng.randint(22, 55)
    username = f"survey_{participant_id.lower()}"
    return full_name, gender, age, username


def import_survey(source: Path) -> tuple[int, int]:
    if not source.exists():
        raise FileNotFoundError(f"Survey file not found: {source}")
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    frame = pd.read_excel(source, sheet_name="Survey Data")
    required = {"Participant ID", *FEATURE_COLUMNS}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Survey is missing required columns: {', '.join(sorted(missing))}")

    model = joblib.load(MODEL_PATH)
    # The saved Random Forest was trained with parallel workers.  One worker is
    # deterministic for prediction and works in restricted Windows environments.
    if hasattr(model, "set_params"):
        model.set_params(n_jobs=1)
    medians = _medians(frame)
    rng = random.Random("tawazon-survey-import-v1")
    created = 0
    skipped = 0

    init_db()
    db = SessionLocal()
    try:
        for _, row in frame.iterrows():
            participant_id = _normalise(row["Participant ID"])
            full_name, gender, age, username = _demo_profile(participant_id, rng)

            if db.query(User).filter(User.username == username).first():
                skipped += 1
                continue

            data = _features(row, medians)
            model_input = pd.DataFrame([[data[name] for name in MODEL_FEATURES]], columns=MODEL_FEATURES)
            probability = float(model.predict_proba(model_input)[0][1])
            score, level = compute_risk(probability)
            reasons = get_top_reasons(model, data, top_n=3)

            user = User(
                username=username,
                full_name=full_name,
                gender=gender,
                age=age,
                role="employee",
                hashed_password=hash_password(DEFAULT_PASSWORD),
            )
            db.add(user)
            db.flush()

            db.add(Assessment(
                user_id=user.id,
                **data,
                feedback="Imported from an anonymised survey response.",
                risk_score=score,
                level=level,
                workload_probability=round(probability, 4),
                sentiment_risk=0.0,
                top_reasons=json.dumps(reasons),
            ))
            created += 1

        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

    print(f"Imported: {created}; skipped existing: {skipped}")
    print(f"Survey default password for demo accounts: {DEFAULT_PASSWORD}")
    print("Category medians used for unavailable answers:", medians)
    return created, skipped


def main() -> None:
    parser = argparse.ArgumentParser(description="Import an anonymised Tawazon survey into the local database.")
    parser.add_argument("source", type=Path, help="Path to the Excel survey workbook")
    args = parser.parse_args()
    import_survey(args.source)


if __name__ == "__main__":
    main()
