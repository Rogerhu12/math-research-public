"""Recompute all 13 physical metric and 32 height columns at a newly verified native input."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

OLD = Path(__file__).resolve().parents[1] / "resume_a1252693"
sys.path.insert(0, str(OLD / "geometry"))
from affine_macro_model import BASE, SUPPORT, install_background, metric_key, specification
from annulus_lobatto import Annulus, Q, R, W, assemble, fl, interpolated
from annulus_node_nullspace import correction
import annulus_steer as steer
from radial977_joint_columns import fixed_basis, verify_direct_source
from run_angular_refinement import digest, read, write


def words(values):
    return [float(x).hex() for x in values]


def full_shape(model, original, t, y, v, tangent, field, metric, destination):
    """The same original geometric formulas on every node/midpoint, including matrix eigenvalue ties."""
    m = model.M
    rad = np.empty(2 * len(t) - 1)
    rad[::2], rad[1::2] = t, (t[:-1] + t[1:]) / 2
    ym, vm = interpolated(y, v, np.diff(t), .5)
    q = len(SUPPORT) + m
    count = model.co.shape[1] // 4 + 1
    C, C1, C2 = model.co[:, :count].T, model.dt[:, :count].T, model.dtt[:, :count].T
    r, w, A = model.background(rad)
    eta, ep = fixed_basis(original, rad)
    eta = np.pad(eta, ((0, 0), (0, m)))
    ep = np.pad(ep, ((0, 0), (0, m)))
    base = np.empty((len(rad), count, 6))
    dS = np.empty((len(rad), count, q))
    dB = np.empty((len(rad), count, 3, q))
    step = 1e-25j
    for i in range(len(rad)):
        j = i // 2
        if i % 2:
            Y, V = ym[j], vm[j]
            d = t[j + 1] - t[j]
            L, Lv = np.split(tangent[j], 2)
            U, Uv = np.split(tangent[j + 1], 2)
            dY = (L + U) / 2 + d * (Lv - Uv) / 8
            dV = 1.5 * (U - L) / d - (Lv + Uv) / 4
        else:
            Y, V = y[j], v[j]
            dY, dV = np.split(tangent[j], 2)
        def lift(value, change):
            return value[:, None] + step * change
        ut = lift(C1[:, 1:] @ Y[:m], C1[:, 1:] @ dY[:m])
        utt = lift(C2[:, 1:] @ Y[:m], C2[:, 1:] @ dY[:m])
        p = lift(C @ Y[m:], C @ dY[m:])
        b = lift(C1 @ Y[m:], C1 @ dY[m:]) - ut
        vp = lift(C @ V[m:], C @ dV[m:])
        wc = w[i] + step * eta[i]
        E = 1 + wc**2
        ac = wc / r[i]
        Ac = (A[i] * w[i] + step * r[i] * ep[i]) / wc
        S = 1 + p + E * utt
        D = 1 - wc**2 * ((1 + p)**2 / E + ut**2)
        assert np.min(D.real) > 0
        X = ac / E * (vp + Ac * (1 + p) / E) / np.sqrt(D)
        Yc = ac * b / np.sqrt(E * D)
        Z = ac * ((1 + p) / E + utt) / np.sqrt(D)
        bx, by, bz = X.real[:, 0], Yc.real[:, 0], Z.real[:, 0]
        K = (abs(bx + bz) + np.hypot(bx - bz, 2 * by)) / 2
        base[i] = np.stack((S.real[:, 0], K, bx, by, bz, D.real[:, 0]), axis=1)
        dS[i] = S.imag / step.imag
        dB[i] = np.stack((X.imag, Yc.imag, Z.imag), axis=1) / step.imag
    assert all(np.isfinite(z).all() for z in (base, dS, dB))
    np.savez_compressed(destination, radial_t=rad, r=r, theta=2 * np.pi * np.arange(count) / model.co.shape[1],
                        base_S_K_X_Y_Z_D=base, dS=dS, dshape_X_Y_Z=dB, field=field, metric=metric)
    return dict(radial_circles=len(rad), angles_on_fundamental_quadrant=count,
                sampled_minS=float(base[:, :, 0].min()), sampled_maxK=float(base[:, :, 1].max()),
                sampled_minD=float(base[:, :, 5].min()), archived_sampled_shape=digest(destination))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("field", "geometry", "history", "native", "shoulder", "shoulder-dn", "out"):
        parser.add_argument("--" + key, required=True, type=Path)
    a = parser.parse_args()
    field, geometry = digest(a.field), digest(a.geometry)
    rows = [z for z in read(a.history) if z["accepted"] and z["field_sha256"] == field]
    assert len(rows) == 1
    row = rows[0]
    assert row["geometry_file_sha256"] == geometry and row["modes"] == 32 and row["angles"] == 264
    assert row["radial_nodes"] == 977
    g = read(a.geometry)
    metric = metric_key(g)
    status = read(a.native / "result.json")
    assert status["field"] == field and status["geometry"] == geometry and status["metric"] == metric
    assert status["reentry"]["accepted"] and max(status["original_blocks"].values()) < 1e-9
    boundary = a.native / "independent-cut/boundary.npz"
    outer = a.native / "outer/outer-dn.npz"
    for name, path in (("root", a.native / "root/verified-state.npz"), ("cut", boundary), ("outer", outer),
                       ("tangents", a.native / "root/node-tangents.npz"), ("input", a.native / "final-wire/004.input"),
                       ("output", a.native / "final-wire/004.output")):
        assert digest(path) == status[name], name
    cr = read(boundary.with_name("return.json"))
    oj = read(outer.with_suffix(".json"))
    assert cr["verified_nonlinear_deep"] and cr["field"] == field and cr["metric"] == metric
    assert cr["saved_root"] == status["root"] and cr["boundary_sha256"] == status["cut"]
    assert oj["verified_nonlinear_deep"] and oj["source_field"] == field and oj["metric"] == metric
    assert oj["endpoint_source"] == status["cut"] and oj["packet"] == status["outer"]
    assert oj["collocation_nodes"] == 977 and oj["angles"] == 264 and oj["relative_backward_error"] < 1e-11
    sm = read(a.shoulder / "summary.json")
    sj = read(a.shoulder_dn.with_suffix(".json"))
    assert sm["fixed"] and sm["solver_success"] and sm["angular_source_field"] == field
    assert sm["raw_sha256"] == digest(a.shoulder / "state.npz") == sj["state"]
    assert sm["quintic_sha256"] == digest(a.shoulder / "physical.npz") == sj["physical"]
    assert sj["packet"] == digest(a.shoulder_dn) and sj["tail"] == status["outer"]
    assert sj["verified_nonlinear_deep"] and sj["annular_metric"] == sm["annular_metric"] == metric
    assert sj["tangent_backward"] < 2e-12
    z, cut, actual, shallow = [np.load(p) for p in (a.field, boundary, outer, a.shoulder_dn)]
    H, c, t, y, v = z["Hphysical"], z["coefficients"], z["x"], z["y"].T, z["dy"].T
    assert len(H) == 32 and len(c) == len(SUPPORT) == 13 and y.shape == v.shape == (977, 65)
    assert row["target_height_hex"] == words(H) and row["coefficients_hex"] == words(c)
    assert metric == row["metric"] == z["geometry"].item() and metric_key(g["log_bernstein"]) == BASE
    assert g == specification(g["log_bernstein"], c)
    assert np.array_equal(cut["U"], y[0, :32]) and cut["source_field"].item() == field
    assert cut["geometry"].item() == metric and cut["J"].shape == (33, 32)
    assert np.array_equal(H, shallow["H"]) and np.array_equal(H, actual["physical_H"])
    assert np.array_equal(H, sm["imposed_height"]) and actual["inner_boundary"].item() == status["cut"]
    fl.RO = Q(1, 100000)
    cells = [(Q(l), Q(h), list(map(Q, d))) for l, h, d in g["log_bernstein"]]
    model = Annulus(fl.numerical(cells), H.copy(), np.zeros(32), 264)
    original = install_background(model, c)
    model.U0, model.P0, model.J0 = cut["U"], cut["P"], cut["J"]
    state = np.c_[y, v]
    eq, dom = assemble(model, t, state, 1.)
    residual = float(np.max(abs(eq)))
    assert residual < 3e-9 and dom > 0
    def metric_directions(at, unused_cells, unused_basis):
        eta, ep = fixed_basis(original, at)
        da = eta / model.background(at)[0][:, None]
        return da, ep - da
    steer.local_controls = metric_directions
    def forcing(at, yy, vv):
        source = steer.forcing(model, at, yy, vv, cells, SUPPORT)
        return np.concatenate((source, np.zeros((len(at), 65, 32))), axis=2)
    direct = verify_direct_source(model, original, t, y, v, forcing)
    ym, vm = interpolated(y, v, np.diff(t), .5)
    direct_mid = verify_direct_source(model, original, (t[1:] + t[:-1]) / 2, ym, vm, forcing)
    rhs = np.c_[np.zeros((32, 13)), np.eye(32)]
    audit = {}
    solution = correction(model, t, state, 1., outer_directions=rhs, interior_directions=forcing, diagnostics=audit)
    assert np.isfinite(solution).all() and max(audit["original_blockwise_backward"].values()) < 1e-9
    tang = solution[:, :, 1:]
    assert tang.shape == (977, 130, 45)
    A = model.background(t[-1:])[2][0]
    slope = W * tang[-1, 32:65]
    second = W / R * (tang[-1, 97:] + A * tang[-1, 32:65])
    J = np.r_[slope[1:], second[1:], slope[:1], second[:1], rhs]
    error = np.max(abs(J[:, 13:] - actual["J"]), axis=0)
    relative = error / np.maximum(1., np.max(abs(actual["J"]), axis=0))
    assert np.max(relative) < 2e-7 and np.max(abs(tang[-1, :32] - rhs / (R * W))) < 2e-7
    val = np.r_[W * y[-1, 33:], W / R * (v[-1, 33:] + A * y[-1, 33:]),
                W * y[-1, 32:33], W / R * (v[-1, 32:33] + A * y[-1, 32:33]), H]
    assert np.max(abs(val - actual["value"])) < 1e-12
    a.out.mkdir(parents=True, exist_ok=False)
    component, shape, packet = (a.out / name for name in ("all-node-tangents.npz", "all-sampled-shape.npz", "macro-columns.npz"))
    np.savez_compressed(component, x=t, y_tangent=tang[:, :65], dy_tangent=tang[:, 65:], coefficient_origin=c,
                        physical_H=H, field=field, metric=metric, cut=status["cut"], column_order=np.r_[np.arange(13), 2*np.arange(1,33)], macro_count=13)
    guards = full_shape(model, original, t, y, v, tang, field, metric, shape)
    np.savez_compressed(packet, field=field, metric=metric, physical_H=H, coefficient_origin=c,
                        windows=json.dumps([(kind, float(lo), float(hi)) for kind, lo, hi in SUPPORT]),
                        inner_boundary=status["cut"], native_root=status["root"], nonlinear_deep=True, radius=R, background_slope=W,
                        Jphysical=J[:, 13:], columns=J[:, :13], slopes=slope[:, :13], seconds=second[:, :13], value=val,
                        inner_normalized_tangents=tang[0, :32], support_gap_height_jacobian=shallow["support_gap_height_jacobian"],
                        actual_shoulder_jacobian=shallow["J"], actual_shoulder_values=shallow["value"], actual_outer=status["outer"],
                        shoulder_jacobian_sha256=digest(a.shoulder_dn))
    report = dict(field=field, metric=metric, geometry=geometry, immutable_basis_background=BASE, cases=45, shape=list(J.shape),
                  current_coefficients_hex=words(c), physical_H_sha256=hashlib.sha256(np.asarray(H,dtype='<f8').tobytes()).hexdigest(),
                  native_root=status["root"], true_cut=status["cut"], actual_outer=status["outer"],
                  actual_shoulder=sm["raw_sha256"], actual_shoulder_physical=sm["quintic_sha256"], shoulder_jacobian=digest(a.shoulder_dn),
                  source_native_receipt=digest(a.native / "result.json"), original_shoulder_rows=sj["rows"], actual_G=sm["axis_support_gap"],
                  original_annulus_residual=residual, original_domain=float(dom), fresh_98x32_H_check_max=float(max(error)),
                  H_columnwise_scaled_error=relative.tolist(), basis_source_node=direct, basis_source_midpoint=direct_mid,
                  original_variational_rows=audit, nodal_tangent_file=digest(component), guard_and_column_packet=digest(packet), **guards,
                  scope="All original finite variations at this newly verified field, metric, native input, and physical shoulder. Samples are continuation guards, not continuous geometry bounds.")
    write(a.out / "receipt.json", report)
    print(json.dumps({k: v for k, v in report.items() if k not in ('H_columnwise_scaled_error','basis_source_node','basis_source_midpoint','original_variational_rows','current_coefficients_hex')}, allow_nan=False), flush=True)


if __name__ == "__main__":
    main()
