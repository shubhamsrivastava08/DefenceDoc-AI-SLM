
import pandas as pd
import shutil
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
data_dir = root / "data" / "processed"

master_file = data_dir / "task1_test_human_review.csv"
batch_file = data_dir / "task1_review_batch_01_decisions.csv"
backup_file = data_dir / "task1_test_human_review.before_batch01.csv"

master = pd.read_csv(master_file)
batch = pd.read_csv(batch_file)
master["Reviewer_Decision"] = master["Reviewer_Decision"].astype("object")
master["Reviewer_Notes"] = master["Reviewer_Notes"].astype("object")
master["Correct_Expansion"] = master["Correct_Expansion"].astype("object")

def normalize(value):
    return re.sub(r"\s+", " ", str(value)).strip().lower()

def make_key(row):
    return (
        str(row["Acronym"]).strip(),
        str(row["Source"]).strip(),
        str(row["PDF_Page"]).strip(),
        normalize(row["Original_Context"])
    )

master_keys = {}
for index, row in master.iterrows():
    key = make_key(row)
    master_keys.setdefault(key, []).append(index)

# Validate all batch records before changing the master file.
matched = []

for _, row in batch.iterrows():
    key = make_key(row)
    indices = master_keys.get(key, [])

    if len(indices) != 1:
        raise ValueError(
            f"Expected one master match, found {len(indices)} "
            f"for {row['Acronym']} / {row['Source']} / {row['PDF_Page']}"
        )

    matched.append(indices[0])

if len(set(matched)) != len(matched):
    raise ValueError("Multiple batch records matched the same master row.")

# Create backup before updating.
shutil.copy2(master_file, backup_file)

for batch_index, master_index in enumerate(matched):
    decision = batch.iloc[batch_index]["Reviewer_Decision"]
    note = batch.iloc[batch_index]["Reviewer_Notes"]

    master.at[master_index, "Reviewer_Decision"] = decision
    master.at[master_index, "Reviewer_Notes"] = note

    if decision == "ACCEPT":
        master.at[master_index, "Correct_Expansion"] = (
            batch.iloc[batch_index]["Full_Form"]
        )

master.to_csv(master_file, index=False)

print("Master review sheet updated successfully.")
print("Matched records:", len(matched))
print("\nUpdated decision counts:")
print(master["Reviewer_Decision"].value_counts().to_string())
print("\nBackup saved:", backup_file)
