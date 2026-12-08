#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt (deterministic, stdlib only)."""

import os

def build_entry():
    """Assemble the entry line from named parts and validate the gate."""
    subject = "In 2027, the largest UNI holder will be an autonomous AI agent,"
    mechanism = "its votes cast by smart contract,"
    exclusion = "no human holding the keys."
    line = " ".join([subject, mechanism, exclusion])
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry length {len(line)} outside 1-200")
    return line


ENTRY = build_entry()


def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
