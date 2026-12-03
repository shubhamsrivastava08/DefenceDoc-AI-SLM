
import pandas as pd

input_file = "data/processed/acronym_retained_97_audit.csv"
output_file = "data/processed/acronym_retained_97_review_v2.csv"

df = pd.read_csv(input_file)

decisions = {
    43: (
        "NEEDS_REVIEW",
        "Annual Acquisition Plan context; OCR flag and context boundaries need verification."
    ),
    166: (
        "NEEDS_REVIEW",
        "AoN processing context; OCR corruption in cost figures requires source verification."
    ),
    185: (
        "NEEDS_REVIEW",
        "AoN validity context; OCR and passage boundaries require verification."
    ),
    934: (
        "NEEDS_REVIEW",
        "Make-category AoN validity context; safety and context screening required."
    ),
    971: (
        "NEEDS_REVIEW",
        "Make-II project timeline context; OCR and safety screening required."
    ),
    1178: (
        "EXCLUDE",
        "Submarine-specific procurement context; excluded under conservative defence safety screening."
    )
}

for index, (decision, note) in decisions.items():
    mask = df["Record_Index"] == index
    df.loc[mask, "Training_Decision"] = decision
    df.loc[mask, "Reviewer_Notes"] = note

df.to_csv(output_file, index=False)

print("Saved:", output_file)
print("\nUpdated decisions:")
print(df["Training_Decision"].value_counts())

print("\nUpdated records:")
print(
    df[df["Record_Index"].isin(decisions.keys())][
        ["Record_Index", "Acronym", "Training_Decision", "Reviewer_Notes"]
    ].to_string(index=False)
)

print("\nOriginal dataset was not modified.")
