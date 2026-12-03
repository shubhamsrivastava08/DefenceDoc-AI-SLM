import pandas as pd
import pymupdf

input_file = "data/processed/aon_human_review_decisions.csv"
output_file = "data/processed/aon_context_repair_working.csv"

df = pd.read_csv(input_file)

# Only proposed INCLUDE records
batch = df[df["Proposed_Decision"] == "INCLUDE"].copy()

pdf_files = {
    "DAP_2020": "data/raw/DAP_2020.pdf",
    "DPM_2025": "data/raw/DPM_2025.pdf"
}

documents = {
    name: pymupdf.open(path)
    for name, path in pdf_files.items()
}

original_page_text = []

for _, row in batch.iterrows():
    source = row["Source"]
    page_number = int(row["PDF_Page"])

    document = documents[source]

    if page_number < 1 or page_number > len(document):
        raise ValueError(
            f"Invalid page {page_number} in {source}"
        )

    page_text = document[page_number - 1].get_text("text")
    original_page_text.append(page_text)

    print(
        f"Extracted Record {row['Record_Index']} "
        f"| {source} | PDF Page {page_number}"
    )

batch["Original_Page_Text"] = original_page_text

# Columns for manual context repair
batch["Repaired_Context"] = ""
batch["Context_Review_Notes"] = ""
batch["Context_Repair_Status"] = "PENDING"

batch.to_csv(output_file, index=False, encoding="utf-8-sig")

for document in documents.values():
    document.close()

print("\nExtraction completed.")
print("Total records:", len(batch))
print("Saved:", output_file)
print("Original PDFs and datasets were not modified.")