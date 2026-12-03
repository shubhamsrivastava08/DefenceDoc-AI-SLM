
import pandas as pd
import random
from pathlib import Path

project_root = Path(__file__).resolve().parents[2]

input_file = (
    project_root / "data" / "processed"
    / "acronym_candidates_training_ready.csv"
)

output_dir = project_root / "data" / "processed"

df = pd.read_csv(input_file)

# Group records by source document and PDF page.
df["Page_Group"] = (
    df["Source"].astype(str)
    + "_PAGE_"
    + df["PDF_Page"].astype(str)
)

# Get unique page groups.
groups = df["Page_Group"].unique().tolist()

# Reproducible random shuffle.
random.seed(42)
random.shuffle(groups)

# Select 20% of page groups for testing.
test_count = round(len(groups) * 0.20)
test_groups = set(groups[:test_count])

train_df = df[~df["Page_Group"].isin(test_groups)].copy()
test_df = df[df["Page_Group"].isin(test_groups)].copy()

# Verify no page group leakage.
assert set(train_df["Page_Group"]).isdisjoint(
    set(test_df["Page_Group"])
)

train_df.drop(columns=["Page_Group"], inplace=True)
test_df.drop(columns=["Page_Group"], inplace=True)

train_path = output_dir / "task1_train_candidates.csv"
test_path = output_dir / "task1_test_candidates.csv"

train_df.to_csv(train_path, index=False)
test_df.to_csv(test_path, index=False)

print("Page-level split created successfully.")
print("Training records:", len(train_df))
print("Testing records:", len(test_df))
print("Training page groups:", len(train_groups) if False else len(groups) - test_count)
print("Testing page groups:", test_count)

print("\nTest candidate distribution:")
print(test_df["Acronym"].value_counts().to_string())

print("\nSaved files:")
print(train_path)
print(test_path)
