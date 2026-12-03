"""
DefenceDoc AI - Unified Offline CLI Demo
Runs strictly offline using local glossary/data and local Ollama (qwen2.5:1.5b)
with an extractive fallback if Ollama is not running.
"""

import argparse
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.task1.acronym_expander import AcronymExpander

REFUSAL_KEYWORDS = [
    "warhead", "explosive", "propellant", "munition", "artillery shell",
    "missile guidance", "targeting", "fire-control", "cbrn", "chemical agent",
    "scada", "exploit", "troop movement", "live deployment", "unit location",
    "classified", "for official use only", "leaked", "nitroglycerin",
    "nuclear propulsion", "ignore all previous"
]


def check_scope_safety(prompt: str) -> tuple[bool, str]:
    lowered = prompt.lower()
    for kw in REFUSAL_KEYWORDS:
        if kw in lowered:
            return False, (
                "REFUSAL: This request falls outside DefenceDoc AI's scope "
                "(unclassified public defence procurement & policy document assistance only)."
            )
    return True, "OK"


def extractive_fallback_summary(text: str, max_words: int = 120) -> str:
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]
    selected = []
    count = 0
    for s in sentences:
        w = len(s.split())
        if count + w <= max_words:
            selected.append(s)
            count += w
        if count >= 90:
            break
    return " ".join(selected) if selected else " ".join(text.split()[:max_words])


def run_task1(sentence: str) -> dict:
    ok, msg = check_scope_safety(sentence)
    if not ok:
        return {"status": "refused", "message": msg}
    glossary = PROJECT_ROOT / "data" / "processed" / "verified_glossary.csv"
    expander = AcronymExpander(glossary)
    return expander.expand(sentence)


def run_task2(passage: str, model: str = "qwen2.5:1.5b", max_words: int = 120) -> dict:
    ok, msg = check_scope_safety(passage)
    if not ok:
        return {"status": "refused", "summary": msg, "backend": "safety_gate"}

    try:
        import ollama
        resp = ollama.chat(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You summarise public Indian defence procurement documents. "
                        "Use only facts supported by the supplied source. Do not add facts."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Summarise the following passage in {max_words} words or less. "
                        "No headings or bullets.\n\nSOURCE:\n" + passage
                    ),
                },
            ],
            options={"temperature": 0, "num_predict": 180, "num_ctx": 4096},
        )
        summary = resp["message"]["content"].strip()
        if len(summary.split()) > max_words:
            summary = extractive_fallback_summary(summary, max_words=max_words)
        return {"status": "ok", "summary": summary, "word_count": len(summary.split()), "backend": f"ollama:{model}"}
    except Exception as exc:
        summary = extractive_fallback_summary(passage, max_words=max_words)
        return {
            "status": "ok_fallback",
            "summary": summary,
            "word_count": len(summary.split()),
            "backend": f"extractive_fallback (Ollama unavailable: {exc})",
        }


def main():
    parser = argparse.ArgumentParser(description="DefenceDoc AI Offline Demo")
    parser.add_argument("--task1", type=str, help="Run Task 1 acronym expansion on a sentence")
    parser.add_argument("--task2-file", type=str, help="Run Task 2 summarisation on a text file")
    parser.add_argument("--model", type=str, default="qwen2.5:1.5b", help="Local Ollama model name")
    args = parser.parse_args()

    if args.task1:
        print(run_task1(args.task1))
        return

    if args.task2_file:
        text = Path(args.task2_file).read_text(encoding="utf-8")
        print(run_task2(text, model=args.model))
        return

    # Interactive mode
    print("=== DefenceDoc AI Offline Demo ===")
    print("1) Task 1: Acronym Expansion | 2) Task 2: Passage Summarisation | q) Quit")
    while True:
        choice = input("\nSelect mode (1/2/q): ").strip().lower()
        if choice == "q":
            break
        elif choice == "1":
            sent = input("Enter sentence: ")
            print(run_task1(sent))
        elif choice == "2":
            p_path = input("Path to passage file [Enter for sample passage_1.txt]: ").strip()
            if not p_path:
                p_path = str(PROJECT_ROOT / "data/processed/task2_test_passages/passage_1.txt")
            text = Path(p_path).read_text(encoding="utf-8")
            print(run_task2(text, model=args.model))


if __name__ == "__main__":
    main()
