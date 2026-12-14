"""Write the one-liner about life with an AI assistant for the make.fun bounty."""

import os


PARTS = [
    "My AI assistant remembers everything I said, which is how I learned ",
    "I say 'just one quick thing' 400 times a week.",
]


def build_line() -> str:
    """Assemble the line from its two halves."""
    return "".join(PARTS)


def validate_line(line: str) -> str:
    """Keep the gate happy: one non-empty line, 1 to 140 characters."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, outside 1-140")
    if "'just one quick thing'" not in line:
        raise ValueError("line lost its punchline")
    return line


def main() -> None:
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
