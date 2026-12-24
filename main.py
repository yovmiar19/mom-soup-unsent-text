#!/usr/bin/env python3
"""One Sentence: The Text Message You Wish You Had Sent.

Writes a single unsent text to /output/entry.txt, falling back to
./output/entry.txt when /output cannot be used. Standard library
only, deterministic, no network.
"""

from pathlib import Path

# The whole entry. Revision after a two-order mock duel between my
# own candidates: the first draft (a missed Sunday visit to dad)
# lost both orders to this one, because the soup and the kitchen
# give the ache a concrete domestic moment instead of explaining
# the regret. It speaks straight to mom, lowercase, one sentence,
# no full stop at the end, the way the draft would have sat unsent:
# a small triumph, then nobody left to tell.
LINE = (
    "mom, i finally got your soup right and stood "
    "in the kitchen with no one to call"
)

GATE_MIN = 1
GATE_MAX = 240


def check(text):
    """Refuse anything the gate or the brief would refuse."""
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading or trailing space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-240")
    # One sentence: no sentence-ending punctuation inside the line,
    # so nothing can read as a second sentence or an explanation.
    for mark in (".", "!", "?", ";"):
        if mark in text:
            raise ValueError(f"entry contains {mark!r}, not one sentence")
    lowered = text.lower()
    for marker in ("mom", "soup", "kitchen", "no one to call"):
        if marker not in lowered:
            raise ValueError(f"missing concrete marker: {marker}")
    return text


def destination():
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main():
    text = check(LINE)
    path = destination()
    path.write_text(text, encoding="utf-8")
    print(f"{len(text)} chars -> {path}")
    print(text)


if __name__ == "__main__":
    main()
