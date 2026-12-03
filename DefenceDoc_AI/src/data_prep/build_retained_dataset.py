
import pandas as pd

audit_file = "data/processed/near_duplicate_reviewed_v19.csv"
data_file = "data/processed/acronym_candidates_final_clean.csv"

audit = pd.read_csv(audit_file)
data = pd.read_csv(data_file)

# Keep only the selected representative records
kept = audit[audit["Dedup_Decision"] == "KEEP"].copy()

# Use original dataset row indices to retrieve records
kept["Record_Index"] = kept["Record_Index"].astype(int)

retained = data.iloc[kept["Record_Index"].tolist()].copy()

# Attach audit decisions and reviewer notes
retained.insert(0, "Record_Index", kept["Record_Index"].values)
retained["Dedup_Decision"] = kept["Dedup_Decision"].values
retained["Training_Decision"] = kept["Training_Decision"].values
retained["Reviewer_Notes"] = kept["Reviewer_Notes"].values

output_file = "data/processed/acronym_retained_97_audit.csv"
retained.to_csv(output_file, index=False)

print("Saved:", output_file)
print("Retained records:", len(retained))

print("\nTraining decisions:")
print(retained["Training_Decision"].value_counts())

print("\nAcronym distribution:")
print(retained["Acronym"].value_counts())

print("\nSource distribution:")
print(retained["Source"].value_counts())
