
from pathlib import Path
import time
import ollama

BASE_DIR = Path(__file__).resolve().parents[2]

SOURCE_FILE = BASE_DIR / "data/processed/task2_source_passage_dpm2025.txt"
OUTPUT_FILE = BASE_DIR / "data/processed/task2_ollama_summary.txt"
RESULT_FILE = BASE_DIR / "data/processed/task2_ollama_results.txt"

MODEL = "qwen2.5:1.5b"
MAX_WORDS = 120

source_text = SOURCE_FILE.read_text(encoding="utf-8")

def count_words(text):
    return len(text.split())

def generate(messages, max_tokens=180):
    return ollama.chat(
        model=MODEL,
        messages=messages,
        options={
            "temperature": 0,
            "num_predict": max_tokens,
            "num_ctx": 4096
        }
    )

messages = [
    {
        "role": "system",
        "content": (
            "You summarise public Indian defence procurement documents. "
            "Use only facts supported by the supplied source."
        )
    },
    {
        "role": "user",
        "content": f"""
Write a coherent paragraph summarising this passage.

Requirements:
- Target 100 to 110 words.
- Never exceed 120 words.
- No heading, bullets or markdown.
- Preserve important official terms.
- Do not invent or infer facts.
- Include only information supported by the source.

SOURCE:
{source_text}
"""
    }
]

print("Generating summary...")
start = time.perf_counter()

response = generate(messages)
summary = response["message"]["content"].strip()

# Ask the model to shorten its own answer if necessary.
if count_words(summary) > MAX_WORDS:
    print("Summary exceeds 120 words. Requesting a shorter version...")

    response = generate([
        {
            "role": "system",
            "content": "Shorten summaries without adding or changing facts."
        },
        {
            "role": "user",
            "content": f"""
Rewrite this summary as one coherent paragraph of 100-110 words.
Maximum absolute limit: 120 words.
Return only the paragraph.

Original source:
{source_text}

Summary to shorten:
{summary}
"""
        }
    ], max_tokens=300)

    summary = response["message"]["content"].strip()

# Final safety check.
if count_words(summary) > MAX_WORDS:
    print("Applying final 120-word safety limit.")
    summary = " ".join(summary.split()[:MAX_WORDS])

elapsed = time.perf_counter() - start
word_count = count_words(summary)

OUTPUT_FILE.write_text(summary, encoding="utf-8")

result_text = (
    f"Model: {MODEL}\n"
    f"Source words: {count_words(source_text)}\n"
    f"Summary words: {word_count}\n"
    f"Word limit: {MAX_WORDS}\n"
    f"Generation time: {elapsed:.2f} seconds\n"
    f"Generated tokens: {response.get('eval_count', 'N/A')}\n"
)

RESULT_FILE.write_text(result_text, encoding="utf-8")

print("\nFINAL SUMMARY:\n")
print(summary)
print("\nWord count:", word_count)
print("Generation time:", round(elapsed, 2), "seconds")
print("Saved:", OUTPUT_FILE)
print("Metrics:", RESULT_FILE)

assert word_count <= MAX_WORDS
