"""A positive, complete, semigeodesic normal-area chart for the actual rim and long radial metric."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
from r940_solve_one_spherical_gauss_generating_function_for_the_entire_positive_chiral_disk import Chart,Rim,Reference,TAU,trigonometric

def step(z):
    z=np.clip(z,0,1);return z**3*(10+z*(-15+6*z))

def step1(z):
    z=np.clip(z,0,1);return 30*z*z*(1-z)**2

def primitive(z,e):
    # Integral of (1-S5(t))*t**e from 0 to z.
    z=np.clip(z,0,1)
    return z**(1+e)/(1+e)-10*z**(4+e)/(4+e)+15*z**(5+e)/(5+e)-6*z**(6+e)/(6+e)

class Positive(Chart):
    def __init__(self,ref,rim,r,ng,cfg):
        super().__init__(ref,rim,r,ng,cfg)
        A,B,G=rim.C;T=rim.end;n=2*(len(A)-1);m=np.arange(len(A))
        # Uniform-in-phi FFT interpolant of the true contact traces. Spectral
        # sup bounds control the interpolation, including between angular nodes.
        us=1+np.fft.irfft(1j*m*B*n,n=n)
        slope=2*np.sum(abs(m*G))
        b=max(1e-10,min(cfg["max_rim_fraction"],(.15*us.min()/max(1e-12,1.5*slope))**2/T))
        a=cfg["center_fraction"]
        x=np.clip(self.tau[:,0]/T,0,1);delta=np.maximum(0,T-self.tau[:,0])
        z=x/a;z1=(1-x)/b;w0=1-step(z);wb=1-step(z1);wm=1-w0-wb
        d0=-step1(z)/(a*T);db=step1(z1)/(b*T);dm=-d0-db
        i0=T*a*primitive(z,0);ib=T*b*(primitive(1,0)-primitive(z1,0))
        ig=(T*b)**1.5*(primitive(1,.5)-primitive(z1,.5))
        im=T*x-i0-ib
        I0=T*a*primitive(1,0);Ib=T*b*primitive(1,0);Ig=(T*b)**1.5*primitive(1,.5)
        Im=T-I0-Ib; center=np.zeros_like(A);center[0]=-rim.phase
        mid=(A-I0*center-Ib*B+1.5*Ig*G)/Im
        self.positive_meta=dict(center_fraction=a,rim_fraction=float(b),rim_slope_l1=float(slope),
                                angular_blend_interior_min=float(np.min(1+np.fft.irfft(1j*m*mid*n,n=n))),
                                angular_boundary_min=float(us.min()))
        self.base[:]=0.
        for m in range(len(A)):
            f=i0*center[m]+im*mid[m]+ib*B[m]-1.5*ig*G[m]
            ft=w0*center[m]+wm*mid[m]+wb*(B[m]-1.5*np.sqrt(delta)*G[m])
            ftt=d0*center[m]+dm*mid[m]+db*(B[m]-1.5*np.sqrt(delta)*G[m])+wb*.75*G[m]/np.sqrt(np.maximum(delta,1e-22))
            coeff=1 if m in (0,len(A)-1) else 2
            self.base+=coeff*trigonometric(m,1,f,ft,ftt,self.phi-rim.phi0)
        # The pole clock is fixed, and the regular free modes extend inward to the pole.
        # For the nonradial seed the C2 cutoff at x=0 contributes six powers of physical s beyond the tangent.
        return

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());base=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    p=next(base.rglob("actual-chiral-parabolic-port-for-the-positive-disk.npz"));pa=np.load(p)
    f=next(base.rglob("long-positive-chiral-reference-and-registered-parabolic-data.npz"));a=np.load(f)
    assert str(a["parent"])==hashlib.sha256(p.read_bytes()).hexdigest()
    # Restore the former actual failed result for independent assessment on these
    # genuine full-amplitude fields; its radial and interior coefficients are not silently relabeled.
    old=next(base.rglob("actual-positive-normal-generating-function-and-integrated-cap.npz"))
    old_state=np.load(old)["coefficients"]
    ref=Reference(float(a["meridional_k"]));rim=Rim(pa,cfg["terminal_Kprime"])
    def mesh(n,shift):return (1-np.cos(np.pi*(np.arange(n)+shift)/n))/2
    tr=Positive(ref,rim,mesh(cfg["work"][0],.5),cfg["work"][1],cfg)
    ck=Positive(ref,rim,mesh(cfg["check"][0],.323),cfg["check"][1],dict(cfg,shift=.317))
    x=np.zeros(tr.nf+tr.nm)
    if len(old_state)!=len(x):raise ValueError("parent coefficient count")
    chosen=None; price=[]
    for label,v in [("new_zero",x),("old_interior",old_state),("old_one_sixteenth",old_state/16)]:
        _,_,g=tr.evaluate(v,1,False);_,_,h=ck.evaluate(v,1,False)
        admissible=min(g["Umin"],h["Umin"])>cfg["Ufloor"] and min(g["tmin"],h["tmin"])>0 and max(g["tmax"],h["tmax"])<1.98
        price.append(dict(state=label,admissible=bool(admissible),work=g,check=h))
        if admissible and (chosen is None or g["merit"]+h["merit"]<chosen[0]):
            chosen=(g["merit"]+h["merit"],v.copy())
    if chosen is None:raise RuntimeError(json.dumps(price))
    x=chosen[1];trace=[];history=[x.copy()]
    for it in range(cfg["iterations"]):
        free=it>=cfg["freeze_first"];E,B,g=tr.evaluate(x,1.,True,free);_,_,cold=ck.evaluate(x,1.,False,free)
        scale=np.maximum(1e-5,np.linalg.norm(B,axis=0));D=B/scale
        # Ridge, and a smooth nonzero inward restoring force on genuinely extreme log-metric coefficients.
        H=D.T@D;H.flat[::len(scale)+1]+=cfg["damping"]
        rhs=-D.T@E
        if free:
            K=cfg["metric_penalty"]*np.ones(tr.nm)
            H[np.arange(tr.nf,len(scale)),np.arange(tr.nf,len(scale))]+=K/scale[tr.nf:]**2
            rhs[tr.nf:]-=K*x[tr.nf:]/scale[tr.nf:]
        dx=solve(H,rhs,assume_a="pos")/scale
        full=np.zeros_like(x);full[:len(dx)]=dx
        for h in range(19):
            trial=x+2.**(-h)*full;_,_,v=tr.evaluate(trial,1.,False,free)
            if v["Umin"]<cfg["Ufloor"] or v["tmin"]<=0 or v["tmax"]>=1.98:continue
            if v["merit"]>=g["merit"]:continue
            _,_,w=ck.evaluate(trial,1.,False,free)
            if w["Umin"]<cfg["Ufloor"] or w["tmin"]<=0 or w["tmax"]>=1.98 or max(v["eta"],w["eta"])>.95:continue
            if v["merit"]+w["merit"]>=g["merit"]+cold["merit"]:continue
            x=trial;history.append(x.copy());trace.append(dict(step=it,alpha=2.**(-h),work=v,check=w));break
        else:
            if it<cfg["freeze_first"]:continue
            break
    rr=np.unique(np.r_[mesh(119,.43),1.]);world=Positive(ref,rim,rr,196,dict(cfg,shift=.13))
    base_world,base_data=world.world(history[0]);final_world,final_data=world.world(x)
    rep=dict(parent=hashlib.sha256(old.read_bytes()).hexdigest(),positive=tr.positive_meta,starts=price,
        actual_steps=len(trace),last=trace[-1] if trace else None,base=base_world,final=final_world)
    np.savez_compressed(out/"actual-positive-angular-density-generating-function-and-whole-world.npz",coefficients=x,history=history,
        parent=rep["parent"],**final_data)
    (out/"whole-positive-gauss-world-and-all-accepted-controls.json").write_text(json.dumps(dict(rep,trace=trace),indent=2))
    print(json.dumps(rep),flush=True)
if __name__=="__main__":main()
