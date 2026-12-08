"""Capture an exception from the exact existing H020 epoch pure reader."""
import argparse
from hashlib import sha256
import importlib
import json
from pathlib import Path
import traceback

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
READER = ("scripts/read_H020_soft_free295_scaled_gradient_epoch_field_and_paired_work_4f20805d.py",
          "78324ab110ffbbb1fd6268295456279ed6f19c22f1fa627a0e08efdd57d7fe27")
OUTPUT = "H020_soft_free295_original_epoch_reader_exception.json"


def run(a):
    a.out.mkdir(parents=True, exist_ok=True)
    verified = False
    try:
        path = BASE / READER[0]
        if sha256(path.read_bytes()).hexdigest() != READER[1]:
            raise ValueError("Different original epoch reader source")
        original = importlib.import_module(path.stem)
        if Path(original.__file__).resolve() != path.resolve():
            raise ValueError("Different imported original epoch reader")
        verified = True
        original.run(a)
    except Exception as exc:
        report = dict(schema="q151-original-epoch-reader-exception-v1",
            entry=[str(HERE.relative_to(BASE)), sha256(HERE.read_bytes()).hexdigest()],
            original_reader=list(READER), original_reader_verified=verified,
            requested_plan=[str(a.plan.resolve().relative_to(BASE)), a.plan_sha256],
            type=type(exc).__name__, error=str(exc)[:2000], trace=traceback.format_exc()[-12000:],
            new_integrations=0, new_equilibria=0,
            scope="Only the unchanged pure reader is called; no physical worker is invoked.")
        data = (json.dumps(report, separators=(",", ":"), allow_nan=False) + "\n").encode()
        if len(data) >= 100000:
            raise ValueError("Oversize exception receipt") from exc
        (a.out / OUTPUT).write_bytes(data)
        raise


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ("plan", "out", "grid-dir"):
        cli.add_argument("--" + name, type=Path, required=True)
    cli.add_argument("--plan-sha256", required=True)
    run(cli.parse_args())
