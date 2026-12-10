"""Change the physical meridian while preserving its genuine m=2 first kernel.
Optimize the dimensionless curvature/diameter gate before any finite solve.
The unknown main time-independent axial shape is fixed by the selected word.
"""
import json,os
from functools import lru_cache
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import differential_evolution,least_squares,minimize
from mirror import Grid,geom,PI

M=2
Y=Poly([0,1]);ONE=Poly([1]);W=ONE-Y
def quotient(p,d):
    q,r=divmod(p,d)
    if np.max(abs(r.coef))>1e-6:raise ValueError("polynomial endpoint")
    return q
def word(params,count):
    a,b,c,H=params
    T=M*M-M*(M+1)*Y+Y*W*(a+b*(2*Y-1)+c*(8*Y**2-8*Y+1))
    B=quotient(M*M-W*(T+2*Y*T.deriv())-Y*T**2/(M*M),Y)
    Tbar=quotient(T+M,W);Db=quotient(B-(M*M-1),W)
    u=np.linspace(0,PI/2,count);x=np.sin(u);z=np.cos(u);y=x*x
    bmin=float(min(B(y)))
    if bmin<.03:raise ValueError("positive square root")
    d=np.sqrt(B(y)/(M*M*(M*M-1)))
    E=Tbar(y)/(M*M)+Db(y)/(M*M*(M*M-1)*(d+1/M))
    Ep=(Tbar.deriv()(y)/(M*M)+Db.deriv()(y)/(M*M*(M*M-1)*(d+1/M))-
        Db(y)*B.deriv()(y)/(2*(M*M*(M*M-1))**2*d*(d+1/M)**2))
    R=np.exp(cumulative_simpson(x*E*z,x=u,initial=0.))
    J=np.exp(cumulative_simpson(x*(Tbar(y)-(M*M-1)*E)*z,x=u,initial=0.))
    if not np.all(np.isfinite(R)) or max(R)>30 or min(R)<.03:raise ValueError("finite radius")
    h=x*(-1+(1-y)*E)
    hp=-1+(1-3*y)*E+2*y*(1-y)*Ep
    r=R*z;Z=H*x;ru=R*h;zu=H*z
    v=np.hypot(ru,zu)
    km=-H*R*(x*h+(1-y)*(x*E*h+hp))/v**3;kl=H/(R*v)
    support=H*R*(1-y*(1-y)*E)/v
    if min(support)<.08:raise ValueError("positive support")
    C=float(max(max(abs(km)),max(abs(kl))));D=2*float(max(np.hypot(r,Z)))
    psi=R*J*z**M*(1-y+y*(M*M-T(y))/(M*M))
    curves=tuple(CubicSpline(u,p,bc_type=((1,l),(1,j))) for p,l,j in
                 ((r,ru[0],ru[-1]),(Z,zu[0],zu[-1]),(psi,0.,0.)))
    meta=dict(coeff=list(params[:3]),H=H,C=C,D=D,CD=C*D,P=float(min(support)),B=bmin,
              maxPhi=float(max(abs(psi))))
    return curves,meta
def energy(params):
    try:curves,meta=word(params,301)
    except (FloatingPointError,ValueError):return 1e3
    return meta["CD"]+.02/meta["B"]+.005*meta["maxPhi"]
def moment(params,deg):
    curves,meta=word(params,2001)
    g=Grid(curves,49,19,4,deg,.49)
    w=g.second()
    E=(g.linear(g.fields(0.,w))+g.quad(g.h,g.h))/g.weight
    return dict(meta,cubic=g.cubic(w),second=float(np.max(abs(E))),
                first=float(np.max(abs(g.linh/g.weight))))
def main():
    name=os.environ["SCIENCE_INPUT"]
    seed={"seed-17":17,"seed-41":41,"seed-73":73}[name]
    bounds=[(-60,60),(-50,50),(-35,35),(.55,7.)]
    opt=differential_evolution(energy,bounds,seed=seed,popsize=8,maxiter=16,
            tol=.0005,polish=False,updating="immediate")
    fine=minimize(energy,opt.x,method="Nelder-Mead",
                  options=dict(maxfev=240,xatol=.0002,fatol=.0002))
    p=np.array(fine.x if fine.fun<opt.fun else opt.x)
    curves,base=word(p,12001)
    ans=dict(initial=base,seed=seed,evaluations=[int(opt.nfev),int(fine.nfev)],candidates=[],stages=[])
    def save():Path("changed-return.json").write_text(json.dumps(ans,allow_nan=False)+"\n")
    print("CHANGED_GEOMETRY",json.dumps(base),flush=True);save()
    if base["CD"]>=9.95:
        ans["guard"]="sampled initial CD at or above 9.95";save();return
    choices=[]
    for fac in np.linspace(.72,1.35,8):
        trial=p.copy();trial[3]*=fac
        q=moment(trial,10);ans["candidates"].append(q)
        if q["CD"]<9.95:choices.append((abs(q["cubic"]),trial,q))
    if not choices:ans["guard"]="all eight nearby physical heights failed";save();return
    _,p,selected=min(choices,key=lambda q:q[0])
    # Four fixed-width small radial shape adjustments preserve the full kernel.
    # Treat the geometry gate as an explicit residual in this co-design step.
    def residual(v):
        pr=p.copy();pr[:]=v
        try:q=moment(pr,9)
        except (FloatingPointError,ValueError):return np.array([1e3]*7)
        return np.r_[q["cubic"],max(0.,q["CD"]-9.6),min(0.,q["P"]-.15),
                     .0001*(v-p)]
    fit=least_squares(residual,p,bounds=(p-[2.,2.,2.,.2],p+[2.,2.,2.,.2]),
                     max_nfev=24,gtol=1e-9,ftol=1e-9,xtol=1e-9)
    q=moment(fit.x,16);ans["adjusted"]=q
    if q["CD"]<9.95 and abs(q["cubic"])<abs(selected["cubic"]):p=fit.x;selected=q
    ans["selected"]=selected
    curves,_=word(p,16385)
    train=Grid(curves,71,31,10,15,.5)
    held=[Grid(curves,91,43,10,15,.19),Grid(curves,109,57,10,15,.87)]
    prev=np.zeros(len(train.ids));second=train.second();old=0.
    for t in (.001,.01,.04,.10,.22,.40,.65):
        init=prev+(t*t-old*old)*second
        fit=least_squares(lambda z:train.rows(t,z),init,jac=lambda z:train.jac(t,z),
                   max_nfev=28,ftol=2e-11,gtol=2e-11,xtol=2e-11)
        prev=fit.x;old=t
        row=dict(t=t,nfev=int(fit.nfev),held=[g.audit(t,prev) for g in held],coeff=prev.tolist())
        ans["stages"].append(row);save()
        print("CHANGED_STAGE",name,t,row["held"],flush=True)
if __name__=="__main__":main()
