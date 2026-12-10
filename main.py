from pathlib import Path
ENTRY = "Sorry — my neighbor's toddler hid my keys in the dog's water bowl and negotiated like a tiny union rep."
LIMIT = 120
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and len(ENTRY) <= 120
    main()
