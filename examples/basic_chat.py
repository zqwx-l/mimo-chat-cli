#!/usr/bin/env python3
"""
examples/basic_chat.py
======================
Contoh penggunaan dasar MiMo API — chat tanpa streaming.

Cara jalankan:
    cd mimo-chat-cli
    pip install -r requirements.txt
    cp .env.example .env   # isi MIMO_API_KEY
    python examples/basic_chat.py
"""

import os
import sys

# Allow running from the examples/ directory
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from dotenv import load_dotenv
from openai import OpenAI

# ── Load environment variables ────────────────────────────────────────────────
load_dotenv()

API_KEY  = os.getenv("MIMO_API_KEY", "")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://api.xiaomimimo.com/v1")
MODEL    = os.getenv("MIMO_MODEL",    "MiMo-7B-RL")

if not API_KEY:
    print("ERROR: MIMO_API_KEY not set. Copy .env.example to .env and add your key.")
    sys.exit(1)


def chat(messages: list[dict], model: str = MODEL) -> str:
    """
    Send a list of messages to MiMo API and return the response text.

    Args:
        messages: List of {'role': ..., 'content': ...} dicts.
        model:    Model identifier (default from env).

    Returns:
        The assistant's reply as a plain string.
    """
    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=1024,
        temperature=0.7,
    )
    return response.choices[0].message.content or ""


def single_question(question: str) -> str:
    """
    Ask a one-shot question without conversation history.

    Args:
        question: The question to ask.

    Returns:
        The model's answer.
    """
    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant powered by Xiaomi MiMo.",
        },
        {
            "role": "user",
            "content": question,
        },
    ]
    return chat(messages)


def multi_turn_conversation() -> None:
    """
    Demonstrate a multi-turn conversation where each reply builds
    on the previous messages.
    """
    print("\n" + "=" * 60)
    print("  Multi-turn Conversation Demo — Xiaomi MiMo")
    print("=" * 60 + "\n")

    history = [
        {
            "role": "system",
            "content": (
                "You are a friendly Python tutor. Keep answers concise "
                "and always include short code examples."
            ),
        }
    ]

    turns = [
        "What is a list comprehension in Python?",
        "Can you show me a more complex example with a condition?",
        "How does that differ from using filter() and map()?",
    ]

    for question in turns:
        print(f"User: {question}\n")

        history.append({"role": "user", "content": question})
        answer = chat(history)
        history.append({"role": "assistant", "content": answer})

        print(f"MiMo: {answer}\n")
        print("-" * 60 + "\n")


def main() -> None:
    # ── Example 1: Single question ────────────────────────────────
    print("\n" + "=" * 60)
    print("  Example 1: Single Question")
    print("=" * 60 + "\n")

    question = "Explain what makes Xiaomi MiMo different from other small language models."
    print(f"Question: {question}\n")

    answer = single_question(question)
    print(f"Answer:\n{answer}\n")

    # ── Example 2: Coding question ────────────────────────────────
    print("=" * 60)
    print("  Example 2: Coding Assistant")
    print("=" * 60 + "\n")

    code_question = (
        "Write a Python function that reads a CSV file and returns "
        "a list of dictionaries, with proper error handling."
    )
    print(f"Question: {code_question}\n")

    code_answer = single_question(code_question)
    print(f"Answer:\n{code_answer}\n")

    # ── Example 3: Multi-turn conversation ────────────────────────
    multi_turn_conversation()


if __name__ == "__main__":
    main()
