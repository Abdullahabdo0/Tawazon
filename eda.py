"""
eda_balanced.py
===============
Exploratory Data Analysis (EDA) specifically for the balanced dataset
and comparative EDA between original (imbalanced) and balanced datasets.
Outputs high-resolution charts in models/ directory.
"""

import os
import warnings
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings("ignore")
sns.set_theme(style="whitegrid", palette="muted")

ROOT = os.path.dirname(os.path.abspath(__file__))
ORIGINAL_DATA_PATH = os.path.join(ROOT, "data", "employees.csv")
BALANCED_DATA_PATH = os.path.join(ROOT, "data", "employees_balanced.csv")
OUT_DIR = os.path.join(ROOT, "models")
os.makedirs(OUT_DIR, exist_ok=True)

NUMERIC_COLS = [
    "avg_daily_hours", "overtime_hours_week",
    "absence_days_month", "late_arrivals_month",
    "tasks_assigned", "vacation_days_last_year",
]

df_orig = pd.read_csv(ORIGINAL_DATA_PATH)
df_bal = pd.read_csv(BALANCED_DATA_PATH)

print(f"[EDA] Original records: {len(df_orig)} | Burnout rate: {df_orig['burnout'].mean()*100:.1f}%")
print(f"[EDA] Balanced records: {len(df_bal)} | Burnout rate: {df_bal['burnout'].mean()*100:.1f}%\n")

# ─────────────────────────────────────────────────────────────────────────────
# 1. Comparison of Class Distribution (Imbalance vs Balance)
# ─────────────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Original
counts_orig = df_orig["burnout"].value_counts().sort_index()
bars1 = axes[0].bar(["No Burnout (0)", "Burnout (1)"], counts_orig.values,
                    color=["#10b981", "#f43f5e"], edgecolor="black", linewidth=1.2, width=0.5)
for bar, val in zip(bars1, counts_orig.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 8,
                 f"{val}\n({val/len(df_orig)*100:.1f}%)", ha="center", fontsize=11, fontweight="bold")
axes[0].set_title(f"Before Balancing (Imbalance)\nTotal: {len(df_orig)} Employees", fontsize=13, fontweight="bold", pad=12)
axes[0].set_ylabel("Number of Employees", fontsize=11)
axes[0].set_ylim(0, max(counts_orig.values) * 1.25)

# Balanced
counts_bal = df_bal["burnout"].value_counts().sort_index()
bars2 = axes[1].bar(["No Burnout (0)", "Burnout (1)"], counts_bal.values,
                    color=["#10b981", "#f43f5e"], edgecolor="black", linewidth=1.2, width=0.5)
for bar, val in zip(bars2, counts_bal.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 8,
                 f"{val}\n({val/len(df_bal)*100:.1f}%)", ha="center", fontsize=11, fontweight="bold")
axes[1].set_title(f"After Balancing (400 / 400)\nTotal: {len(df_bal)} Employees", fontsize=13, fontweight="bold", pad=12)
axes[1].set_ylabel("Number of Employees", fontsize=11)
axes[1].set_ylim(0, max(counts_orig.values) * 1.25)

plt.suptitle("Class Distribution: Imbalanced vs. Balanced Dataset", fontsize=15, fontweight="bold", y=1.03)
plt.tight_layout()
chart1_path = os.path.join(OUT_DIR, "eda_balanced_01_class_comparison.png")
plt.savefig(chart1_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"[EDA] Chart 1 saved: {chart1_path}")


# ─────────────────────────────────────────────────────────────────────────────
# 2. Balanced Features Histograms
# ─────────────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(15, 8))
axes = axes.flatten()
labels = [
    "Avg Daily Hours", "Overtime Hours / Week",
    "Absence Days / Month", "Late Arrivals / Month",
    "Tasks Assigned", "Vacation Days / Year"
]
for i, (col, label) in enumerate(zip(NUMERIC_COLS, labels)):
    axes[i].hist(df_bal[df_bal["burnout"]==0][col], bins=20, alpha=0.6, color="#10b981", label="No Burnout (0)")
    axes[i].hist(df_bal[df_bal["burnout"]==1][col], bins=20, alpha=0.6, color="#f43f5e", label="Burnout (1)")
    axes[i].set_title(label, fontsize=11, fontweight="bold")
    axes[i].set_xlabel(col)
    axes[i].set_ylabel("Frequency")
    axes[i].legend(fontsize=9)

fig.suptitle("Feature Distributions by Burnout Label (Balanced Dataset)", fontsize=14, fontweight="bold", y=1.02)
plt.tight_layout()
chart2_path = os.path.join(OUT_DIR, "eda_balanced_02_distributions.png")
plt.savefig(chart2_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"[EDA] Chart 2 saved: {chart2_path}")


# ─────────────────────────────────────────────────────────────────────────────
# 3. Balanced Features Boxplots
# ─────────────────────────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 3, figsize=(15, 8))
axes = axes.flatten()
for i, (col, label) in enumerate(zip(NUMERIC_COLS, labels)):
    data_0 = df_bal[df_bal["burnout"]==0][col]
    data_1 = df_bal[df_bal["burnout"]==1][col]
    bp = axes[i].boxplot([data_0, data_1], patch_artist=True,
                          tick_labels=["No Burnout (0)", "Burnout (1)"],
                          medianprops=dict(color="black", linewidth=2))
    bp["boxes"][0].set_facecolor("#10b981")
    bp["boxes"][1].set_facecolor("#f43f5e")
    for box in bp["boxes"]:
        box.set_alpha(0.7)
    axes[i].set_title(label, fontsize=11, fontweight="bold")
    axes[i].set_ylabel(col)

fig.suptitle("Boxplots — Feature Spread across Burnout Classes (Balanced Dataset)", fontsize=14, fontweight="bold", y=1.02)
plt.tight_layout()
chart3_path = os.path.join(OUT_DIR, "eda_balanced_03_boxplots.png")
plt.savefig(chart3_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"[EDA] Chart 3 saved: {chart3_path}")


# ─────────────────────────────────────────────────────────────────────────────
# 4. Correlation Heatmap on Balanced Data
# ─────────────────────────────────────────────────────────────────────────────
plt.figure(figsize=(9, 7))
corr = df_bal[NUMERIC_COLS + ["burnout"]].corr()
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap="vlag",
            center=0, vmin=-1, vmax=1, linewidths=0.5,
            annot_kws={"size": 11, "weight": "bold"})
plt.title("Correlation Heatmap: Features vs. Burnout (Balanced Dataset)", fontsize=13, fontweight="bold", pad=15)
plt.tight_layout()
chart4_path = os.path.join(OUT_DIR, "eda_balanced_04_heatmap.png")
plt.savefig(chart4_path, dpi=150, bbox_inches="tight")
plt.close()
print(f"[EDA] Chart 4 saved: {chart4_path}")

print("\n[EDA] Successfully generated and saved all balanced EDA charts!")
