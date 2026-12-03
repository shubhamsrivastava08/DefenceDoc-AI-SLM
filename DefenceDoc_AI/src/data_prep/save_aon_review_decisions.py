import pandas as pd

input_file = "data/processed/acronym_retained_97_review_v2.csv"
output_file = "data/processed/aon_human_review_decisions.csv"

df = pd.read_csv(input_file)

decisions = {
    43: ("INCLUDE", "Annual Acquisition Plan administrative context."),
    166: ("INCLUDE", "AoN processing administrative paragraph only; exclude weapons/platform categorisation passage."),
    185: ("INCLUDE", "AoN validity policy context."),
    211: ("EXCLUDE", "Lease process and operational demonstration context."),
    562: ("INCLUDE", "Vendor name-change approval administrative context."),
    934: ("INCLUDE", "Make-category AoN validity and PFT administrative context."),
    971: ("INCLUDE", "Make-II project timeline and approval authority context."),
    1344: ("EXCLUDE", "ICT/system project context with nearby technical/adversary-countermeasure material."),
    1439: ("INCLUDE", "Explicit AoN expansion and lease procurement policy context."),
    1444: ("EXCLUDE", "OCR-corrupted and overlapping content with record 1439."),
    1458: ("INCLUDE", "AoN validity and subsequent procurement procedure."),
    1595: ("EXCLUDE", "Ship-specific Staff Requirements and operational parameters."),
    1748: ("INCLUDE", "AoN by CFA and quantity-vetting administrative context."),
    1792: ("INCLUDE", "Procurement Committee activities after AoN.")
}

review = df[df["Record_Index"].isin(decisions)].copy()

review["Proposed_Decision"] = review["Record_Index"].map(
    lambda x: decisions[x][0]
)

review["Reviewer_Notes"] = review["Record_Index"].map(
    lambda x: decisions[x][1]
)

review["Review_Status"] = review["Proposed_Decision"].map(
    lambda x: "PENDING_CONTEXT_REPAIR" if x == "INCLUDE" else "PROPOSED_EXCLUDE"
)

review.to_csv(output_file, index=False)

print("AoN review records saved:", len(review))
print("\nProposed decisions:")
print(review["Proposed_Decision"].value_counts())
print("\nReview status:")
print(review["Review_Status"].value_counts())
print("\nSaved:", output_file)
print("Original dataset was not modified.")