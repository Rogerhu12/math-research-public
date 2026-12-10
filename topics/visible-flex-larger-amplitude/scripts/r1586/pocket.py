"""Move an actual near-pole Cauchy line by changing a bounded-slope physical
annulus, preserve the complete primary mode, and measure the sixth return.
"""
import json,os
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import brentq
from cap import ivp,ease,BE

U=.43
ETA=.018
SPEC={"a":(.46,.65,2.2),"b":(.60,.85,2.4),"c":(.72,1.05,2.4)}

def pocket(y,b,up,down):
    t=np.clip(y/up,0.,1.);v=np.clip((y-up)/down,0.,1.)
    p=1+b*(ease(t)-ease(v))
    dp=b*(6*t*(1-t)/up-6*v*(1-v)/down)
    return p,dp

def line(j,frac,b,up,down):
    end=up+down;xl=np.sqrt(1-(frac*np.exp(-end))**2)
    fy=-j/xl+(1-xl**2)/(xl*(xl+1/j))
    def rhs(y,Y):
        x2=1-frac*frac*np.exp(-2*y)
        p,dp=pocket(y,b,up,down);mu=1/x2-dp/p
        return [Y[1],(mu-1)*Y[1]+j*j*mu*Y[0]]
    right=ivp(rhs,(end,up),[1.,fy])
    left=ivp(rhs,(up,0.),right(up))
    f,fy=left(0.);xp=np.sqrt(1-frac*frac)
    v=(fy+j*j*f)/((j*j-1)*xp)
    return np.array([v,fy+xp*v]),(left,right)

def core(J,n=0):
    bounds=[0.,BE,BE+ETA,BE+U,BE+U+ETA]
    y0=[1.,0.,1.,0.,1.,0.]
    data=[]
    for seg,(lo,hi) in enumerate(zip(bounds,bounds[1:])):
        def Q(x):
            v=(x-lo)/(hi-lo)
            if seg==0:return 0*v
            if seg==1:return ease(v)
            if seg==2:return 1+0*v
            return 1-(1+J)*ease(v)
        def rhs(x,Y):return [Y[1],Q(x)*Y[0],Y[3],-3*Q(x)*Y[2],Y[5],-35*Q(x)*Y[4]]
        sol=ivp(rhs,(lo,hi),y0);y0=sol(hi)
        if n:
            xx=np.linspace(lo,hi,n+1)
            data.append((xx,*sol(xx),Q(xx)))
    return y0,data

def ext(J,v0):
    r,rp,a,ap,h,hp=v0
    x=-rp/(r*np.sqrt(J))
    if not -1<x<0:raise ValueError("invalid exterior latitude")
    H=1/(np.sqrt(J)*(1-x*x));R=r/np.sqrt(1-x*x);C=BE+U+ETA-H*x
    return x,H,R,C

def transport(j,diff,v):
    cs=np.cosh(j*diff);sn=np.sinh(j*diff)
    return np.array([cs*v[0]+sn*v[1]/j,j*sn*v[0]+cs*v[1]])

def mismatch(j,J,v,frac):
    state,_=core(J)
    r,rp,a,ap,h,hp=state
    x,H,R,C=ext(J,state);xp=np.sqrt(1-frac**2)
    exitpair=transport(j,np.arctanh(x)-np.arctanh(xp),v)
    am,dm=(a,ap) if j==2 else (h,hp)
    Ue=am/r;Ve=H*(1-x*x)*(dm-rp*Ue)/r
    return float((Ue*exitpair[1]-Ve*exitpair[0])/(np.linalg.norm(exitpair)*np.hypot(Ue,Ve)))

def input_for(b,tag,n):
    frac,up,down=SPEC[tag]
    p2,d2=line(2,frac,b,up,down)
    p6,d6=line(6,frac,b,up,down)
    J0=((np.tanh(U)+np.sqrt(3)*np.tan(np.sqrt(3)*U))/2)**2
    grid=np.unique(np.r_[np.linspace(.40,2.3,19)*J0,J0])
    probes=[]
    for a in grid:
        try:probes.append((a,mismatch(2,a,p2,frac)))
        except ValueError:pass
    roots=[]
    for (a,fa),(bb,fb) in zip(probes,probes[1:]):
        if fa*fb<0:roots.append(brentq(lambda z:mismatch(2,z,p2,frac),a,bb,xtol=4e-13))
    if not roots:raise ValueError("primary line has no admissible bracket")
    J=min(roots,key=lambda j:abs(j-J0));state,inners=core(J,n)
    x,H,R,C=ext(J,state);xp=np.sqrt(1-frac*frac)
    y=np.linspace(0.,up+down,2*n+1);xx=np.sqrt(1-frac**2*np.exp(-2*y))
    r=R*frac*np.exp(-y);p,dp=pocket(y,b,up,down)
    slope=-H*r*p/(R**2*xx);mu=1/xx**2-dp/p
    z=C+H*xp+cumulative_simpson(-r*slope,x=y,initial=0.)
    newC=z[-1]-H*xx[-1]
    k=1.7
    coord=np.linspace(x,xp,n);r0=R*np.sqrt(1-coord**2);z0=(C+H*coord)/k
    D=2*max(max(np.hypot(r,z/k)),max(np.hypot(r0,z0)),(newC+H)/k)
    v=slope/k
    K=max(np.max(abs(v*mu)/(r*(1+v*v)**1.5)),np.max(abs(v)/(r*np.sqrt(1+v*v))),
          R/(H/k)**2,H/k/R**2)
    for zi,ri,rp,a,ap,h,hp,q in inners:
        vel=np.hypot(1,k*rp)
        D=max(D,2*max(np.hypot(ri,zi/k)))
        K=max(K,max(abs(k*k*q*ri)/vel**3),max(1/(ri*vel)))
    return dict(beta=b,J=J,m2=mismatch(2,J,p2,frac),m6=mismatch(6,J,p6,frac),
                x=x,H=H,R=R,C=C,newC=newC,d=D,cd=D*K,innerR=r[-1],
                line2=p2.tolist(),line6=p6.tolist())

def main():
    tag=os.environ["SCIENCE_INPUT"];rows=[]
    for b in (0.,.4,.8,1.2,1.6,2.,2.4,2.8,3.4,4.,5.):
        try:r=input_for(b,tag,260)
        except ValueError as err:r=dict(beta=b,guard=str(err))
        rows.append(r);print("POCKET_PHYSICAL",tag,json.dumps(r),flush=True)
        Path("pocket.json").write_text(json.dumps(rows,allow_nan=False)+"\n")
if __name__=="__main__":main()
