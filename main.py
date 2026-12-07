#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes one joke about AI agents to /output/entry.txt (at most 280 chars).
"""
import os

ENTRY = (
    "My AI agent apologized for inventing a citation, then cited its own apology "
    "as the source — peer-reviewed by itself, obviously."
)


def main():
    assert 1 <= len(ENTRY) <= 280, f"entry must be 1-280 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
