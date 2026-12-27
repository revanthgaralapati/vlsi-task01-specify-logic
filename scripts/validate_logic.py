import csv
import os

def evaluate_controller(reset, enable, input_a, input_b):
    """Check inputs strictly and compute digital controller output."""
    inputs = {
        "reset": reset,
        "enable": enable,
        "input_a": input_a,
        "input_b": input_b,
    }
    for name, val in inputs.items():
        if val is None or str(val).strip() == "":
            raise ValueError(f"Missing or empty input: '{name}'")
        if str(val).strip() not in ("0", "1"):
            raise ValueError(
                f"Constraint violation on '{name}': got '{val}', expected binary (0 or 1)"
            )

    r = int(str(reset).strip())
    e = int(str(enable).strip())
    a = int(str(input_a).strip())
    b = int(str(input_b).strip())
    return int((r == 0) and (e == 1) and (a == 1) and (b == 1))

# Step 1: Verify all 16 rows in inputs/practice-data.csv
input_path = os.path.join("inputs", "practice-data.csv")
mismatches = 0
row_count = 0

with open(input_path, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        row_count += 1
        observed = evaluate_controller(
            row["reset"], row["enable"], row["input_a"], row["input_b"]
        )
        expected = int(row["expected_output"])
        if observed != expected:
            mismatches += 1
            print(f"MISMATCH at {row['case_id']}: expected={expected}, observed={observed}")

print(f"Baseline check: {row_count}/16 synthetic rows verified, {mismatches} mismatches")
print("-" * 60)

# Step 2: Run the 3 required validation test cases (synthetic inputs)
test_cases = [
    ("T01", "Normal input (T08: reset=0, enable=1, input_a=1, input_b=1)", ("0", "1", "1", "1")),
    ("T02", "Missing or empty input (synthetic: input_a='')", ("0", "1", "", "1")),
    ("T03", "Constraint violation (synthetic: input_b='2')", ("0", "1", "1", "2")),
]

for test_id, description, args in test_cases:
    try:
        result = evaluate_controller(*args)
        print(f"{test_id} | {description} -> observed_output={result}")
    except ValueError as err:
        print(f"{test_id} | {description} -> REJECTED: {err}")