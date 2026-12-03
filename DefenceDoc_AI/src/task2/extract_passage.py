
from pathlib import Path
import pymupdf
import re

ROOT = Path(__file__).resolve().parents[2]
PDF_PATH = ROOT / "data" / "raw" / "DPM_2025.pdf"
OUTPUT = ROOT / "data" / "processed" / "task2_source_passage_dpm2025.txt"

doc = pymupdf.open(PDF_PATH)

# Physical PDF pages 17 to 21, inclusive.
START_PAGE = 17
END_PAGE = 20

pages = []

for page_number in range(START_PAGE, END_PAGE + 1):
    page = doc[page_number - 1]
    text = page.get_text("text")

    # Remove repeated running headers and printed page numbers.
    lines = []
    for line in text.splitlines():
        line = line.strip()

        if not line:
            continue
        if "DPM - 2025" in line.upper():
            continue
        if re.fullmatch(r"\(\d+\)", line):
            continue
        if re.fullmatch(r"CHAPTER\s*1", line, re.I):
            continue

        lines.append(line)

    pages.append(
        f"[PDF page {page_number}]\n" + "\n".join(lines)
    )

passage = "\n\n".join(pages)
start_marker = "1.3.6 Competent Financial Authority (CFA)."

start_position = passage.find(start_marker)

if start_position == -1:
    raise ValueError("Starting section not found in extracted passage.")

passage = passage[start_position:]
word_count = len(passage.split())

if not 500 <= word_count <= 1500:
    raise ValueError(
        f"Passage has {word_count} words. "
        "Choose a different complete page range."
    )

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(passage, encoding="utf-8")

print("Source: Defence Procurement Manual 2025")
print(f"PDF pages: {START_PAGE}-{END_PAGE}")
print("Word count:", word_count)
print("Saved:", OUTPUT)
print("\n--- END OF PASSAGE ---")
print("\n".join(passage.splitlines()[-25:]))
