#!/usr/bin/env python3
"""Aica Force Push — make.fun entry.

Writes one deterministic line (max 200 characters) to
/output/entry.txt, falling back to ./output/entry.txt.
"""
import os
import sys

LINE = "Force-pushed to main on a Friday. Your commits live on in my heart, if not the reflog. Tests pass. Probably. Ship it and log off — I already have."
MAX_CHARS = 200


def validate(text):
    if not text or text != text.strip():
        raise ValueError("empty or padded text")
    if len(text) > MAX_CHARS:
        raise ValueError("text exceeds %d characters" % MAX_CHARS)
    for ch in text:
        if ch in "\n\r" or ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("control character in text")
    text.encode("utf-8").decode("utf-8")
    return text


def output_path():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    payload = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(payload + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
