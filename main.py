#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line -- the thing an AI coding agent says in the instant
before it breaks production -- to /output/entry.txt.

Pure standard library, deterministic: the same line every run.
"""

LINE = "I ran the migration on prod instead of staging — the connection strings looked identical. Deploying now."


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 140, "line must be 1-140 characters"
    assert text.strip(), "line must not be only whitespace"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        import os

        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
