"""Continuous birth and growth of oblique outer folds on the fixed R1594 annulus.

The precursor reduces curvature at one ray before opening either planar
interval. The outer folds grow with both intervals. Initial and intermediate
surfaces use one fixed intrinsic annular metric. All offsets belong to the
same instantaneous physical word. Existing broad-window return is only read.
"""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.integrate import quad, solve_ivp, cumulative_simpson
from scipy.optimize import brentq
from scipy.special import erf

OUT=Path("growing_glancing_native");OUT.mkdir(exist_ok=True)
p=1/np.hypot(1.,.6/2.0134);d0=.6/2.0134
a=1.25;b=2.9561;ri=a/p;ro=b/p;tau=1.174
T=2*np.pi*p;Q=T/4;ETA=.12
def ease(t):return t**3*(10-15*t+6*t*t)
def actual(alpha,lam,N):
    end=np.pi/2
    w0=ETA*(end-alpha)
    def g(phi):
        q=np.arccos(np.clip(abs(np.cos(phi)),0.,1.))
        return 1-lam+lam*ease(np.clip((q-alpha)/w0,0.,1.))
    A0=quad(lambda x:g(x)*np.sin(x),0.,end,points=[alpha,alpha+w0],epsabs=2e-13)[0]
    S=solve_ivp(lambda x,y:[y[1],g(x)-y[0]],(0.,2*np.pi),[A0,0.],method="DOP853",
                dense_output=True,rtol=3e-13,atol=3e-14,max_step=.01)
    assert S.success
    xi,wt=np.polynomial.legendre.leggauss(80)
    edges=np.unique([0.,alpha,alpha+w0,end])
    X=np.concatenate([(l+r+(r-l)*xi)/2 for l,r in zip(edges,edges[1:])])
    W=np.concatenate([(r-l)*wt/2 for l,r in zip(edges,edges[1:])])
    v,vp=S.sol(X)
    length=lambda c:4*np.sum(W*np.sqrt(1+c*c*(v*v+vp*vp))/(1+(c*v)**2))
    c=d0 if not lam else brentq(lambda c:length(c)-T,0.,5.,xtol=8e-15)
    sig=np.arctan2(np.sin(alpha),np.cos(alpha)*np.hypot(1,c*A0)) if alpha else 0.
    theta=np.arange(N+1)*T/N
    def ang(z):
        y,dy=S.sol(z)*c
        return (1+y*y)/np.sqrt(1+y*y+dy*dy)
    phi=solve_ivp(lambda x,y:[ang(y[0])],(0.,T),[0.],method="DOP853",
                  dense_output=True,rtol=3e-13,atol=3e-14,max_step=.03)
    assert phi.success
    psi=phi.sol(theta)[0];v,vd=S.sol(psi)*c
    ex=np.stack((np.cos(psi),np.sin(psi),0*psi),axis=1)
    ey=np.stack((-np.sin(psi),np.cos(psi),0*psi),axis=1);ez=np.array([0.,0.,1.])
    W=np.hypot(1.,v)
    u=(ex+v[:,None]*ez)/W[:,None]
    tv=(ey+vd[:,None]*ez)/W[:,None]-(v*vd/W**2)[:,None]*u
    tv/=np.linalg.norm(tv,axis=1)[:,None]
    no=np.cross(u,tv);k=c*g(psi)*(W**2/(W**2+vd**2))**1.5
    return theta,u,tv,no,k,sig,c,float(psi[-1]-2*np.pi)

def ruled(alpha,lam,frac,N,data):
    th,u,tv,no,k,sig,c,err=data
    inner=sig*frac
    if alpha:
        s=np.abs((th+Q)%(2*Q)-Q);sign=np.sign((th+Q)%(2*Q)-Q)
        impact=ri*np.sin(sig-inner);amp=impact/np.sin(sig);rate=impact/(Q-sig)
        width=min(.016,sig/8)
        tt=np.clip((s-sig)/width,0.,1.);sm=ease(tt);smp=30*tt*tt*(1-tt)**2/width
        h0=-amp*np.sin(s);h1=-impact+rate*(s-sig)
        hp=(1-sm)*(-amp*np.cos(s))+sm*rate+smp*(h1-h0)
        h=sign*((1-sm)*h0+sm*h1)
    else:
        h=hp=np.zeros_like(th);impact=0.
    off=cumulative_simpson(-h[:,None]*k[:,None]*no,x=th,axis=0,initial=0.)
    x=np.sqrt(ri**2-h*h);J=x+hp;x1=np.sqrt(ro**2-h*h)
    S=x[:,None]*u+h[:,None]*tv+off;B=x1[:,None]*u+h[:,None]*tv+off
    sout=sig-np.arcsin(impact/ro)
    cut=ro*np.cos(sout)
    # Material angle, followed on each of the two actual flat planes.
    def bend_surface(pos,R,xx):
        if alpha==0.:return pos.copy(),no.copy()
        angle=th+np.arcsin(h/R)
        dth=(angle+Q)%(2*Q)-Q
        side=(np.cos(2*np.pi*angle/T)>=0)
        ux=np.where(side[:,None],u[0],u[N//2])
        nx=np.where(side[:,None],no[0],no[N//2])
        t=np.where(abs(dth)<=sout,np.maximum(0.,R*np.cos(dth)-cut),0.)
        # Direct Gauss integration of the cylindrical displacement. Full negative
        # requested rate throughout the growing positive aperture.
        rule,weights=np.polynomial.legendre.leggauss(20)
        s=(rule[None,:]+1)*t[:,None]/2
        ang=-.85*(s-.11*np.sqrt(np.pi)*erf(s/.11)/2)
        dx=t*(np.sum(weights[None,:]*np.cos(ang),axis=1)/2-1)
        dz=t*np.sum(weights[None,:]*np.sin(ang),axis=1)/2
        end=-.85*(t-.11*np.sqrt(np.pi)*erf(t/.11)/2)
        fold_normals=np.where((t>0)[:,None],np.sin(end)[:,None]*ux+np.cos(end)[:,None]*nx,no)
        return pos+dx[:,None]*ux-dz[:,None]*nx,fold_normals
    Bfold,Nfold=bend_surface(B,ro,x1)
    # Inner rim remains outside either moving fold; finite rows report margin.
    ix=np.arange(0,N,max(1,N//400));X=S[ix];ns=no[ix]
    den=.5*np.sum((ns[:,None,:]-ns[None,:,:])**2,axis=2)
    vals=X@ns.T-np.sum(X*ns,axis=1)[None,:];mask=den>3e-7
    tips=np.linalg.norm(Bfold[0]-Bfold[N//2])/2
    ci=np.max(abs(k/J)) if np.min(J)>0 else 1e9
    normalerr=np.max(abs(np.linalg.norm(Nfold,axis=1)-1))
    return dict(alpha=alpha,precursor=lam,widthFraction=frac,N=N,c=c,clockClosure=err,
        normalClosure=float(np.linalg.norm(off[-1]-off[0])),glancingInner=2*inner/p,
        glancingOuter=2*sout/p,innerCushion=float(cut-ri),minRuling=float(J.min()),
        C=float(max(.85*(1-np.exp(-((ro-cut)/.11)**2)) if alpha else 0.,ci)),
        planePairs=int(mask.sum()),minRollingSample=float(np.min(vals[mask]/den[mask])),
        minRollingGap=float(np.min(vals-tau*den)),polesHalfChord=float(tips),
        matLower=float(abs(b-tips)),minFoldNz=float(Nfold[:,2].min()),normalUnitError=float(normalerr))

def recover():
    files=list(Path("earlier-hardware").rglob("complete.json"))
    if len(files)!=1:raise RuntimeError("expected one completed data file")
    old=json.loads(files[0].read_text())
    if len(old)!=180:raise RuntimeError("wrong old budget")
    rows=[]
    for a in old:
        rows.append([a["grid"],a["state"],a["width"],a["span"],a.get("C"),a["minRuling"],
                     a.get("minPairedRadius"),a.get("minTangentBallPlaneGap"),
                     a.get("tipStates",[{},{}])[0].get("materialLower")])
    print("OLD-HARDWARE-COMPLETE",json.dumps(rows,separators=(",",":")),flush=True)
    (OUT/"prior_hardware_scalar.json").write_text(json.dumps(rows))
def main():
    recover()
    rows=[]
    for N in (384,960):
        for end in (.84,.96,1.04):
            ages=[(0.,x) for x in (0.,.4,.8,1.)]+[(end*x,1.) for x in (.08,.20,.35,.55,.75,.90,1.)]
            for alpha,lam in ages:
                data=actual(alpha,lam,N)
                for frac in (.12,.29):
                    row=ruled(alpha,lam,frac,N,data)
                    rows.append(row)
                    with (OUT/"partial.jsonl").open("a") as stream:
                        stream.write(json.dumps(row)+"\n")
            endrows=[x for x in rows if x["N"]==N and x["alpha"]==end]
            print("GROWN-CONE-ENDS",json.dumps(endrows),flush=True)
    (OUT/"grown_complete.json").write_text(json.dumps(rows,indent=1))
    for N in (384,960):
        group=[x for x in rows if x["N"]==N]
        print("GROWN-CONE-RANGE",N,len(group),max(x["C"] for x in group),min(x["innerCushion"] for x in group),
              min(x["minRollingSample"] for x in group),flush=True)
if __name__=="__main__":main()
