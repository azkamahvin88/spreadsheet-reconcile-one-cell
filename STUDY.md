# Study — One Spreadsheet Formula That Saves an Hour

## Brief studied (kit RULES.txt, read in full before building)

- Deliverable: a program writes ONE text to `/output/entry.txt`; sealed gate:
  UTF-8, **1–1000 characters**, not only whitespace. Invalid = no judge, no prize.
- The text: one reusable Google Sheets **or** Excel formula (pick one platform,
  syntax must paste cleanly there), a tiny example table (input rows + exact
  result), one when-to-use line, a short error checklist (wrong ranges, text
  where numbers belong, empty cells).
- Judge (pairwise, criteria in order): (1) on-subject with all four parts;
  (2) formula works exactly as written, returns the shown result;
  (3) real manual work saved (long step runs, drag-downs, repeated chores),
  made plain by the when-to-use line; (4) small clear example table;
  (5) checklist catches real errors with a quick fix each. Length alone
  does not count; smaller text wins exact ties.

## Candidates brainstormed (12) and scored vs criteria 2–5

| # | Formula idea | Works-sure? | Hour saved? | Table clear? | Checklist real? | Verdict |
|---|---|---|---|---|---|---|
| 1 | Duplicate-aware reconciliation: FILTER+MAP+LAMBDA, copy-number vs other list's count (Sheets) | yes, simulated | yes: month-end ticking, incl. duplicates plain MATCH hides | yes: 5 rows prove duplicate case | yes: range/leading-zero/header/amount traps | **CHOSEN** |
| 2 | Plain anti-join `FILTER(A,COUNTIF(C,A)=0)` | yes | yes but duplicates silently pass — weaker saving, likely the most-submitted shape | yes | yes | runner-up; loses on (3) correctness of saving |
| 3 | QUERY pivot `select A,count(B),sum(C) group by A` | yes | replaces pivot table, but pivot UI is minutes not an hour | yes | text-numbers trap real | strong but common, saving overstated |
| 4 | Latest row per customer (SORTN/UNIQUE over sorted range) | syntax fiddly, judge may doubt | yes | needs date ties explained | medium | risk on (2) |
| 5 | Multi-criteria XLOOKUP on concatenated keys | yes | drag-down still needed per row | yes | delimiter collisions | loses on (3): not one-cell spill |
| 6 | Unpivot wide→long (TOCOL/WRAPROWS, Excel 365) | version-gated | yes for reshaping | wide table eats char cap | medium | niche + cap pressure |
| 7 | Extract all emails from messy text (REGEXEXTRACT+UNIQUE) | array regex fiddly | yes for lead lists | messy input hard to show small | medium | risk on (2)/(4) |
| 8 | Running balance skipping blanks | yes | small | yes | circular-ref trap | saving too small |
| 9 | NETWORKDAYS deadline + holidays | yes | minutes | yes | locale date traps | saving too small |
| 10 | Split full name TEXTBEFORE/TEXTAFTER (Excel 365) | version-gated | drag-down | yes | middle names | loses on (3) |
| 11 | Top-N per group (FILTER+SORT+LARGE) | tie handling murky | yes | needs many rows | ties real | risk on (2)/(4) |
| 12 | Clean phone numbers REGEXREPLACE chain | yes | yes for CRM imports | yes | country-code traps | decent; narrower audience than reconciliation |

## Why #1 wins

- Criterion 2: every function is stock Google Sheets (FILTER, MAP, LAMBDA,
  SEQUENCE, INDEX-as-range-endpoint, COUNTIF, IFNA); logic simulated locally
  in `verify_formula.py` against the printed example plus edge cases
  (all-matched, blanks, triple-vs-one, empty bank, bank extras) — all pass.
  Platform claimed: Google Sheets only; no Excel claim (MAP/LAMBDA dialect
  and spill behaviour differ enough not to promise both).
- Criterion 3: reconciliation ticking is the canonical lost hour, and the
  duplicate-counting twist fixes the exact failure of the obvious
  FILTER/MATCH answer (candidate 2): a duplicated invoice with one bank
  match looks "matched" there and is flagged here. Swap A/C covers the
  other direction with the same formula.
- Criterion 4: five rows show match, duplicate-flag, and missing-flag in one
  glance; result column aligned beside inputs.
- Criterion 5: checklist items are the four traps this exact formula has
  (self-reference/range growth, text-vs-number leading zeros, headers in
  range, ID-only scope), each with its fix, inside the 1000-char cap
  (entry = 994 chars).
