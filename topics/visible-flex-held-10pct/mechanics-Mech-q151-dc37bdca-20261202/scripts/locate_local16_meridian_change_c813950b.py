"""Locate changes between the two sealed local16 equilibria and list candidate midpoint insertions."""
import argparse
import hashlib
import json
import tempfile
import zipfile
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from amplitude_free_spline import _basis, _coordinates, _sample
from amplitude_l48_direction_c813950b import get_current, read_inputs
from amplitude_meridian_common96_c813950b import make_plans, meridians
from koiter import contraction, eig_generalized, forms, quadratic, vector
from q151_geometry import Q151Geometry
from run_meridian_local16_c813950b import finished_rule


LEVELS = ("uniform_L48x64", "central16_L64x64")
ENERGY = ("Um_J", "Ub_J", "U_J")
PEAK = ("mid_peak_pct", "inner_peak_pct", "outer_peak_pct", "face_peak_pct")
ROOT = Path(__file__).resolve().parents[1]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def member(z, name):
    paths = [a for a in z.namelist() if Path(a).name == name]
    if len(paths) != 1:
        raise ValueError("expected a unique archived member named " + name)
    return z.read(paths[0])


def read_terminal(args, plans, cfg):
    if sha(args.artifact.read_bytes()) != args.artifact_sha256:
        raise ValueError("local16 terminal artifact digest differs")
    with zipfile.ZipFile(args.artifact) as z, tempfile.TemporaryDirectory() as tmp:
        raw = member(z, "meridian_local16.json")
        if sha(raw) != args.receipt_sha256:
            raise ValueError("archived terminal receipt differs from its published digest")
        d = json.loads(raw)
        if (str(d["run"]) != "47002812056" or d["backend"] != "github_actions"
                or d["numerical_source"] != "2a093644f4ee7405dd53f76e1345aa0a66ceddf7"
                or d["stage"] != "completed_adjacent_local_meridian_observations"
                or d["parameter_sha256"] != sha(args.parameters.read_bytes())
                or d["source_state_sha256"] != cfg["source_state_sha256"]):
            raise ValueError("terminal local16 identity or completion differs")
        states = []
        for label, n in zip(LEVELS, (9070, 12142), strict=True):
            level = d["levels"][label]
            if not level["G4_to_G6"]["all_observations_pass"]:
                raise ValueError("source equilibrium has an unresolved integration comparison")
            for o in (4, 6):
                rule = level["rules"]["G"+str(o)]
                f = rule["state"]["file"]
                if Path(f).name != f:
                    raise ValueError("invalid local16 state basename")
                (Path(tmp)/f).write_bytes(member(z, f))
                x = finished_rule(rule, o, n, plans[o, 512], cfg["stationarity_tolerance"], Path(tmp))
                if x is None:
                    raise ValueError("source rule has an incomplete stationary-field audit")
                if o == args.order:
                    states.append(x)
    return d, states


def shortlist(nodes, absolute, peaks, missing, coverage):
    """Rank mirrored span pairs without constraining either hemisphere's displacement."""
    n = len(nodes)-1
    if n % 2 or not np.allclose(nodes, -nodes[::-1], rtol=0, atol=4e-15):
        raise ValueError("expected the recorded symmetric meridian span layout")
    n2 = n//2
    chosen = set()
    for j, name in enumerate(ENERGY):
        if name not in missing:
            continue
        paired = absolute[:n2, j] + absolute[n2:, j][::-1]
        rank = np.argsort(-paired, kind="stable")
        total = paired.sum()
        if total <= 0:
            raise ValueError("positive energy-change support missing")
        stop = np.searchsorted(np.cumsum(paired[rank]), coverage*total, side="left")
        chosen.update(rank[:stop+1].tolist())
    for j, name in enumerate(PEAK):
        if name in missing:
            # Include the peak regions of both actual fields. Each maximum
            # here is the union of positive and independent peak-search nodes.
            for shape in range(2):
                v = peaks[shape, :, j]
                for i in np.flatnonzero(np.isclose(v, v.max(), rtol=1e-8, atol=5e-12)):
                    chosen.add(min(int(i), n-1-int(i)))
    bins = sorted(chosen | {n-1-i for i in chosen})
    unsupported = [i for i in bins if i < 2 or i >= n-2]
    # Choosing midpoints on the canonical lattice avoids one-ULP differences
    # from independently averaging two rounded parent breaks.
    grid = np.linspace(-1., 1., 193)
    idx = np.searchsorted(grid, nodes)
    if not np.array_equal(grid[idx], nodes) or any((idx[i]+idx[i+1]) % 2 for i in bins):
        raise ValueError("parent or proposed midpoint differs from the N192 lattice")
    cuts = grid[[(idx[i]+idx[i+1])//2 for i in bins]].astype("<f8")
    out = np.sort(np.r_[nodes, cuts]).astype("<f8")
    return dict(energy_change_coverage_target=coverage, selected_parent_span_indices=bins,
                first_or_last_polar_support_spans=unsupported, new_t=cuts.tolist(),
                target_nodes_little_endian_float64_sha256=sha(out.tobytes()),
                coefficients=3*((len(out)-2)*64+6)+28,
                common_radial_n=96 if np.isin(cuts, grid[::2]).all() else 192,
                polar_preserving_nested_insertion_possible=not unsupported and bool(bins))


def run(args):
    cfg = json.loads(args.parameters.read_text())
    original, _, _, _ = read_inputs(args.original_l48_zip)
    for name, expected in original["provenance"]["input_sha256"].items():
        if sha((args.cache/name).read_bytes()) != expected:
            raise ValueError("original shell geometry differs")
    geo = Q151Geometry.from_cache(args.cache)
    plans = make_plans(geo, original["G4"]["positive_grid"]["native_quadrature"], cfg)
    doc, states = read_terminal(args, plans, cfg)
    plan = plans[args.order, 512]
    coarse, local, _ = meridians()
    n = len(local)-1
    energy = np.zeros((2, n, 3))
    absolute = np.zeros((n, 3))
    peak = np.zeros((2, n, 4))
    area = np.zeros(n)
    view = SimpleNamespace(length=150./geo.height)
    nu, h = .38, .6
    cm = 1300*h/(2*(1-nu**2)*1000)
    cb = 1300*h**3/(24*(1-nu**2)*1000)
    for kind in ("positive", "peak"):
        for side in (1, -1):
            for chart in ("shoulder", "cap"):
                if kind == "positive":
                    qs, ws, u, wu = plan.integration(chart, side)
                else:
                    qs, u = plan.peak_search(chart, side)
                for lo in range(0, len(qs), 4):
                    q = qs[lo:lo+4]
                    t, tq, tqq = _coordinates(chart, side, q)
                    bins = np.clip(np.searchsorted(local, t, side="right")-1, 0, n-1)
                    nat, extras = _sample(geo, side, chart, q, u, 24)
                    nat *= view.length
                    a0, b0, jac, n0 = forms(nat.transpose(2, 0, 1, 3), orientation=1.)
                    orient = np.where(np.sum(nat[:, :, 0]*n0, axis=-1) >= 0, 1., -1.)
                    if kind == "positive":
                        K = contraction(a0, nu)
                        W = np.outer(ws[lo:lo+len(q)], wu)*jac
                        np.add.at(area, bins, W.sum(axis=1))
                    prior = None
                    for j, (xx, nodes) in enumerate(zip(states, (coarse, local), strict=True)):
                        mats = _basis(t, tq, tqq, u, len(nodes)-1, 64, meridian_nodes=nodes)
                        cur = get_current(view, xx, mats, nat, extras)
                        a, b, jc, _ = forms(cur.transpose(2, 0, 1, 3), orientation=1.)
                        if np.min(jc/jac) <= 0:
                            raise ValueError("singular archived physical field")
                        strain, bend = (a-a0)/2, b-b0
                        if kind == "positive":
                            mm = cm*W*quadratic(vector(strain), K)
                            bb = cb*W*quadratic(vector(bend), K)
                            dens = np.stack((mm, bb, mm+bb), axis=-1)
                            np.add.at(energy[j], bins, dens.sum(axis=1))
                            if prior is not None:
                                np.add.at(absolute, bins, np.abs(dens-prior).sum(axis=1))
                            prior = dens
                        off = .5*h*orient[..., None, None]*bend
                        rows = [100*np.abs(eig_generalized(z, a0)).max(axis=(1, 2))
                                for z in (strain, strain+off, strain-off)]
                        rows.append(np.maximum(rows[1], rows[2]))
                        np.maximum.at(peak[j], bins, np.stack(rows, axis=-1))
    finals = [doc["levels"][k]["rules"]["G"+str(args.order)]["final"] for k in LEVELS]
    for j, v in enumerate(finals):
        if max(abs(energy[j].sum(axis=0)-[v[k] for k in ENERGY])) > 1e-10:
            raise ArithmeticError("regional physical energies did not replay the original two fields")
        if max(abs(peak[j].max(axis=0)-[v[k] for k in PEAK])) > 2e-9:
            raise ArithmeticError("regional peak search did not reproduce its original peak grid")
    missed = [k for k in (*ENERGY, *PEAK) if any(
        not doc["adjacent_spatial_observations"]["G"+str(o)]["values"][k]["pass_gate"] for o in (4, 6))]
    signed = energy[1]-energy[0]
    proposals = [shortlist(local, absolute, peak, missed, v) for v in (.5, .8, .9)]
    return dict(source_run=doc["run"], archive_sha256=args.artifact_sha256,
                terminal_receipt_sha256=args.receipt_sha256, script_sha256=sha(Path(__file__).read_bytes()),
                state_sha256=[doc["levels"][k]["rules"]["G"+str(args.order)]["state"]["sha256"] for k in LEVELS],
                quadrature=plan.metadata(), failed_spatial_observations_used_for_ranking=missed,
                rank_diagnostic="Pointwise absolute density change integrated per signed t span. Each missed energy channel is ranked separately then unioned with peak locations. No energetic or spatial error bound follows from the shortlist.",
                energy_keys=list(ENERGY), peak_keys=list(PEAK), order=args.order,
                signed_energy_change_J=signed.tolist(), integrated_absolute_energy_density_change_J=absolute.tolist(),
                peak_percent_by_shape_and_span=peak.tolist(), area_mm2_by_span=area.tolist(),
                parent_nodes_t=local.tolist(), candidate_meshes=proposals,
                separate_checks="Actual enhanced equilibria still require harmonics, frame, energy, reactions, original dual norms, full tangent inertia, peaks, angular and G4/G6 comparisons. Use an independent angular refinement if angular convergence remains unresolved.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ("artifact", "cache", "original_l48_zip", "out"):
        ap.add_argument("--"+k.replace("_", "-"), required=True, type=Path)
    ap.add_argument("--artifact-sha256", required=True)
    ap.add_argument("--receipt-sha256", required=True)
    ap.add_argument("--parameters", type=Path, default=ROOT/"parameters/amplitude_meridian_local16_c813950b.json")
    ap.add_argument("--order", type=int, choices=(4, 6), default=4)
    a = ap.parse_args()
    a.out.write_text(json.dumps(run(a), indent=2, allow_nan=False)+"\n")

