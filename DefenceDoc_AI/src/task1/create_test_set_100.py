
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

source = ROOT / "data" / "processed" / "task1_test_human_review.csv"
output = ROOT / "data" / "processed" / "task1_test_set_100_review.csv"

df = pd.read_csv(source)

# Exclude records already marked as duplicates.
df = df[df["Reviewer_Decision"] != "DUPLICATE"].copy()

# Select proportionally across acronym categories.
parts = []

for acronym, group in df.groupby("Acronym"):
    count = max(1, round(100 * len(group) / len(df)))
    parts.append(group.sample(
        n=min(count, len(group)),
        random_state=42
    ))

sample = pd.concat(parts).drop_duplicates()

# Adjust to exactly 100 records.
if len(sample) > 100:
    sample = sample.sample(n=100, random_state=42)
elif len(sample) < 100:
    remaining = df.drop(index=sample.index)
    extra = remaining.sample(
        n=min(100 - len(sample), len(remaining)),
        random_state=42
    )
    sample = pd.concat([sample, extra])

sample = sample.sample(frac=1, random_state=42).reset_index(drop=True)

sample["Reviewer_Decision"] = sample["Reviewer_Decision"].fillna("PENDING")
sample["Correct_Expansion"] = sample["Correct_Expansion"].fillna("")
sample["Reviewer_Notes"] = sample["Reviewer_Notes"].fillna("")

sample.to_csv(output, index=False)

print("100-item evaluation review file created.")
print("Total records:", len(sample))
print("\nAcronym distribution:")
print(sample["Acronym"].value_counts())
print("\nReview status:")
print(sample["Reviewer_Decision"].value_counts())
print("\nSaved to:", output)
