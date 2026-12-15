"""Writes the spreadsheet-formula entry text to /output/entry.txt."""

import os

TEXT = """Google Sheets: bank lines missing from your ledger
Paste in E2 (keep E:F below/right empty):
=IFERROR(SORT(UNIQUE(FILTER(A2:B,A2:A<>"",ISNA(MATCH(A2:A,C2:C,0))))),"All matched")
Example: A=Bank ref, B=Amount, C=Ledger ref
INV-101 | 250 | INV-101
INV-102 | 480 | INV-103
INV-103 | 125 | INV-105
INV-104 | 480 |
INV-102 | 480 |
Returns: INV-102 | 480  and  INV-104 | 480
When: month-end reconciliation: paste once over hundreds of bank lines and chase only the unmatched ones, instead of ticking every line against the ledger by eye for an hour. Swap A and C for the reverse check.
Checklist:
- Refs must match exactly: INV-0102 is not INV-102; trailing spaces break MATCH. Format both columns alike.
- Start at row 2, else the header lists as unmatched; notes below the table in A:C are scanned too.
- Empty bank rows are ignored; nothing unmatched returns "All matched", not an error.
- #REF! = the spill in E:F is blocked; clear those cells.
- Identical ref+amount duplicates show once (UNIQUE)."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
