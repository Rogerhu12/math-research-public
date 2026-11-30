"""Check original fixed-gauge prefix F and J on the retained seventh slow36 design prefix."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

import numpy as np

from frequency_fixed import PORT_DIGESTS, SCRIPTS, digest, load, write
from mixed15_metric import model

sys.path.insert(0,str(SCRIPTS/"resume_20261128/analytic"))
import chord_fixed_support_actual_model as original


def errors(function, point, direction, prediction, steps):
    output=[]
    for h in steps:
        observed=(function(point+h*direction)-function(point-h*direction))/(2*h)
        relative=float(np.max(abs(observed-prediction)))/max(1.,float(np.max(abs(prediction))))
        output.append([h,relative])
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("archive","work","returned-port","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    args=parser.parse_args()
    source,upper=args.archive.resolve(),args.returned_port.resolve()
    m=len(load(upper)["modes"])
    if (m not in PORT_DIGESTS or digest(upper)!=PORT_DIGESTS[m]
            or digest(source/"run.json")!="646e3c7465df9548f24d4ead8d7de4847d57d13d9115b31dd66e4d67f6ef7990"):
        raise ValueError("Use G006 and the archived complete M48 or M64 port")
    rec=load(source/"run.json")
    with TemporaryDirectory() as tmp:
        inputs=Path(tmp)
        for name,archived in (("gauge-profile.json","gauge-profile.json"),("chart.json","resonant-reference-chart.json")):
            (inputs/name).symlink_to(source/archived)
        old=model(rec,inputs,source/"core.json",args.work.resolve(),source/"m24-linear-port.json")
    raw=source/rec["raw_return"]["file"]
    if digest(raw)!=rec["raw_return"]["sha256"]:
        raise ValueError("Original complete spline changed")
    with np.load(raw,allow_pickle=False) as z:
        x,y,p,scale=(z[k] for k in ("x","y","p","pscale"))
    old_in=old.initial(p).copy()
    old_coefficients=old._core.coefficients.copy()
    problem=dict(frozen_profile=rec["frozen_profile"],physical_tail_parameters=rec["physical_tail_parameters"],
        physical_tail_cut=rec["physical_tail_cut"],gauge_q=old.q,warp_reference_q=old.warp_q,
        frozen_literal_radial_chart=original.chart_record(old),
        bc_normalization=rec["gates"]["physical_bc_tol"]/rec["gates"]["bc_tol"],
        q_seed=old.seed_support_amplitude,bridge_sigma=old.bridge.sigma)
    new=original.construct(old,problem,upper,m,32*m)
    v=np.zeros(m)
    v[0]=np.log(old.support_amplitude/new.seed_support_amplitude)
    v[1:24]=p[1:]
    new_in=new.initial(v).copy()
    assert np.array_equal(new._core.coefficients[:24],old_coefficients) and np.all(new._core.coefficients[24:]==0)
    assert new.fixed and new.cfg==rec["frozen_profile"] and np.array_equal(scale,new.pscale[:23])
    s,ds=new.chart(x,v[0])
    old_s,old_ds=old.chart(x,p[0])
    assert np.array_equal(s,old_s) and np.array_equal(ds,old_ds)
    delta=new_in-original.embed(old_in,24,m)
    yup=original.embed(y,24,m)+original.lift_weight(new.flow(v[0]),s)[None,:]*delta[:,None]
    at=int(np.argmin(abs(s-.2745182403579014)))
    t=x[at:at+1]
    vals=yup[:,at:at+1].copy()
    F=new.fun(t,vals,v)
    J,P=new.fun_jac(t,vals,v)
    BC=new.bc(yup[:,0],yup[:,-1],v)
    A,B,C=new.bc_jac(yup[:,0],yup[:,-1],v)
    n=3*m+1
    assert F.shape==(n,1) and J.shape==(n,n,1) and P.shape==(n,m,1) and BC.shape==(n+m,)
    assert A.shape==(n+m,n) and B.shape==A.shape and C.shape==(n+m,m)
    assert all(np.isfinite(z).all() for z in (F,J,P,BC,A,B,C))
    d=np.zeros(n)
    d[0],d[1],d[m+4],d[2*m]=1.,-.02,.03,.002
    dv=np.zeros(m)
    dv[0],dv[1],dv[-1]=.2,.3,-10.
    state_fd=errors(lambda q:new.fun(t,q,v)[:,0],vals,d[:,None],J[:,:,0]@d,(1e-5,3e-6,1e-6))
    control_fd=errors(lambda q:new.fun(t,vals,q)[:,0],v,dv,P[:,:,0]@dv,(1e-5,3e-6))
    if min(z[1] for z in state_fd)>1e-6 or min(z[1] for z in control_fd)>1e-6:
        raise ArithmeticError("A fixed-metric directional derivative failed the finite-difference check")
    write(args.out,dict(M=m,n=n,p=m,bc=n+m,s=float(s[at]),fixed_delta=new.cfg["delta"],gauge_q=new.q,
          old_mesh=len(x),state_j_shape=list(J.shape),control_j_shape=list(P.shape),
          bc_j_shapes=[list(z.shape) for z in (A,B,C)],fd_state_dir=state_fd,fd_fixed_control_dir=control_fd,
          original_inlet_residual_linf=float(np.max(abs(BC[:n]))),projection_lift_linf=float(np.max(abs(delta))),
          input_run_sha256=digest(source/"run.json"),upper_port_sha256=digest(upper),
          original_design_is_true_DN=False,linear_terminal_used_only_for_BC_shape=True))


if __name__=="__main__":
    main()
