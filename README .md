# Task 01 - Specify Logic (VLSI Design Internship)
All data is synthetic (fictional practice case). No credentials or personal data.

## Files (all in the repository root)
- practice-data.csv, data-dictionary.csv - original inputs (unchanged)
- working-copy.csv - separate working copy of the input
- validate.py - builds the truth table and runs validation (Python 3, no packages)
- truth_table.csv - DELIVERABLE: truth table (16 rows, supplied expected vs model output)
- validation_results.csv - 3 validation cases (expected, observed, pass/fail, evidence)
- test_log.txt - log from running validate.py

## Workflow (original -> output)
practice-data.csv -> working-copy.csv -> validate.py -> truth_table.csv + validation_results.csv + test_log.txt
Reproduce: `python3 validate.py` from this folder.

## Logic
output = (NOT reset) AND enable AND input_a AND input_b
Only reset=0, enable=1, a=1, b=1 (T08) gives 1. Result: 16/16 rows match expected_output.

| reset | enable | input_a | input_b | output |
|---|---|---|---|---|
| 1 | x | x | x | 0 |
| 0 | 0 | x | x | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | other | other | 0 |

## Clock / reset assumptions
- The practice data has no clock column, so the logic is modelled as combinational (each row is one stable input sample).
- If implemented as a registered design, assume a single clock, output sampled on the rising edge, inputs stable around the edge.
- reset is active-high and has priority over enable.
- Reset is treated as synchronous (takes effect on the next rising edge) in a registered version; in the combinational model it takes effect immediately.
- All inputs are single-bit values, 0 or 1.

## Validation
| ID | Case | Result |
|---|---|---|
| T01 | Normal input (0,1,1,1) -> 1 | PASS |
| T02 | Empty input_b -> rejected, not treated as 0 | PASS |
| T03 | input_a=2 violates 0/1 constraint -> rejected | PASS |

## Limitations
- No timing, clock or glitch behaviour is simulated; the model is a software check, not an HDL simulation.
- Missing and invalid values are rejected, never silently replaced.
- Only the 16 supplied cases plus 2 synthetic negative cases (T02, T03) were tested.
