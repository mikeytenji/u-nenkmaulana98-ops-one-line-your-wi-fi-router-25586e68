#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

The confession is a credit grudge only a router can hold: six years of
blame under one name, and every success thanked to the streaming service.
Deadpan, one sentence, punch on the final clause.
"""
import os

ENTRY = (
    "I die at the reveal every night because for six years you've "
    "blamed me as 'the Wi-Fi' and thanked Netflix for everything that worked."
)
MAX_CHARS = 280


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    if len(text) > 160:
        raise ValueError("short is strong: keep the confession tight")
    if text != text.strip() or "  " in text:
        raise ValueError("no edge whitespace or double spaces")
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127 or code > 126:
            raise ValueError("plain printable ASCII only, one line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence")
    beats = ["I die at the reveal every night", "for six years",
             "blamed me as 'the Wi-Fi'", "thanked Netflix",
             "everything that worked."]
    pos = -1
    for beat in beats:
        nxt = text.find(beat, pos + 1)
        if nxt < 0:
            raise ValueError("missing beat in order: " + beat)
        pos = nxt
    # The grudge needs both halves: blame for failures, no credit for wins.
    if "blamed" not in text or "thanked" not in text:
        raise ValueError("confession needs the blame and the missing thanks")
    for banned in ("clock out", "lunch break", "microwave", "fridge",
                   "unplug", "buffering"):
        if banned in text.lower():
            raise ValueError("saturated angle crept in: " + banned)


def output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base, raw)


def main():
    validate(ENTRY)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    with open(path, "rb") as fh:
        back = fh.read()
    if back != ENTRY.encode("utf-8"):
        raise ValueError("read-back mismatch")
    print("wrote", path, len(ENTRY), "chars")
    print(ENTRY)


if __name__ == "__main__":
    main()
