
from pathlib import Path
import re
import math
from collections import Counter

from rouge_score import rouge_scorer

ROOT = Path(__file__).resolve().parents[2]

SOURCE_FILE = ROOT / "data" / "processed" / "task2_source_passage_dpm2025.txt"
REFERENCE_FILE = ROOT / "data" / "processed" / "task2_reference_summary.txt"

OUTPUT_FILE = ROOT / "data" / "processed" / "task2_extractive_summary.txt"
RESULT_FILE = ROOT / "data" / "processed" / "task2_rouge_results.txt"

MAX_WORDS = 120

STOPWORDS = {
    "the", "a", "an", "and", "or", "of", "to", "in", "for",
    "on", "by", "with", "as", "is", "are", "was", "were",
    "be", "been", "being", "this", "that", "these", "those",
    "it", "its", "from", "at", "which", "who", "their",
    "they", "them", "shall", "may", "will", "would", "should",
    "such", "also", "any", "all", "other", "under", "above",
    "below", "into", "within", "where", "when", "than",
    "has", "have", "had", "not", "if", "then", "there",
    "each", "more", "less", "only", "one", "two"
}


def clean_text(text):
    text = re.sub(r"\[PDF page \d+\]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_sentences(text):
    # Split after sentence-ending punctuation.
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", text)

    cleaned = []
    for sentence in sentences:
        sentence = sentence.strip()
        words = sentence.split()

        if len(words) >= 6:
            cleaned.append(sentence)

    return cleaned


def tokenize(text):
    return re.findall(r"\b[a-zA-Z][a-zA-Z0-9'-]*\b", text.lower())


def generate_summary(source_text):
    sentences = split_sentences(clean_text(source_text))

    all_tokens = tokenize(source_text)
    frequencies = Counter(
        word for word in all_tokens if word not in STOPWORDS
    )

    scored_sentences = []

    for index, sentence in enumerate(sentences):
        tokens = [
            word for word in tokenize(sentence)
            if word not in STOPWORDS
        ]

        if not tokens:
            continue

        # Frequency-based sentence importance score.
        score = sum(
            frequencies[word] for word in tokens
        ) / math.sqrt(len(tokens))

        # Slight preference for earlier sentences.
        position_bonus = 1 / (1 + index * 0.01)
        score *= position_bonus

        scored_sentences.append((score, index, sentence))

    # Select high-scoring sentences while respecting word limit.
    ranked = sorted(
        scored_sentences,
        key=lambda item: item[0],
        reverse=True
    )

    selected = []
    current_words = 0

    for score, index, sentence in ranked:
        sentence_words = len(sentence.split())

        if current_words + sentence_words <= MAX_WORDS:
            selected.append((index, sentence))
            current_words += sentence_words

    # Restore original document order.
    selected.sort(key=lambda item: item[0])

    return " ".join(sentence for _, sentence in selected)


def main():
    if not SOURCE_FILE.exists():
        raise FileNotFoundError(f"Source file not found: {SOURCE_FILE}")

    if not REFERENCE_FILE.exists():
        raise FileNotFoundError(f"Reference file not found: {REFERENCE_FILE}")

    source = SOURCE_FILE.read_text(encoding="utf-8")
    reference = REFERENCE_FILE.read_text(encoding="utf-8")

    generated = generate_summary(source)

    generated_words = len(generated.split())
    reference_words = len(reference.split())

    OUTPUT_FILE.write_text(generated, encoding="utf-8")

    scorer = rouge_scorer.RougeScorer(
        ["rouge1", "rouge2", "rougeL"],
        use_stemmer=True
    )

    scores = scorer.score(reference, generated)

    result_lines = [
        "TASK 2: EXTRACTIVE BASELINE EVALUATION",
        f"Source: Defence Procurement Manual 2025",
        f"Source word count: {len(source.split())}",
        f"Reference summary words: {reference_words}",
        f"Generated summary words: {generated_words}",
        "",
        "ROUGE SCORES (F1):"
    ]

    for metric, score in scores.items():
        result_lines.append(f"{metric}: {score.fmeasure:.4f}")

    result_lines.extend([
        "",
        "Generated summary saved at:",
        str(OUTPUT_FILE),
        "",
        "This is a frequency-based extractive baseline.",
        "ROUGE measures textual overlap, not factual correctness."
    ])

    RESULT_FILE.write_text(
        "\n".join(result_lines),
        encoding="utf-8"
    )

    print("\n--- GENERATED SUMMARY ---\n")
    print(generated)

    print("\n--- EVALUATION ---\n")
    print("\n".join(result_lines))


if __name__ == "__main__":
    main()
