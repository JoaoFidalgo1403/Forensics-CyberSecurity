#!/usr/bin/env python3
"""
pdf_lines_to_wordlist_keep_punct.py

Usage:
    python pdf_lines_to_wordlist_keep_punct.py input.pdf output.txt

What it does:
  - Reads the PDF using pdfplumber.
  - Processes text line-by-line.
  - For each line: lowercases it, strips leading/trailing whitespace.
  - Keeps punctuation and digits exactly as they appear in the PDF.
  - Writes each processed line as a candidate passphrase in the output file.
"""

import argparse
from pathlib import Path

try:
    import pdfplumber
except Exception as e:
    raise SystemExit("pdfplumber is required. Install with: pip install pdfplumber") from e


def process_line(line: str) -> str:
    """Return a lowercase, stripped version of the line (keeps punctuation)."""
    return line.strip().lower()


def pdf_to_line_wordlist(pdf_path: Path, out_path: Path):
    tokens = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue
            for line in text.splitlines():
                candidate = process_line(line)
                if candidate:  # skip empty
                    tokens.append(candidate)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as fh:
        for t in tokens:
            fh.write(t + "\n")

    print(f"Wrote {len(tokens)} lines to {out_path}")


def main():
    p = argparse.ArgumentParser(description="Create a passphrase-candidate list from PDF by lines (keep punctuation).")
    p.add_argument("pdf", type=Path, help="Input PDF file path")
    p.add_argument("out", type=Path, help="Output wordlist txt path")
    args = p.parse_args()

    if not args.pdf.exists():
        raise SystemExit(f"Input PDF not found: {args.pdf}")

    pdf_to_line_wordlist(args.pdf, args.out)


if __name__ == "__main__":
    main()
