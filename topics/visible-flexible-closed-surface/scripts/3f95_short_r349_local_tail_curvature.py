#!/usr/bin/env python3
"""Recheck the actual R21 high-curvature cells with local second forms."""
import os
for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
import argparse
from fractions import Fraction
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import urllib.request

import numpy as np

HERE = Path(__file__).resolve().parent
NOTES = HERE.parent / "notes"
PIN = "aed993f7bd33fc6f545f941171c1b78d67258cca"
URL = f"https://raw.githubusercontent.com/Rogerhu12/math-research-public/{PIN}/topics/visible-flexible-closed-surface/notes/"
MANIFEST = "2026-11-09-db6f-tail-inc-flat17-m12-critical-r01-s64-q512-manifest.json"
PACKET = "2026-11-09-db6f-audit-transfer-tight-m12-critical-r01.json"
CERT = "2026-11-09-db6f-audit-tail-m12-critical-tight-full.json"
EXPECTED = {
    MANIFEST: "cc23977e25a09c34db91723dd784cab4b18b89e325fc2ca2fb8dd7ee6866a104",
    PACKET: "c3dbdbe79e42528b58b033f48e3694e70776666b8b890fbcb0d5b378539d2108",
    CERT: "9c6a7f1b5e9a440a0a51581d76f657cb4df0784b99a2284b167062dec2db8015",
}
PACKET_SHA = "47509eb91f8b714dc78bd02a17f5386737582a88fb50c72fcee604a8b9a6ff69"
ROWS_SHA = "cb88576c24f831803b5fc2cf99bbb3dfa9a5be57e6337821c5d3bf7dc43fbaab"


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def material(work, name, expected, nearby):
    if Path(name).name != name:
        raise ValueError("A scientific input must have a plain basename")
    dest = work / name
    if not dest.exists():
        old = next((folder / name for folder in nearby if (folder / name).is_file()), None)
        if old is not None:
            shutil.copyfile(old, dest)
        else:
            with urllib.request.urlopen(URL + name, timeout=120) as response, dest.open("wb") as fd:
                shutil.copyfileobj(response, fd)
    if sha(dest) != expected:
        raise ValueError(f"Scientific input SHA mismatch for {name}")
    return dest


def source():
    path = HERE / "db6f-audit-tail-stream.py"
    if sha(path) != "adfcfbfe03643cf8a4284c078edb13d5caa49ad5eb7f94ce822ba8c27354a456":
        raise ValueError("Changed original stream reader")
    spec = importlib.util.spec_from_file_location("r21_original_stream", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def ranges(f, fields, radius, w, wr, trig, metric):
    I, B = f.I, f.base
    R, T, Z = fields[0]
    Rr, Tr, Zr = fields[1]
    Rrr, Trr, Zrr = fields[2]
    # Actual derivatives in the cylindrical orthonormal ambient frame.
    expressions = [
        (1+Rr, Tr, w+Zr),
        (R.theta()-T, radius+R+T.theta(), Z.theta()),
        (Rrr, Trr, wr+Zrr),
        (Rr.theta()-Tr, 1+Rr+Tr.theta(), Zr.theta()),
        (R.theta().theta()-2*T.theta()-R-radius,
         2*R.theta()+T.theta().theta()-T, Z.theta().theta()),
    ]
    a, b, c, d, e = [f.vector_range(item, trig) for item in expressions]
    r, ww = f.value_range(radius), f.value_range(w)
    reference_E = 1+ww.square()
    root_E = reference_E.sqrt()
    area = B.cross(a, b)
    norm = B.norm(area)
    analytic_min = r*root_E*(1-I(metric))
    norm = I(np.maximum(norm.lo, analytic_min.lo), norm.hi)
    if np.any(norm.lo <= 0) or np.any(norm.lo > norm.hi):
        raise ValueError("Area bounds are contradictory")
    n = area/norm[..., None]
    # Every actual unit vector has background squared norm at most 1/(1-eps).
    l = B.dot(c, n)/reference_E
    m = B.dot(d, n)/(r*root_E)
    p = B.dot(e, n)/r.square()
    # In dimension two the exact spectral radius is
    # (abs(l+p)+hypot(l-p,2m))/2. Gershgorin independently bounds the same norm.
    discr = (l-p).square()+4*m.square()
    discr = I(np.maximum(0, discr.lo), discr.hi)
    signed = ((l+p).abs()+discr.sqrt())/2
    gersh = np.maximum((l.abs()+m.abs()).hi, (p.abs()+m.abs()).hi)
    op = I(np.minimum(gersh, signed.hi).max())/(1-I(metric))
    # Also reuse the old certified Hessian against the actual local background.
    bg_rad = f.value_range(wr).abs()/(reference_E*root_E)
    bg_ang = ww.abs()/(r*root_E)
    bg = min(6., float(max(bg_rad.hi, bg_ang.hi)))
    return float(op.hi), bg


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--source-directory", type=Path, action="append", default=[])
    ap.add_argument("--threshold", type=float, default=6.75)
    ap.add_argument("--angular", type=int, default=256)
    ap.add_argument("--radial", type=int, default=2)
    args = ap.parse_args()
    if not (6 < args.threshold < 8.46 and args.angular >= 4 and args.radial >= 1):
        raise ValueError("Invalid local curvature recheck settings")
    args.work.mkdir(parents=True, exist_ok=True)
    nearby = [*args.source_directory, NOTES]
    for name, digest in EXPECTED.items():
        material(args.work, name, digest, nearby)
    meta = json.loads((args.work/MANIFEST).read_text())
    packet = json.loads((args.work/PACKET).read_text())
    cert = json.loads((args.work/CERT).read_text())
    if (cert["manifest_sha256"] != EXPECTED[MANIFEST] or cert["packet_sha256"] != EXPECTED[PACKET]
            or cert["packet_data_sha256"] != PACKET_SHA or cert["row_data_sha256"] != ROWS_SHA
            or packet["data_sha256"] != PACKET_SHA):
        raise ValueError("Original certificate identity mismatch")
    row_file = material(args.work, cert["row_data_file"], ROWS_SHA, nearby)
    with gzip.open(row_file, "rt") as reader:
        rows = json.load(reader)
    if len(rows) != 29023 or not all(r["packet_row"] == i and r["curvature_resolved"]
                                     for i,r in enumerate(rows)):
        raise ValueError("Incomplete original curvature accounting")
    for item in meta["files"]:
        material(args.work, Path(item["path"]).name, item["sha256"], nearby)
    material(args.work, packet["data_file"], PACKET_SHA, nearby)
    stream = source()
    f = stream.frozen
    for name, field in (("db6f-audit-tail-metric-curvature.py","script_sha256"),
                        ("db6f-audit-metric-polynomial.py","polynomial_backend_sha256"),
                        ("db6f-audit-continuous-hermite.py","interval_backend_sha256"),
                        ("db6f_tail_integrated.py","reader_sha256")):
        if sha(HERE/name) != cert[field]:
            raise ValueError(f"Unmatched unchanged certificate dependency {name}")
    geom = stream.StreamingExactIntegratedTail(args.work/MANIFEST)
    _, archived, _ = f.load_packet(args.work/PACKET, geom)
    data = {name: archived[name] for name in archived.files}
    archived.close()
    if geom.N != 18552 or len(data["span_index"]) != len(rows):
        raise ValueError("Wrong true finite tail or collar")
    if not np.array_equal(data["span_index"], [r["span_index"] for r in rows]):
        raise ValueError("Row/physical span correspondence changed")
    trig = f.base.trigonometry(geom.M, args.angular)
    selected = [r for r in rows if r["principal_curvature_upper"] > args.threshold]
    result = []
    untouched = max(r["principal_curvature_upper"] for r in rows
                    if r["principal_curvature_upper"] <= args.threshold)
    for i, row in enumerate(selected):
        k = row["packet_row"]
        span = row["span_index"]
        ua, ub = (f.exact(data[name][k]) for name in ("u_left", "u_right"))
        w0, wr0 = (f.poly.target_scalar(data, name, k) for name in ("w", "wr"))
        epsilon = row["metric_operator_upper"]
        hessian = row["covariant_hessian_upper"]
        worst = direct = local = background = 0.
        for child in range(args.radial):
            a, b = Fraction(child,args.radial), Fraction(child+1,args.radial)
            left, right = ua+(ub-ua)*a, ua+(ub-ua)*b
            fields = geom.fields(span, left, right)
            r, _, _ = geom.interval_radius(span,left,right)
            w, wr = f.restricted(w0,a,b), f.restricted(wr0,a,b)
            d, k0 = ranges(f,fields,r,w,wr,trig,epsilon)
            kp = float(((f.I(k0)+f.I(hessian))/(1-f.I(epsilon))).hi)
            worst = max(worst,min(d,kp,row["principal_curvature_upper"]))
            direct, local, background = max(direct,d), max(local,kp), max(background,k0)
        result.append(dict(row=k,span=span,bound=worst,direct=direct,
                           local_perturbative=local,local_background=background))
        if (i+1) % 30 == 0:
            print(json.dumps(dict(processed=i+1,selected=len(selected),
                                  revised_peak=max(v["bound"] for v in result))),flush=True)
    peak = max(result,key=lambda r:r["bound"])
    kappa = max(untouched,peak["bound"])
    report = dict(schema="R21-local-second-form-recheck-v1",
                  code_sha=sha(Path(__file__)), manifest_sha=EXPECTED[MANIFEST],
                  old_rows_sha=ROWS_SHA, packet_sha=PACKET_SHA,
                  total=len(rows),processed=len(selected),native_spans=geom.N,
                  radial=args.radial,angular=args.angular,threshold=args.threshold,
                  untouched_upper=untouched,worst=peak,all_tail_upper=kappa,
                  original_prefix_upper=5.547266,original_rectified_cap_upper=3.333334,
                  whole_R21_upper=max(kappa,5.547266),cells=result)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="cells"},separators=(",",":")),flush=True)


if __name__ == "__main__":
    main()
