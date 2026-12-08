"""Screen the actual saved radial target in its genuine material disk.

This reads only the returned coefficients. It does not rerun a world field,
PDE, cone, material-chart inverse proof, or nearest-foot computation.
Exact binary spline coefficients are evaluated with directed Arb arithmetic.
A strict point violation excludes this fixed target at the specified radius,
not all targets and not a C0 approximate metric without an additional theorem.
"""
import bisect
import hashlib
import json
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from flint import arb,ctx


def exact(x):
    if isinstance(x,Fraction):return arb(x.numerator)/x.denominator
    if isinstance(x,(int,np.integer)):return arb(int(x))
    n,d=float(x).as_integer_ratio()
    return arb(n)/d


def low(x):
    return float(np.nextafter(float(x.lower()),-np.inf))


def high(x):
    return float(np.nextafter(float(x.upper()),np.inf))


def bounds(x):
    return [low(x),high(x)]


def interval(a,b):
    A=exact(a);B=exact(b)
    return (A+B)/2+arb(0,1)*(B-A)/2


def derivative(knots,coefficients,degree):
    result=[]
    for i in range(len(coefficients)-1):
        den=knots[i+degree+1]-knots[i+1]
        if den<=0:raise ArithmeticError("A true derivative denominator vanished")
        result.append(degree*(coefficients[i+1]-coefficients[i])/den)
    return knots[1:-1],result,degree-1


def de_boor(piece,x,midpoint):
    knots,coefficients,degree=piece
    span=min(len(coefficients)-1,max(degree,bisect.bisect_right(knots,midpoint)-1))
    d=[exact(coefficients[span-degree+j]) for j in range(degree+1)]
    for level in range(1,degree+1):
        for j in range(degree,level-1,-1):
            left=knots[j+span-degree]
            right=knots[j+span+1-level]
            if right<=left:raise ArithmeticError("A true de Boor denominator vanished")
            alpha=(x-exact(left))/exact(right-left)
            d[j]=(1-alpha)*d[j-1]+alpha*d[j]
    return d[degree]


class ActualRadialTarget:
    def __init__(self,parent):
        self.knots=np.asarray(parent["radial_log_density_knots"],float)
        self.coefficients=np.asarray(parent["radial_log_density_coefficients"],float)
        self.period=float(parent["period"])
        self.extension=float(parent["extension"])
        self.transition=float(parent["transition"])
        self.radius=float(parent["radius"])
        self.diameter=float(parent["diameter_bound"])
        if self.transition<=0 or self.period<=0 or self.radius<=0:raise ArithmeticError("Positive actual scales required")
        if len(self.knots)!=len(self.coefficients)+4:raise ArithmeticError("Wrong actual radial cubic")
        self.sigma=float(2*np.pi/self.period)
        self.spline=BSpline(self.knots,self.coefficients,3,extrapolate=False)
        k=[Fraction(float(v)) for v in self.knots]
        c=[Fraction(float(v)) for v in self.coefficients]
        self.pieces=[(k,c,3)]
        self.pieces.append(derivative(*self.pieces[-1]))
        self.pieces.append(derivative(*self.pieces[-1]))
        self.sigmas={"actual_binary_runtime":exact(self.sigma),
                     "exact_two_pi_over_saved_period":2*arb.pi()/exact(self.period)}

    def floating(self,s):
        s=np.asarray(s,float);rho=self.spline(s);rp=self.spline(s,nu=1);rpp=self.spline(s,nu=2)
        h=rho.copy();L=rp+s*rpp
        positive=s>0
        u=np.ones(s.shape)
        u[positive]=np.clip((-.5*np.log(s[positive])/self.sigma-self.extension)/self.transition,0.,1.)
        collar=u<=0
        h[collar]=-2*np.log(self.sigma)-np.log(s[collar]);L[collar]=0.
        active=(u>0)&(u<1)
        z=s[active];v=u[active];b=-2*np.log(self.sigma)-np.log(z)
        H=v**3*(10-15*v+6*v*v);Hu=30*v*v*(1-v)**2;Huu=60*v*(1-v)*(1-2*v)
        h[active]=b+H*(rho[active]-b)
        L[active]=H*(rp[active]+z*rpp[active])+Huu*(rho[active]-b)/(4*self.sigma**2*self.transition**2*z)-Hu*(rp[active]+1/z)/(self.sigma*self.transition)
        return h,-2*np.exp(-h)*L

    def directed(self,a,b,variant):
        a=Fraction(a);b=Fraction(b)
        if not 0<=a<=b<=1:raise ArithmeticError("Outside the complete material disk")
        midpoint=(a+b)/2;x=interval(a,b);sigma=self.sigmas[variant]
        ext=exact(self.extension);tr=exact(self.transition)
        rho,rp,rpp=[de_boor(piece,x,midpoint) for piece in self.pieces]
        # The pole and a whole neighborhood use the genuine smooth core.
        if b==0 or -exact(b).log()/(2*sigma)>=ext+tr:
            return rho,-2*(-rho).exp()*(rp+x*rpp)
        if a==0:raise ArithmeticError("Split the pole interval before taking a logarithm")
        if -exact(a).log()/(2*sigma)<=ext:
            return -2*sigma.log()-x.log(),arb(0)
        u=(-x.log()/(2*sigma)-ext)/tr
        # Clipping remains valid across either seam: both smoothstep
        # derivatives vanish at 0 and 1, including on the constant branches.
        lo=max(0.,low(u));hi=min(1.,high(u))
        if lo>hi:raise ArithmeticError("Inconsistent directed cutoff")
        v=interval(Fraction(lo),Fraction(hi))
        H=v**3*(10-15*v+6*v*v)
        Hu=30*v*v*(1-v)**2;Huu=60*v*(1-v)*(1-2*v)
        base=-2*sigma.log()-x.log();h=base+H*(rho-base)
        L=H*(rp+x*rpp)+Huu*(rho-base)/(4*sigma*sigma*tr*tr*x)-Hu*(rp+1/x)/(sigma*tr)
        return h,-2*(-h).exp()*L


def main():
    config_path,retained,out=map(Path,sys.argv[1:])
    cfg=json.loads(config_path.read_bytes());out.mkdir(parents=True,exist_ok=True)
    ctx.prec=int(cfg.get("precision_bits",192));started=time.perf_counter()
    parent_path=retained/cfg["parent_member"]
    with np.load(parent_path,allow_pickle=False) as parent:
        target=ActualRadialTarget(parent)
        identity=dict(joint_steps=int(parent["total_joint_steps"]),
                      material_steps=int(parent["total_material_only_steps"]),
                      chart_cells=int(parent["material_chart_cells"]),
                      coefficient_count=len(target.coefficients),
                      radius=target.radius,diameter_bound=target.diameter,
                      period=target.period,extension=target.extension,transition=target.transition)
    with parent_path.open("rb") as stream:parameter_sha=hashlib.file_digest(stream,"sha256").hexdigest()
    exact_input={**identity,"sigma_runtime_hex":target.sigma.hex(),
                 "knots_hex":[float(x).hex() for x in target.knots],
                 "coefficients_hex":[float(x).hex() for x in target.coefficients],
                 "parameter_sha256":parameter_sha}
    (out/"the-actual-radial-target-exact-binary-input.json").write_text(json.dumps(exact_input,indent=2)+"\n")
    joins=[math.exp(-2*target.sigma*(target.extension+q*target.transition)) for q in (0,1)]
    s=np.unique(np.r_[np.linspace(0,1,131073),np.geomspace(1e-14,1,32769),target.knots,joins])
    s=s[(s>=0)&(s<=1)]
    h,K=target.floating(s)
    if not np.isfinite(h).all() or not np.isfinite(K).all():raise ArithmeticError("Actual floating target is not finite")
    indices=np.unique(np.r_[0,np.argsort(K)[:6],np.argsort(K)[-6:],np.argsort(abs(K))[-6:]])
    exact_limit=1/exact(target.radius)**2
    point_records=[];strict=False
    for i in indices:
        point=Fraction(float(s[i]));row=dict(s_hex=float(s[i]).hex(),s=float(s[i]),sampled_K=float(K[i]),directed={})
        for variant in target.sigmas:
            H,V=target.directed(point,point,variant)
            margin=abs(V)*exact(target.radius)**2-1
            violates=bool(margin>0)
            row["directed"][variant]=dict(log_density=bounds(H),K=bounds(V),
                dimensionless_curvature_violation=bounds(margin),strictly_violates_specified_radius=violates)
            strict=strict or violates
        point_records.append(row)
    cover_report=None
    # A strict point is already a complete obstruction to this exact fixed
    # target and radius. Do not spend a full covering computation to reprove it.
    if not strict:
        cuts=sorted(set([Fraction(0),Fraction(1)]+[Fraction(float(v)) for v in target.knots if 0<v<1]+[Fraction(v) for v in joins if 0<v<1]))
        stack=[(a,b) for a,b in zip(cuts[:-1],cuts[1:])];passed=[];undecided=[];checks=0
        while stack:
            a,b=stack.pop();checks+=1;enclosures={}
            for variant in target.sigmas:
                try:H,V=target.directed(a,b,variant);enclosures[variant]=V
                except ArithmeticError:enclosures[variant]=None
            if all(v is not None and abs(v)<exact_limit for v in enclosures.values()):
                passed.append([str(a),str(b),{v:bounds(k) for v,k in enclosures.items()}]);continue
            if checks>=cfg["maximum_interval_checks"] or time.perf_counter()-started>cfg["interval_seconds"]:
                undecided.append([str(a),str(b)]);undecided.extend([[str(x),str(y)] for x,y in stack]);stack.clear();break
            m=(a+b)/2;stack.extend([(a,m),(m,b)])
        cover_report=dict(checks=checks,successful_intervals=len(passed),unresolved_intervals=len(undecided),
                          whole_radius_bound_proved=not undecided)
        (out/"whole-radial-target-curvature-cover.json").write_text(json.dumps(dict(report=cover_report,passed=passed,unresolved=undecided))+"\n")
    result=dict(status="completed",input_identity=identity,parameter_sha256=parameter_sha,
                sample_points=len(s),sampled_minimum_K=float(K.min()),sampled_maximum_K=float(K.max()),
                sampled_minimum_log_density=float(h.min()),sampled_maximum_log_density=float(h.max()),
                specified_radius_curvature_limit=bounds(exact_limit),precision_bits=ctx.prec,
                strict_fixed_target_at_specified_radius_obstruction_found=strict,
                witnesses=point_records,whole_cover=cover_report,
                world_field_PDE_cone_nearest_foot_or_old_inverse_computations_repeated=False,
                fixed_target_or_physical_coefficients_changed=False,
                C0_one_ppm_metric_lower_bound_claimed=False,completion_claimed=False,
                seconds=time.perf_counter()-started)
    (out/"summary.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_SAVED_RADIAL_TARGET_CURVATURE",json.dumps(result,allow_nan=False),flush=True)


if __name__=="__main__":main()
