"""Write the spreadsheet-formula entry judged by this competition.

The gate reads UTF-8 text of 1 to 1000 characters from entry.txt in the
grader output directory. The brief wants four parts: one reusable
Sheets/Excel formula ready to paste, a tiny example table with the
result it returns, one when-to-use line, and a short error checklist.
Standard library only, deterministic, no network.
"""

import os

ENTRY = """Clean a messy email list in one paste (Google Sheets / Excel 365):
=SORT(UNIQUE(FILTER(LOWER(TRIM(A2:A1000)),TRIM(A2:A1000)<>"")))

Example: A2:A6 holds
  Ana@Example.com
   ana@example.com
  (blank)
  bob@x.io
  BOB@x.io
The formula spills exactly:
  ana@example.com
  bob@x.io

When to use: sign-up/CRM lists pasted from several sources, where
duplicates hide behind capitals and spaces and deduping by eye
takes an hour.

Error checklist:
- #SPILL! / #CALC!: clear the cells below/right of the formula; a
  fully blank A2:A1000 spills nothing, so check the range first.
- Wrong range: rows past A1000 are silently ignored; widen both
  A2:A1000 ranges together, never just one.
- Numeric IDs: wrap as TEXT(A2:A1000,"0") or leading zeros vanish.
- It lowercases all: fine for emails, wrong for case-sensitive codes.
- Paste-values the result before deleting column A, or the spill
  vanishes with its source."""

MAX_CHARS = 1000


def output_path() -> str:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    for part in ("=SORT(UNIQUE(FILTER", "Example:", "When to use:", "Error checklist:"):
        if part not in text:
            raise ValueError(f"missing required part: {part}")
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read().strip()
    if written != text:
        raise ValueError("written entry does not match")


if __name__ == "__main__":
    main()
