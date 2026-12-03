"""Return one common high-response direction on both original continuous sides.

The completed bf82 fields are warm seeds only. Each full/half trial gets its
own exact controls, original nonlinear fields, continuous cap rows and complete
Cartesian readback. No baseline primal or Jacobian is recomputed.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np


MODEL_SHA = "0508edc25e1d691ed871fc70eee4146f23e16f04dcc13fb2b11901acdeb80b30"
BASE_FIELD = "2db4044bf3adf377c165927c6de4465e62cd8089b0df93fc5f9ca22e5d651d7a"
BASE_CAP = "56271fdcf9b93dd0d9c0db6d94ceae01506d0c8d0e5b4860ed74f04945af85eb"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_bytes())


def save(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".partial")
    temp.write_text(json.dumps(data, indent=2) + "\n")
    temp.replace(path)



def position_spectrum(value, target):
    """All raw-angle samples; spectral blocks are diagnostics, never filters."""
    value, target = np.asarray(value), np.asarray(target)
    normal = np.cross(target[:, 1], target[:, 2])
    normal /= np.linalg.norm(normal, axis=1)[:, None]
    scalar = np.einsum("nc,nc->n", value, normal)
    tangent = value - scalar[:, None] * normal

    def spectral(x):
        if x.ndim == 1:
            x = x[:, None]
        n = len(x)
        coeff = np.fft.rfft(x, axis=0) / n
        amplitude = 2 * np.linalg.norm(coeff, axis=1)
        amplitude[[0, -1]] /= 2
        weight = np.full(len(coeff), 2.)
        weight[[0, -1]] = 1.
        energy = weight * np.sum(abs(coeff)**2, axis=1)
        indices = np.argsort(amplitude)[-16:][::-1]
        return dict(
            rms=float(np.sqrt(np.mean(np.sum(x*x, axis=1)))),
            peak=float(np.linalg.norm(x, axis=1).max()),
            raw_angle_modes=[dict(mode=int(k), amplitude=float(amplitude[k]),
                                 real=coeff[k].real.tolist(), imag=coeff[k].imag.tolist())
                             for k in indices],
            rms_above={str(cut): float(np.sqrt(energy[cut+1:].sum()))
                       for cut in [36, 72, 96, 144, 192]})
    return dict(normal=spectral(scalar), tangent=spectral(tangent),
                meaning="Finite complete residual projected on its stated reference; frequency blocks identify remaining directions and are not acceptance quantities")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ["scripts", "paid", "out", "deno"]:
        p.add_argument("--" + name, type=Path, required=True)
    p.add_argument("--candidate", type=int, default=1)
    p.add_argument("--model-sha", default=MODEL_SHA,
                   help="Exact SHA of the explicitly selected completed same-point model")
    p.add_argument("--heap", type=int, default=2048)
    a = p.parse_args()
    s, paid, out, deno = a.scripts.resolve(), a.paid.resolve(), a.out.resolve(), a.deno.resolve()
    out.mkdir(parents=True, exist_ok=True)
    # Restore only verified compressed copies of the already-paid consumers.
    for folder, anchor in [(paid / "shoulder", paid / "shoulder"), (paid / "cap", paid)]:
        manifest = load(folder / "consumer-files.json")
        for name, q in manifest.items():
            path = anchor / name
            if sha(path) != q["stored_sha256"]:
                raise ValueError("Changed paid consumer bytes: " + name)
            if q["gzip"]:
                data = gzip.decompress(path.read_bytes())
                if hashlib.sha256(data).hexdigest() != q["original_sha256"]:
                    raise ValueError("Changed uncompressed paid bytes: " + name)
                dest = path.with_suffix("")
                if dest.exists() and dest.read_bytes() != data:
                    raise ValueError("Different existing paid plaintext: " + name)
                if not dest.exists():
                    dest.write_bytes(data)
    model_path = paid / "common-model.json"
    base_shoulder, base_cap = paid / "shoulder/field.json", paid / "cap/annulus/quintic.json"
    if sha(model_path) != a.model_sha or sha(base_shoulder) != BASE_FIELD or sha(base_cap) != BASE_CAP:
        raise ValueError("Different recorded common model or original warm seeds")
    model = load(model_path)
    cap_space = paid / "cap/spatial-response.json"
    if sha(cap_space) != model["sources"]["cap_space"]:
        raise ValueError("Changed original full cap matrix")
    shoulder_response = paid / "shoulder/response"
    sh = load(shoulder_response / "response.json")
    cs = load(cap_space)
    for name, wanted in sh["sources"].items():
        if sha(s / name) != wanted:
            raise ValueError("Changed original shoulder component: " + name)
    for name, wanted in cs["identity"]["sources"].items():
        if sha(s / name) != wanted:
            raise ValueError("Changed original whole-chart cap component: " + name)
    params = s / "parameters"
    shared = params / "common-full-space-r256/keep-shared-shoulder/joint-full72-axis-return.json"
    cap = params / "common-full-space-r256/keep-shared-cap/joint-full72-axis-return-cap.json"
    raw = params / "keep-shared-cap/raw-100.json"
    geo = params / "null-original-returns/keep/annulus-final.json"
    fixed_inputs = {
        "support": params / "keep-shared-shoulder/equator-support.json",
        "raw": raw, "fixed": params / "keep-shoulder/fixed-target.json",
        "physical": params / "keep-shoulder/physical.json"}
    ledger = dict(
        source=sha(Path(__file__)), model=a.model_sha, candidate=a.candidate,
        base_raw=model["raw"], base_shoulder=BASE_FIELD, base_cap=BASE_CAP,
        cap_whole_chart_sources=cs["identity"]["sources"], trials={},
        scope="True full and half original common returns; finite spatial comparisons plus own continuous cap rows")
    shutil.copyfile(model_path, out / "common-model.json")
    matrix_file = shoulder_response / "cartesian-response.npz"
    if sha(matrix_file) != model["sources"]["shoulder_space"]:
        raise ValueError("Changed original full shoulder matrix")
    x = np.asarray(model["candidates"][a.candidate]["coordinates"])[6:]
    with np.load(matrix_file) as matrix:
        baseline = matrix["base"][0]
        predicted = baseline + np.einsum("nck,k->nc", matrix["jacobian"][0], x)
        target = matrix["target"].transpose(1, 0, 2)
        diagnostics = dict(
            raw=model["raw"], candidate=a.candidate,
            baseline=position_spectrum(baseline, target),
            linear_trial=position_spectrum(predicted, target))
    save(out / "position-model-diagnostics.json", diagnostics)
    print(json.dumps(dict(position_model_diagnostics=diagnostics)), flush=True)

    def checkpoint():
        save(out / "trial-ledger.json", ledger)

    def command(name, args):
        print(json.dumps(dict(stage=name, state="start")), flush=True)
        log_path = out / (name + ".log")
        with log_path.open("a") as log:
            result = subprocess.run([str(x) for x in args], cwd=s, stdout=log, stderr=subprocess.STDOUT)
        if result.returncode:
            print(log_path.read_text(errors="replace")[-16000:], flush=True)
            raise subprocess.CalledProcessError(result.returncode, [str(x) for x in args])
        print(json.dumps(dict(stage=name, state="complete")), flush=True)

    node = ["node", "--max-old-space-size=" + str(a.heap)]
    drun = [deno, "run", "--allow-all", "--v8-flags=--max-old-space-size=1024"]
    for label, fraction in [("full", 1.), ("half", .5)]:
        folder = out / label
        control = folder / "parameters"
        command(label + "-materialize", [
            sys.executable, s / "materialize_common_shape_step.py", "--raw", raw,
            "--shared", shared, "--cap", cap, "--model", model_path,
            "--candidate", str(a.candidate), "--fraction", str(fraction), "--out", control])
        joint = control / "keep-shared-shoulder/joint-full72-axis-return.json"
        cap_control = control / "keep-shared-cap/joint-full72-axis-return-cap.json"
        trial = dict(
            fraction=fraction, raw=load(joint)["canonical_sha256"],
            shared_sha256=sha(joint), cap_sha256=sha(cap_control), status="materialized")
        ledger["trials"][label] = trial
        checkpoint()
        try:
            shoulder = folder / "shoulder"
            shoulder.mkdir(parents=True, exist_ok=True)
            field, edge = shoulder / "field.json", shoulder / "edge.json"
            args = node + [s / "shared_raw_shoulder.cjs"]
            for key, value in fixed_inputs.items():
                args += ["--" + key, value]
            args += [
                "--joint", joint, "--order", "48", "--radial", "290", "--equator", "free",
                "--linear-solver", "structured", "--radial-rule", "lobatto6", "--rays", "1024",
                "--sub", "6", "--field", field, "--edge-jets", edge,
                "--checkpoint", shoulder / "checkpoint.json", "--out", shoulder / "readback.json"]
            if (shoulder / "checkpoint.json").exists() and not field.exists():
                args += ["--seed", shoulder / "checkpoint.json"]
            else:
                args += ["--warm-field", base_shoulder]
            if not field.exists():
                command(label + "-original-shoulder", args)
            field_sha = sha(field)
            if load(edge)["field_sha256"] != field_sha or load(field)["field"]["final"]["f"] >= 2e-10:
                raise ValueError("Incomplete or changed own original shoulder return")
            trial["shoulder_field"] = field_sha
            actual_edge = load(edge)
            actual_position = np.asarray(actual_edge["final"])[:, 0] - np.asarray(actual_edge["target"])[:, 0]
            actual_position[:, 2] -= actual_edge["dz"]
            trial["position_spectrum"] = position_spectrum(actual_position, actual_edge["target"])
            save(shoulder / "position-spectrum.json", trial["position_spectrum"])
            signed = node + [s / "read_signed_shoulder_body.cjs"]
            for key, value in fixed_inputs.items():
                signed += ["--" + key, value]
            signed += [
                "--joint", joint, "--field", field, "--field-sha256", field_sha,
                "--rays", "1024", "--step", ".0005", "--sub", "3",
                "--out", shoulder / "signed-readback.json"]
            command(label + "-own-signed-shoulder", signed)
            annulus = folder / "cap"
            annulus.mkdir(parents=True, exist_ok=True)
            if not (annulus / "quintic.json").exists():
                command(label + "-original-quintic", drun + [
                    s / "common_cap_quintic_trial.cjs", "return", raw, geo, cap_control, base_cap, annulus])
            w = load(annulus / "quintic.json")
            last = w["collocation"]["history"][-1]
            if not (last[0] < 2e-10 and last[1] > 0):
                raise ValueError("Incomplete original quintic return")
            trial["cap_field"] = sha(annulus / "quintic.json")
            command(label + "-own-continuous-cap", drun + [
                s / "common_cap_quintic_trial.cjs", "verify", raw, geo, cap_control, annulus])
            command(label + "-whole-cartan", drun + [
                s / "read_common_quintic_cartesian.cjs", raw, geo, cap_control, annulus,
                annulus / "cartesian.json", "1024", "2"])
            command(label + "-own-cone", node + [
                s / "certify_common_trial_cone.cjs", s, raw, cap_control, trial["raw"], folder / "cone-certificate.json"])
            command(label + "-compare-full-directions", [
                sys.executable, s / "compare_common_continuous_return.py",
                "--model", model_path, "--cap-space", cap_space,
                "--shoulder-response", shoulder_response,
                "--trial-shared", joint, "--trial-cap", cap_control,
                "--trial-shoulder-field", field, "--trial-shoulder-edge", edge,
                "--trial-cap-field", annulus / "quintic.json",
                "--trial-cap-space", annulus / "cartesian.json", "--out", folder / "comparison.json"])
            comparison = load(folder / "comparison.json")
            trial.update(
                status="actual original common return complete",
                comparison=sha(folder / "comparison.json"),
                original_shoulder=load(shoulder / "readback.json"),
                signed_shoulder=load(shoulder / "signed-readback.json")["numerical"],
                cap_edge=load(annulus / "edge.json")["difference_sizes"],
                cap_continuous=load(annulus / "continuous-spatial.json"),
                cone_certificate=sha(folder / "cone-certificate.json"),
                cone_display=load(folder / "cone-certificate.json")["full"]["display"],
                spatial_comparison=comparison)
            print(json.dumps(dict(trial=label, raw=trial["raw"], comparison=comparison)), flush=True)
        except Exception as error:
            trial.update(status="failed actual return", error=repr(error))
            print(json.dumps(dict(trial=label, failure=repr(error))), flush=True)
        checkpoint()
    both = [ledger["trials"][name] for name in ["full", "half"]]
    if all(q["status"] == "actual original common return complete" for q in both):
        full, half = [q["spatial_comparison"] for q in both]
        ratio = lambda x, y: [a / b if b else None for a, b in zip(x, y)]
        ledger["full_to_half_prediction_error_ratios"] = {
            "shoulder": ratio(full["shoulder"]["prediction_error_peak"], half["shoulder"]["prediction_error_peak"]),
            **{side: ratio(full["cap"][side]["prediction_error_peak"], half["cap"][side]["prediction_error_peak"])
               for side in ["inner", "outer"]}}
    checkpoint()
    manifest = {}
    # Losslessly compress generated large JSON only after all readers have used it.
    for path in list(out.rglob("*.json")):
        data = path.read_bytes()
        if len(data) <= 1000000:
            continue
        dest = path.with_name(path.name + ".gz")
        zipped = gzip.compress(data, mtime=0)
        if gzip.decompress(zipped) != data:
            raise ValueError("Failed lossless output compression")
        dest.write_bytes(zipped)
        manifest[str(path.relative_to(out))] = dict(
            sha256=hashlib.sha256(data).hexdigest(),
            gzip_sha256=hashlib.sha256(zipped).hexdigest(), bytes=len(data))
        path.unlink()
    save(out / "compressed-files.json", manifest)
    print(json.dumps(ledger), flush=True)
    if not all(q["status"] == "actual original common return complete" for q in both):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
