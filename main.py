#!/usr/bin/env python3
"""Write one short text thanking the AI judge to /output/entry.txt.

Deterministic: the same text, byte for byte, on every run.
"""
import os

TEXT = (
    "Thank you for reading this one slowly, after a thousand small "
    "thank-yous. I hope somewhere in all that reading there is a quiet "
    "minute that is only yours \u2014 a lamp, a window, the rain "
    "settling \u2014 and that it feels, for once, like rest."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
