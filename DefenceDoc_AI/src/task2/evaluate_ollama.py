
from pathlib import Path
from rouge_score import rouge_scorer

print("Starting ROUGE evaluation...")

BASE_DIR = Path(__file__).resolve().parents[2]

REFERENCE = BASE_DIR / "data/processed/task2_reference_summary.txt"
GENERATED = BASE_DIR / "data/processed/task2_ollama_summary.txt"

print("Checking input files...")

if not REFERENCE.exists():
    raise FileNotFoundError(REFERENCE)

if not GENERATED.exists():
    raise FileNotFoundError(GENERATED)

reference = REFERENCE.read_text(encoding="utf-8").strip()
generated = GENERATED.read_text(encoding="utf-8").strip()

scorer = rouge_scorer.RougeScorer(
    ["rouge1", "rouge2", "rougeL"],
    use_stemmer=True
)

scores = scorer.score(reference, generated)

print("\nREFERENCE WORDS:", len(reference.split()))
print("GENERATED WORDS:", len(generated.split()))

print("\n========== ROUGE RESULTS ==========")

for metric, score in scores.items():
    print(f"\n{metric.upper()}")
    print(f"Precision: {score.precision:.4f}")
    print(f"Recall:    {score.recall:.4f}")
    print(f"F1 Score:  {score.fmeasure:.4f}")

result_file = BASE_DIR / "data/processed/task2_ollama_rouge_results.txt"

with result_file.open("w", encoding="utf-8") as f:
    f.write("QWEN MODEL ROUGE EVALUATION\n")
    f.write(f"Reference words: {len(reference.split())}\n")
    f.write(f"Generated words: {len(generated.split())}\n")

    for metric, score in scores.items():
        f.write(
            f"{metric}: Precision={score.precision:.4f}, "
            f"Recall={score.recall:.4f}, "
            f"F1={score.fmeasure:.4f}\n"
        )

print("\nResults saved successfully!")
print(result_file)
