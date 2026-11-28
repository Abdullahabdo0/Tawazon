"""
train_balanced_comparison.py
============================
Trains and compares the Random Forest model on:
1. Imbalanced dataset (Original: 800 train, 200 test)
2. Balanced dataset   (New: 640 train, 160 test - derived directly from original splits)

Produces:
- Side-by-side Confusion Matrix figure (models/confusion_matrix_comparison.png)
- Feature Importance chart (models/feature_importance_balanced.png)
- Full metrics comparison table printed and saved
- Balanced model artifact (models/workload_model_balanced.pkl)
"""

import os
import json
import warnings
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, confusion_matrix, classification_report
)

warnings.filterwarnings("ignore")

ROOT = os.path.dirname(os.path.abspath(__file__))
ORIGINAL_DATA_PATH = os.path.join(ROOT, "data", "employees.csv")
BALANCED_TRAIN_PATH = os.path.join(ROOT, "data", "train_balanced.csv")
BALANCED_TEST_PATH = os.path.join(ROOT, "data", "test_balanced.csv")
MODEL_DIR = os.path.join(ROOT, "models")
BALANCED_MODEL_PATH = os.path.join(MODEL_DIR, "workload_model_balanced.pkl")

FEATURES = [
    "avg_daily_hours",
    "overtime_hours_week",
    "absence_days_month",
    "late_arrivals_month",
    "tasks_assigned",
    "vacation_days_last_year",
]
TARGET = "burnout"

def run_comparison():
    # ── 1. Imbalanced Setup ──────────────────────────────────────────
    df_orig = pd.read_csv(ORIGINAL_DATA_PATH)
    X_orig = df_orig[FEATURES]
    y_orig = df_orig[TARGET]
    
    X_train_imb, X_test_imb, y_train_imb, y_test_imb = train_test_split(
        X_orig, y_orig, test_size=0.20, random_state=42, stratify=y_orig
    )

    rf_imb = RandomForestClassifier(
        n_estimators=200, max_depth=10, min_samples_split=5, random_state=42, n_jobs=-1
    )
    rf_imb.fit(X_train_imb, y_train_imb)
    y_pred_imb = rf_imb.predict(X_test_imb)

    cm_imb = confusion_matrix(y_test_imb, y_pred_imb)
    acc_imb = accuracy_score(y_test_imb, y_pred_imb)
    prec_imb_0 = precision_score(y_test_imb, y_pred_imb, pos_label=0)
    rec_imb_0  = recall_score(y_test_imb, y_pred_imb, pos_label=0)
    f1_imb_0   = f1_score(y_test_imb, y_pred_imb, pos_label=0)

    prec_imb_1 = precision_score(y_test_imb, y_pred_imb, pos_label=1)
    rec_imb_1  = recall_score(y_test_imb, y_pred_imb, pos_label=1)
    f1_imb_1   = f1_score(y_test_imb, y_pred_imb, pos_label=1)

    macro_f1_imb = f1_score(y_test_imb, y_pred_imb, average="macro")

    # ── 2. Balanced Setup ────────────────────────────────────────────
    train_bal = pd.read_csv(BALANCED_TRAIN_PATH)
    test_bal = pd.read_csv(BALANCED_TEST_PATH)

    X_train_bal = train_bal[FEATURES]
    y_train_bal = train_bal[TARGET]
    X_test_bal = test_bal[FEATURES]
    y_test_bal = test_bal[TARGET]

    rf_bal = RandomForestClassifier(
        n_estimators=200, max_depth=10, min_samples_split=5, random_state=42, n_jobs=-1
    )
    rf_bal.fit(X_train_bal, y_train_bal)
    y_pred_bal = rf_bal.predict(X_test_bal)

    # Save balanced model
    joblib.dump(rf_bal, BALANCED_MODEL_PATH)
    print(f"[Model] Saved balanced model to: {BALANCED_MODEL_PATH}")

    cm_bal = confusion_matrix(y_test_bal, y_pred_bal)
    acc_bal = accuracy_score(y_test_bal, y_pred_bal)
    prec_bal_0 = precision_score(y_test_bal, y_pred_bal, pos_label=0)
    rec_bal_0  = recall_score(y_test_bal, y_pred_bal, pos_label=0)
    f1_bal_0   = f1_score(y_test_bal, y_pred_bal, pos_label=0)

    prec_bal_1 = precision_score(y_test_bal, y_pred_bal, pos_label=1)
    rec_bal_1  = recall_score(y_test_bal, y_pred_bal, pos_label=1)
    f1_bal_1   = f1_score(y_test_bal, y_pred_bal, pos_label=1)

    macro_f1_bal = f1_score(y_test_bal, y_pred_bal, average="macro")

    # ── 3. Plot Confusion Matrix Comparison ──────────────────────────
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # CM Imbalance
    sns.heatmap(cm_imb, annot=True, fmt="d", cmap="Blues", ax=axes[0],
                xticklabels=["No Burnout (0)", "Burnout (1)"],
                yticklabels=["No Burnout (0)", "Burnout (1)"],
                annot_kws={"size": 14, "weight": "bold"})
    axes[0].set_title(f"Imbalanced Test Set (N=200)\nAccuracy: {acc_imb*100:.2f}% | Macro F1: {macro_f1_imb*100:.2f}%",
                      fontsize=12, fontweight="bold", pad=12)
    axes[0].set_xlabel("Predicted Label", fontsize=11, fontweight="bold")
    axes[0].set_ylabel("True Label", fontsize=11, fontweight="bold")

    # Annotate details inside CM Imbalance
    axes[0].text(0.5, 0.25, f"TN={cm_imb[0,0]}", ha="center", va="center", color="gray", fontsize=9)
    axes[0].text(1.5, 0.25, f"FP={cm_imb[0,1]}", ha="center", va="center", color="gray", fontsize=9)
    axes[0].text(0.5, 1.25, f"FN={cm_imb[1,0]}", ha="center", va="center", color="gray", fontsize=9)
    axes[0].text(1.5, 1.25, f"TP={cm_imb[1,1]}", ha="center", va="center", color="gray", fontsize=9)

    # CM Balance
    sns.heatmap(cm_bal, annot=True, fmt="d", cmap="Greens", ax=axes[1],
                xticklabels=["No Burnout (0)", "Burnout (1)"],
                yticklabels=["No Burnout (0)", "Burnout (1)"],
                annot_kws={"size": 14, "weight": "bold"})
    axes[1].set_title(f"Balanced Test Set (N=160)\nAccuracy: {acc_bal*100:.2f}% | Macro F1: {macro_f1_bal*100:.2f}%",
                      fontsize=12, fontweight="bold", pad=12)
    axes[1].set_xlabel("Predicted Label", fontsize=11, fontweight="bold")
    axes[1].set_ylabel("True Label", fontsize=11, fontweight="bold")

    # Annotate details inside CM Balance
    axes[1].text(0.5, 0.25, f"TN={cm_bal[0,0]}", ha="center", va="center", color="gray", fontsize=9)
    axes[1].text(1.5, 0.25, f"FP={cm_bal[0,1]}", ha="center", va="center", color="gray", fontsize=9)
    axes[1].text(0.5, 1.25, f"FN={cm_bal[1,0]}", ha="center", va="center", color="gray", fontsize=9)
    axes[1].text(1.5, 1.25, f"TP={cm_bal[1,1]}", ha="center", va="center", color="gray", fontsize=9)

    plt.suptitle("Confusion Matrix Comparison: Imbalanced vs. Balanced Model",
                 fontsize=15, fontweight="bold", y=1.03)
    plt.tight_layout()
    cm_fig_path = os.path.join(MODEL_DIR, "confusion_matrix_comparison.png")
    plt.savefig(cm_fig_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[Plot] Confusion matrix comparison saved to: {cm_fig_path}")

    # ── 4. Feature Importance for Balanced Model ─────────────────────
    importances = rf_bal.feature_importances_
    sorted_idx = np.argsort(importances)
    plt.figure(figsize=(8, 5))
    plt.barh([FEATURES[i] for i in sorted_idx], importances[sorted_idx], color="#0d9488", edgecolor="black")
    plt.title("Feature Importance (Balanced Random Forest Model)", fontsize=13, fontweight="bold")
    plt.xlabel("Gini Importance")
    plt.tight_layout()
    fi_path = os.path.join(MODEL_DIR, "feature_importance_balanced.png")
    plt.savefig(fi_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"[Plot] Feature importance saved to: {fi_path}")

    # ── 5. Print Comparison Summary Table ────────────────────────────
    comparison_data = {
        "Metric": [
            "Dataset Total Rows",
            "Train / Test Split",
            "Train Samples (Class 0 / Class 1)",
            "Test Samples (Class 0 / Class 1)",
            "Accuracy",
            "Precision (Class 0 - No Burnout)",
            "Recall (Class 0 - No Burnout)",
            "F1-Score (Class 0 - No Burnout)",
            "Precision (Class 1 - Burnout)",
            "Recall (Class 1 - Burnout)",
            "F1-Score (Class 1 - Burnout)",
            "Macro Average F1-Score",
            "True Positive (TP)",
            "True Negative (TN)",
            "False Positive (FP)",
            "False Negative (FN)"
        ],
        "Imbalanced Model": [
            f"{len(df_orig)} (559 / 441)",
            "80% / 20%",
            f"{len(X_train_imb)} (447 / 353)",
            f"{len(X_test_imb)} (112 / 88)",
            f"{acc_imb*100:.2f}%",
            f"{prec_imb_0*100:.2f}%",
            f"{rec_imb_0*100:.2f}%",
            f"{f1_imb_0*100:.2f}%",
            f"{prec_imb_1*100:.2f}%",
            f"{rec_imb_1*100:.2f}%",
            f"{f1_imb_1*100:.2f}%",
            f"{macro_f1_imb*100:.2f}%",
            f"{cm_imb[1,1]}",
            f"{cm_imb[0,0]}",
            f"{cm_imb[0,1]}",
            f"{cm_imb[1,0]}"
        ],
        "Balanced Model": [
            f"800 (400 / 400)",
            "80% / 20%",
            f"{len(X_train_bal)} (320 / 320)",
            f"{len(X_test_bal)} (80 / 80)",
            f"{acc_bal*100:.2f}%",
            f"{prec_bal_0*100:.2f}%",
            f"{rec_bal_0*100:.2f}%",
            f"{f1_bal_0*100:.2f}%",
            f"{prec_bal_1*100:.2f}%",
            f"{rec_bal_1*100:.2f}%",
            f"{f1_bal_1*100:.2f}%",
            f"{macro_f1_bal*100:.2f}%",
            f"{cm_bal[1,1]}",
            f"{cm_bal[0,0]}",
            f"{cm_bal[0,1]}",
            f"{cm_bal[1,0]}"
        ]
    }

    comp_df = pd.DataFrame(comparison_data)
    print("\n" + "="*80)
    print("                     MODEL PERFORMANCE COMPARISON")
    print("="*80)
    print(comp_df.to_string(index=False))
    print("="*80)

    # Save to JSON for quick programmatic consumption
    with open(os.path.join(MODEL_DIR, "comparison_results.json"), "w") as f:
        json.dump(comparison_data, f, indent=2)

if __name__ == "__main__":
    run_comparison()
