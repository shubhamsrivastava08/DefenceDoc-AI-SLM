import pandas as pd
import pymupdf

input_file = "data/processed/acronym_retained_97_review_v2.csv"
output_file = "data/processed/review_batch_01_aon.txt"

df = pd.read_csv(input_file)

batch = df[
    (df["Training_Decision"] == "NEEDS_REVIEW") &
    (df["Acronym"] == "AoN")
].copy()

pdf_files = {
    "DAP_2020": "data/raw/DAP_2020.pdf",
    "DPM_2025": "data/raw/DPM_2025.pdf"
}

documents = {
    name: pymupdf.open(path)
    for name, path in pdf_files.items()
}

with open(output_file, "w", encoding="utf-8") as f:

    for _, row in batch.iterrows():

        source = row["Source"]
        page_number = int(row["PDF_Page"])

        page_text = documents[source][page_number - 1].get_text("text")

        f.write("\n" + "=" * 80 + "\n")
        f.write(f"Record Index: {row['Record_Index']}\n")
        f.write(f"Acronym: {row['Acronym']}\n")
        f.write(f"Source: {source}\n")
        f.write(f"PDF Page: {page_number}\n")
        f.write(f"Quality Flag: {row['Quality_Flag']}\n")
        f.write(f"OCR Flag: {row['OCR_Flag']}\n")

        for column in ["Full_Form", "Final_Context", "Corrected_Context"]:
            if column in row.index:
                f.write(f"\n{column}:\n{row[column]}\n")

        f.write("\nORIGINAL PDF PAGE TEXT:\n")
        f.write(page_text)
        f.write("\n")

for doc in documents.values():
    doc.close()

print("AoN records extracted:", len(batch))
print("Saved:", output_file)
print("Original PDFs and datasets were not modified.")