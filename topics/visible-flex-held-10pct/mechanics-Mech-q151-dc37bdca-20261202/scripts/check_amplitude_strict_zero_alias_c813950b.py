"""Check strict zero-amplitude continuation, native ray inertia, and hash custody."""
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from scipy import sparse

import amplitude_strict_zero_alias_c813950b as alias
from amplitude_native_cycle_c813950b import NativeCycle,axes
from amplitude_orientation import EqualitySystem
from amplitude_stability import stable_tangent


class Toy:
    n=10
    G=np.eye(10)[:6]
    A=np.eye(10)[6:8]
    constraints=np.vstack((G,A))
    reference_hessian=sparse.diags([1]*6+[4,1,1,1],format="csc")
    q0=np.array([1.,0.])
    basis_signature="manufactured-10"
    control_signature="manufactured-two"
    size="H150"
    h_mm=.6
    def polar_frame_record(self,x):
        return {"frame_proper":True}


def main():
    m=Toy()
    full=EqualitySystem(m,m.constraints)
    K0=alias.reference_amplitude_stiffness(full)
    np.testing.assert_allclose(K0,np.diag([4.,1.]),atol=1e-13)
    g=np.array([-1.,0.])
    assert alias.strict_arc(g,K0,55,90,2e-5)["strict"]
    assert alias.strict_arc(g,K0,90,55,2e-5)["strict"]
    # Endpoints are positive around u=0 and 360 degrees. The middle crosses negative force.
    assert not alias.strict_arc(-g,K0,3,177,2e-5)["strict"]
    assert not alias.strict_arc(g,K0,50,44,2e-5)["strict"]
    assert not alias.strict_arc(g,K0,55,45,2e-5)["strict"]
    assert not alias.strict_arc(1e-6*g,K0,55,90,2e-5)["strict"]
    x=np.zeros(m.n)
    x[6:8]=-m.q0
    sig=alias.npy_hash(x)
    before=60.
    H=sparse.diags([1]*6+[-2.,1.,1.,1.],format="csc")
    fixed=stable_tangent(H,full.rows,m.reference_hessian)
    _,s=axes(before)
    old_ray=stable_tangent(H,np.vstack((m.G,s@m.A)),m.reference_hessian)
    assert old_ray["negative"]==0 and fixed["positive"]==2
    rb=dict(control_C_mm=0.,control_S_mm=0.,control_alpha_deg=before,active_zero=True,control_kind="orientation",
            U_J=.123,Um_J=.001,Ub_J=.122,torque_Nmm=0.,radial_force_N=.5,native_peak_search_performed=True,
            native_peak_grid_identity="peak",native_quadrature_identity="mesh",state_sha256=sig,min_area_ratio=.99,
            dU_dqx_N=-1.,dU_dqy_N=0.,projected_gradient_dual_norm=1e-6,orientation_kkt_pass=True,
            orientation_kkt_dual_residual=1e-6,mid_peak_pct=.043)
    audit=dict(controls=dict(kind="orientation",active_zero=True,alpha_deg=before),state_sha256=sig,
               native_stationarity_pass=True,stable_computed_tangent=True,critical_tangent_inertia=fixed,
               hessian_quadrature_identity="mesh")
    row=dict(native_readback=rb,native_polish=audit,section_inertia=fixed,accepted_step=True,
             active_zero=True,state={"sha256":sig},alpha_deg=before,frame="polar_caps",
             basis_signature=m.basis_signature,control_signature=m.control_signature,size=m.size,h_mm=m.h_mm)
    engine=SimpleNamespace(m=m,full=full,tol=2e-5,tie=1e-12,peak_search=True,cache=None,
                           order=4,nangle=256,grid={},grid_id=dict(integration_sha256="mesh",peak_rule_sha256="peak"))
    def stable(p):
        return NativeCycle.stable(engine,p)
    engine.stable=stable
    engine.feasible_stationary=lambda p:NativeCycle.feasible_stationary(engine,p)
    engine.step=lambda x,a:(None,[],{"fallback_alpha":a})
    choices=alias.StrictZeroSteps(engine)
    with patch.object(alias,"native_hessian_many",return_value=[H]) as assemble:
        p,_,stage=choices.advance(row,x,80.)
        assert assemble.call_count==1
        assert alias.npy_hash(p["x"])==sig and p["rb"]["U_J"]==.123 and p["rb"]["mid_peak_pct"]==.043
        assert stage["ray_inertia"]["negative"]==1 and stage["section_inertia"]["negative"]==0
        assert stage["strict_zero_alias"]["hessian_loaded_by_native_reassembly"]
        assert p["audit"]["controls"]["alpha_deg"]==80. and p["audit"]["controls"]["active_zero"]
        np.testing.assert_allclose(p["rb"]["radial_force_N"],-np.cos(np.deg2rad(160.)))
        np.testing.assert_allclose(p["rb"]["torque_Nmm"],0.,atol=1e-15)
        choices.advance(row,x,85.)
        assert assemble.call_count==1
        assert choices.advance(row,x,45.)[2]=={"fallback_alpha":45.}
        assert choices.advance(row,x,30.)[2]=={"fallback_alpha":30.}
        assert choices.advance(dict(row,accepted_step=False),x,80.)[2]=={"fallback_alpha":80.}
        bad=x.copy();bad[-1]=1e-13
        try:
            choices.advance(row,bad,80.)
        except ValueError:
            pass
        else:
            raise AssertionError("Changed coefficients accepted")
        assert assemble.call_count==1
    assert rb["control_alpha_deg"]==before and audit["controls"]["alpha_deg"]==before
    print("PASS strict-zero arc, weak/negative fallback, native ray inertia change, exact field hash and one-assembly cache")


if __name__=="__main__":
    main()
