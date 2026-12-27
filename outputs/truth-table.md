# Digital Controller Logic Specification & Truth Table

*Data Note: All 16 baseline records below are synthetic practice data taken directly from `inputs/practice-data.csv`, preserving all original field names from `inputs/data-dictionary.csv`.*

## 1. Plain-English Logic Rule
The controller acts as a **gated 2-input AND gate with active-high reset and active-high enable**:
- `expected_output` is `1` **only when** `reset = 0`, `enable = 1`, `input_a = 1`, and `input_b = 1` (Case `T08`).
- For all other 15 input combinations, `expected_output` is `0`.

**Boolean Equation:**
`expected_output = (NOT reset) AND enable AND input_a AND input_b`

## 2. Complete Truth Table (16 Synthetic Cases)

| case_id | reset | enable | input_a | input_b | expected_output | Behavior / Reason |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| T01 | 0 | 0 | 0 | 0 | 0 | Disabled (`enable = 0`) |
| T02 | 0 | 0 | 0 | 1 | 0 | Disabled (`enable = 0`) |
| T03 | 0 | 0 | 1 | 0 | 0 | Disabled (`enable = 0`) |
| T04 | 0 | 0 | 1 | 1 | 0 | Disabled (`enable = 0`) |
| T05 | 0 | 1 | 0 | 0 | 0 | Enabled, AND condition false |
| T06 | 0 | 1 | 0 | 1 | 0 | Enabled, AND condition false |
| T07 | 0 | 1 | 1 | 0 | 0 | Enabled, AND condition false |
| T08 | 0 | 1 | 1 | 1 | 1 | Enabled, AND condition true (`input_a = 1` and `input_b = 1`) |
| T09 | 1 | 0 | 0 | 0 | 0 | Reset active (overrides all) |
| T10 | 1 | 0 | 0 | 1 | 0 | Reset active (overrides all) |
| T11 | 1 | 0 | 1 | 0 | 0 | Reset active (overrides all) |
| T12 | 1 | 0 | 1 | 1 | 0 | Reset active (overrides all) |
| T13 | 1 | 1 | 0 | 0 | 0 | Reset active (overrides `enable`) |
| T14 | 1 | 1 | 0 | 1 | 0 | Reset active (overrides `enable`) |
| T15 | 1 | 1 | 1 | 0 | 0 | Reset active (overrides `enable`) |
| T16 | 1 | 1 | 1 | 1 | 0 | Reset active (overrides `enable`, `input_a`, `input_b`) |

## 3. Clock, Reset & Input Assumptions
- **Clock (`clk`) Assumption:** Inputs are sampled on the rising edge (`posedge`) of a single system clock (`clk`), and `expected_output` updates deterministically after each active clock edge.
- **Reset Assumption:** `reset` is **active-high** (`1` = reset active, `0` = normal operation) and synchronous to the rising clock edge. When `reset = 1`, `expected_output` is forced to `0`.
- **Priority Order:** `reset` (highest) > `enable` > data inputs (`input_a`, `input_b`). Case `T16` confirms `reset = 1` overrides `enable = 1`, `input_a = 1`, and `input_b = 1`.
- **Enable Assumption:** `enable` is **active-high** (`1` = active, `0` = disabled, forcing `expected_output` to `0` rather than holding a previous state).
- **Input Rules:** `case_id` is preserved as text. All signal fields (`reset`, `enable`, `input_a`, `input_b`, `expected_output`) must strictly be single-bit binary values (`0` or `1`). Missing or non-binary values must be rejected with an error and never silently replaced with `0`.