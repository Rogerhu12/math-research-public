"""Position-based knot-removal diagnostic on archived native fields, without a shell solve."""
import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.special import roots_legendre


ROOT = Path(__file__).resolve().parents[1]
FIXED_ZIP = "q151-L24-a30-46932471762.zip"
FIXED_SHA = "5a5b294c18844ddd58187a971ad80a3628dbc7376d779619480707e89d026285"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def member(z, name):
    paths = [p for p in z.namelist() if Path(p).name == name]
    if len(paths) != 1:
        raise ValueError("expected one archive member named " + name)
    return z.read(paths[0])


def load_state(z, info):
    if Path(info["file"]).name != info["file"]:
        raise ValueError("unexpected coefficient path")
    raw = member(z, info["file"])
    if digest(raw) != info["sha256"]:
        raise ValueError("coefficient checksum differs")
    x = np.load(io.BytesIO(raw), allow_pickle=False)
    if x.shape != (2254,) or x.dtype != np.float64 or not np.isfinite(x).all():
        raise ValueError("expected one P-F24-L24x32 field")
    # The two analytic poles are three vector coefficients each. The final
    # 28 enrichments are unchanged in the positional fit and cancel exactly.
    return x[:-28].reshape(-1, 3)[3:-3].reshape(23, 32, 3)


def quadrature(edges, order):
    z, w = roots_legendre(order)
    widths = np.diff(edges)[:, None]
    return (edges[:-1, None] + widths * (1 + z) / 2).ravel(), (widths * w / 2).ravel()


def radial(t, nodes):
    knots = np.r_[[-1.] * 3, nodes, [1.] * 3]
    return BSpline.design_matrix(t, knots, 3).toarray()[:, 2:-2]


def periodic(u, m):
    # The four local cubic columns in the shell map to block+[-1,0,1,2].
    matrix = BSpline.design_matrix(u*m/(2*np.pi), np.arange(-3, m+4), 3).toarray()
    wrap = np.eye(m)[(np.arange(m+3)-1) % m]
    return matrix @ wrap


def losses(x, order):
    nodes = np.linspace(-1., 1., 25)
    t, wt = quadrature(nodes, order)
    u, wu = quadrature(np.linspace(0, 2*np.pi, 33), order)
    a = np.sqrt(wt)[:, None] * radial(t, nodes)
    b = np.sqrt(wu)[:, None] * periodic(u, 32)
    y = np.einsum("ij,jkd,lk->ild", a, x, b, optimize=True)
    # Polar supports and their analytic first harmonics stay identical when
    # the first and last two original interior breaks remain in the basis.
    odd = np.arange(3, 22, 2)
    center = np.abs(nodes[odd]) < 1/3
    def residual(values, trial):
        q, _ = np.linalg.qr(trial, mode="reduced")
        flat = values.reshape(len(q), -1)
        diff = flat - q @ (q.T @ flat)
        return float(np.linalg.norm(diff) / np.sqrt(4*np.pi))
    out = {}
    for label, removed in (("remove_four_central_t_knots", odd[center]),
                           ("remove_six_outer_t_knots", odd[~center]),
                           ("remove_all_ten_t_knots", odd)):
        trial = np.sqrt(wt)[:, None] * radial(t, np.delete(nodes, removed))
        out[label] = residual(y, trial)
    out["halve_angular_resolution"] = residual(y.transpose(1, 0, 2), np.sqrt(wu)[:, None]*periodic(u, 16))
    if max(residual(y, a), residual(y.transpose(1, 0, 2), b)) > 1e-11:
        raise ArithmeticError("full-space reproduction failed")
    return out


def evaluate(z, r, label, source):
    info = r["state"]
    x = load_state(z, info)
    first, second = losses(x, 4), losses(x, 5)
    err = max(abs(first[k] - second[k]) for k in first)
    if err > 2e-12:
        raise ArithmeticError("positive quadrature did not reproduce the positional losses")
    return dict(label=label, archive_sha256=source, state_sha256=info["sha256"],
                alpha_deg=r["alpha_deg"], C_mm=r["C_mm"], h_mm=r["h_mm"],
                coordinate_L2_position_RMS_mm=first, G4_G5_max_abs_difference_mm=err)


def run(directory):
    results = []
    path = directory / FIXED_ZIP
    if digest(path.read_bytes()) != FIXED_SHA:
        raise ValueError("source fixed path archive differs")
    with zipfile.ZipFile(path) as z:
        doc = json.loads(member(z, "H150-h060_P-F24-L24x32_a30_from_A.json"))
        for r in doc["records"]:
            if r["fraction"] not in (0., .5, .9, 1.):
                continue
            audit = r["native_polish"]
            if (not audit["native_stationarity_pass"] or audit["state_sha256"] != r["state"]["sha256"]
                    or not audit["stable_computed_tangent"]):
                raise ValueError("source fixed-amplitude equilibrium differs")
            results.append(evaluate(z, r, "H150/.6 fixed C/C0=" + str(r["fraction"]), FIXED_SHA))
    for batch in ("01", "02", "03"):
        cfg = json.loads((ROOT / "parameters" / ("amplitude_fold_recovery_terminal_"+batch+"_c813950b.json")).read_text())
        for c in cfg["cases"]:
            if c["level"] != "P-F24-L24x32":
                continue
            art = c["terminal_artifact"]
            path = directory / ("q151-fold-" + str(art["id"]) + ".zip")
            if digest(path.read_bytes()) != art["sha256"]:
                raise ValueError("historical section archive differs")
            with zipfile.ZipFile(path) as z:
                raw = member(z, "sections.json")
                if digest(raw) != c["sections_sha256"]:
                    raise ValueError("section table differs")
                doc = json.loads(raw)
                r = doc["sections"][c["recovery_window"]["parent_section_index"]]
                if (r["state"]["sha256"] != c["entry"]["state_sha256"] or not r["native_stationarity_pass"]
                        or r["section_inertia"]["positive"] != 2246
                        or r["section_inertia"]["negative"] or r["section_inertia"]["near_zero"]):
                    raise ValueError("historical native parent is unresolved")
                results.append(evaluate(z, dict(r, alpha_deg=doc["alpha_deg"]), "historical candidate section", art["sha256"]))
    if len(results) != 8:
        raise ValueError("expected four prescribed amplitudes and four native continuation parents")
    return dict(source_sha256=digest(Path(__file__).read_bytes()), rows=results,
                measure="Unweighted dt du/(4 pi) mean square of Cartesian displacement position error in mm, QR least squares. All polar and enriched coefficients fixed; harmonic and rigid controls are not imposed on projected fields.",
                scope="Saved-shape representation only. The four central and six outer removals have different ranks. Their separate squared errors need not add. Equilibrium, energy, a saddle and a critical thickness require independent physical checks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.write_text(json.dumps(run(args.archives), indent=2, allow_nan=False)+"\n")

