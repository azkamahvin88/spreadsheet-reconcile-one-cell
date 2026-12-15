"""Write the entry text for make.fun's spreadsheet-formula bounty.

The entry is one Google Sheets formula that reconciles two ID lists
(ledger vs bank) in a single cell, counting duplicates: the n-th copy
of an ID in the ledger is flagged when the bank holds fewer than n
copies. The text below is 994 characters, inside the 1000-character
gate, and carries the four required parts: copy-paste formula, tiny
example table, when-to-use line, error checklist.
"""

import os

ENTRY = """RECONCILE TWO LISTS, ONE CELL (Google Sheets)
Paste in E2: ledger A2:A1000, bank C2:C1000. Spills each ledger ID the bank cannot cover, counting duplicates — a 2nd INV-101 with one bank match is flagged:
=IFNA(FILTER(A2:A1000,(A2:A1000<>"")*MAP(A2:A1000,SEQUENCE(999),LAMBDA(x,i,COUNTIF(A$2:INDEX(A$2:A$1000,i),x)>COUNTIF(C$2:C$1000,x)))),"All matched ✓")
Logic: COUNTIF up to a row = which copy it is; copy # over the bank's count = unmatched.
Example (A ledger | C bank -> E spills):
INV-101 | INV-102 -> INV-101
INV-102 | INV-101 -> INV-104
INV-101 | INV-103
INV-103 | INV-105
INV-104 |
When: month-end bank/ledger, invoices, stock — an hour of ticking lists, gone. Swap A/C for bank-only items.
Checklist:
- Paste outside A/C or it reads itself; past row 1000 grow ranges + SEQUENCE together.
- IDs as text both sides: INV-0101 ≠ INV-101; numbers lose leading zeros.
- Headers in range count as IDs; blanks ignored.
- Same ID, wrong amount passes: IDs only — check amounts on flagged rows.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1..1000"
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "out"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("out", exist_ok=True)
        path = os.path.join("out", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
