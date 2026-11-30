"""Expose authenticated physical scalars and the exact unfinished radial cells of a torus run."""
import argparse
import base64
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import zlib


def read(path):
    return json.loads(Path(path).read_bytes())


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def compact(rows, n):
    """Losslessly encode the exact sorted cell indices, using whichever spelling is shorter."""
    runs = []
    bits = bytearray((n + 7) // 8)
    for i in rows:
        if not isinstance(i, int) or not 0 <= i < n:
            raise ValueError("An index lies outside the exact radial grid")
        bits[i // 8] |= 1 << (i % 8)
        if runs and runs[-1][1] + 1 == i:
            runs[-1][1] = i
        else:
            runs.append([i, i])
    zipped = base64.b64encode(zlib.compress(bits, 9)).decode("ascii")
    if len(zipped) + 30 < len(json.dumps(runs, separators=(",", ":"))):
        return {"zlib_lsb_first_base64": zipped, "bytes": len(bits)}
    return {"inclusive_ranges": runs}


def position(path):
    chain = read(path)
    target = chain["target"]
    fields = chain["fields"]
    ancestors = chain["ancestors"]
    if len(fields) != len(ancestors) + 1 or not ancestors:
        raise ValueError("Incomplete physical ancestry")
    audit, field = map(Path, ancestors[-1])
    row = read(audit)
    if (row["target"] != target or row["parent"] != fields[-2] or row["field"] != fields[-1]
            or sha(field) != fields[-1] or not row["unchanged_six_grids_decrease"]):
        raise ValueError("The reported terminal position differs from its actual six-grid archive")
    import numpy as np
    file = Path(__file__).with_name("3f95_short_toroidal_chart_strain.py")
    spec = importlib.util.spec_from_file_location("torus_physical_digest", file)
    physical = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(physical)
    with np.load(field, allow_pickle=False) as z:
        c = np.ascontiguousarray(z["c"], dtype="<f8")
        if (str(z["target"]) != target or str(z["parent"]) != row["parent"]
                or str(z["coef"]) != row["coefficient"] or physical.D.arrsha(c) != row["coefficient"]):
            raise ValueError("Terminal Cartesian coefficient identity differs")
    if len(row["after"]) != 6:
        raise ValueError("The six physical observations are missing")
    peak = max(x["gram"] for x in row["after"])
    if not math.isfinite(peak):
        raise ValueError("Invalid actual sampled maximum")
    start = chain.get("starting")
    new = chain.get("accepted")
    if start is not None and new is not None:
        if list(new) and new[-1]["field"] != fields[-1]:
            raise ValueError("The number of newly selected fields does not match the terminal one")
        if not new and start[1] != fields[-1]:
            raise ValueError("Zero new acceptances must retain the actual starting position")
    return dict(target=target, field=fields[-1], coefficient=row["coefficient"],
                accepted=len(new) if new is not None else None, peak=peak,
                sites=[dict(grid=v["grid"], gram=v["gram"], at=v["peak"]) for v in row["after"]],
                reported_stages=len(ancestors), stage_receipt=sha(path), terminal_receipt=sha(audit))


def complete_sizes(ident, paid, missing, nu, previous):
    # Old passed rows had all eight tests at every angle. A failed old row may
    # contain a null normal callback which omitted that angle's original box.
    if ident["mode"] == "metric":
        return None, None, None
    def row_size(row, angles):
        v = row.get("size")
        if v is not None:
            if (ident.get("size_kernel") != "8d618559af67518e6043065e995f251e7763de553c6f3c3f72b7876797404c18" or len(v) != 3
                    or type(v[0]) is not int or v[0] != angles
                    or not all(type(a) in (float, int) and math.isfinite(a) and a >= 0 for a in v[1:])):
                raise ValueError("Invalid independently counted whole-angular position bounds")
            return tuple(v[1:])
        if row["pass"]:
            b = row["bounds"]
            return b[4], b[5]
        return None

    def join(items):
        return tuple(map(max, zip(*items))) if items else None

    completed = [row_size(r, a) for _, a, r in paid]
    if previous and previous["paid_size_bounds"] is not None:
        completed.append(previous["paid_size_bounds"])
    paid_bounds = join(completed)
    outstanding = [row_size(r, nu) for r in missing]
    incomplete = sum(v is None for v in outstanding)
    full_bounds = None if incomplete else join(completed + outstanding)
    inherited = previous["full_size_bounds"] if previous else None
    if inherited is not None:
        full_bounds = tuple(map(min, zip(inherited, full_bounds))) if full_bounds is not None else inherited
    return paid_bounds, full_bounds, incomplete


def cover(work, seen=None):
    work = work.resolve()
    seen = set() if seen is None else seen
    if work in seen:
        raise ValueError("A geometric coverage receipt refers to itself")
    seen.add(work)
    path = work / "final.json"
    end = read(path)
    ident = read(work / "identity.json")
    if end["identity"] != ident or ident["mode"] not in ("metric", "geometry", "both"):
        raise ValueError("A completed full-domain proof attempt is required")
    previous = None
    base_units, base_cells = 0, 0
    nt, nu = ident["start"], ident["angles"]
    pending = list(range(nt))
    if ident.get("prior_geometry_sha256"):
        prior_dir = (work / end["prior_geometry_work"]).resolve()
        previous = cover(prior_dir, seen)
        prior = read(prior_dir / "final.json")
        if (prior["identity"]["mode"] not in ("geometry", "both")
                or previous["receipt"] != ident["prior_geometry_sha256"]
                or previous["receipt"] != end["prior_geometry_receipt"]
                or any(previous[key] != ident[key] for key in ("field", "coefficient", "target", "packet"))
                or ident["start"] != 2 * prior["finest"]):
            raise ValueError("Different original physical partition in the geometry continuation")
        base_units, base_cells = prior["units"], prior["cells"]
        nt, nu = prior["finest"], previous["angular"]
        pending = prior["remaining_children"]
    paid = []
    missing = []
    expected_nt = ident["start"]
    for entry in end["history"]:
        nt, nu = entry["nt"], entry["nu"]
        if nt != expected_nt:
            raise ValueError("Radial refinement does not double its actual preceding grid")
        expected_nt = 2 * nt
        source = work / f"rows-{nt}-{nu}.jsonl"
        with source.open() as stream:
            rows = [json.loads(line) for line in stream if line.strip()]
        rows.sort(key=lambda r: r["i"])
        if [r["i"] for r in rows] != pending or any(type(r["pass"]) is not bool for r in rows):
            raise ValueError("Actual written row identities differ from the inherited partition")
        yes = [r for r in rows if r["pass"]]
        for row in yes:
            if ident["mode"] != "metric":
                b = row["bounds"]
                if (not b or len(b) != 8 or not all(math.isfinite(v) for v in b)
                    or not (b[0] > .015 and b[1] > .115 and b[2] > .348 and b[3] > .115
                            and b[4] < 1.879 and b[5] < 3.759 and b[6] > 0 and b[7] < 1)):
                    raise ValueError("An inherited complete leaf does not meet the original geometric gates")
            if ident["mode"] != "geometry" and not (0 <= row["upper"] < ident["goal"]):
                raise ValueError("An inherited complete leaf does not meet its original metric gate")
        missing = [r for r in rows if not r["pass"]]
        if (len(rows), len(yes), len(missing)) != (entry["checked"], entry["paid"], entry["remaining"]):
            raise ValueError("Written classifications differ from the original directed receipt")
        paid.extend((nt, nu, r) for r in yes)
        pending = [2*r["i"]+b for r in missing for b in (0, 1)]
    if (pending != end["remaining_children"] or nt != end["finest"]
            or base_units * (nt // previous["finest"] if previous else 1) + sum(nt // n for n, _, _ in paid) != end["units"]
            or base_cells + sum(a for _, a, _ in paid) != end["cells"]
            or end["units"] + len(missing) != nt or end["whole"] != (not pending)):
        raise ValueError("Claimed leaf partition is incomplete")
    metric = previous["full_gram_upper"] if previous else None
    if ident["mode"] != "geometry":
        pu = max((r["upper"] for _, _, r in paid), default=None)
        if pu != end["paid_gram_upper"]:
            raise ValueError("Paid metric maximum differs")
        values = ([] if pu is None else [pu]) + [r["upper"] for r in missing]
        if not values or not all(isinstance(v, (float, int)) and math.isfinite(v) and v >= 0 for v in values):
            raise ValueError("Invalid complete metric enclosure")
        metric = max(values)
    paid_size, full_size, unknown_sizes = complete_sizes(ident, paid, missing, nu, previous)
    child = compact([r["i"] for r in missing], nt)
    return dict(field=ident["field"], coefficient=ident["coefficient"], target=ident["target"],
                packet=ident["packet"], receipt=sha(path), finest=nt, angular=nu,
                paid_units=end["units"], remaining=len(missing), whole=end["whole"],
                reported_point_lower=previous["reported_point_lower"] if previous else end["point_lower"],
                point_cell=previous["point_cell"] if previous else end["point_cell"],
                full_gram_upper=metric, remaining_leaf_rows=child,
                size_labels=["norm_upper", "mixed_at_2_194_upper"],
                paid_size_bounds=paid_size, full_size_bounds=full_size,
                final_rows_without_independent_size=unknown_sizes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("position", "cover"))
    parser.add_argument("input", type=Path)
    parser.add_argument("--github-output", type=Path)
    parser.add_argument("--write-json", type=Path)
    args = parser.parse_args()
    info = position(args.input) if args.phase == "position" else cover(args.input)
    print(json.dumps({"stage": "actual_torus_" + args.phase + "_summary", **info}, separators=(",", ":")))
    if args.write_json:
        data = json.dumps(info, separators=(",", ":"), allow_nan=False) + "\n"
        if args.write_json.exists():
            if args.write_json.read_text() != data:
                raise ValueError("Saved parent observations differ from the actual source")
        else:
            args.write_json.write_text(data)
    if args.github_output:
        keys = ("target", "field", "coefficient", "accepted", "peak") if args.phase == "position" else (
            "target", "field", "receipt", "remaining", "full_gram_upper")
        with args.github_output.open("a") as out:
            for key in keys:
                value = str(info[key])
                if any(c in value for c in "\r\n"):
                    raise ValueError("Invalid single-line output")
                out.write(f"{key}={value}\n")


if __name__ == "__main__":
    main()
