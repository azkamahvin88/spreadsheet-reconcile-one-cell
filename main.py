"""Write the entry text for make.fun's spreadsheet-formula bounty.

The entry is one Google Sheets formula that reconciles two ID lists
(ledger vs bank) in a single cell, counting duplicates: the n-th copy
of an ID in the ledger is flagged when the bank holds fewer than n
copies. The text below is 994 characters, inside the 1000-character
gate, and carries the four required parts: copy-paste formula, tiny
example table, when-to-use line, error checklist.
"""

import os
import sys
import tempfile

MIN_CHARS = 1
MAX_CHARS = 1000
# Markers for the four parts the brief requires, checked before writing
# so a truncated edit fails loudly instead of shipping a partial entry.
REQUIRED_MARKERS = ("=IFNA(FILTER(", "Example (", "When:", "Checklist:")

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


def validate_entry(entry: str) -> None:
    """Fail with a clear message if the entry breaks the sealed gate.

    The gate is UTF-8 text of 1..1000 characters that is not only
    whitespace. A bare ``assert`` would vanish under ``python -O`` and
    says nothing about which rule broke, so check each rule explicitly
    and also confirm the four required parts survived any edit.
    """
    if not isinstance(entry, str):
        raise SystemExit(f"entry must be str, got {type(entry).__name__}")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} characters; "
            f"the gate allows {MIN_CHARS}..{MAX_CHARS}"
        )
    if not entry.strip():
        raise SystemExit("entry is only whitespace; the gate rejects that")
    missing = [marker for marker in REQUIRED_MARKERS if marker not in entry]
    if missing:
        raise SystemExit(f"entry is missing required part(s): {missing}")
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:  # e.g. a lone surrogate from an edit
        raise SystemExit(f"entry is not encodable as UTF-8: {exc}") from exc


def output_candidates() -> list[str]:
    """Directories to try for entry.txt, best first.

    The sealed runner provides ``/output``; use it only when it already
    exists, so a local run never creates a stray directory at the
    filesystem root just because ``/`` happens to be writable. Locally,
    fall back to ``out/`` beside this script (not the caller's cwd, so
    running from another directory still writes to a predictable place).
    """
    candidates = []
    if os.path.isdir("/output"):
        candidates.append("/output")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    candidates.append(os.path.join(script_dir, "out"))
    return candidates


def write_entry(entry: str) -> str:
    """Write entry atomically to the first usable candidate directory.

    Writes to a temp file in the target directory and renames it over
    entry.txt, so a crash mid-write cannot leave a truncated entry
    behind. Reads the result back and verifies it matches exactly.
    Returns the path written; raises SystemExit if no candidate works.

    ``tempfile.mkstemp`` creates its file mode 0600 (owner-only), and
    ``os.replace`` preserves that mode, so the renamed entry.txt would
    be unreadable by any other user. The grader requires every file in
    the output folder to be readable by any user (mode 0644), so chmod
    explicitly -- on the temp file before the rename (so entry.txt is
    never briefly private) and again on entry.txt after it.
    """
    errors = []
    for out_dir in output_candidates():
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-")
            try:
                with os.fdopen(fd, "w", encoding="utf-8", newline="") as fh:
                    fh.write(entry)
                os.chmod(tmp_path, 0o644)
                os.replace(tmp_path, path)
                os.chmod(path, 0o644)
            except BaseException:
                if os.path.exists(tmp_path):
                    os.unlink(tmp_path)
                raise
            with open(path, encoding="utf-8", newline="") as fh:
                written = fh.read()
            if written != entry:
                raise OSError(
                    f"read-back mismatch: wrote {len(entry)} chars, "
                    f"read {len(written)} from {path}"
                )
            return path
        except OSError as exc:
            errors.append(f"{out_dir}: {exc}")
    raise SystemExit("could not write entry.txt anywhere:\n  " + "\n  ".join(errors))


def main(argv: list[str] | None = None) -> int:
    if argv:
        print(f"usage: {os.path.basename(__file__)}  (takes no arguments)",
              file=sys.stderr)
        return 2
    validate_entry(ENTRY)
    path = write_entry(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars "
          f"(gate {MIN_CHARS}..{MAX_CHARS}, utf-8, read-back verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
