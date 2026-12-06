"""Entry for 'The Pettiest Line a Program Ever Delivered' (make.fun).

Writes one line of text to /output/entry.txt.
"""
import os

ENTRY = """The dialog's Cancel button slid one pixel left as you clicked it — the software equivalent of 'oops, my hand slipped.'"""


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
