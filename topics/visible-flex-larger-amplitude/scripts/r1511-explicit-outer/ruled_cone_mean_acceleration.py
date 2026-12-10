"""Maximum average pole-direction travel permitted by the full shape budget.

This full-meridian test adds mean-acceleration bounds on flat cone intervals
covered by the rulings entering through their inner circle.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp
import free_cartesian_polar_disk as w

OUT=Path("cone_center_native");OUT.mkdir(exist_ok=True)


def calc(mode,denom,tol,sub,caprate):
    C=10/denom;g=.6
    peak=C if not caprate else caprate
    slope=(peak+g*g/peak)/2
    x0=1e-7
    # physical radius, proper length, directional travel, mean directional speed, reference height
    y=np.array([x0,x0,.5*slope*x0*x0,slope*x0,.5*g*x0*x0])
    rows=[]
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
        for a,b in zip(knots[:-1],knots[1:]):
            sol=solve_ivp(rhs,[a,b],y,method="DOP853",rtol=tol,atol=tol/20,
                          max_step=(b-a)/sub)
            if not sol.success:raise RuntimeError(sol.message)
            y=sol.y[:,-1]
            rows.append(dict(section=sec,x=float(b),radius=float(y[0]),proper=float(y[1]),
                             z=float(y[2]),u=float(y[3]),reference=float(y[4])))
    return dict(mode=mode,diameterLower=denom,globalC=C,capC=caprate,tolerance=tol,steps=sub,
                terminalRange=2*y[2],referenceChord=2*y[4],allowedIncrease=2*(y[2]-y[4]),
                excessAboveTarget=2*(y[2]-y[4])-4.71,rows=rows)
def main():
    ar=[]
    for den in (11.386,2*5.71714837142045):
        for cap in (0.,.844,.72):
            for mode in ("first","second","both"):
                for tol,sub in ((2e-10,12),(2e-12,36)):
                    r=calc(mode,den,tol,sub,cap);ar.append(r)
                    print("RULED-CONE-ENVELOPE",json.dumps({k:v for k,v in r.items() if k!="rows"}),flush=True)
    (OUT/"envelopes.json").write_text(json.dumps(ar,indent=2))
if __name__=="__main__":main()
