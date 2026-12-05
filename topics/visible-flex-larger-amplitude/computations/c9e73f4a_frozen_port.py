"""Recover the entire fixed meridian and cap from saved design coefficients, without refitting an angular donor chart."""
import hashlib
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from c9e73f4a_true_volterra import Body,Waist,box
from c9e73f4a_conformal_exchange import transfer
from c9e73f4a_native_mixed_donor import basis
from c9e73f4a_volterra_free import Rolled

def fixed_world(source,shape,mixed,archive,ellipse=False,output=None):
    b=Body.__new__(Body);_,b.g=transfer(source,shape);b.w=Waist(b.g,ellipse)
    b.r0=b.w.r0;b.rho=b.g.rho;b.mark=.518405 if ellipse else b.g.material_pair()[0]
    with np.load(mixed,allow_pickle=False) as q:
        L=float(q['guide_L']);nr=int(q['nr']);nm=int(q['nm']);v=np.linspace(0,1,1001);E=CubicSpline(q['x'],np.log(q['E']),bc_type=((1,0.),(1,0.)))
        G=CubicSpline(q['x'],np.log(q['G']),bc_type=((1,2*L/b.rho),(1,0.)))
        B=basis(v,nr)[0];n=B.shape[1];hg=q['phase'][n*nm:n*(nm+1)]
    prim=CubicSpline(v,np.exp(E(v)/2)).antiderivative();s=prim(1)-prim(v);b.S=s[0]
    r=np.exp(G(v)/2)/(1+B@hg)
    if ellipse:r+=(b.r0-r[-1])*(1-box(s/b.S))
    b.spline=CubicSpline(s[::-1],r[::-1],bc_type=((1,0.),(1,-1.)))
    x=archive['metric_and_cap'];lo=.014;hi=b.S-.014;k=np.r_[[lo]*3,np.linspace(lo,hi,13),[hi]*3]
    R=BSpline(k,np.eye(len(k)-4)[:,3:-3],3);rc=.009*x[:9]
    def extra(s,i):return (R(np.clip(s,lo,hi),i)@rc)*((s>=lo)&(s<=hi))
    b.radial_extra=extra;b.fixed_free_knots=R.t;b.cap=Rolled(b.g.endcap,.5*x[9:])
    for order,key in [(0,'radius'),(2,'radial_second')]:
        y=b.radial(archive['radial_grid'],order)
        error=np.max(abs(y-archive[key]));tol=2e-13 if order==0 else 1e-9
        if not np.all(np.isfinite(y)) or not np.isfinite(error) or error>tol:raise ValueError(f'fixed reference mismatch at {key}: {error}')
        print(f'archived {key} maximum replay difference {error:.16g}',flush=True)
    cap=b.cap.base;arr=dict(radius_base_breaks=b.spline.x,radius_base_power=b.spline.c,
        radius_control_knots=R.t,radius_control_c=R.c@rc,radius_control_degree=3,
        S_r0_rho=np.array([b.S,b.r0,b.rho]),radius_gates=np.array([.02,.075,b.S-.055,b.S-.02,lo,hi]),
        waist_axis_radius=np.array([1.112609,.594204]) if ellipse else np.array([]),
        cap_base_rho_eta_ramp_curvature=np.array([cap.rho,cap.eta,cap.ramp,cap.c]),
        cap_control_knots=b.cap.B.t,cap_control_c=b.cap.B.c@b.cap.coef,cap_control_degree=3,
        waist_patch_width=6.3e-7,metric_and_cap=x,formula_version='60bb78e28892f52b8d27ec4182e2af07d0546dc5',
        input_sha256=np.array([hashlib.sha256(p.read_bytes()).hexdigest() for p in (source,shape,mixed)]))
    h=hashlib.sha256()
    for name in sorted(arr):
        a=np.asarray(arr[name]);h.update(name.encode()+a.dtype.str.encode()+str(a.shape).encode()+a.tobytes())
    if output is not None:np.savez_compressed(output,**arr)
    return b,h.hexdigest()
