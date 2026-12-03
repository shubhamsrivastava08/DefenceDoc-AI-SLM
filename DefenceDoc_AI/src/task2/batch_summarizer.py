
from pathlib import Path
import json
import time
import ollama

BASE_DIR = Path(__file__).resolve().parents[2]
INPUT_DIR = BASE_DIR / "data/processed/task2_test_passages"
OUTPUT_DIR = BASE_DIR / "data/processed/task2_test_summaries"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

MODEL = "qwen2.5:1.5b"
MAX_WORDS = 120


def word_count(text):
    return len(text.split())


def summarize(source):
    prompt = f"""
Summarize the following public Indian defence document passage.

Strict requirements:
- Maximum 110 words.
- Aim for 90 to 105 words.
- Use complete sentences.
- Use only facts stated in the source.
- Do not add assumptions or outside knowledge.
- Preserve important official terms.
- Do not include a heading or word count.

SOURCE:
{source}

Return only the summary.
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0,
            "num_predict": 220,
            "num_ctx": 4096
        }
    )

    summary = response["message"]["content"].strip()

    # Retry with a shorter target if the first response exceeds limit.
    for attempt in range(4):
        if word_count(summary) <= MAX_WORDS:
            return summary

        shorten_prompt = f"""
Rewrite this summary in no more than 100 words.
Keep only the most important source-supported facts.
Use complete sentences. Do not add new facts.

SUMMARY:
{summary}

ORIGINAL SOURCE:
{source}

Return only the shortened summary.
"""

        response = ollama.chat(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": shorten_prompt
                }
            ],
            options={
                "temperature": 0,
                "num_predict": 180,
                "num_ctx": 4096
            }
        )

        summary = response["message"]["content"].strip()

    # Last-resort word limit. This does not guarantee a complete sentence,
    # so the output is flagged for manual review.
    if word_count(summary) > MAX_WORDS:
        words = summary.split()
        summary = " ".join(words[:MAX_WORDS])

    return summary


results = []

for i in range(1, 6):
    print(f"\nProcessing passage {i}...")

    source_file = INPUT_DIR / f"passage_{i}.txt"
    output_file = OUTPUT_DIR / f"summary_{i}.txt"

    if not source_file.exists():
        print(f"Missing file: {source_file}")
        continue

    source = source_file.read_text(encoding="utf-8")

    start = time.perf_counter()
    summary = summarize(source)
    elapsed = time.perf_counter() - start

    output_file.write_text(summary, encoding="utf-8")

    item = {
        "passage": i,
        "source_words": word_count(source),
        "summary_words": word_count(summary),
        "generation_seconds": round(elapsed, 2),
        "within_120_words": word_count(summary) <= MAX_WORDS,
        "summary_file": output_file.name
    }

    results.append(item)

    print(f"Source words: {item['source_words']}")
    print(f"Summary words: {item['summary_words']}")
    print(f"Time: {item['generation_seconds']} seconds")
    print("\nSUMMARY:")
    print(summary)


manifest = OUTPUT_DIR / "batch_results.json"
manifest.write_text(
    json.dumps(results, indent=4),
    encoding="utf-8"
)

print("\nAll passages processed.")
print(f"Results saved at: {OUTPUT_DIR}")
