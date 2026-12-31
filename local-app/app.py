import argparse
import re
from pathlib import Path

PATTERNS = {
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "PHONE": r"(?<!\w)(?:\+\d{1,3}[ -]?)?\d{10}(?!\d)",
    "URL": r"https?://[^\s<>]+",
}

def redact(text, names=()):
    patterns = dict(PATTERNS)
    if names:
        patterns["NAME"] = r"(?<!\w)(?:" + "|".join(re.escape(n) for n in sorted(names, key=len, reverse=True) if n) + r")(?!\w)"
        if not any(names):
            patterns.pop("NAME")
    for label in ("URL", "EMAIL", "PHONE", "NAME"):
        if label not in patterns:
            continue
        pattern = patterns[label]
        text = re.sub(pattern, "[" + label + "]", text, flags=re.I)
    return text

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    p.add_argument("--name", action="append", default=[])
    args = p.parse_args()
    print(redact(args.file.read_text(encoding="utf-8"), args.name))
