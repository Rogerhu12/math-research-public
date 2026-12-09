"""A new short high-q two-mode core in a high-excess outward annular lid.

The Arb part proves entire-profile reference geometry by a first-exit ODE
box and analytic monotone comparison, not by sampling. The numerical part
evaluates that same explicit C-infinity profile and its unmatched central
linear fields. Flat-tail kernel matching and a nonlinear bending remain open.
"""
import hashlib,json,math,sys,time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
from scipy.special import expit
from flint import arb,ctx

def ar(x):
    q=x if isinstance(x,F) else F(str(x))
    return arb(q.numerator)/q.denominator
def bd(x):return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]
def ub(x):return arb(x.abs_upper())
def require(v,label):
    if not v:raise ArithmeticError(label)
def step(t):
    a=np.asarray(t,dtype=float);out=np.zeros_like(a);out[a>=1]=1
    mask=(a>0)&(a<1)
    z=a[mask];out[mask]=expit(-1/z+1/(1-z))
    return out.item() if out.ndim==0 else out
def stepp(t):
    a=np.asarray(t,dtype=float);out=np.zeros_like(a);mask=(a>0)&(a<1)
    z=a[mask];s=step(z);out[mask]=s*(1-s)*(1/z**2+1/(1-z)**2)
    return out.item() if out.ndim==0 else out

def directed(cfg):
    ctx.prec=cfg["arb_precision_bits"]
    A=ar("7/5");aa=ar("18/5").sqrt();x0=ar(cfg["extension_half_width"])
    q0=ar(cfg["q_mid"]);qr=ar("1/50");qb=q0+arb(0,qr.abs_upper())
    X=arb(0,x0.abs_upper())
    rhs=2*aa*qb+X*X-A-qb*qb
    require(rhs.abs_upper()<ar("3/5").lower(),"Whole q derivative rectangle")
    require((ar("3/5")*x0).upper()<qr.lower(),"Strict first-exit q trap")
    ql=q0-qr;qh=q0+qr;r0=ar(cfg["r_mid"]);T=ar(cfg["core_half_width"])
    rlo=r0*(-qh*x0).exp();rhi=r0*(qh*x0).exp()
    core_left=(r0*(-qh*T).exp()).union(r0*(-ql*T).exp())
    core_right=(r0*(ql*T).exp()).union(r0*(qh*T).exp())
    p=ar(cfg["nu_peak"]);w0=p/(1-p*p).sqrt()
    logchange=(A+x0*x0)*x0/ql
    wlo=w0*(-logchange).exp();whi=w0*logchange.exp()
    nlo=wlo/(1+wlo*wlo).sqrt();nhi=whi/(1+whi*whi).sqrt()
    delta=arb(max((nlo-p).abs_upper(),(nhi-p).abs_upper()))
    core_curv=(A+x0*x0)/(ql*ql)*whi/(rlo*(1+wlo*wlo)*(1+wlo*wlo).sqrt())
    blend=ar(cfg["core_blend_width"])
    blend_curv=core_curv+5*delta/blend
    k=ar(cfg["meridian_curvature"]);eps=ar(cfg["ramp_width"])
    left=ar(cfg["rise_start"]);right=ar(cfg["fall_end"]);R=ar(cfg["outer_radius"])
    rise_end=left+p/k+eps;fall_start=right-p/k-eps;platform=fall_start-rise_end
    require((core_left-blend).lower()>rise_end.upper(),"Left blend lies in the plateau")
    require((core_right+blend).upper()<fall_start.lower(),"Right blend lies in the plateau")
    require((r0*(-ql*x0).exp()).upper()<(core_left-blend).lower(),"Left extension covers the blend")
    require((r0*(ql*x0).exp()).lower()>(core_right+blend).upper(),"Right extension covers the blend")
    require(nhi.upper()<1,"Every slope stays finite")
    require(blend_curv.upper()<k.lower(),"Blends obey the physical curvature cap")
    rho=ar(cfg["normal_radius"])
    require((rho*k).upper()<1,"Strict whole upper-graph normal pipe")
    h_upper=2*((1-(1-p*p).sqrt())/k+eps*w0)+platform*whi
    ell_lower=2*(p.asin()/k+eps)+platform*(1+wlo*wlo).sqrt()+(R-right)
    excess_lower=ell_lower-(R-left)
    eta=ar(cfg["shell_radial_rounding"]);H0=ar(cfg["shell_core_height"])
    top=(4*R*R+h_upper*h_upper).sqrt()
    shell=2*rho+(4*(R+eta)*(R+eta)+H0*H0).sqrt()
    cross=rho+((2*R+eta)*(2*R+eta)+(h_upper+rho+H0)*(h_upper+rho+H0)).sqrt()
    diameter=arb(max(top.upper(),shell.upper(),cross.upper()))
    require(h_upper.upper()<ar("113/50").lower(),"Entire lid height below 2.26")
    require(excess_lower.lower()>ar("169/100").upper(),"Entire lid excess above 1.69")
    require(diameter.upper()<ar("15/4").lower(),"Complete outward closure diameter below 3.75")
    require((rho-diameter/10).lower()>0,"Strict complete reference thickness margin")
    return dict(q_derivative_rectangle=bd(rhs),q_first_exit_bound=bd(ar("3/5")*x0),
      q_box=bd(qb),r_extension=bd(rlo.union(rhi)),core_left_radius=bd(core_left),
      core_right_radius=bd(core_right),w_extension=bd(wlo.union(whi)),
      nu_extension=bd(nlo.union(nhi)),core_meridian_curvature_upper=bd(core_curv)[1],
      blend_meridian_curvature_upper=bd(blend_curv)[1],
      entire_meridian_curvature_upper=bd(k)[1],entire_parallel_curvature_upper=bd(k)[1],
      whole_upper_normal_radius=cfg["normal_radius"],whole_upper_focal_product_upper=bd(rho*k)[1],
      rise_end=bd(rise_end),fall_start=bd(fall_start),platform_width=bd(platform),
      entire_height_upper=bd(h_upper)[1],entire_meridian_length_lower=bd(ell_lower)[0],
      entire_meridian_excess_lower=bd(excess_lower)[0],closed_top_top_diameter_upper=bd(top)[1],
      closed_shell_shell_diameter_upper=bd(shell)[1],closed_cross_diameter_upper=bd(cross)[1],
      complete_reference_diameter_upper=bd(diameter)[1],
      complete_reference_reach_over_diameter_lower=bd(rho/diameter)[0],
      complete_reference_reach_minus_tenth_diameter_lower=bd(rho-diameter/10)[0],
      arb_precision_bits=ctx.prec,whole_reference_only=True,
      actual_flat_tail_kernel_matching=False,actual_nonlinear_family=False)

class Profile:
    def __init__(self,cfg):
        self.cfg=cfg;self.a=math.sqrt(3.6);self.A=1.4
        self.p=float(F(cfg["nu_peak"]));self.w0=self.p/math.sqrt(1-self.p*self.p)
        self.k=float(F(cfg["meridian_curvature"]));self.eps=float(F(cfg["ramp_width"]))
        self.left=float(F(cfg["rise_start"]));self.right=float(F(cfg["fall_end"]))
        self.R=float(F(cfg["outer_radius"]));self.blend=float(F(cfg["core_blend_width"]))
        self.T=float(F(cfg["core_half_width"]));self.X=float(F(cfg["extension_half_width"]))
        self.r0=float(F(cfg["r_mid"]));self.q0=float(F(cfg["q_mid"]))
        def ode(x,y):
            r,q,w=y
            return [q*r,2*self.a*q+x*x-self.A-q*q,(x*x-self.A)*w/q]
        y0=[self.r0,self.q0,self.w0]
        self.neg=solve_ivp(ode,[0,-self.X],y0,rtol=2e-13,atol=2e-14,
                          max_step=self.X/128,method="DOP853",dense_output=True)
        self.pos=solve_ivp(ode,[0,self.X],y0,rtol=2e-13,atol=2e-14,
                          max_step=self.X/128,method="DOP853",dense_output=True)
        require(self.neg.success and self.pos.success,"Actual new core integration")
        self.rl=self.neg.sol(-self.T)[0];self.rr=self.pos.sol(self.T)[0]
        self.peakleft=self.left+self.p/self.k+self.eps
        self.peakright=self.right-self.p/self.k-self.eps
        self.primitive=solve_ivp(lambda t,y:[step(t)],[0,1],[0],rtol=2e-13,atol=2e-15,
                                max_step=1/512,method="DOP853",dense_output=True)
        self.breakpoints=sorted(set([0,self.left,self.left+self.eps,
          self.peakleft-self.eps,self.peakleft,self.rl-self.blend,self.rl,
          self.rr,self.rr+self.blend,self.peakright,self.peakright+self.eps,
          self.right-self.eps,self.right,self.R]))
    def core(self,r):
        sign=self.neg if r<=self.r0 else self.pos
        bracket=(-self.X,0) if r<=self.r0 else (0,self.X)
        x=brentq(lambda x:sign.sol(x)[0]-r,*bracket,xtol=5e-15,rtol=1e-14)
        rr,q,w=sign.sol(x);nu=w/math.hypot(1,w)
        nup=(x*x-self.A)*w/(q*q*rr*math.hypot(1,w)**3)
        return nu,nup,x,q,w
    def rise(self,r):
        s=r-self.left
        if s<=0:return 0.,0.
        if r>=self.peakleft:return self.p,0.
        if s<self.eps:
            t=s/self.eps
            return self.k*self.eps*self.primitive.sol(t)[0],self.k*step(t)
        if r<=self.peakleft-self.eps:
            return self.k*(s-self.eps/2),self.k
        t=(self.peakleft-r)/self.eps
        return self.p-self.k*self.eps*self.primitive.sol(t)[0],self.k*step(t)
    def at(self,r):
        if r<self.peakleft:return self.rise(r)
        if r>self.peakright:
            n,d=self.rise(self.left+self.right-r);return n,-d
        if r<self.rl-self.blend or r>self.rr+self.blend:return self.p,0.
        nu,der,_,_,_=self.core(r)
        if r<self.rl:
            t=(r-self.rl+self.blend)/self.blend;s=step(t);ds=stepp(t)/self.blend
            return self.p+s*(nu-self.p),s*der+ds*(nu-self.p)
        if r>self.rr:
            t=(r-self.rr)/self.blend;s=1-step(t);ds=-stepp(t)/self.blend
            return self.p+s*(nu-self.p),s*der+ds*(nu-self.p)
        return nu,der
    def integrand(self,r,arc=False):
        n,_=self.at(r)
        return (1 if arc else n)/math.sqrt(1-n*n)

def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=cfgpath.read_bytes();cfg=json.loads(raw)
    began=time.perf_counter();proof=directed(cfg)
    print("ACTUAL_HIGH_EXCESS_SHORT_CORE_DIRECTED",json.dumps(proof,allow_nan=False),flush=True)
    p=Profile(cfg);height=0.;length=0.;errors=[0.,0.]
    segment_height=[]
    for l,r in zip(p.breakpoints[:-1],p.breakpoints[1:]):
        h,eh=quad(lambda r:p.integrand(r),l,r,epsabs=2e-12,epsrel=2e-12,limit=200)
        ell,ee=quad(lambda r:p.integrand(r,True),l,r,epsabs=2e-12,epsrel=2e-12,limit=200)
        height+=h;length+=ell;errors[0]+=eh;errors[1]+=ee;segment_height.append(h)
    n=cfg["profile_points"];grid=np.unique(np.r_[np.linspace(0,p.R,n),p.breakpoints])
    vals=np.array([p.at(float(r)) for r in grid]);nu=vals[:,0];dn=vals[:,1]
    def height_rhs(r,y):return [-p.integrand(r)]
    hs=solve_ivp(height_rhs,[p.R,0],[0.],rtol=4e-12,atol=2e-13,
                 max_step=1/8192,method="DOP853",dense_output=True)
    require(hs.success,"Actual full height integration")
    z=hs.sol(grid)[0];w=-nu/np.sqrt(1-nu*nu)
    kp=np.divide(-nu,grid,out=np.zeros_like(grid),where=grid>0)
    km=-dn
    # True unmatched central Fourier fields, propagated only to positive-slope cuts.
    cutw=float(F(cfg["linear_positive_cut_slope"]))
    low=brentq(lambda r:p.at(r)[0]/math.sqrt(1-p.at(r)[0]**2)-cutw,
               p.left+1e-10,p.left+p.eps,xtol=2e-15)
    high=p.left+p.right-low
    fields={};summaries=[]
    def values(x,j):
        if j==2:f=math.exp(p.a*x-x*x);fx=(p.a-2*x)*f
        else:f=x*math.exp(p.a*x-1.5*x*x);fx=math.exp(p.a*x-1.5*x*x)*(1+p.a*x-3*x*x)
        core=p.neg.sol(x) if x<0 else p.pos.sol(x)
        return [f,fx/core[1]]
    for side,start,end,x in [("left",p.rl,low,-p.T),("right",p.rr,high,p.T)]:
        for j in (2,3):
            y0=values(x,j)
            def linear(r,y):
                n,np_=p.at(r);kappa=r*np_/(n*(1-n*n))
                return [y[1]/r,((1-kappa)*y[1]+j*j*kappa*y[0])/r]
            sol=solve_ivp(linear,[start,end],y0,method="DOP853",
                rtol=4e-11,atol=1e-12,max_step=abs(end-start)/1024,dense_output=True)
            require(sol.success,"Actual central linear propagation")
            rr=np.linspace(start,end,1025);ff=sol.sol(rr)
            fields[f"{side}_{j}_r"]=rr;fields[f"{side}_{j}_f_p"]=ff
            norms=np.hypot(ff[0],ff[1])
            summaries.append(dict(side=side,angular_frequency=j,cut_radius=end,
              actual_state_at_cut=sol.y[:,-1].tolist(),
              projective_line_at_cut=(sol.y[:,-1]/np.linalg.norm(sol.y[:,-1])).tolist(),
              max_f_p_norm=float(norms.max()),flat_kernel_match=False))
    state=out/"actual-high-excess-outward-lid-and-unmatched-linear-fields.npz"
    np.savez_compressed(state,r=grid,z=z,w=w,nu=nu,meridian_curvature=km,
                        parallel_curvature=kp,**fields)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),directed=proof,
      numerical=dict(height=height,meridian_length_between_flat_ports=length-p.left,
        meridian_excess=length-p.R,quadrature_error_estimates=errors,
        core_left_radius=p.rl,core_right_radius=p.rr,
        core_left_state=p.neg.sol(-p.T).tolist(),core_right_state=p.pos.sol(p.T).tolist(),
        sample_meridian_curvature_max=float(np.max(np.abs(km))),
        sample_parallel_curvature_max=float(np.max(np.abs(kp))),
        full_height_ode_agreement=abs(z[0]-height),
        positive_slope_linear_cut=cfg["linear_positive_cut_slope"],linear_fields=summaries),
      array_sha256=hashlib.sha256(state.read_bytes()).hexdigest(),
      array_bytes=state.stat().st_size,wall_seconds=time.perf_counter()-began,
      no_actual_nonlinear_deformation_or_macro_witness=True)
    target=out/"actual-high-excess-outward-lid-summary.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_HIGH_EXCESS_SHORT_CORE_NUMERICAL",json.dumps(report["numerical"],allow_nan=False),flush=True)
    print("ACTUAL_HIGH_EXCESS_SHORT_CORE_SUMMARY",json.dumps(dict(
      output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
      array_sha256=report["array_sha256"],array_bytes=report["array_bytes"],
      config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"]),allow_nan=False),flush=True)
if __name__=="__main__":main()
