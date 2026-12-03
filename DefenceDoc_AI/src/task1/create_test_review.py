
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parents[2]

source = root / "data" / "processed" / "task1_test_candidates.csv"
output = root / "data" / "processed" / "task1_test_human_review.csv"

df = pd.read_csv(source)

review = df[
    [
        "Acronym",
        "Full_Form",
        "Source",
        "PDF_Page",
        "Original_Context",
        "Quality_Flag",
        "OCR_Flag",
    ]
].copy()

review["Reviewer_Decision"] = "PENDING"
review["Correct_Expansion"] = ""
review["Reviewer_Notes"] = ""

review.to_csv(output, index=False)

print("Human review sheet created.")
print("Total records:", len(review))
print("Pending review:", (review["Reviewer_Decision"] == "PENDING").sum())
print("Saved to:", output)
