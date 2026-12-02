"""Read material-corresponded RMS distances to B and to the full prescribed F_alpha.

The angle is fixed to each recorded control. A proper rigid pose is fitted for
each reference separately. No coefficient, material correspondence or material
angle is optimized. Use on one immutable branch receipt and its field files.
"""
import argparse
from collections import defaultdict
import json
import os
from pathlib import Path
import subprocess

import numpy as np

from amplitude_free_spline import FreeShell
from amplitude_native_quadrature import NativeQuadrature
from amplitude_readback import _Registration
from run_amplitude import sha, write


def compare_shapes(model, states, angles_deg, plan):
    if len(states) != len(angles_deg) or not states:
        raise ValueError("Each saved coefficient vector requires its material angle")
    if any(not np.isfinite(a) for a in angles_deg):
        raise ValueError("Nonfinite prescribed material angle")
    by_angle = defaultdict(list)
    for i, alpha in enumerate(angles_deg):
        by_angle[float(alpha)].append(i)
    origins = [_Registration() for _ in states]
    family = [_Registration() for _ in states]
    for side in (1, -1):
        for chart in ("shoulder", "cap"):
            qs, wq, u, wu = plan.integration(chart, side)
            for start in range(0, len(qs), 4):
                q = qs[start:start+4]
                natural, mats = model.evaluation_design(chart, side, q, u)
                natural = natural.reshape(-1, 6, 3)
                area = np.multiply.outer(wq[start:start+len(q)], wu).ravel()
                area *= np.linalg.norm(np.cross(natural[:, 1], natural[:, 2]), axis=1)
                pos = mats[0]
                del mats
                # The exact revolution and each prescribed phase are evaluated
                # with the original polar markers, directly on material nodes.
                geom = model.geometry
                b = model.length*geom.jets(chart, q, u, side=side, reference="revolution", markers=True)[0].reshape(-1, 3)
                for alpha, indices in by_angle.items():
                    f = model.length*geom.jets(chart, q, u, alpha=np.deg2rad(alpha), side=side,
                                              reference="q151", markers=True)[0].reshape(-1, 3)
                    for i in indices:
                        x = natural[:, 0] + (pos@states[i]).reshape(-1, 3)
                        origins[i].update(b, x-b, area)
                        family[i].update(f, x-f, area)
    out = []
    for alpha, b, f in zip(angles_deg, origins, family):
        # The helper's historical B_ prefix names the comparator, while the
        # weighted Kabsch solve itself accepts any reference position array.
        fields = {k.replace("B_", "F_alpha_", 1):v for k,v in f.result().items()}
        fields.update(b.result())
        for ref in ("B", "F_alpha"):
            fields[ref+"_registered_rms_over_nominal_size"] = fields[ref+"_registered_rms_mm"]/150.
        fields["alpha_deg"] = float(alpha)
        out.append(fields)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("cache", "receipt", "states", "out"):
        parser.add_argument("--"+name, required=True, type=Path)
    parser.add_argument("--index", nargs="+", type=int, help="Zero-based indices; default all recorded states")
    args = parser.parse_args()
    doc = json.loads(args.receipt.read_text())
    mesh, cfg = doc["mesh"], doc["parameters"]
    if mesh["frame"] != "polar_caps" or doc["size"] not in ("H150","D150"):
        raise ValueError("Use a polar-caps H150/D150 receipt")
    if any(sha(args.cache/k) != v for k,v in doc["input_sha256"].items()):
        raise ValueError("Geometry input hash changed")
    model = FreeShell(args.cache, doc["size"], doc["h_mm"], mesh["n_meridian"], mesh["n_angular"],
                      **{k:mesh[k] for k in ("quad","split_source","radial_refine","source_stride","family_order",
                                            "frame","gauge_n_angle","control_n_angle") if k in mesh})
    plan = NativeQuadrature(model.geometry, cfg["readback_gauss"], cfg["readback_n_angle"], cfg["native_quadrature"])
    grid = plan.metadata()["integration_sha256"]
    indices = args.index if args.index is not None else list(range(len(doc["records"])))
    if len(indices) != len(set(indices)) or any(i<0 or i>=len(doc["records"]) for i in indices):
        raise ValueError("Use distinct valid record indices")
    states, angles, ids = [], [], []
    for i in indices:
        r = doc["records"][i]
        state = r["state"]
        path = args.states/state["file"]
        if sha(path) != state["sha256"] or r["basis_signature"] != model.basis_signature or r["control_signature"] != model.control_signature:
            raise ValueError(f"Field bytes, basis or material controls differ at record {i}")
        x = np.load(path, allow_pickle=False)
        if x.shape != (model.n,) or state["coefficients"] != model.n or not np.isfinite(x).all():
            raise ValueError(f"Wrong coefficient array at record {i}")
        native = r.get("native_readback") or {}
        polish = r.get("native_polish") or {}
        if native and (native.get("native_quadrature_identity") != grid or native.get("state_sha256") != state["sha256"]):
            raise ValueError(f"Archived native grid or state differs at record {i}")
        if polish and (polish.get("state_sha256") != state["sha256"] or not native):
            raise ValueError(f"Native correction and readback provenance differ at record {i}")
        states.append(x)
        angles.append(float(r["alpha_deg"]))
        ids.append(dict(index=i, state=state, C_mm=r["C_mm"], fraction=r["fraction"],
                        phase_comparison_uses_recorded_control=True, native_readback_available=bool(native),
                        source_solve_converged=r.get("converged"), archived_B_rms_mm=native.get("B_registered_rms_mm")))
    results = compare_shapes(model, states, angles, plan)
    for fields, identity in zip(results, ids):
        fields.update(identity)
        if identity["archived_B_rms_mm"] is not None:
            fields["B_replay_minus_archived_mm"] = fields["B_registered_rms_mm"]-identity["archived_B_rms_mm"]
    script = Path(__file__).resolve()
    source = os.environ.get("GITHUB_SHA") or subprocess.check_output(
        ["git","-C",str(script.parent),"rev-parse","HEAD"],text=True).strip()
    names = [script.name, "amplitude_readback.py","amplitude_native_quadrature.py","amplitude_free_spline.py",
             "q151_geometry.py","run_amplitude.py"]
    write(args.out,dict(source_commit=source, run_id=os.environ.get("GITHUB_RUN_ID","local"),
        source_receipt=args.receipt.name, source_receipt_sha256=sha(args.receipt), source_run=doc["run_id"],
        production_source_commit=doc["source_commit"], production_script_sha256=doc["script_sha256"],
        parameter_sha256=doc["parameter_sha256"], input_sha256=doc["input_sha256"],
        reader_script_sha256={name:sha(script.parent/name) for name in names},
        mesh=mesh,size=doc["size"],h_mm=doc["h_mm"],branch=doc["branch"],direction=doc.get("continuation_direction"),
        native_quadrature=plan.metadata(), nominal_size_mm=150., nominal_size_axis=("height" if doc["size"]=="H150" else "diameter"),
        reference="Analytic full q151 phase at the recorded alpha (original markers); exact revolution B evaluated separately.",
        measure="Natural A area; proper rigid Kabsch fit only, with the same material coordinates on both references.",
        records=results))


if __name__ == "__main__":
    main()
