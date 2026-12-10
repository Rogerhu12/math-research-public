"""Bound directional centroid travel using the same generator across each cone.

The signed-moment dual is pointwise in radius and permits all entrance speeds
below their prior comparison bound. Assumes the inner-circle rulings cover
the chosen cone. Values are numerical screening results for the nominal metric.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp, quad
import free_cartesian_polar_disk as w

OUT=Path("cone_dual_native");OUT.mkdir(exist_ok=True)


def cone_ceiling(k, speed, scale, slopes):
    # For y in [0,1], f(y)=sqrt(y(1-k^2+k^2 y)).
    # max(f-b*y) is attained at 1 if b<=f'(1), else at its unique tangent.
    v=min(1.,max(-1.,float(speed)))
    a=k*k
    residual=np.maximum(0.,slopes-1)
    positive=np.where(slopes<=(1+a)/2,1-slopes,
                      (1-a)/(2*(slopes+np.sqrt(np.maximum(0.,slopes**2-a)))))
    residual=scale*np.maximum(residual,positive)
    # Exact sup of b*u+residual*sqrt(1-u^2) on [-1,v].
    length=np.hypot(slopes,residual)
    best_v=np.minimum(v,slopes/length)
    value=slopes*best_v+residual*np.sqrt(np.maximum(0.,1-best_v**2))
    return min(1.,float(np.min(value)))


def calc(mode,denom,tol,sub,caprate,nslope):
    C=10/denom;g=.6
    peak=C if not caprate else caprate
    slope=(peak+g*g/peak)/2
    x0=1e-7
    # physical radius, proper length, directional travel, mean directional speed, reference height
    y=np.array([x0,x0,.5*slope*x0*x0,slope*x0,.5*g*x0*x0])
    rows=[]
    slopes=np.linspace(.5,3.,nslope)
    for sec,l,h in ((0,x0,.75),(1,.75,1.25),(2,1.25,w.R2-.25),(3,w.R2-.25,w.R2+.25),
                    (4,w.R2+.25,w.R3),(5,0.,1.)):
        knots=l+(h-l)*(np.array([0,.09,.91,1.]) if sec in (1,3,5) else np.array([0.,1.]))
        ceiling=caprate if sec==0 and caprate else C
        def rhs(x,y):
            r,ss,z,u,z0=y
            if sec==0:
                p=1/np.hypot(1.,g*x);nu=g*x*p;km=g*p**3;sp=1/p
            else:p,nu,km,sp=w.geo(sec,x)
            K=km*nu/r;normal=np.sqrt(max(0,1-u*u))
            acc=ceiling*normal-abs(p*u/r-K*normal/ceiling)
            if (sec==2 and mode in ("first","both")) or (sec==4 and mode in ("second","both")):
                k=min(1.,max(0.,(1.25 if sec==2 else w.R2+.25)/r))
                if k>=1-2e-12:
                    h=1.
                else:
                    kval=k*k
                    opt=4/(3+kval+np.sqrt(max(0.,(1-kval)*(9-kval))))
                    h=opt*np.sqrt((1-opt)/(1-kval*opt))
                avg=k**3*h
                acc=min(acc,ceiling*avg,ceiling*np.sqrt(avg)*normal)
            return np.array([p,1,u,acc,nu])*sp
        pointwise=(sec==2 and mode in ("first","both")) or (sec==4 and mode=="both")
        for a,b in zip(knots[:-1],knots[1:]):
            sol=solve_ivp(rhs,[a,b],y,method="DOP853",rtol=tol,atol=tol/20,
                          max_step=(b-a)/sub,dense_output=pointwise)
            if not sol.success:raise RuntimeError(sol.message)
            prev=y.copy()
            y=sol.y[:,-1].copy()
            if pointwise:
                r0=prev[0]
                p,_,_,sp=w.geo(sec,a)
                def bounded(x):
                    state=sol.sol(x)
                    cap=cone_ceiling(min(1.,r0/state[0]),prev[3],C*r0/p,slopes)
                    return min(float(state[3]),cap)
                y[2]=prev[2]+sp*quad(bounded,a,b,epsabs=tol*20,limit=90)[0]
                y[3]=bounded(b)
            rows.append(dict(section=sec,x=float(b),radius=float(y[0]),proper=float(y[1]),
                             z=float(y[2]),u=float(y[3]),reference=float(y[4])))
    return dict(mode=mode,diameterLower=denom,globalC=C,capC=caprate,dualSlopes=nslope,tolerance=tol,steps=sub,
                terminalRange=2*y[2],referenceChord=2*y[4],allowedIncrease=2*(y[2]-y[4]),
                excessAboveTarget=2*(y[2]-y[4])-4.71,rows=rows)
def main():
    ar=[]
    for den in (11.386,2*5.71714837142045):
        for cap in (0.,.844):
            for mode in ("first","both"):
                for sub,ds in ((15,101),(42,501)):
                    r=calc(mode,den,2e-12,sub,cap,ds);ar.append(r)
                    print("CONE-MOMENT-DUAL",json.dumps({k:v for k,v in r.items() if k!="rows"}),flush=True)
    (OUT/"envelopes.json").write_text(json.dumps(ar,indent=2))
if __name__=="__main__":main()
