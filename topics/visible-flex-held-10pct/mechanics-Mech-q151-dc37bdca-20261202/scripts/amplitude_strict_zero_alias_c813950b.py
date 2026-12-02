"""Exact-state strict-complementarity certificate for serial q151 angle steps.

The caller supplies its immediately preceding accepted orientation row. A failed
certificate returns control to the original native step. The existing acc8
driver stays executable independently of this optional component.
"""
import copy
import hashlib
import io
from pathlib import Path

import numpy as np

from amplitude_native_cycle_c813950b import axes
from amplitude_native_tangent import native_hessian_many
from amplitude_orientation import EqualitySystem
from amplitude_stability import lowest_mode, stable_tangent


def npy_hash(x):
    stream=io.BytesIO()
    np.save(stream,np.asarray(x),allow_pickle=False)
    return hashlib.sha256(stream.getbuffer()).hexdigest()


def sparse_hash(matrix):
    csr=matrix.tocsr()
    h=hashlib.sha256()
    h.update(np.asarray(csr.shape,dtype="<i8").tobytes())
    for v in (csr.indptr,csr.indices,csr.data):
        h.update(v.dtype.str.encode("ascii"))
        h.update(np.ascontiguousarray(v).view("u1"))
    return h.hexdigest()


def reference_amplitude_stiffness(system):
    """Condense the reference metric with the same six gauges and both q rows."""
    n=system.model.n
    lu,scale=system.reference
    rhs=np.zeros((len(scale),2))
    rhs[-2:]=np.diag(1/system.norms[-2:])
    response=scale[:,None]*lu.solve(scale[:,None]*rhs)
    k=-response[n+len(system.norms)-2:]/system.norms[-2:,None]
    if np.linalg.norm(k-k.T)>1e-6*max(1.,np.linalg.norm(k)):
        raise ArithmeticError("Asymmetric reference harmonic stiffness")
    k=.5*(k+k.T)
    if not np.isfinite(k).all() or np.min(np.linalg.eigvalsh(k))<=0:
        raise ArithmeticError("Nonpositive reference harmonic stiffness")
    return k


def strict_arc(gq,K0,alpha0,alpha1,tolerance):
    """Sufficient margin on the closed angle interval, including interior minima."""
    values=np.r_[np.asarray(gq).ravel(),np.asarray(K0).ravel(),alpha0,alpha1,tolerance]
    if (not np.isfinite(values).all() or not 0<=alpha0<=180 or not 0<=alpha1<=180 or
            tolerance<=0 or np.asarray(gq).shape!=(2,) or np.asarray(K0).shape!=(2,2)):
        raise ValueError("Invalid force, stiffness, control angle, or tolerance")
    k=np.asarray(K0,dtype=float)
    w=np.linalg.eigvalsh(k)
    if w[0]<=0 or not np.allclose(k,k.T,rtol=1e-12,atol=1e-14):
        raise ValueError("Reference amplitude stiffness must be positive definite and symmetric")
    gq=np.asarray(gq,dtype=float)
    low,high=np.deg2rad(2*np.sort([alpha0,alpha1]))
    dip=(np.arctan2(gq[1],gq[0])+np.pi)%(2*np.pi)
    candidates=[low,high]+[b for b in (dip-2*np.pi,dip,dip+2*np.pi) if low<=b<=high]
    forces=[float(gq@np.array([np.cos(b),np.sin(b)])) for b in candidates]
    i=int(np.argmin(forces))
    bound=float(tolerance*np.sqrt(w[-1]))
    margin=forces[i]-bound
    slack=64*np.finfo(float).eps*max(np.linalg.norm(gq),bound)
    e,s=axes(alpha1)
    compliance=1/float(e@k@e)
    return dict(strict=bool(margin>slack),alpha0_deg=float(alpha0),alpha1_deg=float(alpha1),
                min_force_angle_deg=float(np.rad2deg(candidates[i])/2),min_force_N=forces[i],
                force_tolerance_upper_bound_N=bound,roundoff_slack_N=float(slack),
                minimum_strict_margin_N=float(margin),radial_force_N=float(gq@e),
                angular_reaction_N=float(gq@s),radial_compliance_mm_per_N=compliance,
                endpoint_force_tolerance_N=float(tolerance/np.sqrt(compliance)))


def positive(inertia):
    return bool(inertia and inertia.get("negative")==0 and inertia.get("near_zero")==0
                and isinstance(inertia.get("positive"),(int,np.integer)) and inertia["positive"]>0)


class StrictZeroSteps:
    """In-memory same-field tangent cache for one NativeCycle model."""
    def __init__(self,engine):
        self.engine=engine
        self.reference=None
        self.cache=None

    def remember(self,x,H):
        """Use only a true native H assembled by this engine at exactly x."""
        if H is not None:
            self.cache=(npy_hash(x),H,sparse_hash(H))

    def certificate(self,row,x,alpha):
        engine=self.engine
        m=engine.m
        rb=row.get("native_readback",{})
        audit=row.get("native_polish",{})
        state=row.get("state",{}).get("sha256")
        ctrl=audit.get("controls",{})
        # Frozen fixed-C profiles can support independent ray diagnostics. A
        # serial-cycle predecessor must itself be an accepted orientation row.
        if not (row.get("accepted_step") and row.get("active_zero") and ctrl.get("kind")=="orientation"
                and ctrl.get("active_zero") is True and rb.get("active_zero") is True and rb.get("control_kind")=="orientation"
                and ctrl.get("alpha_deg")==row.get("alpha_deg")==rb.get("control_alpha_deg")
                and row.get("basis_signature")==m.basis_signature and row.get("control_signature")==m.control_signature
                and row.get("size")==m.size and row.get("h_mm")==m.h_mm and row.get("frame")=="polar_caps"):
            return None
        if npy_hash(x)!=state or rb.get("state_sha256")!=state or audit.get("state_sha256")!=state:
            raise ValueError("State, readback and stationary tangent identify different coefficients")
        grid=engine.grid_id["integration_sha256"]
        section=row.get("section_inertia")
        critical=audit.get("critical_tangent_inertia")
        rb_pass=(rb.get("orientation_kkt_pass") and rb["orientation_kkt_dual_residual"]<=engine.tol
                 and rb["projected_gradient_dual_norm"]<=engine.tol and rb["min_area_ratio"]>1e-8)
        if not (rb_pass and audit.get("native_stationarity_pass") and audit.get("stable_computed_tangent")
                and positive(section) and section["positive"]==m.n-len(m.G)-2 and positive(critical)
                and rb.get("native_quadrature_identity")==grid and audit.get("hessian_quadrature_identity")==grid
                and (not engine.peak_search or rb.get("native_peak_search_performed"))
                and (not rb.get("native_peak_search_performed") or
                     rb.get("native_peak_grid_identity")==engine.grid_id["peak_rule_sha256"])
                and np.linalg.norm(m.G@x,np.inf)<=1e-10 and m.polar_frame_record(x)["frame_proper"]):
            return None
        q=m.q0+m.A@x
        if np.linalg.norm(q)>1e-10:
            return None
        if self.reference is None:
            self.reference=reference_amplitude_stiffness(engine.full)
        g=np.array([rb["dU_dqx_N"],rb["dU_dqy_N"]])
        bounds=strict_arc(g,self.reference,row["alpha_deg"],alpha,engine.tol)
        if not bounds["strict"]:
            return None
        return dict(state_sha256=state,control_signature=m.control_signature,
                    basis_signature=m.basis_signature,native_quadrature_identity=grid,
                    original_peak_grid_identity=rb.get("native_peak_grid_identity"),
                    harmonic_N=g.tolist(),reference_d2U_dq2_N_per_mm=self.reference.tolist(),
                    reference_tolerance_sqrt_Nmm=engine.tol,arc=bounds)

    def attempt(self,row,x,alpha):
        engine=self.engine
        cert=self.certificate(row,x,alpha)
        if cert is None:
            return None
        sig=cert["state_sha256"]
        loaded=self.cache is None or self.cache[0]!=sig
        if loaded:
            H,=native_hessian_many(engine.m,[x],cache=engine.cache,order=engine.order,
                    n_angle=engine.nangle,quadrature_config=engine.grid)
            self.remember(x,H)
        _,H,hsha=self.cache
        cert.update(native_hessian_sha256=hsha,hessian_loaded_by_native_reassembly=loaded,
                    alias_source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
        e,s=axes(alpha)
        ray=EqualitySystem(engine.m,np.vstack((engine.m.G,s@engine.m.A)))
        m=engine.m
        b=cert["arc"]
        # Agreement with the exact angle-specific implementation adds an
        # independent check on the reduced reference stiffness normalization.
        radial=ray.project(e@m.A)
        comp=float(radial@ray.tangent_solve(ray.reference,radial))
        if not np.isclose(comp,b["radial_compliance_mm_per_N"],rtol=1e-6,atol=0):
            raise ArithmeticError("Angle-dependent radial compliance disagrees with condensed reference")
        tol=engine.tol/np.sqrt(comp)
        if not b["radial_force_N"]>tol:
            return None
        fixed=copy.deepcopy(row["section_inertia"])
        free=stable_tangent(H,ray.rows,m.reference_hessian)
        try:
            free_mode={"lowest":float(lowest_mode(H,ray.rows,m.reference_hessian,False)[0])}
        except (ArithmeticError,RuntimeError,ValueError) as err:
            free_mode={"error":str(err)}
        fixed_mode=copy.deepcopy(row.get("native_lowest_reference_normalized",{}).get("fixed_C"))
        if fixed_mode is None:
            try:
                fixed_mode={"lowest":float(lowest_mode(H,engine.full.rows,m.reference_hessian,False)[0])}
            except (ArithmeticError,RuntimeError,ValueError) as err:
                fixed_mode={"error":str(err)}
        ctrl=dict(kind="orientation",alpha_deg=float(alpha),active_zero=True)
        rb=copy.deepcopy(row["native_readback"])
        c=float(e@(m.q0+m.A@x))
        dual=rb["projected_gradient_dual_norm"]
        rb.update(control_kind="orientation",control_alpha_deg=float(alpha),control_C_mm=c,
            control_S_mm=float(s@(m.q0+m.A@x)),radial_force_N=b["radial_force_N"],
            angular_reaction_N=b["angular_reaction_N"],torque_Nmm=2*c*b["angular_reaction_N"],
            torque_scope="fixed zero-amplitude endpoint",active_zero=True,orientation_dual_residual=dual,
            orientation_kkt_dual_residual=dual,radial_compliance_mm_per_N=comp,
            radial_force_tolerance_N=tol,complementarity_pass=True,ray_feasible=True,
            orientation_kkt_pass=True,strict_zero_control_recomputed=True)
        audit=dict(initial_native_energy_J=rb["U_J"],final_native_energy_J=rb["U_J"],
            initial_native_dual=dual,final_native_dual=dual,native_stationarity_pass=True,
            history=[],controls=ctrl,original_span_energy_acceptance=True,native_newton_directions=0,
            final_peak_search=rb.get("native_peak_search_performed",False),spatially_converged=False,
            critical_tangent_inertia=fixed,stable_computed_tangent=True,hessian_native_gauss_order=engine.order,
            hessian_native_n_angle=engine.nangle,hessian_quadrature_config=engine.grid,
            hessian_quadrature_identity=engine.grid_id["integration_sha256"],
            hessian_quadrature_role="same-field strict active fixed-q native tangent")
        p=dict(x=x,initial=x,rb=rb,audit=audit,H=H,distance_mm=0.)
        if not engine.stable(p):
            raise ArithmeticError("Reconstructed strict-angle record did not pass native acceptance")
        stage=dict(projected_rms_mm=0.,predictor_kind="same_native_strict_zero_state",
                   negative_mode_event=None,stable_candidates=1,multiple_distinct_stable_candidates=False,
                   tie_tolerance_J=engine.tie,distance_metric="identical coefficients",
                   selection="continuation of the strict boundary minimum along a certified closed angle interval",
                   section_inertia=fixed,ray_inertia=free,critical_space="strict_active_fixed_section",
                   lowest_reference_normalized=dict(fixed_C=fixed_mode,free_C_ray=free_mode),
                   strict_zero_alias=cert)
        return p,[p],stage

    def advance(self,previous_record,x,alpha):
        """Revoke the alias and run the usual native corrector at any weak/negative margin."""
        aliased=self.attempt(previous_record,x,alpha) if previous_record is not None else None
        if aliased is not None:
            return aliased
        result=self.engine.step(x,alpha)
        winner=result[0]
        if winner is not None and winner["rb"].get("active_zero") and winner.get("H") is not None:
            self.remember(winner["x"],winner["H"])
        return result
