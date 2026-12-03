
import pandas as pd

input_file = "data/processed/near_duplicate_reviewed_v18.csv"
output_file = "data/processed/near_duplicate_reviewed_v19.csv"

df = pd.read_csv(input_file)

decisions = {
    780: ("REMOVE_DUPLICATE", "EXCLUDE", "Shorter overlapping IM Kit based ToT evaluation context."),
    781: ("KEEP", "EXCLUDE", "More complete IM Kit based ToT evaluation context; exclude pending safety review."),

    1197: ("KEEP", "EXCLUDE", "More complete submarine design and ToT context; excluded due to military capability relevance."),
    1198: ("REMOVE_DUPLICATE", "EXCLUDE", "Shorter overlapping submarine design and ToT context."),

    1199: ("REMOVE_DUPLICATE", "EXCLUDE", "Shorter overlapping ToT module and board terms of reference context."),
    1200: ("KEEP", "NEEDS_REVIEW", "More complete ToT module explanation; OCR and safety screening required."),

    1230: ("REMOVE_DUPLICATE", "EXCLUDE", "Shorter overlapping RFP requirements and ToT context."),
    1231: ("KEEP", "NEEDS_REVIEW", "More complete RFP requirements context; OCR and safety screening required."),

    1295: ("KEEP", "NEEDS_REVIEW", "More complete technology acquisition and indigenisation context; safety screening required."),
    1296: ("REMOVE_DUPLICATE", "EXCLUDE", "Shorter overlapping technology acquisition context."),

    1300: ("KEEP", "NEEDS_REVIEW", "Explicit Transfer of Technology heading and explanation; safety screening required."),
    1301: ("REMOVE_DUPLICATE", "EXCLUDE", "Overlapping ToT explanation with additional next-section text.")
}

for index, (dedup, training, note) in decisions.items():
    mask = df["Record_Index"] == index
    df.loc[mask, "Dedup_Decision"] = dedup
    df.loc[mask, "Training_Decision"] = training
    df.loc[mask, "Reviewer_Notes"] = note

df.to_csv(output_file, index=False)

print("Saved:", output_file)
print("Total records:", len(df))
print("Reviewed records:", (df["Dedup_Decision"] != "PENDING").sum())
print("Reviewed clusters:", df[df["Dedup_Decision"] != "PENDING"]["Cluster_ID"].nunique())

print("\nDuplicate decisions:")
print(df["Dedup_Decision"].value_counts())

print("\nTraining decisions:")
print(df["Training_Decision"].value_counts())
