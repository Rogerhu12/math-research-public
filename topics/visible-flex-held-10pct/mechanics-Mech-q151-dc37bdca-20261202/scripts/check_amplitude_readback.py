"""Short deterministic checks of the native-readback registration and phase KKT."""
import json
from types import SimpleNamespace

import numpy as np
from scipy.sparse import eye

from amplitude_readback import _Registration, _read_control


def close(x, target, tol=1e-10):
    if not np.isclose(x,target,atol=tol,rtol=1e-10):
        raise AssertionError(f"{x} differs from {target}")


def registration_cases():
    # With uniform mass on six axial unit vectors, E[bb^T] = I/3.
    b = np.vstack((np.eye(3),-np.eye(3)))
    rotation = np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
    mirror = np.diag([-1.,1.,1.])
    cases = {"identity":(b,0.),"rigid":(b@rotation+[7.,-2.,3.],0.),
             "scaled_rotated":(1.1*b@rotation+[7.,-2.,3.],.1),
             "reflection":(b@mirror,2/np.sqrt(3))}
    result = {}
    for label,(x,expected) in cases.items():
        fit = _Registration()
        fit.update(np.array([[500.,100.,-700.]]),np.array([[3e4,5e4,-1e5]]),np.zeros(1))
        for subset in (slice(0,2),slice(2,5),slice(5,6)):
            fit.update(b[subset],(x-b)[subset],np.ones(len(x[subset])))
        val = fit.result()
        close(val["B_registered_rms_mm"],expected,
              tol=max(1e-12,val["B_rms_roundoff_scale_mm"]) if expected==0 else 1e-10)
        close(val["B_alignment_rotation_det"],1.)
        close(val["B_registration_area_A_mm2"],6.)
        result[label] = val["B_registered_rms_mm"]
    return result


def kkt_cases():
    # Six frame rows, two physical Fourier rows, one internal tangent coordinate.
    # Scaled Fourier rows make the radial compliance four under the identity H0.
    m = SimpleNamespace(n=9,G=np.eye(9)[:6],A=2*np.eye(9)[6:8],q0=np.zeros(2),
                        reference_hessian=eye(9,format="csc"))
    angle = 30.
    theta = np.deg2rad(2*angle)
    e = np.array([np.cos(theta),np.sin(theta)])
    s = np.array([-e[1],e[0]])
    result = {}
    for label,active,amp,radial,tail in (("interior",False,.7,.31,.04),
                                        ("positive_boundary",True,0.,.125,0.),
                                        ("negative_boundary",True,0.,-.125,0.)):
        x = np.zeros(9)
        x[6:8] = .5*amp*e
        reaction = radial*e+.27*s
        g = reaction@m.A
        g[:6] = .5
        g[-1] = tail
        target = dict(alpha_deg=angle,kind="orientation",active_zero=active)
        obs = _read_control(m,x,g,np.r_[np.full(6,.5),reaction],tail,target,2e-5)
        dual = tail if active else np.hypot(tail,2*radial)
        projected_cone_dual = np.hypot(tail,2*min(0.,radial)) if active else dual
        close(obs["angular_reaction_N"],.27)
        close(obs["torque_Nmm"],2*amp*.27)
        close(obs["radial_force_N"],radial)
        close(obs["control_S_mm"],0.)
        close(obs["control_C_mm"],amp)
        close(obs["radial_compliance_mm_per_N"],4.)
        close(obs["radial_force_tolerance_N"],1e-5)
        close(obs["gauge_only_dual_residual"],np.sqrt((2*radial)**2+(2*.27)**2+tail**2))
        assert not obs["gauge_only_stationary_at_tolerance"]
        close(obs["orientation_dual_residual"],dual)
        close(obs["orientation_kkt_dual_residual"],projected_cone_dual)
        assert obs["orientation_kkt_pass"] == (label=="positive_boundary")
        assert obs["complementarity_pass"] == (label!="negative_boundary")
        result[label] = {"dual":obs["orientation_dual_residual"],
                         "cone_dual":obs["orientation_kkt_dual_residual"],
                         "gauge_only_dual":obs["gauge_only_dual_residual"],
                         "kkt_pass":obs["orientation_kkt_pass"]}
    m = SimpleNamespace(n=9,G=np.eye(9)[:6],A=np.eye(9)[6:8],
                        q0=np.zeros(2),reference_hessian=eye(9,format="lil"))
    m.reference_hessian[6,7] = m.reference_hessian[7,6] = .25
    m.reference_hessian=m.reference_hessian.tocsc()
    x = np.zeros(9); x[6]=1.
    g = np.zeros(9); g[6]=.4; g[7]=.3
    obs = _read_control(m,x,g,np.r_[np.zeros(6),.4,.3],0.,
                        dict(kind="orientation",alpha_deg=0.,active_zero=False),2e-5)
    close(obs["angular_reaction_N"],.3-.25*.4)
    close(obs["torque_Nmm"],.4)
    result["correlated_reference_ray_torque_Nmm"] = obs["torque_Nmm"]
    return result


if __name__=="__main__":
    print(json.dumps({"B_registered_rms":registration_cases(),"orientation_KKT":kkt_cases()},indent=2))
