"""Produce the original 18 × 5 R931 control comparisons as exact, signed rational records."""
import argparse
import hashlib
import json
import os
from fractions import Fraction
from math import comb
from pathlib import Path
from time import perf_counter_ns


ROOT = Path("r931-ninety-control-state")
Q = Fraction


def encoded(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def save(path, data):
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("wb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


def event(record):
    with (ROOT / "cost.jsonl").open("ab") as stream:
        stream.write(encoded(record))
        stream.flush()
        os.fsync(stream.fileno())


def measured(identity, ordinal, key, calculate):
    header = dict(identity=identity, ordinal=ordinal, key=key)
    destination = ROOT / "operands" / f"{ordinal:03d}.json"
    if destination.exists():
        raise RuntimeError("A saved official operand already occupies this destination")
    event(dict(header, event="start"))
    started = perf_counter_ns()
    try:
        result = calculate()
    except Exception as error:
        event(dict(header, event="failed", elapsed_ns=perf_counter_ns() - started,
                   error=repr(error)))
        raise
    elapsed = perf_counter_ns() - started
    data = encoded(dict(header, value=result))
    save(destination, data)
    record = dict(header, event="saved", elapsed_ns=elapsed, bytes=len(data), sha256=digest(data),
                  member=str(destination.relative_to(ROOT)))
    event(record)
    return result, record


def polynomial(inputs):
    description = inputs["polynomial"]
    degree = inputs["subdivision"]["degree"]
    coeff = [Q(0)] * (degree + 1)
    for factor in description["ascending_factors_squared"]:
        exact = list(map(Q, factor))
        for i, a in enumerate(exact):
            for j, b in enumerate(exact):
                coeff[i + j] += a * b
    debit = description["normal_signed_debit"]
    if debit["factor"] != "twice_ball_radius":
        raise ValueError("Unrecognized normal debit")
    multiplier = 2 * Q(inputs["source_geometry"]["ball_radius"])
    for k, value in enumerate(debit["ascending"]):
        coeff[k] -= multiplier * Q(value)
    coeff[2] -= Q(description["angular_debit_quadratic"])
    return dict(ascending_power_coefficients=list(map(str, coeff)),
                source_squared_factors=description["ascending_factors_squared"],
                normal_factor=str(multiplier), normal_debit=debit["ascending"],
                angular_quadratic=description["angular_debit_quadratic"])


def cell_result(j, coeff, inputs):
    degree = len(coeff) - 1
    scale = inputs["subdivision"]["denominator"]
    left = Q(j, scale)
    right = Q(j + 1, scale)
    bound = Q(inputs["strict_lower_bound"])
    # Coefficients of P(left+(right-left)*t) in ascending powers of t.
    translated = []
    for k in range(degree + 1):
        derivative_over_factorial = sum(comb(p, k) * coeff[p] * left ** (p-k)
                                        for p in range(k, degree + 1))
        translated.append(derivative_over_factorial * (right-left) ** k)
    controls = []
    for i in inputs["fully_enumerated_control_indices"]:
        weights = [Q(comb(i, k), comb(degree, k)) for k in range(i + 1)]
        control = sum(a * b for a, b in zip(weights, translated))
        gap = control - bound
        controls.append(dict(cell=j, control_index=i, weights=list(map(str, weights)),
                             value=str(control), lower=str(bound), difference=str(gap),
                             sign=(gap > 0) - (gap < 0), strict_pass=gap > 0))
    return dict(cell=j, interval=[str(left), str(right)],
                local_power_coefficients=list(map(str, translated)), controls=controls)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--request-path", required=True)
    args = parser.parse_args()
    ROOT.mkdir(exist_ok=True)
    (ROOT / "operands").mkdir(exist_ok=True)
    raw_input = Path(args.config).read_bytes()
    raw_request = Path(args.request_path).read_bytes()
    inputs = json.loads(raw_input)
    request = json.loads(raw_request)
    if inputs["subdivision"] != dict(first_numerator=0, denominator=40, intervals=18, degree=4):
        raise ValueError("The request does not select the original eighteen quartic cells")
    if inputs["fully_enumerated_control_indices"] != list(range(5)):
        raise ValueError("All five Bernstein coordinates must be present")
    scope = dict(input_sha256=digest(raw_input), kernel_sha256=digest(Path(__file__).read_bytes()),
                 type=inputs["schema"])
    identity = digest(encoded(scope))
    save(ROOT / "original-input.json", raw_input)
    save(ROOT / "public-request.json", raw_request)
    run = dict(repository=os.environ["GITHUB_REPOSITORY"], commit=os.environ["GITHUB_SHA"],
               run=os.environ["GITHUB_RUN_ID"], attempt=os.environ["GITHUB_RUN_ATTEMPT"],
               job=os.environ["GITHUB_JOB"])
    save(ROOT / "public-source.json", encoded(dict(scope, identity=identity, action=run,
         request_sha256=digest(raw_request), original_sources=request["source_sha256"])))
    poly, first = measured(identity, 0, ["original_power_coefficients"], lambda: polynomial(inputs))
    coeff = list(map(Q, poly["ascending_power_coefficients"]))
    records = [first]
    rows = []
    for j in range(inputs["subdivision"]["intervals"]):
        row, receipt = measured(identity, j+1, ["five_exact_control_comparisons", j],
                                lambda j=j: cell_result(j, coeff, inputs))
        rows.extend(row["controls"])
        records.append(receipt)
    # Each entry retains its exact positive, zero or negative difference even on a failed test.
    outfile = encoded(rows)
    save(ROOT / "all-ninety-controls.json", outfile)
    def summary():
        worst = min(rows, key=lambda r: Q(r["difference"]))
        return dict(cell=worst["cell"], control_index=worst["control_index"], value=worst["value"],
                    minimum_signed_gap=worst["difference"], checked=len(rows),
                    passing=sum(r["strict_pass"] for r in rows),
                    failed_indices=[[r["cell"], r["control_index"]] for r in rows if not r["strict_pass"]])
    result, last = measured(identity, 19, ["minimum_and_signed_verdicts"], summary)
    records.append(last)
    result.update(identity=identity, source=scope, action=run, complete=len(rows)==90,
                  control_output_bytes=len(outfile), control_output_sha256=digest(outfile),
                  original_input_bytes=len(raw_input), original_request_sha256=digest(raw_request),
                  operands=records, exclusive_scientific_ns=sum(r["elapsed_ns"] for r in records),
                  ledger_sha256=digest((ROOT/"cost.jsonl").read_bytes()),
                  signed_geometric_case=inputs["source_geometry"]["signed_term_in_polynomial"],
                  previous_public_operand_count=0, geometry_measured=False,
                  shell_qualification=False)
    save(ROOT / "native.json", encoded(result))
    print("R931_NINETY_PUBLIC_FINAL " + encoded(result).decode().rstrip("\n"), flush=True)
    return 0 if result["complete"] and result["passing"] == result["checked"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
