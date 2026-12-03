import pandas as pd

file_path = "data/processed/acronym_retained_97_review_v2.csv"
df = pd.read_csv(file_path)

review_df = df[df["Training_Decision"] == "NEEDS_REVIEW"].copy()

print("Total records needing review:", len(review_df))

print("\nAcronym-wise distribution:")
print(review_df["Acronym"].value_counts())

print("\nSource-wise distribution:")
print(review_df["Source"].value_counts())

print("\nQuality flags:")
print(review_df["Quality_Flag"].value_counts(dropna=False))

print("\nOCR flags:")
print(review_df["OCR_Flag"].value_counts(dropna=False))

print("\nFirst 15 records:")
columns = [
    "Record_Index",
    "Acronym",
    "Source",
    "PDF_Page",
    "Quality_Flag",
    "OCR_Flag",
    "Training_Decision"
]

print(review_df[columns].head(15).to_string(index=False))