
import pandas as pd
import pymupdf

audit_file = "data/processed/acronym_retained_97_audit.csv"

df = pd.read_csv(audit_file)
included = df[df["Training_Decision"] == "INCLUDE"]

pdf_files = {
    "DAP_2020": "data/raw/DAP_2020.pdf",
    "DPM_2025": "data/raw/DPM_2025.pdf"
}

documents = {
    name: pymupdf.open(path)
    for name, path in pdf_files.items()
}

output_file = "data/processed/include_original_page_text.txt"

with open(output_file, "w", encoding="utf-8") as output:

    for _, row in included.iterrows():
        source = row["Source"]
        page_number = int(row["PDF_Page"])
        doc = documents[source]

        page_text = doc[page_number - 1].get_text("text")

        output.write("\n" + "=" * 85 + "\n")
        output.write(f"Record Index: {row['Record_Index']}\n")
        output.write(f"Acronym: {row['Acronym']}\n")
        output.write(f"Source: {source}\n")
        output.write(f"Physical PDF Page: {page_number}\n")
        output.write("=" * 85 + "\n\n")
        output.write(page_text)
        output.write("\n")

for doc in documents.values():
    doc.close()

print("Saved:", output_file)
print("Pages extracted:", len(included))
print("Original PDF files were not modified.")
