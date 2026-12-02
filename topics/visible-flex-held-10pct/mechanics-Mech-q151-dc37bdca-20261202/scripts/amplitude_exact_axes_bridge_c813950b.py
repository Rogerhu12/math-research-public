"""Pin archived native quadrature data before importing a frozen q151 solver.

The nine coordinate and weight axes stay in the Actions artifact. Original
solver and checkpoint recipe bytes are not edited. Both the grid adapter and
the frozen native quadrature implementation are identified in each receipt.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import runpy
import sys

import numpy as np
import scipy


ARCHIVE = "native_axes.npz"
CERTIFICATE = "native_axes.json"
AXES = ("u", "wu", "shoulder_q", "shoulder_wq", "cap_q", "cap_wq",
        "peak_u", "peak_shoulder_q", "peak_cap_q")
HASH_FIELDS = ("integration_sha256", "peak_rule_sha256", "positive_axis_sha256",
               "peak_axis_sha256", "rule", "source_sha256")


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temp.replace(path)


def identity(meta):
    return {key: meta[key] for key in HASH_FIELDS}


def row_metadata(row, cycle):
    rb = row["native_readback"]
    meta = rb["native_quadrature"]
    tangent = row.get("native_polish", {})
    state = row["state"]["sha256"]
    if (rb.get("state_sha256") != state or tangent.get("state_sha256") != state
            or rb["native_quadrature_identity"] != meta["integration_sha256"]
            or (rb.get("native_peak_search_performed") and
                rb["native_peak_grid_identity"] != meta["peak_rule_sha256"])
            or (tangent.get("hessian_quadrature_identity") is not None and
                tangent["hessian_quadrature_identity"] != meta["integration_sha256"])):
        raise ValueError("Archived grid is inconsistent with its native field")
    if cycle and (row.get("accepted_step") is not True or
                  tangent.get("hessian_quadrature_identity") != meta["integration_sha256"]):
        raise ValueError("Missing native acceptance or tangent grid on serial predecessor")
    return meta


def expected_metadata(doc):
    cycle = "steps" in doc
    rows = [step["record"] for step in doc["steps"]] if cycle else doc["records"]
    if not rows:
        return None
    expected = row_metadata(rows[0], cycle)
    for row in rows[1:]:
        if identity(row_metadata(row, cycle)) != identity(expected):
            raise ValueError("Prior fields used different native quadrature axes")
    return expected


def arrays(plan):
    values = [plan.u, plan.wu, *plan.radial["shoulder"], *plan.radial["cap"],
              plan.peak_u, plan.peak_q["shoulder"], plan.peak_q["cap"]]
    return dict(zip(AXES, values, strict=True))


def apply(plan, data):
    if set(data) != set(AXES):
        raise ValueError("Unexpected axis names in witness")
    for name, axis in data.items():
        if (axis.ndim != 1 or not len(axis) or not np.isfinite(axis).all()
                or axis.dtype != np.dtype("<f8")):
            raise ValueError("Invalid axis " + name)
        axis.flags.writeable = False
    plan.u, plan.wu, plan.peak_u = data["u"], data["wu"], data["peak_u"]
    plan.radial = {c: (data[c+"_q"], data[c+"_wq"]) for c in ("cap", "shoulder")}
    plan.peak_q = {c: data["peak_"+c+"_q"] for c in ("cap", "shoulder")}
    plan._metadata = plan._make_metadata()
    return plan


def load_npz(path):
    if path.stat().st_size > 2_000_000:
        raise ValueError("Unexpected quadrature witness size")
    with np.load(path, allow_pickle=False) as saved:
        return {k: saved[k] for k in saved.files}


def donor_axes(path, expected, helper):
    if path.suffix.lower() == ".npz":
        data = load_npz(path)
        if set(data) != {"q", "w", "peak_q"}:
            raise ValueError("Expected three original cap axes")
        return [data[k] for k in ("q", "w", "peak_q")]
    doc = json.loads(path.read_text())
    if identity(doc["archived_metadata"]) != identity(expected):
        raise ValueError("Cap witness names a different complete grid")
    if doc.get("scope") == "native_cap_rule_parameters" and doc.get("schema") == 1:
        pole = np.asarray(doc["near_pole_edges"], dtype="<f8")
        roots = np.asarray(doc["common_cap_roots"], dtype="<f8")
        if (pole.shape != (17,) or roots.shape != (3,) or np.any(np.diff(pole) <= 0)
                or np.any(np.diff(roots) <= 0) or not np.isfinite(np.r_[pole, roots]).all()):
            raise ValueError("Invalid archived cap rule parameters")
        edges = helper._augment(np.unique(np.r_[pole, np.linspace(1e-5, helper.R, 65)]), roots)
        q, w = helper._gauss(edges, 4)
        return [q, w, np.unique(np.r_[q, edges, pole, np.linspace(1e-5, helper.R, 97)])]
    return helper.from_pack(doc["packed_cap_axes"])


def environment():
    features = getattr(np._core._multiarray_umath, "__cpu_features__", {})
    return dict(python=sys.version, numpy=np.__version__, scipy=scipy.__version__,
                machine=platform.machine(), libc=platform.libc_ver(), cpu=sorted(k for k,v in features.items() if v),
                NPY_DISABLE_CPU_FEATURES=os.environ.get("NPY_DISABLE_CPU_FEATURES"))


def differences(first, second):
    return {group: {k: v != second[group].get(k) for k, v in first[group].items()}
            for group in ("positive_axis_sha256", "peak_axis_sha256")}


def prepare_witness(plan, expected, directory, helper, donor=None, donor_digest=None):
    local = plan.metadata()
    target = expected if expected is not None else local
    if local["rule"] != target["rule"] or local["source_sha256"] != target["source_sha256"]:
        raise ValueError("Frozen quadrature source or rule differs from the predecessor")
    directory.mkdir(parents=True, exist_ok=True)
    path, cert = directory / ARCHIVE, directory / CERTIFICATE
    method = None
    donor_sha = sha(donor) if donor else None
    if donor_digest and donor_sha != donor_digest:
        raise ValueError("Pinned donor file digest differs")
    if path.exists() or cert.exists():
        original = json.loads(cert.read_text())
        if (sha(path) != original["npz_sha256"] or
                identity(original["native_quadrature"]) != identity(target)):
            raise ValueError("Prior artifact witness differs from its receipt")
        apply(plan, load_npz(path))
        method = "previous_full_artifact"
    elif donor:
        result = helper.admit(plan, target, donor_axes(donor, target, helper))
        if result is None:
            raise ValueError("Original cap witness failed archived per-axis hashes")
        plan = result
        method = "verified_original_cap_witness"
    elif identity(local) == identity(target):
        method = "direct_local_grid"
    else:
        plan, method = helper.restore(plan, target)
    if identity(plan.metadata()) != identity(target):
        raise ValueError("Restored complete grid differs from its archived SHA-256")
    if not cert.exists():
        temp = path.with_suffix(".tmp")
        with temp.open("wb") as stream:
            np.savez_compressed(stream, **arrays(plan))
        temp.replace(path)
        write(cert, dict(schema=1, npz_sha256=sha(path), native_quadrature=plan.metadata(),
                         capture_run_id=os.environ.get("GITHUB_RUN_ID"), method=method,
                         donor_sha256=donor_sha, adapter_sha256=sha(Path(__file__))))
    # Check the actual binary witness, including on its first write.
    pinned = load_npz(path)
    apply(plan, pinned)
    if identity(plan.metadata()) != identity(target):
        raise ValueError("Serialized witness did not recover its native axes")
    return pinned, dict(method=method, witness_sha256=sha(path), donor_sha256=donor_sha,
                        native_quadrature=target, host_native_quadrature=local,
                        host_axis_mismatch=differences(local, target))


def install(module, frozen_class, target, axes, allow_peak_refinement, g6_helper=None):
    derived = {}
    class PinnedQuadrature(frozen_class):
        def __init__(self, geom, radial_order, n_angle, config=None):
            super().__init__(geom, radial_order, n_angle, config)
            if g6_helper and self.order == 6:
                requested = dict(target["rule"], radial_order=6, angular_order=6)
                if self.config != requested:
                    raise ValueError("Unsupported deviation from the derived G6 rule")
                if not derived:
                    base_config = {k: v for k,v in config.items() if k != "angular_order"}
                    base_config["angular_order"] = 4
                    g4 = apply(frozen_class(geom, 4, n_angle, base_config), axes)
                    if identity(g4.metadata()) != identity(target):
                        raise ValueError("Derived G6 lost its archived G4 parent")
                    new_plan, audit = g6_helper.derived_g6(copy.copy(self), g4)
                    data = arrays(new_plan)
                    derived.update(data=data, meta=new_plan.metadata())
                    write(g6_helper.audit_path, audit)
                apply(self, derived["data"])
                if identity(self.metadata()) != identity(derived["meta"]):
                    raise ValueError("Derived G6 consumer grid differs")
                return
            exact = self.config == target["rule"]
            if not exact:
                mod = dict(self.config)
                mod["peak_n_angle"] = target["rule"]["peak_n_angle"]
                if (not allow_peak_refinement or mod != target["rule"] or
                        self.config["peak_n_angle"] <= target["rule"]["peak_n_angle"]):
                    raise ValueError("Frozen solver requested a different native rule")
            data = axes if exact else dict(axes, peak_u=self.peak_u)
            apply(self, data)
            meta = self.metadata()
            if (meta["integration_sha256"] != target["integration_sha256"] or
                    (exact and identity(meta) != identity(target)) or
                    any(meta["peak_axis_sha256"][k] != target["peak_axis_sha256"][k]
                        for k in ("cap_q", "shoulder_q"))):
                raise ValueError("Frozen native consumer saw incorrect quadrature axes")
    module.NativeQuadrature = PinnedQuadrature


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--frozen", required=True, type=Path)
    p.add_argument("--cache", required=True, type=Path)
    p.add_argument("--parameters", required=True, type=Path)
    p.add_argument("--expected-receipt", type=Path)
    p.add_argument("--witness-dir", required=True, type=Path)
    p.add_argument("--donor", type=Path)
    p.add_argument("--donor-sha256")
    p.add_argument("--allow-peak-refinement", action="store_true")
    p.add_argument("--derived-g6-helper", type=Path)
    p.add_argument("--derived-g6-sha256")
    p.add_argument("command", nargs=argparse.REMAINDER)
    args = p.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    scriptdir = (args.frozen / "scripts").resolve()
    if command and Path(command[0]).resolve().parent != scriptdir:
        raise ValueError("Numerical entrypoint must reside in frozen scripts")
    sys.path.insert(0, str(scriptdir))
    from q151_geometry import Q151Geometry
    import amplitude_native_quadrature as module
    if Path(module.__file__).resolve().parent != scriptdir:
        raise ValueError("Frozen native quadrature was shadowed")
    helper_path = Path(__file__).with_name("amplitude_restore_cap_axes_c813950b.py")
    spec = importlib.util.spec_from_file_location("q151_cap_restorer", helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    cfg = json.loads(args.parameters.read_text())
    frozen_class = module.NativeQuadrature
    plan = frozen_class(Q151Geometry.from_cache(args.cache), cfg["readback_gauss"],
                        cfg["readback_n_angle"], cfg["native_quadrature"])
    expected = expected_metadata(json.loads(args.expected_receipt.read_text())) if args.expected_receipt else None
    run_id = os.environ.get("GITHUB_RUN_ID", "local")
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    output = args.witness_dir / f"host-{run_id}-{attempt}.json"
    report = dict(schema=1, run_id=run_id, attempt=attempt, environment=environment(),
                  adapter_sha256=sha(Path(__file__)), cap_restorer_sha256=sha(helper_path),
                  numerical_source=os.environ.get("GITHUB_SHA"), controller_source=os.environ.get("Q151_GRID_CONTROLLER_COMMIT"),
                  prior_receipt_sha256=sha(args.expected_receipt) if args.expected_receipt else None,
                  local_metadata=plan.metadata(), expected_metadata=expected)
    try:
        axes, how = prepare_witness(plan, expected, args.witness_dir, helper, args.donor, args.donor_sha256)
        target = how["native_quadrature"]
        g6_module = None
        if args.derived_g6_helper or args.derived_g6_sha256:
            if not args.derived_g6_helper or sha(args.derived_g6_helper) != args.derived_g6_sha256:
                raise ValueError("Explicit derived G6 helper SHA-256 differs")
            gspec = importlib.util.spec_from_file_location("q151_derived_g6", args.derived_g6_helper)
            g6_module = importlib.util.module_from_spec(gspec)
            gspec.loader.exec_module(g6_module)
            g6_module.audit_path = args.witness_dir / f"derived-g6-{run_id}-{attempt}.json"
            report["derived_g6_helper_sha256"] = args.derived_g6_sha256
        install(module, frozen_class, target, axes, args.allow_peak_refinement, g6_module)
        late = {name for name in ("amplitude_readback", "amplitude_native_tangent", "amplitude_native_polish")
                if name in sys.modules}
        if late:
            raise ValueError("A native consumer was imported before quadrature binding: "+str(sorted(late)))
        report.update(status="complete_grid_verified", adaptation=how,
                      allow_peak_refinement=args.allow_peak_refinement)
    except Exception as exc:
        report.update(status="grid_verification_failed", reason=str(exc),
                      axis_mismatch=differences(plan.metadata(), expected) if expected else None)
        write(output, report)
        raise
    write(output, report)
    print("native_grid_verified", target["integration_sha256"], target["peak_rule_sha256"], how["method"], flush=True)
    if command:
        sys.argv = command
        runpy.run_path(command[0], run_name="__main__")


if __name__ == "__main__":
    main()
