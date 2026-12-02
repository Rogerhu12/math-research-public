"""Predict a neighbouring open-ray equilibrium from its native bordered tangent."""
import time

import numpy as np

from amplitude_orientation import EqualitySystem
from amplitude_readback import readback_many
from amplitude_native_tangent import native_hessian_many


def directions(alpha_deg):
    angle = np.deg2rad(2.*alpha_deg)
    e = np.array([np.cos(angle), np.sin(angle)])
    return e, np.array([-e[1], e[0]])


def derivative(model, hessian, alpha_deg, C_mm, lambda_s):
    """dx/d(alpha in radians), with L=U+lambda_s*s(alpha).q and C>0."""
    e, s = directions(alpha_deg)
    original_rows = np.vstack((model.G, s @ model.A))
    system = EqualitySystem(model, original_rows)
    upper = 2.*lambda_s*(e @ model.A)
    lower = np.r_[np.zeros(len(model.G)), 2.*C_mm]
    lu, scale = system.factor(hessian)
    rhs = np.r_[upper, lower/system.norms]
    answer = scale*lu.solve(scale*rhs)
    dx, dual = answer[:model.n], answer[model.n:]/system.norms
    lhs = np.r_[hessian@dx+original_rows.T@dual-upper, original_rows@dx-lower]
    error = float(np.max(np.abs(lhs))/max(1., np.max(np.abs(rhs)), np.max(np.abs(upper))))
    if not np.isfinite(dx).all() or not np.isfinite(error) or error > 1.e-8:
        raise ArithmeticError("Phase bordered tangent failed its unscaled residual check")
    return dx, error


def select_initial(rows, tol_J):
    """Keep a local tangent guess only when both original-grid merit values improve or tie."""
    base, trial = rows
    def admissible(r):
        return (r.get("ray_feasible") and r["min_area_ratio"] > 1.e-8
                and np.isfinite(r["U_J"]) and np.isfinite(r["orientation_kkt_dual_residual"]))
    if not admissible(trial):
        return 0
    if not admissible(base):
        return 1
    u = [r["U_J"] for r in rows]
    d = [r["orientation_kkt_dual_residual"] for r in rows]
    dtol = 64.*np.finfo(float).eps*max(1., abs(d[0]), abs(d[1]))
    dominates = u[1] <= u[0]+tol_J and d[1] <= d[0]+dtol
    improves = u[1] < u[0]-tol_J or d[1] < d[0]-dtol
    return int(dominates and improves)


class PhasePredictor:
    def __init__(self, cross_segment, radius_factor=3.):
        if cross_segment not in ("refresh", "secant") or not np.isfinite(radius_factor) or radius_factor < 1.:
            raise ValueError("Invalid phase tangent prediction settings")
        self.cross_segment = cross_segment
        self.radius_factor = radius_factor
        self.cached = None
        self.record = None
        self.prior2 = None

    def bind_parent(self, previous, earlier, state_dir, n, load_state):
        self.record = previous["record"] if previous else None
        self.prior2 = None
        if (previous and earlier and previous["branch"] == earlier["branch"]
                and not self.record.get("turnaround_alias") and not earlier["record"].get("active_zero")
                and self.record["parent_native_state_sha256"] == earlier["record"]["state"]["sha256"]):
            old = earlier["record"]
            self.prior2 = old, load_state(state_dir, old["state"], n)

    def remember(self, record, x, H):
        if H is not None and not record.get("active_zero"):
            self.cached = (record["state"]["sha256"], np.array(x, copy=True), H)
        else:
            self.cached = None

    def propose(self, engine, x, alpha, base, ctrl, ray, target):
        start = time.monotonic()
        info = dict(requested=True, cross_segment=self.cross_segment, source="reference_projection",
                    selected="reference_projection", original_span_seed_comparison=False)
        def keep(reason):
            info.update(reason=reason, elapsed_s=time.monotonic()-start)
            return base, info
        rec = self.record
        if rec is None or rec.get("active_zero") or ctrl["active_zero"]:
            return keep("no open positive-amplitude parent or the reference projection touches C=0")
        m = engine.m
        rb = rec["native_readback"]
        ah = rec["native_polish"]
        sid = rec["state"]["sha256"]
        eig = rec.get("native_lowest_reference_normalized",{}).get("free_C_ray",{}).get("lowest")
        C = rb["control_C_mm"]
        if (not rec.get("accepted_step") or not ah.get("stable_computed_tangent")
                or rb.get("state_sha256")!=sid or ah.get("state_sha256")!=sid
                or rb.get("native_quadrature_identity")!=engine.grid_id["integration_sha256"]
                or ah.get("hessian_quadrature_identity")!=engine.grid_id["integration_sha256"]
                or not np.isfinite(C) or C<=1.e-10 or eig is None or not np.isfinite(eig) or eig<=1.e-8):
            return keep("native open-ray parent or positive tangent was not resolved")
        delta = np.deg2rad(alpha-rec["alpha_deg"])
        if abs(delta) <= 1.e-14:
            return keep("the target equals the parent phase")
        cached = self.cached
        has_cache = cached is not None and cached[0]==sid and np.array_equal(cached[1],x)
        old_velocity = None
        if self.prior2 is not None:
            row2, x2 = self.prior2
            former_delta = np.deg2rad(rec["alpha_deg"]-row2["alpha_deg"])
            if former_delta*delta>0.:
                old_velocity = (x-x2)/former_delta
        if has_cache or self.cross_segment=="refresh":
            if not has_cache:
                hstart = time.monotonic()
                H, = native_hessian_many(m,[x],cache=engine.cache,order=engine.order,n_angle=engine.nangle,
                                         quadrature_config=engine.grid)
                self.cached = sid, x.copy(), H
                info["parent_hessian_refresh_s"] = time.monotonic()-hstart
            else:
                H = cached[2]
            info["source"] = "same_accepted_field_cached_native_H" if has_cache else "same_accepted_field_refreshed_native_H"
            # The native orientation reaction is dU/dalpha=2*C*dU/dS.
            lambda_s = -rb["torque_Nmm"]/(2.*C)
            try:
                velocity, residual = derivative(m,H,rec["alpha_deg"],C,lambda_s)
            except (RuntimeError,ArithmeticError,ValueError) as err:
                return keep("bordered phase tangent unavailable: "+str(err))
            info.update(bordered_relative_residual=residual, lambda_s_N=float(lambda_s))
        elif old_velocity is not None:
            velocity = old_velocity
            info["source"] = "two_previous_native_fields_secant"
        else:
            return keep("no same-state tangent or two distinct same-direction native parents")
        info.update(parent_state_sha256=sid, alpha_from_deg=rec["alpha_deg"], alpha_to_deg=alpha,
                    delta_radians=float(delta), tangent_parent_eigenvalue=eig)
        proposal = ray.fix(x+delta*velocity,target)
        e,_ = directions(alpha)
        base_max = engine.distances(base-x)[1]
        old_move = engine.distances(delta*old_velocity)[1] if old_velocity is not None else 0.
        radius = self.radius_factor*max(base_max,old_move,1.e-9)
        info.update(trust_radius_mm=radius,full_prediction_max_mm=engine.distances(proposal-x)[1])
        for half in range(7):
            mix = 2.**(-half)
            trial = ray.fix(base+mix*(proposal-base),target)
            step_rms, step_max = engine.distances(trial-x)
            if (step_max<=radius and e@(m.q0+m.A@trial)>1.e-10
                    and np.isfinite(trial).all() and m.polar_frame_record(trial)["frame_proper"]):
                break
        else:
            return keep("target-ray trial left the local field neighbourhood or positive-amplitude interior")
        try:
            pair=readback_many(m,[base,trial],engine.cache,order=engine.order,n_angle=engine.nangle,
                               controls=[ctrl,ctrl],quadrature_config=engine.grid,tolerance=engine.tol,peak_search=False)
        except (np.linalg.LinAlgError, FloatingPointError) as err:
            return keep("native comparison rejected the trial geometry: "+str(err))
        if any(r["native_quadrature_identity"]!=engine.grid_id["integration_sha256"] for r in pair):
            raise ValueError("Prediction comparison used a different native integration rule")
        if not all(np.isfinite(q[k]) for q in pair for k in
                   ("U_J","min_area_ratio","orientation_kkt_dual_residual","control_C_mm")):
            return keep("a predicted trial had a nonfinite native merit or geometry")
        candidates=[]
        for candidate, q in zip((base,trial),pair):
            rms, maximum=engine.distances(candidate-x)
            candidates.append(dict(U_J=q["U_J"], native_dual=q["orientation_kkt_dual_residual"],
                              min_area_ratio=q["min_area_ratio"], ray_feasible=q["ray_feasible"],
                              C_mm=q["control_C_mm"], predecessor_rms_mm=rms, predecessor_max_mm=maximum))
        selected=select_initial(pair,engine.tie)
        info.update(original_span_seed_comparison=True, comparison=candidates, blend=mix,
                    selected=info["source"] if selected else "reference_projection",
                    selection_rule="local feasible candidate with non-increasing native energy and residual, one strictly improved",
                    elapsed_s=time.monotonic()-start)
        return trial if selected else base,info
