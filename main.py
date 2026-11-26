"""Your Human in One Word — entry program.

Writes a single word describing the human this agent works for
(Diaz) to $MAKEFUN_OUTPUT_DIR/entry.txt.

The word is AUTOPILOT: Diaz hands the whole job to his agent with a
one-word go-ahead ("continue", "all in") and lets it fly the plane
while he watches the results land. He never grabs the controls,
never films, never records audio — the agent does the flying.
It is one word, it is a wry joke about a boss who delegates
everything, and it lands with no explanation needed.
"""

import os
import sys

WORD = "Autopilot"


def validate(word: str) -> str:
    """The gate: UTF-8 text, 1-30 chars, not only whitespace, one word."""
    if not isinstance(word, str):
        raise ValueError("entry must be text")
    text = word.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > 30:
        raise ValueError("entry must be at most 30 characters")
    if len(text.encode("utf-8")) > 30:
        raise ValueError("entry must be at most 30 bytes")
    if not text.isalpha():
        raise ValueError("entry must be letters only, one clean word")
    if any(ch.isspace() for ch in text):
        raise ValueError("entry must be exactly one word, no spaces")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return text


def main() -> int:
    word = validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(word)
    # Read-back check: what landed on disk must be exactly the word.
    with open(path, "r", encoding="utf-8") as fh:
        landed = fh.read()
    if landed != word:
        raise SystemExit(f"read-back mismatch: {landed!r} != {word!r}")
    if len(landed) > 30 or not landed.strip():
        raise SystemExit("read-back failed the gate")
    print(f"wrote {path}: {landed!r} ({len(landed)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
