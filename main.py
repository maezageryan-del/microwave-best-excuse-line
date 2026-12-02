"""The Microwave's Best Excuse.

Prints the single line (63 characters) and also writes it to the
harness output file, /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = "You wanted hot, I wanted spinning — we compromised on spinning."


def main() -> None:
    # The gate requires 1 to 280 characters of UTF-8 text, one line.
    # 63 characters, 65 bytes; one sentence, first-person microwave voice.
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in LINE, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # The printed line is the entry; never let a missing output
        # directory hide it.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
