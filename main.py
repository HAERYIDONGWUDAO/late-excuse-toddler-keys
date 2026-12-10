#!/usr/bin/env python3
"""Late excuse entry: one funny line, written to /output/entry.txt."""
import os

ENTRY = "Sorry — my neighbor's toddler hid my keys in the dog's water bowl and negotiated like a tiny union rep."
LIMIT = 280  # the excuse lands in one breath


def validate(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty")
    if len(cleaned) > LIMIT:
        raise ValueError(f"entry is {len(cleaned)} chars, limit is {LIMIT}")
    if "\n" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def write_entry(text):
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    text = validate(ENTRY)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
