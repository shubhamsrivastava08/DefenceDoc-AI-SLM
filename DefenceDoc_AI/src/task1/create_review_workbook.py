
import pandas as pd
import re
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[2]

source = ROOT / "data/processed/task1_test_set_100_review.csv"
output = ROOT / "data/processed/task1_test_set_100_review.xlsx"

df = pd.read_csv(source).fillna("")

# Remove Excel-incompatible control characters only in export copy.
def clean_excel_text(value):
    if isinstance(value, str):
        return re.sub(r"[\x00-\x08\x0B\x0C\x0E-\x1F]", "", value)
    return value

excel_df = df.apply(lambda column: column.map(clean_excel_text))
excel_df.to_excel(output, index=False)

wb = load_workbook(output)
ws = wb.active
ws.title = "Human Review"
ws.freeze_panes = "A2"
ws.auto_filter.ref = ws.dimensions

headers = {
    cell.value: cell.column
    for cell in ws[1]
}

if "Reviewer_Decision" in headers:
    col = get_column_letter(headers["Reviewer_Decision"])
    dv = DataValidation(
        type="list",
        formula1='"PENDING,ACCEPT,NEEDS_REVIEW,EXCLUDE"',
        allow_blank=False
    )
    ws.add_data_validation(dv)
    dv.add(f"{col}2:{col}{ws.max_row}")

for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="24476B")

for column in ws.columns:
    letter = get_column_letter(column[0].column)
    max_length = max(
        len(str(cell.value or "")) for cell in column[:20]
    )
    ws.column_dimensions[letter].width = min(
        max(max_length + 3, 14), 45
    )

wb.save(output)

print("Review workbook created:", output)
print("Total records:", len(df))
print(
    "Review pending:",
    (df["Reviewer_Decision"] == "PENDING").sum()
)
print("Original CSV preserved.")
