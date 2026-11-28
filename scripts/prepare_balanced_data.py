import os
import pandas as pd
from sklearn.model_selection import train_test_split

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORIGINAL_DATA_PATH = os.path.join(ROOT, "data", "employees.csv")
BALANCED_DATA_PATH = os.path.join(ROOT, "data", "employees_balanced.csv")
BALANCED_TRAIN_PATH = os.path.join(ROOT, "data", "train_balanced.csv")
BALANCED_TEST_PATH = os.path.join(ROOT, "data", "test_balanced.csv")

def prepare_balanced_data(random_state=42):
    df = pd.read_csv(ORIGINAL_DATA_PATH)
    print(f"Original dataset shape: {df.shape}")
    print(f"Original class counts:\n{df['burnout'].value_counts()}\n")

    # Recreate the exact original train / test split
    train_orig, test_orig = train_test_split(
        df, test_size=0.20, random_state=random_state, stratify=df["burnout"]
    )
    
    print(f"Original Train shape: {train_orig.shape} | counts: {dict(train_orig['burnout'].value_counts())}")
    print(f"Original Test shape:  {test_orig.shape} | counts: {dict(test_orig['burnout'].value_counts())}\n")

    # Balanced Test: exactly 80 from class 0 and 80 from class 1 (subset of test_orig)
    test_c0 = test_orig[test_orig["burnout"] == 0].sample(n=80, random_state=random_state)
    test_c1 = test_orig[test_orig["burnout"] == 1].sample(n=80, random_state=random_state)
    test_balanced = pd.concat([test_c0, test_c1]).sample(frac=1.0, random_state=random_state).reset_index(drop=True)

    # Balanced Train: exactly 320 from class 0 and 320 from class 1 (subset of train_orig)
    train_c0 = train_orig[train_orig["burnout"] == 0].sample(n=320, random_state=random_state)
    train_c1 = train_orig[train_orig["burnout"] == 1].sample(n=320, random_state=random_state)
    train_balanced = pd.concat([train_c0, train_c1]).sample(frac=1.0, random_state=random_state).reset_index(drop=True)

    # Combined balanced dataset
    df_balanced = pd.concat([train_balanced, test_balanced]).reset_index(drop=True)

    print("--- Balanced Datasets Created ---")
    print(f"Balanced Train shape: {train_balanced.shape} | counts: {dict(train_balanced['burnout'].value_counts())}")
    print(f"Balanced Test shape:  {test_balanced.shape}  | counts: {dict(test_balanced['burnout'].value_counts())}")
    print(f"Total Balanced shape: {df_balanced.shape}    | counts: {dict(df_balanced['burnout'].value_counts())}\n")

    # Save files
    df_balanced.to_csv(BALANCED_DATA_PATH, index=False)
    train_balanced.to_csv(BALANCED_TRAIN_PATH, index=False)
    test_balanced.to_csv(BALANCED_TEST_PATH, index=False)

    print(f"Saved balanced dataset to: {BALANCED_DATA_PATH}")
    print(f"Saved balanced train to:   {BALANCED_TRAIN_PATH}")
    print(f"Saved balanced test to:    {BALANCED_TEST_PATH}")

if __name__ == "__main__":
    prepare_balanced_data()
