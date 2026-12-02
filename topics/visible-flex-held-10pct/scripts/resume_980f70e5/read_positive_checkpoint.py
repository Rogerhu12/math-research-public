"""Read the source-bound positive radial continuation checkpoints from paid Actions ZIPs."""
import argparse
import ast
import hashlib
import io
import json
import struct
import zipfile
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checkpoint(data):
    def parse(part):
        assert part.read(6) == b"\x93NUMPY"
        version, _ = part.read(2)
        length = int.from_bytes(part.read(2 if version == 1 else 4), "little")
        header = ast.literal_eval(part.read(length).decode("latin1"))
        return header, part.read() if header["shape"] == () else None

    with zipfile.ZipFile(io.BytesIO(data)) as array:
        keys = set(array.namelist())
        assert keys == {"x.npy", "y.npy", "dy.npy", "tau.npy", "trial.npy", "binding.npy"}
        result = {"sha256": digest(data)}
        for name in ("tau", "trial", "binding", "x", "y", "dy"):
            with array.open(name + ".npy") as part:
                header, word = parse(part)
            if word is None:
                result[name + "_shape"] = header["shape"]
            elif name == "binding":
                assert header["descr"].startswith("<U")
                result[name] = word.decode("utf-32-le")
            elif name == "tau":
                assert header["descr"] == "<f8"
                result[name] = struct.unpack("<d", word)[0]
            elif name == "trial":
                assert header["descr"] == "|b1"
                result[name] = bool(word[0])
        return result


def read_archive(path, expected):
    data = path.read_bytes()
    if digest(data) != expected:
        raise ValueError("Original GitHub ZIP digest mismatch")
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        roots = [p.removesuffix("source.json") for p in archive.namelist() if p.endswith("positive/source.json")]
        assert len(roots) == 1
        prefix = roots[0]
        read = lambda name: archive.read(prefix + name)
        source = read("source.json")
        log = read("continuation.json")
        history = json.loads(log)
        completed = checkpoint(read("last-completed-parameter.npz"))
        assert completed["binding"] == digest(source) and completed["trial"] is False
        accepted = [row for row in history if "all_original_forced" in row and row["target"] <= completed["tau"]]
        if accepted:
            paid = accepted[-1]
            assert paid["target"] == completed["tau"]
            assert paid["all_original_forced"] < 2e-9 and paid["original_D"] > 0
            completed_row = {k: v for k, v in paid.items() if k != "newton"}
        else:
            assert completed["tau"] == 0
            completed_row = None
        trial = history[-1] if history else {}
        last = (trial.get("newton") or [{}])[-1]
        compact = {k: last[k] for k in ("residual", "S_screen", "D", "node", "damping", "retained") if k in last}
        latest = None
        if prefix + "latest-iterate.npz" in archive.namelist():
            latest = checkpoint(read("latest-iterate.npz"))
            assert latest["binding"] == digest(source) and latest["trial"] is True
        initial = json.loads(source)
        return {"archive": expected, "source": digest(source), "history": digest(log),
                "dependencies": {k: initial.get(k) for k in ("L1_field", "metric", "geometry", "grid", "forcing", "outer_height", "positive_L1_certificate")},
                "regular_unit": prefix + "regular-unit.json" in archive.namelist(), "accepted_count": len(accepted),
                "trial_count": len(history), "accepted_checkpoint": completed, "accepted_original_rows": completed_row,
                "last_trial": {k: trial[k] for k in ("start", "target", "reason", "detail") if k in trial},
                "last_trial_newton": compact, "latest_iterate_checkpoint": latest}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("archive", type=Path)
    p.add_argument("expected_fragment_sha256")
    p.add_argument("output", type=Path)
    args = p.parse_args()
    receipt = read_archive(args.archive, args.expected_fragment_sha256)
    body = json.dumps(receipt, indent=2, sort_keys=True) + "\n"
    args.output.write_text(body)
    print(body)
