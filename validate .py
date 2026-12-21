"""Task 01 - Specify logic. Builds truth table and runs validation. Synthetic data only."""
import csv

def logic(reset, enable, a, b):
    """Combinational model: output = (NOT reset) AND enable AND a AND b. Reset has priority."""
    for name, v in (("reset", reset), ("enable", enable), ("input_a", a), ("input_b", b)):
        if v is None or str(v).strip() == "":
            raise ValueError(f"missing value for {name}")
        if str(v).strip() not in ("0", "1"):
            raise ValueError(f"{name}={v} violates constraint (must be 0 or 1)")
    r, e, x, y = (int(str(v).strip()) for v in (reset, enable, a, b))
    return 0 if r else (e & x & y)

# 1) Truth table + comparison with supplied expected_output
rows = list(csv.DictReader(open("practice-data.csv", newline="")))
mismatch = 0
with open("truth_table.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case_id", "reset", "enable", "input_a", "input_b", "expected_output", "model_output", "match"])
    for r in rows:
        out = logic(r["reset"], r["enable"], r["input_a"], r["input_b"])
        ok = out == int(r["expected_output"])
        mismatch += not ok
        w.writerow([r["case_id"], r["reset"], r["enable"], r["input_a"], r["input_b"], r["expected_output"], out, "yes" if ok else "NO"])
log = [f"Truth table check: {len(rows)} rows, {mismatch} mismatches"]

# 2) Three validation cases
def run(args):
    try:
        return str(logic(*args)), None
    except ValueError as e:
        return "ERROR: " + str(e), str(e)

cases = [
    ("T01", "Normal input (reset=0,enable=1,a=1,b=1)", "1", ("0", "1", "1", "1")),
    ("T02", "Missing or empty input (input_b empty)", "ERROR: missing value for input_b", ("0", "1", "1", "")),
    ("T03", "Constraint violation (input_a=2)", "ERROR: input_a=2 violates constraint (must be 0 or 1)", ("0", "1", "2", "1")),
]
with open("validation_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    for tid, name, exp, args in cases:
        obs, _ = run(args)
        pf = "PASS" if obs == exp else "FAIL"
        ev = f"validate.py run; input={args}; see test_log.txt"
        w.writerow([tid, name, exp, obs, pf, ev])
        log.append(f"{tid} | {name} | expected={exp} | observed={obs} | {pf}")
open("test_log.txt", "w").write("\n".join(log) + "\n")
print("\n".join(log))
