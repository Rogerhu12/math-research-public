"""Reproduce actual nested XYZ fields, their proofs and five small meshes.

All regenerable inputs and outputs are outside the source checkout. The two
input ZIPs are original GitHub Actions artifacts; their identities are guarded.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import zipfile

INPUT_ZIP = "9d823e866fc458dfc7e21b1e15a520b5cee46f8f69e254960238430727eba53f"
PARENT_ZIP = "24c4611515715582cc79535423abffc743d64ad3d6f12d4c8b9d349bf9103abf"
FILES = {
    "annulus/geometry-001.json": "80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30",
    "native/native/native-fields/static-template.bin": "8fdc2923a5602a04808bf176fc5016e4d788a418911c108a6b2f547a493fdaad",
    "native/native/native-fields/static-metadata.json.gz": "83c321766e4a46dca66d1381ebacf16aebb0b3ab7de291c1460ae2d1b8861c64",
}


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def run(command, log):
    with log.open("w") as stream:
        subprocess.run(list(map(str, command)), stdout=stream,
                       stderr=subprocess.STDOUT, check=True)
    lines = log.read_text().strip().splitlines()
    result = json.loads(log.read_text() if lines[-1] == "}" else lines[-1])
    print(json.dumps(dict(log=log.name, sha256=sha(log), result=result)), flush=True)
    return result


def main(args):
    work = args.work.resolve(); work.mkdir(parents=True, exist_ok=True)
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[key] = "1"
    if sha(args.input_zip) != INPUT_ZIP or sha(args.parent_zip) != PARENT_ZIP:
        raise ValueError("input archive identity mismatch")
    found = set()
    with zipfile.ZipFile(args.input_zip) as z:
        name = next(n for n in z.namelist() if n.endswith("checkpoint-columns.tgz"))
        with z.open(name) as gz, tarfile.open(fileobj=gz, mode="r|gz") as archive:
            for member in archive:
                match = next((k for k in FILES if member.name.removeprefix("./") == k), None)
                if match is None:
                    continue
                target = work / Path(match).name
                with archive.extractfile(member) as source, target.open("wb") as dest:
                    shutil.copyfileobj(source, dest)
                if sha(target) != FILES[match]:
                    raise ValueError("inner file identity mismatch: " + match)
                found.add(match)
    if found != set(FILES):
        raise ValueError("missing physical metric inputs: " + str(set(FILES)-found))
    parent = work / "parent"
    with zipfile.ZipFile(args.parent_zip) as z:
        for name in z.namelist():
            target = (parent / name).resolve()
            if not target.is_relative_to(parent.resolve()):
                raise ValueError("unsafe parent archive path")
        z.extractall(parent)
    scripts = Path(__file__).resolve().parent.parent
    solver = scripts / "solver"
    common = ["--repo", args.repo.resolve(), "--work", work,
              "--geometry", work / "geometry-001.json"]
    py = sys.executable
    low = run([py, solver / "deep_xyz.py", *common, "--output", "actual32b.npz",
               "--spans", 32, "--modes", 3, "--steps", 16, "--scale-floor", 1,
               "--ridge", "1e-6"], work / "actual32b.log")
    high = run([py, solver / "deep_xyz.py", *common, "--output", "actual64b.npz",
                "--resume", work / "actual32b.npz", "--spans", 64, "--modes", 6,
                "--steps", 16, "--scale-floor", 1, "--ridge", "1e-6"], work / "actual64b.log")
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = []
        for n, angles in [(32, 128), (64, 192)]:
            proof_work = work / f"proof{n}"; proof_work.mkdir(exist_ok=True)
            futures.append(pool.submit(run, [py, solver / "certify_deep.py",
                "--repo", args.repo.resolve(), "--work", proof_work,
                "--geometry", work / "geometry-001.json",
                "--field", work / f"actual{n}b.npz", "--radial", 64,
                "--angles", angles], work / f"certactual{n}b.log"))
        certificates = [future.result() for future in futures]
    for cert in certificates:
        if not cert["source_strict_gain"] or cert["corrected_curvature"] >= 3.061:
            raise ArithmeticError("outer proof did not preserve the claimed geometry")
    if certificates[-1]["corrected_gram"] >= 9e-15:
        raise ArithmeticError("new platform requires a separately reported outer field")
    inner_args = [*common, "--outer", work / "actual64b.npz", "--meta", work / "static-metadata.json.gz",
                  "--native", work / "static-template.bin", "--expected-outer-sha", high["coeff_sha"]]
    inner_low = run([py, solver / "full_deep_xyz.py", *inner_args, "--output", "full4b.npz",
                     "--spans", 4, "--modes", 2, "--steps", 5], work / "full4b.log")
    inner_high = run([py, solver / "full_deep_xyz.py", *inner_args, "--output", "full8b.npz",
                      "--resume", work / "full4b.npz", "--spans", 8, "--modes", 3,
                      "--steps", 7, "--trust", ".095", "--ridge", ".001"], work / "full8b.log")
    full_certificate = run([py, solver / "certify_full_deep.py", *common,
                            "--field", work / "full8b.npz", "--expected-outer-sha", high["coeff_sha"]],
                           work / "full8b-cert.log")
    if (full_certificate["true_native_and_log_curvature"] >= 3.283269020
            or full_certificate["true_native_and_log_gram"] >= 1e-18
            or full_certificate["delta_displacement"] >= 1e-20
            or full_certificate["delta_differential"] >= 1e-11):
        raise ArithmeticError("full deep certificate does not fit the closed-family transfer")
    run([py, solver / "full_deep_witness.py", *common, "--fields",
         work / "full4b.npz", work / "full8b.npz"], work / "witness48b.log")
    witnesses = [json.loads(line) for line in (work / "witness48b.log").read_text().splitlines()]
    if len(witnesses) != 6 or not all(item["strict"] for item in witnesses):
        raise ArithmeticError("the six true point comparisons did not all improve twice")
    bundle = work / "bundle"
    bundle.mkdir(exist_ok=True)
    mesh = run([py, scripts / "delivery/refine_bf5e_mesh.py", "--parent", parent / "bundle",
                "--field", work / "full8b.npz", "--output", bundle / "mesh"], work / "mesh.log")
    shutil.copytree(scripts / "solver", bundle / "sources/solver", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(scripts / "delivery", bundle / "sources/delivery", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(parent / "bundle/parent/proofs", bundle / "parent-proofs", dirs_exist_ok=True)
    for name in ["definition.json", "family-recipe.json", "variant-ledger.json"]:
        shutil.copy2(parent / "bundle" / name, bundle / ("parent-" + name))
    manifest = dict(schema="VF-FULL-DEEP-REPRODUCTION-v1", source_commit=args.source_commit,
                    input_archives={"15604015282": INPUT_ZIP, "15712980003": PARENT_ZIP},
                    outer=[low, high], outer_certificates=certificates,
                    inner=[inner_low, inner_high], full_certificate=full_certificate,
                    strict_point_witnesses=witnesses, mesh=mesh,
                    scope="Actual fixed-metric nested fields; mathematical conclusions are in the source results.")
    (bundle / "reproduction.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (bundle / "README.txt").write_text(
        "Full fixed-metric deep Cartesian refinement, Astra-visible-flex-673a6cf2-20261204\n\n"
        "Source commit: " + args.source_commit + "\n"
        "Repository: https://github.com/Rogerhu12/math-research-public\n"
        "Fixed marked metric: d3a09c9372479e1ea423ce2f647cf41e2a902ae5687df14bf31cd7a702f8c971\n"
        "Continuous family: the R300 registered Y plus the two independent C2-clamped XYZ blocks, "
        "reflected south, followed by the original R_alpha Y(P_-alpha p) action and fixed markers.\n"
        "The generated whole-field coefficients, logs, and directed certificates are at archive root.\n"
        "Five meshes under mesh/ have 14018 vertices and 28032 faces each, at times 0,1/4,1/2,3/4,1.\n"
        "Use x_base+deep_dx, y_base+deep_dy and z_base+deep_dz+marker_z_offset for split positions.\n"
        "They are finite previews. Continuous C2 and all-time bounds come from R9033 and R9036, "
        "not from treating triangles or rounded vertex positions as exact smooth maps.\n"
        "Reproduction: gh workflow run visible-flex-673a6cf2-full-deep.yml "
        "--repo Rogerhu12/math-research-public --ref main\n"
        "The workflow genuinely solves the nested fields at fixed geometry; "
        "input artifact identities and all output identities are in reproduction.json.\n"
        "The numerical evidence and terminal tolerance do not constitute an infinite-dimensional "
        "existence theorem or a proof of C2 convergence of infinitely many solutions.\n")
    print(json.dumps(dict(bundle=str(bundle), receipt_sha256=sha(bundle / "reproduction.json"))), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for key in ["repo", "work", "input-zip", "parent-zip"]:
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--source-commit", required=True)
    main(parser.parse_args())
