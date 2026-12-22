"""Write the contest entry for "Funniest One-Line Excuse for Forgetting to Reply"."""

from pathlib import Path

ENTRY = (
    "Sorry, I sent 'on my way' to a group chat from 2019 instead, "
    "so six strangers are still waiting for me and you got my silence at full speed."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty")
    # splitlines() catches every line boundary (\n, \r, \u2028, \v, ...),
    # including a trailing newline.
    if text.splitlines() != [text]:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
