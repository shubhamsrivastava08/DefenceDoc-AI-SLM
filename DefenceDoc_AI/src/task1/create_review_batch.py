
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parents[2]

source = root / "data" / "processed" / "task1_test_human_review.csv"
output = root / "data" / "processed" / "task1_review_batch_01.csv"

df = pd.read_csv(source)

eligible = df[
    (df["OCR_Flag"] == False)
    & (df["Quality_Flag"] == "REVIEW_REQUIRED")
].copy()

# Select up to 2 records per acronym.
selected = []

for acronym, group in eligible.groupby("Acronym"):
    selected.append(
        group.sample(n=min(2, len(group)), random_state=42)
    )

batch = pd.concat(selected, ignore_index=True)

batch.to_csv(output, index=False)

print("Review Batch 01 created successfully.")
print("Total records:", len(batch))

print("\nAcronym distribution:")
print(batch["Acronym"].value_counts().to_string())

print("\nSaved to:", output)
