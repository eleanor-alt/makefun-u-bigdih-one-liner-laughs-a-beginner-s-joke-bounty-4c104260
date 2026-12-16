import os

ENTRY = "I joined a gym for confidence, and now I'm confident enough to cancel my membership.\n"


def validate(text):
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "entry is whitespace only"
    text.encode("utf-8")
    assert text.count("\n") == 1 and text.endswith("\n")
    line = text.strip()
    assert "\n" not in line, "entry must be a single line"
    # One sentence only: a single terminal period, no other sentence breaks.
    assert line.endswith(".")
    assert line.count(".") == 1
    assert "!" not in line and "?" not in line and ";" not in line
    # Economical: a one-liner, not a paragraph.
    assert len(line.split()) <= 25, len(line.split())


def main():
    validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
