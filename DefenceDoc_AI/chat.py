"""
DefenceDoc AI - Local Terminal Chat
Uses a locally running Ollama model. No cloud API is used.

Examples:
    python chat.py
    python chat.py --model qwen2.5:1.5b
    python chat.py --file "data/processed/task2_test_passages/passage_1.txt"
"""

import argparse
import sys
from pathlib import Path

try:
    import ollama
except ImportError:
    print("Missing dependency: ollama")
    print("Install it with: python -m pip install ollama")
    sys.exit(1)


def read_document(file_path):
    if not file_path:
        return ""
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"Document not found: {path}")
    text = path.read_text(encoding="utf-8", errors="replace").strip()
    if not text:
        raise ValueError(f"Document is empty: {path}")
    return text


def main():
    parser = argparse.ArgumentParser(
        description="Chat with DefenceDoc AI using a local Ollama model."
    )
    parser.add_argument("--model", default="qwen2.5:1.5b")
    parser.add_argument("--file", help="Optional text file for document Q&A")
    args = parser.parse_args()

    try:
        document = read_document(args.file)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}")
        sys.exit(1)

    system_prompt = (
        "You are DefenceDoc AI, an offline assistant for public procurement and policy "
        "documents. Be precise. Never invent facts, dates, figures, rules, citations, or "
        "document contents. If information is missing, say so. Distinguish source statements "
        "from interpretations. Do not provide classified, restricted, operational, or "
        "weapon-enabling guidance."
    )

    if document:
        system_prompt += (
            "\n\nDOCUMENT CONTEXT (the only source for document-specific facts):\n"
            + document
            + "\n\nAnswer document questions only from this context. If a detail is absent, say so."
        )

    messages = [{"role": "system", "content": system_prompt}]

    print("\n" + "=" * 58)
    print(" DefenceDoc AI | Local Terminal Chat")
    print("=" * 58)
    print(f"Model: {args.model}")
    print("Mode:", f"Document Q&A ({args.file})" if document else "General local chat")
    print("Commands: /help  /clear  /exit")
    print("Uses Ollama locally. No cloud API.")
    print("-" * 58)

    try:
        ollama.show(args.model)
    except Exception as exc:
        print("\nCannot access the local Ollama model.")
        print("Start Ollama and run:")
        print(f"ollama pull {args.model}")
        print(f"\nTechnical detail: {exc}")
        sys.exit(1)

    while True:
        try:
            user_text = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting DefenceDoc AI.")
            break

        if not user_text:
            continue
        if user_text.lower() in {"/exit", "/quit"}:
            print("Exiting DefenceDoc AI.")
            break
        if user_text.lower() == "/help":
            print("Ask a question. /clear resets history. /exit closes the chat.")
            continue
        if user_text.lower() == "/clear":
            messages = [{"role": "system", "content": system_prompt}]
            print("Chat history cleared.")
            continue

        messages.append({"role": "user", "content": user_text})
        print("\nDefenceDoc AI: ", end="", flush=True)

        try:
            stream = ollama.chat(
                model=args.model,
                messages=messages,
                stream=True,
                options={"temperature": 0.1},
            )
            answer_parts = []
            for chunk in stream:
                part = chunk.get("message", {}).get("content", "")
                if part:
                    print(part, end="", flush=True)
                    answer_parts.append(part)
            print()
            answer = "".join(answer_parts).strip()
            if answer:
                messages.append({"role": "assistant", "content": answer})
            else:
                messages.pop()
                print("The model returned an empty response.")
        except Exception as exc:
            messages.pop()
            print(f"\nChat request failed: {exc}")
            print("Check that Ollama is running and the model is available.")


if __name__ == "__main__":
    main()
