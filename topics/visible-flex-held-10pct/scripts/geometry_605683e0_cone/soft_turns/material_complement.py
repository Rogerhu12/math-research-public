"""A positive material-angle control outside the R138 window fixes the true twofold support gap."""
import argparse
import json
import math
import subprocess
import sys
from pathlib import Path
from types import MethodType,SimpleNamespace

import numpy as np

import turn_profile
from exact_protected_inlet import adapter
from physical_gap_protected import get_cell,replace_cell,physical_gap_coordinate
from positive_joint import KIND
from protected_profile import ProtectedTurns
from regular_joint import solve_step
from solve import HERE,digest


def tent(theta,L,U,eta=.06,order=2):
    """Odd material-angle shift, smooth on the whole sector and zero in the protected arc."""
    u=np.asarray(theta,float);upper=u>L
    x=np.where(upper,2*L-u,u)/U
    right=x>.5
    s=np.minimum(x,1-x)
    v,p,d,dd=[np.zeros_like(x) for _ in range(4)]
    if not 0<eta<.25:raise ValueError("Invalid material transition width")
    def poly(z):
        if order!=2:
            if order not in (4,6,8):raise ValueError("Unspecified smoothstep polynomial")
            # S'_n(x)=C x^n(1-x)^n, with S(0)=0,S(1)=1; its primitive is anchored at zero.
            z=np.asarray(z);x=np.minimum(z,1-z);right=z>.5
            C=math.factorial(2*order+1)/math.factorial(order)**2
            value=np.zeros_like(x);integral=np.zeros_like(x)
            for j in range(order+1):
                n=order+j+1;coef=C*(-1)**j*math.comb(order,j)/n
                value+=coef*x**n;integral+=coef*x**(n+1)/(n+1)
            first=C*(x*(1-x))**order
            second=C*order*(x*(1-x))**(order-1)*(1-2*x)
            return (np.where(right,1-value,value),np.where(right,z-.5+integral,integral),
                    first,np.where(right,-second,second))
        return (z**3*(10-15*z+6*z*z), z**4*(2.5-3*z+z*z),
                30*z*z*(1-z)**2,60*z*(1-z)*(1-2*z))
    lo=(s>=0)&(s<eta)
    a,b,c,g=poly(s[lo]/eta)
    v[lo]=U*eta*b;p[lo]=a;d[lo]=c/(eta*U);dd[lo]=g/(eta*U)**2
    mid=(s>=eta)&(s<=.5-eta)
    v[mid]=U*(s[mid]-.5*eta);p[mid]=1.
    turn=(s>.5-eta)&(s<=.5)
    z=(s[turn]-.5+eta)/(2*eta)
    a,b,c,g=poly(z)
    v[turn]=U*(.5-1.5*eta+2*eta*(z-2*b));p[turn]=1-2*a
    d[turn]=-c/(eta*U);dd[turn]=-g/(2*(eta*U)**2)
    return np.where(upper,-v,v),np.where(right,-p,p),np.where(upper,-d,d),np.where(right,-dd,dd)


def compensate(c,target,eta=.06,target_lambda_derivative=None,target_primary_derivative=2.):
    L=c.halfperiod;U=L-c.halfwidth
    order=getattr(c,"material_tent_order",2)
    old=c._phase_fields
    breaks=U*np.array([0.,eta,.5-eta,.5,.5+eta,1.-eta,1.])
    grid=np.unique(np.r_[np.linspace(0,L,97),breaks,U-c.transition,U,L,getattr(c,"additional_gap_breaks",())])
    gx,gw=np.polynomial.legendre.leggauss(12)
    x=((grid[1:,None]+grid[:-1,None])+(grid[1:,None]-grid[:-1,None])*gx)/2
    q=((grid[1:,None]-grid[:-1,None])*gw/2).ravel()
    x=x.ravel();base=old(x);phi=base["phi"];psi=tent(x,L,U,eta,order)[0]
    c0=0.
    for i in range(16):
        f=phi+c0*psi;sn,co=np.sin(f),np.cos(f)
        residual=float(q@(sn-co)-target)
        J=float(q@((sn+co)*psi))
        if J<=.09:raise FloatingPointError("Nonpositive material-complement gap coordinate")
        if abs(residual)<2e-14:break
        c0-=residual/J
    else:raise FloatingPointError("Gap normalization failed at the actual material angle")
    control=(np.r_[float(target_primary_derivative),np.zeros(c._p-1)]-base["phi_p"]@(q*(sn+co)))/J
    def phase(t):
        p=old(t);v,dp,d2,d3=tent(t,L,U,eta,order)
        p["phi"]+=c0*v;p["phi_p"]+=control[:,None]*v
        p["kappa"]+=c0*dp;p["kappa_p"]+=control[:,None]*dp
        p["kappa_u"]+=c0*d2;p["kappa_uu"]+=c0*d3
        return p
    c._phase_fields=phase
    first_bound,_=c._bound_provider(c.original)
    k0lo,k0hi=1/c.original.rho_upper,1/c.original.rho_lower
    first_bound+=c.homotopy*(630/(256*c.transition))*max(abs(k0lo-c.k+c.beta),abs(k0hi-c.k+c.beta))
    first_bound+=abs(c0)*(math.factorial(2*order+1)/math.factorial(order)**2/4**order)/(eta*U)
    for N in (512,1024,2048,4096,8192,16384):
        kap=phase(np.arange(N)*c.period/N)["kappa"]
        slack=first_bound*c.period/(2*N)+1e-12
        lower=float(min(kap)-slack);upper=float(max(kap)+slack)
        if min(kap)<=1e-5:raise FloatingPointError("Measured material curve has lost convexity")
        if lower>1e-5:break
    else:raise FloatingPointError("Positive material curvature not resolved")
    c.curvature_lower_bound=lower;c.curvature_upper_bound=upper;c.rho_lower=1/upper;c.rho_upper=1/lower
    c.curvature_guard=dict(method="complete_material_tent_first_derivative",samples=N,first_derivative_bound=first_bound,
                           interpolation_slack=slack,lower=lower,upper=upper)
    c._integration_grid=np.unique(np.r_[c._integration_grid,breaks,2*L-breaks])
    inc=c._position_integral(c._integration_grid[:-1],c._integration_grid[1:])
    c._position_grid=np.vstack((np.zeros(c._p+1,dtype=complex),np.cumsum(inc,axis=0)))
    start=c._position_grid[-1]/np.expm1(1j*c.period);c.reflection_roundoff=float(max(abs(start.imag)))
    c._origin=start.real.astype(complex);c._cache_theta=None;c._cache_jets=None
    if target_lambda_derivative is not None:
        local,_,_,_,integral=c._window(x)
        base_lambda=c._omega(x)[:,0]+(local-integral)*c._beta_all[0]
        c.tent_lambda_derivative=float((target_lambda_derivative-q@((sn+co)*base_lambda))/J)
    c.tent_control=c0;c.tent_derivative=J;c.tent_residual=residual
    return c


def material_complement(obj):
    native=obj.initial.__func__;base=get_cell(native,"PlanarSupportCore");lam=base.flattening_settings["homotopy"]
    if lam==0:
        physical_gap_coordinate(obj)
        return
    def factory(q,corrections=(),base_mode=2):
        return compensate(base(q,corrections,base_mode),2*q)
    obj.initial=MethodType(replace_cell(native,"PlanarSupportCore",factory),obj)


def solve(a):
    raw=json.loads((a.restart/"summary.json").read_text())
    if not raw["solver_success"] or raw.get("physical_shoulder_kind")!=KIND or raw["physical_shoulder_sha256"]!=digest(HERE/"protected_profile.py"):
        raise ValueError("The real positive-turn shoulder and held core are required")
    turn_profile.Turns=ProtectedTurns
    controls=raw["turn_caps"];m=a.modes
    mu=min(1.,2*a.lam)
    o=SimpleNamespace(source=a.source,out=a.out,freeze=a.freeze,restart=a.restart,modes=m,q=raw["requested_q"],
                      cap_modes=max(24,2*m),radial=max(12,m),tol=a.tol,max_nodes=3600,turn_caps=controls,linear_peak=raw["peak"])
    base=adapter(a.lam,mu,controls,material_complement)
    def hook(obj):
        base(obj)
        previous=obj.physical_core_statistics
        def stats():
            d=previous();c=obj._core
            if abs(d["axis_support_gap"]-2*obj.support_amplitude)>2e-11:
                raise ValueError("Independent Cartesian core did not reproduce true support gap")
            d.update(material_complement_gauge=True,tent_control=float(getattr(c,"tent_control",0.)),
                     tent_gap_derivative=float(getattr(c,"tent_derivative",0.)),actual_primary_role="half true physical support gap",
                     physical_gap_control=2*obj.support_amplitude,tent_source_sha256=digest(__file__))
            return d
        obj.physical_core_statistics=stats
    solve_step(o,hook,design=a.freeze is None)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ["source","out"]:p.add_argument("--"+k,type=Path,required=True)
    for k in ["initial","restart","freeze"]:p.add_argument("--"+k,type=Path)
    p.add_argument("--lam",type=float);p.add_argument("--modes",type=int);p.add_argument("--tol",type=float,default=4e-6)
    a=p.parse_args()
    if a.restart:solve(a);return
    a.out.mkdir(parents=True,exist_ok=False);prior=a.initial;serial=0
    base=json.loads((prior/"summary.json").read_text());m=base["modes"]
    def tryit(lam,m,freeze=None,tol=4e-6):
        nonlocal serial
        serial+=1;out=a.out/f"step-{serial:03d}"
        cmd=[sys.executable,"-u",__file__,"--source",a.source,"--out",out,"--restart",prior,"--lam",str(lam),"--modes",str(m),"--tol",str(tol)]
        if freeze:cmd+=["--freeze",freeze]
        rc=subprocess.run(cmd).returncode
        if rc==22:raise RuntimeError("Actual material implementation exception")
        if rc or not (out/"accepted-ready").exists():return None
        r=json.loads((out/"summary.json").read_text())
        print(json.dumps(dict(event="physical_material_complement",step=serial,lam=lam,lift=r["true_inlet_lift"],gap=r["axis_support_gap"],
                              normalization=r["tent_control"],gain=r["tent_gap_derivative"],metric=r["audit"]["metric_l1"],
                              actual_peak=r["peak"],inlet_c2=r["measured_full_inlet_jet"],arc_error=r["core_arc_curvature_residual"])),flush=True)
        return out
    queue=[.025,.07,.14,.25,.4,.55,.7,.85,1.];last=0.
    while queue and serial<42:
        v=queue.pop(0);got=tryit(v,m)
        if got is None:
            if v-last<=.001:raise RuntimeError("Physical complement branch stopped at "+str(last))
            queue[:0]=[(last+v)/2,v]
        else:prior=got;last=v
    if last!=1:raise RuntimeError("Full material window not reached")
    freeze=prior
    for n in (m,m+2,m+4,m+8,m+12,24):
        got=tryit(1.,n,freeze,2e-7)
        if got is None:raise RuntimeError("Fixed full material window stopped during angular refinement")
        prior=got

if __name__=="__main__":
    try:main()
    except (AttributeError,KeyError,TypeError,ImportError,IndexError):
        import traceback
        traceback.print_exc();sys.exit(22)
