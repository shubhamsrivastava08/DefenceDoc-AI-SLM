
import pandas as pd
from pathlib import Path

root = Path(__file__).resolve().parents[2]
data_dir = root / "data" / "processed"

batch_file = data_dir / "task1_review_batch_01.csv"
output_file = data_dir / "task1_review_batch_01_decisions.csv"

df = pd.read_csv(batch_file)

decisions = {
    0: ("NEEDS_REVIEW", "AoN context requires exact source-page confirmation."),
    1: ("ACCEPT", "AoN explicitly expanded in ship induction procurement context."),
    2: ("ACCEPT", "CFA approval role in contractual deviations verified."),
    3: ("ACCEPT", "CFA role in bid security return decisions verified."),
    4: ("ACCEPT", "DAP procurement procedure context verified."),
    5: ("ACCEPT", "DAP referenced in contract and advance payment context."),
    6: ("ACCEPT", "Earlier DPP provisions explicitly referenced."),
    7: ("ACCEPT", "Buy (Indian-IDDM) category verified."),
    8: ("ACCEPT", "Buy (Indian-IDDM) design and development flowchart verified."),
    9: ("ACCEPT", "RFI explicitly expanded in procurement context."),
    10: ("DUPLICATE", "Overlapping continuation of the preceding RFI context."),
    11: ("ACCEPT", "RFP explicitly expanded in DAP 2020."),
    12: ("NEEDS_REVIEW", "Supplied screenshot does not verify this exact candidate page."),
    13: ("ACCEPT", "TEC explicitly expanded in technical bid evaluation context."),
    14: ("NEEDS_REVIEW", "FPET context does not independently establish TEC expansion."),
    15: ("ACCEPT", "ToT used in Indian Production Agency context."),
    16: ("ACCEPT", "Phased ToT absorption context verified.")
}

df["Reviewer_Decision"] = [
    decisions[i][0] for i in range(len(df))
]

df["Reviewer_Notes"] = [
    decisions[i][1] for i in range(len(df))
]

df.to_csv(output_file, index=False)

print("Batch 01 decisions saved.")
print(df["Reviewer_Decision"].value_counts().to_string())
print("File:", output_file)
