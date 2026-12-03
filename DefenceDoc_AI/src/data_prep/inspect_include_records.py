
import pandas as pd

file = "data/processed/acronym_retained_97_audit.csv"
df = pd.read_csv(file)

included = df[df["Training_Decision"] == "INCLUDE"]

print("=" * 75)
print("INITIAL TRAINING-INCLUDE RECORD REVIEW")
print("=" * 75)

print("Total INCLUDE records:", len(included))

for _, row in included.iterrows():
    print("\n" + "=" * 75)
    print("Record Index:", row["Record_Index"])
    print("Acronym:", row["Acronym"])
    print("Full Form:", row["Full_Form"])
    print("Source:", row["Source"])
    print("PDF Page:", row["PDF_Page"])
    print("Quality Flag:", row["Quality_Flag"])
    print("OCR Flag:", row["OCR_Flag"])
    print("\nCONTEXT:")
    print(row["Final_Context"])
    print("\nReviewer Notes:")
    print(row["Reviewer_Notes"])

print("\n" + "=" * 75)
print("Inspection completed. No source files modified.")
