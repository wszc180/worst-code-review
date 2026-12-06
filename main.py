#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Prints the sentence to stdout and writes it to entry.txt next to main.py
(so it works even when run from another cwd, e.g. cwd=/)
and /output/entry.txt (the sealed gate reads /output/entry.txt).
"""

import os

SENTENCE = "This fix breaks the workaround our biggest customer relies on — please revert it and document the bug as a feature."


def main() -> None:
    text = SENTENCE.strip()
    assert text, "sentence must not be empty"
    assert len(text.encode("utf-8")) <= 180, (
        f"sentence is {len(text.encode('utf-8'))} UTF-8 bytes, over the 180 limit"
    )
    print(text)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(script_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass  # repo may be read-only in the grader; /output is the graded copy
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
