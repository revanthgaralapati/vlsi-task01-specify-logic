# vlsi-task01-specify-logic
VLSI Design Internship - Task 01: Specify logic (truth table, assumptions, and validation)

## 1. Project Overview
This submission specifies the digital controller logic for a simulated practice project using the supplied synthetic dataset (`inputs/practice-data.csv`, 16 records, 6 fields) and field definitions (`inputs/data-dictionary.csv`). No real client data, credentials, or personal information are used.

## 2. Folder Structure (Original-to-Output Workflow)
- `inputs/` — Original supplied files kept completely unmodified (`practice-data.csv`, `data-dictionary.csv`, `validation-template.csv`).
- `scripts/validate_logic.py` — Standalone Python script used to verify all 16 truth-table rows and run edge-case validation tests.
- `outputs/truth-table.md` — Complete 16-row truth table, Boolean formula, and clock/reset assumptions.
- `outputs/validation-results.csv` — Completed validation log based on `validation-template.csv`.
- `evidence/` — Captured terminal output (`validation-log.txt`) and readable screenshot (`validation-screenshot.png`).

## 3. Tools & How to Reproduce
- **Tools used:** Python 3 (built-in `csv` and `os` modules only; run locally with no external packages or network access).
- **Steps to reproduce:**
  1. Open a terminal inside the `task01-specify-logic` root folder.
  2. Run: `python scripts/validate_logic.py`
  3. Confirm `16/16 synthetic rows verified, 0 mismatches` and review `T01`, `T02`, and `T03` outputs against `outputs/validation-results.csv` and `evidence/validation-log.txt`.

## 4. Logic Summary & Clock/Reset Assumptions
- **Logic Rule:** `expected_output = (NOT reset) AND enable AND input_a AND input_b` (active only in case `T08`).
- **Clock (`clk`):** Inputs are assumed to be sampled on the rising edge (`posedge`) of a single synchronous clock.
- **Reset (`reset`):** Active-high (`1` clears `expected_output` to `0`) with highest priority, overriding `enable`, `input_a`, and `input_b` (confirmed by cases `T09`–`T16`).
- **Enable (`enable`):** Active-high (`0` forces `expected_output` to `0`; `1` enables normal AND evaluation).
- **Data Integrity:** Original field names are preserved (`case_id` as text; all signals strictly binary `0` or `1`). Missing or invalid inputs raise explicit errors rather than being silently replaced.

## 5. Validation Summary & Changes Explanation
- **Original Data Changes:** Zero modifications were made to the supplied files in `inputs/`.
- **Synthetic Test Inputs Added:** To test error handling, two clearly labeled synthetic test cases were run inside `scripts/validate_logic.py`: `T02` (empty `input_a`) and `T03` (non-binary `input_b = 2`), alongside `T01` (normal case `T08` + all 16 baseline rows). All three passed with saved logs and screenshots in `evidence/`.

## 6. Limitations
- `practice-data.csv` represents stateless, steady-state truth-table rows and does not include explicit clock waveforms, prior-state hold behavior, propagation delays, setup/hold timing margins, or gate-level synthesis/power metrics.
- Timing behavior (rising-edge sampling and synchronous reset) is therefore documented as an explicit design assumption for downstream RTL implementation.
