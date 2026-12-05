"""Use the actual pole poses and marked-disk distances to bound all cross-cap pairs."""
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb,ctx

import r939_carry_two_substantially_different_spindle_curvatures_across_the_whole_middle_and_refit_the_true_surface_at_fixed_metric as caps


ctx.prec=180


def rational(q):
    return arb(q.numerator)/q.denominator


def exact(x):
    return rational(Fraction.from_float(float(x)))


def norm(v):
    return sum(x*x for x in v).sqrt()


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def cross(x,y):
    return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]


def vertical(orientation, rot):
    q=[exact(x) for x in orientation]
    length=norm(q)
    x,y,z,w=[v/length for v in q]
    n=[2*(x*z+y*w),2*(y*z-x*w),1-2*(x*x+y*y)]
    r=[exact(v) for v in rot]
    theta=norm(r)
    if all(float(v)==0. for v in rot):
        return n
    axis=[v/theta for v in r]
    c,s=theta.cos(),theta.sin()
    k=cross(axis,n)
    return [c*a+s*b+(1-c)*dot(axis,n)*j for a,b,j in zip(n,k,axis)]


def projected_length(zeta,B,length):
    half_pi=arb.pi()/2
    if zeta+ B*length<half_pi:
        return (zeta.cos()-(zeta+B*length).cos())/B
    if zeta<half_pi and zeta+B*length>half_pi:
        return length+(zeta.cos()-(half_pi-zeta))/B
    return length


def run(cfg,out):
    donor=caps.offsets.Donors(cfg)
    donor.flat=donor.verified
    with np.load("spindle/input/movie-0.npz") as z, np.load("spindle/new/family-0-controls.npz") as c:
        poles=[[exact(v) for v in z[f"C_{i}"][0]] for i in range(2)]
        body=c["coefficients"][:24].reshape(2,3,4)
        normals=[vertical(z[f"quat_{i}"][0], body[i,0,:3]) for i in range(2)]
    with np.load("before/offset-world-1/new-spindle-0.npz") as f:
        coef=f["coef"].copy()
    with open("cap-balls/summary.json") as f:
        disks=json.load(f)
    B=max(rational(Fraction(int(d["B"][0]),int(d["B"][1]))).upper() for pair in disks["disks"] for d in pair)
    L=rational(Fraction(*map(int,disks["retained_cut"])))*rational(Fraction(*map(int,disks["sphere_radius"])))
    aux=caps.cap_bound(donor,coef,cfg["h_targets"][0])
    S=exact(donor.cap.S)
    B0=[S*rational(Fraction(int(d["curvature_squared_upper_numerator"]),int(d["curvature_squared_upper_denominator"]))).sqrt() for d in aux]
    f=donor.initial
    xy=norm([exact(v) for v in f[:2]])
    rot=norm([exact(v) for v in f[2:5]])
    old=[a-b for a,b in zip(poles[1],poles[0])]
    ell=norm(old)
    e0=[v/ell for v in old]
    start=[abs(dot(n,e0)) for n in normals]
    if any(not 0<x<1 for x in start):
        raise ValueError("the initial normal lies too close to a polar angle boundary")
    angles=[x.acos() for x in start]
    end=exact(cfg["terminal_pole_gap"])
    join=exact(cfg["design_join_end"])
    stop=arb(27)/1000
    n=cfg["cross_early_cells"]
    if not stop<join:
        raise ValueError("the early interpolation range must contain all short chords")
    lev=end-ell
    # More precise than all-time tilt boxes: t²,4t²(1-t),16t²(1-t)².
    oldc=coef.reshape(3,2,2,2)
    tilt=[sum(factor*abs(exact(v)) for j,factor in enumerate([1,4,16]) for v in oldc[j,i,0]) for i in range(2)]
    report=dict(B=str(B),L=str(L),initial_distance=str(ell),initial_abs_normal_projection=[str(v) for v in start],
                initial_rotation_speed=str(rot),initial_transverse_speed=str(xy),early=[],cells=n)
    def save():
        (out/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
    save()
    lower=ell+stop*lev-2*L
    report["late_separation"]=str(lower)
    for j in range(n):
        t0=stop*j/n
        t1=stop*(j+1)/n
        h=t1/join
        q=h**3*(10-15*h+6*h*h)
        if not q<arb(1)/2:
            raise ValueError("the normalized pole-direction blend left its certified range")
        delta=t1*lev
        direction=(delta*xy/ell).atan()+(q/(1-q)).asin()
        extra=[t1*t1*tilt[i]*B0[i] for i in range(2)]
        z0=angles[0]+direction+extra[0]
        z1=angles[1]+direction+delta*rot+arb.pi()*q+extra[1]
        lengths=[projected_length(v,B,L) for v in (z0,z1)]
        d=ell+t0*lev-sum(lengths)
        lower=min(lower,d.lower())
        report["early"].append(dict(t_upper=str(t1),normal_angle_upper=[str(z0),str(z1)],separation=str(d)))
    report["separation_lower"]=str(lower)
    report["radius_0716_clear"]=bool(lower>arb(1432)/1000)
    save()
    print("TWO_ENTIRE_PITCHED_CAPS",json.dumps({k:v for k,v in report.items() if k!="early"}),flush=True)


if __name__=="__main__":
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
