"""Read the true saved ends of each physical shoulder and the sharp planar-curvature interval."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import time

import numpy as np

import torsion_helix_changed_joint_carrier_full_geometry_and_rim as post


PARENT = "bce21ea0fd7b89f54f9f0828f31b55470f7498d4d63c3a7ddfaecccb040eb266"
STEP = Fraction(17407871, 8589934592)
WIDTH = 0.11
INNER = 0.015
LENGTH = WIDTH - INNER
BUDGET = float(10 / post.DSTAR)


def dot(x, y):
    return np.einsum("...i,...i->...", x, y)


def norm(v):
    return np.sqrt(dot(v, v))


def root_term(q):
    """1-sqrt(1-q^2), stable at small q."""
    return q*q / (1 + np.sqrt(np.maximum(0., 1-q*q)))


def height_interval(k, q):
    if k == 0:
        return (0., 0.) if q == 0 else None
    if abs(q) > k*LENGTH or (abs(q) + k*LENGTH)/2 >= 1:
        return None
    lo = (q-k*LENGTH)/2
    hi = (q+k*LENGTH)/2
    return (root_term(q)-2*root_term(lo))/k, (2*root_term(hi)-root_term(q))/k


def minimum_budget(q, height):
    lo = abs(q)/LENGTH
    hi = (2-abs(q))*(1-1e-12)/LENGTH
    def feasible(k):
        interval = height_interval(k, q)
        return interval is not None and interval[0] <= height <= interval[1]
    if feasible(lo):
        return lo
    if hi <= lo or not feasible(hi):
        return None
    for _ in range(65):
        mid = (lo+hi)/2
        if feasible(mid):
            hi = mid
        else:
            lo = mid
    return hi


def invert_saved(mapping, source, address):
    """Recover the old physical second jets at the existing position; no root solve."""
    ids = np.asarray(address)
    x = source["x_before"][ids]
    y, jac, hess = mapping.jets(x, 2)
    max_error = float(norm(y-source["x"][ids]).max())
    if max_error > 5e-12 or np.min(np.linalg.det(jac)) <= 0:
        raise ValueError("The saved ambient map does not reproduce a requested physical end")
    def solve(v):
        return np.linalg.solve(jac, v[..., None])[..., 0]
    xs, xu = (solve(source[k][ids]) for k in ("Xs", "Xu"))
    def second(k, v, w):
        return solve(source[k][ids]-np.einsum("nabc,nb,nc->na", hess, v, w))
    xss = second("Xss", xs, xs)
    xsu = second("Xsu", xs, xu)
    xuu = second("Xuu", xu, xu)
    n = np.cross(xu, xs)
    n /= norm(n)[:, None]
    normal_error = float(norm(n-source["normal_before"][ids]).max())
    if normal_error > 3e-10:
        raise ValueError("The recovered and original true normals disagree")
    tangent = np.stack((xs, xu), axis=1)
    first = tangent @ tangent.transpose(0, 2, 1)
    second_form = np.empty_like(first)
    second_form[:, 0, 0] = dot(n, xss)
    second_form[:, 1, 1] = dot(n, xuu)
    second_form[:, 0, 1] = second_form[:, 1, 0] = dot(n, xsu)
    lower = np.linalg.cholesky(first)
    symmetric = np.linalg.solve(lower, second_form)
    symmetric = np.linalg.solve(lower, symmetric.transpose(0, 2, 1)).transpose(0, 2, 1)
    kv = np.linalg.eigvalsh((symmetric+symmetric.transpose(0, 2, 1))/2)
    spectrum_error = (None if "k_before" not in source else
                      float(np.max(abs(np.max(abs(kv), axis=1)-source["k_before"][ids]))))
    if spectrum_error is not None and spectrum_error > 3e-5:
        raise ValueError("Recovered original curvatures fail the archived floating comparison")
    return dict(x=x, Xs=xs, Xu=xu, Xss=xss, Xsu=xsu, Xuu=xuu, n=n, kvals=kv), dict(
        recovered_position_error=max_error, recovered_normal_error=normal_error,
        recovered_archived_peak_difference=spectrum_error)


def restored_exterior(mapping, args, parent, out):
    """Separate first-map damage from the untouched entropy surface at each identical stored point."""
    old, first_map, residual = [], [], []
    max_position = 0.; max_normal = 0.
    keys = (*post.BASEKEYS, "x_before", "normal_before", "kvals", "node", "level_residual")
    for meta in parent["new_exterior_blocks"]:
        path = args.parts/meta["name"]
        if path.stat().st_size != meta["bytes"] or post.hull.sha(path) != meta["sha256"]:
            raise ValueError("Incorrect genuine exterior block")
        with np.load(path, allow_pickle=False) as z:
            if str(z["changed_sha"]) != post.EXACT["changed"] or str(z["design_sha"]) != post.EXACT["design"]:
                raise ValueError("Exterior physical map ancestry differs from the shoulder map")
            piece = {k:z[k] for k in keys}
        offset = sum(len(v) for v in old)
        if not np.array_equal(piece["node"], np.arange(offset, offset+len(piece["x"]))):
            raise ValueError("Exterior addresses do not match the official order")
        for first in range(0,len(piece["x"]),256):
            ids = np.arange(first,min(first+256,len(piece["x"])))
            previous, check = invert_saved(mapping,piece,ids)
            old.append(previous["kvals"])
            first_map.append(piece["kvals"][ids])
            residual.append(piece["level_residual"][ids])
            max_position = max(max_position,check["recovered_position_error"])
            max_normal = max(max_normal,check["recovered_normal_error"])
    old = np.concatenate(old)
    first_map = np.concatenate(first_map)
    residual = np.concatenate(residual)
    if len(old) != 19969 or len(parent["new_exterior_blocks"]) != 20:
        raise ValueError("Incomplete genuine exterior atlas")
    peak = np.max(abs(old),axis=1); after = np.max(abs(first_map),axis=1)
    reference = parent["changed_exterior_at_saved_analytic_sites"]["largest_diverse"][0]
    if abs(after.max()-reference["kmax"])>1e-10 or int(np.argmax(after))!=reference["index"]:
        raise ValueError("Could not recover the published first-map exterior maximum")
    idx = np.unique(np.r_[np.argsort(-peak)[:5],np.argsort(-after)[:5],
                         np.argsort(-(after-peak))[:5]])
    state = post.records(out/"whole_exterior_before_and_after_first_map.npz",
                         original_principal=old,first_composed_principal=first_map,
                         original_level_residual=residual,node=np.arange(len(peak)),
                         source_parent=np.array(PARENT),first_map_sha=np.array(post.EXACT["design"]))
    return dict(points=len(peak),original_max=float(peak.max()),original_max_index=int(np.argmax(peak)),
                first_map_max=float(after.max()),first_map_max_index=int(np.argmax(after)),
                at_first_map_worst_original=float(peak[np.argmax(after)]),
                largest_increase=float(np.max(after-peak)),largest_increase_index=int(np.argmax(after-peak)),
                originally_above_target=int(np.sum(peak>BUDGET)),after_above_target=int(np.sum(after>BUDGET)),
                safe_to_above_target=int(np.sum((peak<=BUDGET)&(after>BUDGET))),
                maximum_abs_original_level_residual=float(np.max(abs(residual))),
                recovered_position_vs_archive=max_position,recovered_normal_vs_archive=max_normal,
                hard_sites=[dict(index=int(j),original_principal=old[j].tolist(),first_map_principal=first_map[j].tolist(),
                                 original_peak=float(peak[j]),first_map_peak=float(after[j])) for j in idx],
                paired_spectra=state,scope="Original level-set second jets recovered at the saved approximate physical exterior positions; distinct from the previously proved exact entropy zero-level reach.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("parent", "parts", "design", "cloud", "output"):
        parser.add_argument("--"+key, type=Path, required=True)
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter_ns()
    report = dict(source_sha256=post.hull.sha(__file__), entropy_level_projections=0,
                  Frenet_integrations=0, harmonic_solves=0, scope="Finite original physical endpoints, floating readings.")
    def save():
        report["science_ns"] = time.perf_counter_ns()-start
        (out/"return.json").write_text(json.dumps(report, indent=2, allow_nan=False))
    try:
        parent = json.loads(args.parent.read_bytes())
        if (post.hull.sha(args.parent) != PARENT or parent["source_sha256"] != post.hull.sha(post.__file__)
                or post.hull.sha(args.design) != post.EXACT["design"] or post.hull.sha(args.cloud) != post.hull.CLOUD):
            raise ValueError("Unexpected complete poststate, first ambient map or true cloud")
        if parent["inputs"] != post.EXACT or parent["changed_whole_ribbon_samples"]["new_angular_stations"] != 192:
            raise ValueError("Unexpected genuine-shoulder reading")
        keys = (*post.BASEKEYS, "x_before", "normal_before", "k_before", "s", "u")
        data = []
        for info in parent["new_shoulder_blocks"]:
            path = args.parts/info["name"]
            if path.stat().st_size != info["bytes"] or post.hull.sha(path) != info["sha256"]:
                raise ValueError("Wrong stored genuine-shoulder block")
            with np.load(path, allow_pickle=False) as z:
                if str(z["changed_sha"]) != post.EXACT["changed"] or str(z["design_sha"]) != post.EXACT["design"]:
                    raise ValueError("Incorrect original-to-changed physical geometry")
                data.append({k:z[k] for k in keys})
        raw = {k:np.concatenate([v[k] for v in data]) for k in keys}
        angles, inverse = np.unique(raw["s"], return_inverse=True)
        if len(angles) != 192 or len(raw["s"]) != 192*53:
            raise ValueError("Incomplete saved shoulder grid")
        def addresses(u):
            ids = np.flatnonzero(abs(raw["u"]-u) < 1e-13)
            ids = ids[np.argsort(inverse[ids])]
            if not np.array_equal(inverse[ids], np.arange(len(angles))):
                raise ValueError("A required true rim has missing or repeated stations")
            return ids
        cloud = post.hull.TrueCloud(args.cloud)
        if np.max(abs(angles - (np.arange(192)+.5)*float(cloud.L)/192)) > 5e-14:
            raise ValueError("The genuine angles differ from the offset material stations")
        mapping = post.ActualMap(args.design, cloud, STEP)
        central, rec = invert_saved(mapping, raw, addresses(0.))
        gamma, T, N = central["x"], central["Xs"], central["n"]
        B = (raw["x_before"][addresses(INNER)]-raw["x_before"][addresses(-INNER)])/(2*INNER)
        k = dot(central["Xss"], N)
        Np = -k[:, None]*T+B
        frame = np.stack((T, N, B), axis=1)
        frame_error = float(np.max(abs(frame@frame.transpose(0, 2, 1)-np.eye(3))))
        if frame_error > 8e-11:
            raise ValueError("Recovered unraised Frenet frame is not orthonormal")
        report.update(input_sha256=dict(parent=PARENT, design=post.EXACT["design"], cloud=post.hull.CLOUD),
                      curvature_budget=BUDGET, archive_blocks=len(data), angles=len(angles), frame_error=frame_error,
                      midpoint_recovery=rec, sides=[])
        state = dict(s=angles, gamma=gamma, T=T, N=N, B=B, N_s=Np, signed_kappa=k,
                     parent_sha256=np.array(PARENT), map_sha256=np.array(post.EXACT["design"]))
        for sign in (-1, 1):
            outer, ro = invert_saved(mapping, raw, addresses(sign*WIDTH))
            inner, ri = invert_saved(mapping, raw, addresses(sign*INNER))
            u = sign*WIDTH
            Z = dot(outer["x"]-gamma-u*B, N)
            denominator = dot(outer["n"], N)
            if np.min(denominator) <= .01:
                raise ValueError("Outer plane is not transverse to the true vertical")
            v = -sign*dot(outer["n"], B)/denominator
            Zs = dot(outer["Xs"], N)+u
            Zss = dot(outer["Xss"], N)-k+Z*(1+k*k)
            vs = sign*(dot(outer["Xsu"], N)+1)
            ztt = dot(outer["Xuu"], N)
            q = v/np.sqrt(1+v*v)
            qs = vs/(1+v*v)**1.5
            planar = ztt/(1+v*v)**1.5
            direct = norm(np.cross(outer["Xu"], outer["Xuu"]))/norm(outer["Xu"])**3
            er = float(np.max(abs(direct-abs(planar))))
            jerr = max(float(norm(outer["x"]-gamma-u*B-Z[:, None]*N).max()),
                       float(norm(outer["Xu"]-B-sign*v[:, None]*N).max()),
                       float(norm(outer["Xs"]-(T-u*N+Zs[:, None]*N+Z[:, None]*Np)).max()))
            if er > 1e-7 or jerr > 3e-9:
                raise ValueError("The recovered physical shoulder does not have the stated ruling geometry")
            rows = []
            for j in range(len(q)):
                pair = height_interval(BUDGET, q[j])
                slack = None if pair is None else float(min(Z[j]-pair[0], pair[1]-Z[j]))
                minimum = minimum_budget(float(q[j]), float(Z[j]))
                rows.append(dict(station=j, s=float(angles[j]), sign=sign, Z=float(Z[j]), q=float(q[j]),
                                 endpoint_interval=(None if pair is None else [float(y) for y in pair]),
                                 height_slack=slack, speed_slack=float(BUDGET*LENGTH-abs(q[j])),
                                 minimum_planar_budget=minimum, outer_planar=float(planar[j]),
                                 outer_principal=outer["kvals"][j].tolist(), inner_principal=inner["kvals"][j].tolist()))
            def badkey(row):
                if row["height_slack"] is None:
                    return (0, row["speed_slack"])
                return (1,row["height_slack"])
            side = dict(sign=sign, inner_jet_recovery=ri, outer_jet_recovery=ro, ruling_position_error=jerr,
                        direct_planar_curvature_error=er, maximum_abs_outer_planar=float(np.max(abs(planar))),
                        maximum_abs_inner_planar=float(np.max(norm(np.cross(inner["Xu"], inner["Xuu"]))/norm(inner["Xu"])**3)),
                        inner_full_principal_peak=float(np.max(abs(inner["kvals"]))),
                        outer_full_principal_peak=float(np.max(abs(outer["kvals"]))),
                        end_speed_failures=sum(r["speed_slack"] < 0 for r in rows),
                        planar_endpoint_interval_passes=sum(r["height_slack"] is not None and r["height_slack"]>=0 for r in rows),
                        open_collar_outer_planar_budget_failures=int(np.count_nonzero(abs(planar)>BUDGET)),
                        censored_scalar_minima=sum(r["minimum_planar_budget"] is None for r in rows),
                        worst_height_decisions=sorted(rows,key=badkey)[:5],
                        largest_required=[r for r in sorted(rows,key=lambda row: -(row["minimum_planar_budget"] or 0))[:5]])
            report["sides"].append(side)
            sfx = "positive" if sign>0 else "negative"
            for name, arr in dict(Z=Z,Z_s=Zs,Z_ss=Zss,v=v,v_s=vs,q=q,q_s=qs,z_tt=ztt,
                                  planar_curvature=planar,outer_principal=outer["kvals"],inner_principal=inner["kvals"],
                                  minimum_k=np.array([np.nan if r["minimum_planar_budget"] is None else r["minimum_planar_budget"] for r in rows]),
                                  feasible_margin=np.array([np.nan if r["height_slack"] is None else r["height_slack"] for r in rows]),
                                  X=outer["x"],X_s=outer["Xs"],X_ss=outer["Xss"],normal=outer["n"]).items():
                state[sfx+"_"+name] = arr
            save()
        report["saved_physical_endpoints"] = post.records(out/"all_saved_genuine_ruling_ends.npz", **state)
        save()
        report["whole_original_exterior_and_first_map"] = restored_exterior(mapping,args,parent,out)
        report["still_needed_for_longitudinal_candidate_second_jet"] = "q_ss: analytic entropy D^3S at the known ends plus true kappa_s; no angular finite difference substituted."
        report["status"] = "completed; sampled endpoint and planar reachability data, separate from a global curvature or metric pass"
        save()
        print("RULING_ENDPOINT_RETURN "+json.dumps(report, separators=(",",":"), allow_nan=False))
    except Exception as exc:
        report["status"] = "partial"; report["error"] = repr(exc); save(); raise


if __name__ == "__main__":
    main()
