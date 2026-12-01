"""Prove the actual 216-piece material-margin restriction on its original target."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import threading

here = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("original_run", here / "3f95_r262_d2_planar_band_production.py")
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
B = P.B
# Both new root READMEs add the December 1 interruption/backoff rule.
# All subsequent literal pulls must still match all three reviewed files.
B.RULES = ("7995ed481ede27c17bd5bc67b80604612403a328",
           "0fcd0958b4c11d310601a8add083087d6c038b90",
           "ed9da425aff9f33396e31bb43abfdf086c20f3f7")


def prove(source, out):
    out.mkdir(parents=True, exist_ok=True)
    field = out / "field"
    registered = os.environ.get("R262_REGISTERED_MATERIAL_MARGIN") == "1"
    writer = ("3f95_r262_d2_portable_margin_prefix.cjs" if registered
              else "3f95_r262_d2_margin_prefix_export.cjs")
    subprocess.run(["node", str(source / writer), str(field)], check=True)
    meta = json.loads((field / "identity.json").read_text())
    identity = meta["sha256"]
    if registered and (identity != "9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e"
                       or meta["parent_coefficient_sha256"] != "0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e"):
        raise RuntimeError("registered prefix or complete parent differs")
    if os.environ.get("R262_ALL_INDIVIDUAL_ANCHORS") == "1":
        if not registered:
            raise ValueError("individual-anchor comparison requires the registered field")
        subprocess.run(["node", "--require", str(source / "3f95_r262_d2_trig_preload.cjs"),
                        str(source / "3f95_r262_marked_normal_pose.cjs"), "--registered-fixture"], check=True)
        return subprocess.run([sys.executable, "-u",
                               str(source / "3f95_r262_all_individual_anchor_caps.py"),
                               str(field), str(out / "individual-anchors.json")]).returncode
    cover = source / "3f95_r262_d2_planar_band_cover.py"
    reports = {}
    for mode, partitions in (
        ("gram", [(1536,8,1),(1536,8,3),(3072,8,3),(6144,8,3)]),
        ("geometry", [(6144,8,1),(12288,8,2),(24576,8,2),(32768,8,3)]),
    ):
        previous = None
        for i, (angles, split, depth) in enumerate(partitions):
            report = out / f"{mode}-{i}.json"
            cmd = [sys.executable,"-u",str(cover),str(field),str(report),"--expected",identity,
                   "--mode",mode,"--angles",str(angles),"--split",str(split),"--depth",str(depth),
                   "--goal","0.000001","--curvature-limit","2.58","--diameter-limit","3.781"]
            if previous is not None:
                cmd += ["--resume",str(previous)]
            completed = subprocess.run(cmd)
            if not report.is_file() or completed.returncode not in (0,1):
                raise RuntimeError(f"{mode} did not produce its partition")
            receipt = json.loads(report.read_text())
            if (receipt["identity"] != identity or receipt["mode"] != mode
                    or [receipt["first"], receipt["last"]] != [0,216]
                    or bool(receipt["failed"]) != bool(completed.returncode)
                    or receipt["whole"] != (not receipt["failed"])):
                raise RuntimeError(f"{mode} final partition mismatch")
            if receipt["whole"]:
                if receipt["width"] != receipt["paid"]:
                    raise RuntimeError(f"{mode} radial coverage mismatch")
                reports[mode] = report
                break
            previous = report
    if "geometry" in reports:
        normal = out / "normal.json"
        subprocess.run([sys.executable,"-u",str(source / "3f95_r262_d2_planar_band_normal_graph.py"),
                        str(field),str(normal),"--expected",identity,"--radius","0.385",
                        "--geometry",str(reports["geometry"]),"--angles","2048","--split","8","--tau","32"],
                       check=True)
        row = json.loads(normal.read_text())
        if (row["identity"] != identity or not row["injective_two_sided_normal_segments"]
                or row["focal_proof"] != B.digest(reports["geometry"])):
            raise RuntimeError("own geometry and normal proof disagree")
        reports["normal"] = normal
    B.emit("D2-216-prefix-whole-proof", field=identity, parent=meta["parent_coefficient_sha256"],
           original_registered_literal=identity=="9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e",
           retained=meta["verified_source_coefficients"], cut=meta["knots"][-1],
           receipts={k:B.digest(path) for k,path in reports.items()}, closed_surface=False)
    return int(len(reports) != 3)


class Run(P.Run):
    def main(self):
        self.clone(self.pub, "https://github.com/Rogerhu12/math-research-public.git")
        self.clone(self.priv, "https://github.com/Rogerhu12/math-research.git")
        self.refresh()
        threading.Thread(target=self.watch, daemon=True).start()
        self.execute("whole-material-margin-prefix", [sys.executable,"-u",str(self.source / Path(__file__).name),
                     "--science",str(self.source),"--out",str(self.directory / "proofs")], report=False)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--source",type=Path)
    p.add_argument("--science",type=Path)
    p.add_argument("--out",type=Path,required=True)
    args = p.parse_args()
    if args.science:
        raise SystemExit(prove(args.science,args.out))
    job = Run(args.source,args.out)
    try:
        job.main()
    finally:
        job.stop.set()
