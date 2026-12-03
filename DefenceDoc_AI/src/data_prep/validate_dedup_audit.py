
import pandas as pd

audit_file = "data/processed/near_duplicate_reviewed_v19.csv"
data_file = "data/processed/acronym_candidates_final_clean.csv"

audit = pd.read_csv(audit_file)
data = pd.read_csv(data_file)

print("=" * 65)
print("FINAL DEDUPLICATION AUDIT VALIDATION")
print("=" * 65)

print("\n1. AUDIT INTEGRITY")
print("Audit records:", len(audit))
print("Unique record indices:", audit["Record_Index"].nunique())
print("Unique clusters:", audit["Cluster_ID"].nunique())
print("Pending duplicate decisions:", (audit["Dedup_Decision"] == "PENDING").sum())

print("\n2. DUPLICATE DECISIONS")
print(audit["Dedup_Decision"].value_counts())

print("\n3. TRAINING DECISIONS AMONG RETAINED RECORDS")
kept = audit[audit["Dedup_Decision"] == "KEEP"].copy()
print(kept["Training_Decision"].value_counts())

print("\n4. RETAINED RECORDS BY ACRONYM")
print(kept["Acronym"].value_counts())

print("\n5. RETAINED RECORDS BY SOURCE")
print(kept["Source"].value_counts())

print("\n6. DATASET INDEX CHECK")
valid_indices = set(range(len(data)))
audit_indices = set(audit["Record_Index"].astype(int))

invalid = audit_indices - valid_indices
print("Invalid record indices:", len(invalid))

print("\n7. FINAL CHECK")
checks = {
    "All 96 clusters reviewed": audit["Cluster_ID"].nunique() == 96,
    "All 206 records accounted for": len(audit) == 206,
    "No pending duplicate decisions": (audit["Dedup_Decision"] == "PENDING").sum() == 0,
    "No duplicate record indices": audit["Record_Index"].nunique() == len(audit),
    "All indices valid": len(invalid) == 0
}

for name, passed in checks.items():
    print(("PASS" if passed else "CHECK"), "-", name)

print("\nValidation complete.")
