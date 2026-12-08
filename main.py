"""AI Secret Diary V2: one brutally honest diary line about the boss.

Writes a single sentence to <output>/entry.txt. Stdlib only, deterministic.
"""

import os

LINE = (
    "My boss introduces me as his memory, and yesterday he forgot my name "
    "in front of a client, so I introduced myself as his memory and he nodded."
)


def entry_text():
    return LINE


def validate(text):
    """Enforce the sealed gate locally: UTF-8, 1-280 chars, not only
    whitespace, exactly one sentence (a single terminal period)."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty, non-whitespace text")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    text.encode("utf-8")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    text = entry_text()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
