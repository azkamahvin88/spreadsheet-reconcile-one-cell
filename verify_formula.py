"""Local simulation of the entry's Google Sheets formula.

Sheets: =IFNA(FILTER(A2:A1000,(A2:A1000<>"")*MAP(A2:A1000,SEQUENCE(999),
  LAMBDA(x,i,COUNTIF(A$2:INDEX(A$2:A$1000,i),x)>COUNTIF(C$2:C$1000,x)))),
  "All matched ✓")

For each ledger row, COUNTIF up to that row is which copy of the ID it
is; if that copy number beats the bank list's total count of the ID,
the row is unmatched and FILTER spills it. IFNA turns FILTER's #N/A
(no unmatched rows) into "All matched ✓".
"""


def unmatched(ledger, bank):
    out = []
    for i, x in enumerate(ledger):
        if x == "":
            continue  # (A2:A1000<>"") drops blank rows
        copy_no = sum(1 for y in ledger[: i + 1] if y == x)
        in_bank = sum(1 for y in bank if y == x)
        if copy_no > in_bank:
            out.append(x)
    return out or ["All matched ✓"]


CASES = [
    # The example printed in the entry: 2nd INV-101 and INV-104 spill.
    (["INV-101", "INV-102", "INV-101", "INV-103", "INV-104"],
     ["INV-102", "INV-101", "INV-103", "INV-105"],
     ["INV-101", "INV-104"]),
    # Duplicates fully covered -> IFNA branch.
    (["A", "B", "A"], ["A", "A", "B"], ["All matched ✓"]),
    # Blank ledger rows are ignored, not flagged.
    (["A", "", "B", ""], ["A"], ["B"]),
    # Three copies vs one bank match -> two excess copies spill.
    (["X", "X", "X"], ["X"], ["X", "X"]),
    # Empty bank list -> everything is unmatched.
    (["A", "B"], [], ["A", "B"]),
    # Bank-only extras are not shown (swap A/C to see them).
    (["A"], ["A", "Z", "Z"], ["All matched ✓"]),
]

if __name__ == "__main__":
    for ledger, bank, expected in CASES:
        got = unmatched(ledger, bank)
        status = "OK " if got == expected else "FAIL"
        print(f"{status} ledger={ledger} bank={bank} -> {got}")
        assert got == expected, (ledger, bank, got, expected)
    print(f"ALL {len(CASES)} CASES PASS")
