
from pathlib import Path
import json
import re
import pymupdf

BASE_DIR = Path(__file__).resolve().parents[2]
PDF_PATH = BASE_DIR / "data/raw/DPM_2025.pdf"
OUTPUT_DIR = BASE_DIR / "data/processed/task2_test_passages"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

doc = pymupdf.open(PDF_PATH)

# Existing source uses physical PDF pages 17-20.
# Skip those pages (zero-based indexes 16-19).
excluded_pages = set(range(16, 20))

def clean_text(text):
    text = re.sub(r"DPM\s*-\s*2025", " ", text, flags=re.I)
    text = re.sub(r"\n\s*\(\d+\)\s*\n", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

candidates = []

# Try windows of 3, 4 and 5 pages.
for window_size in (3, 4, 5):
    for start in range(0, len(doc) - window_size + 1):
        page_indexes = set(range(start, start + window_size))

        if page_indexes & excluded_pages:
            continue

        raw = "\n".join(
            doc[p].get_text("text") for p in range(start, start + window_size)
        )
        passage = clean_text(raw)
        words = passage.split()

        if 500 <= len(words) <= 1500:
            candidates.append({
                "start_page": start + 1,
                "end_page": start + window_size,
                "text": passage,
                "word_count": len(words)
            })

# Select five passages with no overlapping page ranges.
selected = []

for candidate in sorted(candidates, key=lambda x: x["start_page"]):
    overlaps = any(
        not (
            candidate["end_page"] < item["start_page"]
            or candidate["start_page"] > item["end_page"]
        )
        for item in selected
    )

    if not overlaps:
        selected.append(candidate)

    if len(selected) == 5:
        break

if len(selected) < 5:
    raise RuntimeError(
        f"Only {len(selected)} suitable passages found. "
        "We need to adjust the page-window selection."
    )

for i, item in enumerate(selected, start=1):
    path = OUTPUT_DIR / f"passage_{i}.txt"
    path.write_text(item["text"], encoding="utf-8")
    item["file"] = path.name
    print(
        f"Passage {i}: PDF pages {item['start_page']}-"
        f"{item['end_page']}, {item['word_count']} words"
    )

manifest = OUTPUT_DIR / "passage_manifest.json"
manifest.write_text(
    json.dumps(selected, indent=2),
    encoding="utf-8"
)

print("\n5 additional passages saved successfully.")
print("Folder:", OUTPUT_DIR)
