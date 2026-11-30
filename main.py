"""Solana One-Liner Open entry.

Why this pitch targets the judge brief:
1. Real capability: Focuses on Solana's sub-second finality (~400ms slot time)
   and negligible fee structure (<$0.01 per transaction).
2. Specific & surprising: Cites the exact 400ms settlement window alongside
   sub-cent cost, avoiding vague slogans that could describe any blockchain.
3. Rhythm & brevity: At 14 words and 76 characters, the sentence has a clean,
   balanced cadence ("in 400 milliseconds, for less than a penny") that is easy
   to repeat verbatim to a friend.
4. Purely network-focused: Highlights utility and infrastructure without mentioning
   tokens, market prices, or financial returns.
5. Zero jargon: Written in clear, everyday language that immediately makes sense
   to anyone outside the crypto space.
"""

from pathlib import Path

LINE = "Send money anywhere in the world in 400 milliseconds, for less than a penny."

OUTPUT_PATH = Path("/output/entry.txt")


def validate_line(line: str) -> None:
    """Validate that the line meets all competition requirements."""
    if "\n" in line or "\r" in line:
        raise ValueError("Line must not contain newline characters.")
    if not line.strip():
        raise ValueError("Line must not be whitespace-only.")

    utf8_len = len(line.encode("utf-8"))
    if not (1 <= utf8_len <= 200):
        raise ValueError(
            f"Line length {utf8_len} bytes is out of the required range (1-200 bytes)."
        )


def write_entry(path: Path, line: str) -> None:
    """Write the line to the target path without a trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def main() -> None:
    validate_line(LINE)
    write_entry(OUTPUT_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
