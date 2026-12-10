"""Actual whole polar disks with oblique rulings and narrower inner glancing data.

The rim is the full oblique developable family of moving_oblique_rulings.py.
Its displacement below the rim is lifted by a regular clamped-radius chart.
All derivatives at the rim equal those of the actual developable cuff; the
interior solve uses full world metric and curvature on the prescribed R1594 g.
"""
from pathlib import Path
import sys
import json
import numpy as np
from scipy.integrate import solve_ivp
import full_polar_reaches_glancing_rim as cap
import moving_oblique_rulings as ob

WIDTH,FORM={"narrow":(.055,"balanced"),"medium":(.145,"thick")}[sys.argv[1]]
SPAN=.018
OUT=Path("oblique_full_polar_"+sys.argv[1]);OUT.mkdir(exist_ok=True)

def frame(phi,d,c):
    w,wp=cap.SUP.sol(phi); w=d+c*w; wp=c*wp
    ang=np.asarray(phi);co=np.cos(ang);si=np.sin(ang)
    ez=np.array([0.,0.,1.]);er=np.stack((co,si,np.zeros_like(co)),axis=-1)
    et=np.stack((-si,co,np.zeros_like(co)),axis=-1)
    W=np.sqrt(1+w*w)
    U=(er+w[...,None]*ez)/W[...,None]
    dU=(et+wp[...,None]*ez)/W[...,None]-U*(w*wp/(1+w*w))[...,None]
    T=dU/np.linalg.norm(dU,axis=-1)[...,None];n=np.cross(U,T)
    k=(d+c*cap.support_source(ang))*((1+w*w)/(1+w*w+wp*wp))**1.5
    return (1+w*w)/np.sqrt(1+w*w+wp*wp),U,T,n,k

class ObliqueGrid(cap.Grid):
    def state(self,state):
        if state==0.:
            self.hard=self.ax.copy()
            return dict(width=WIDTH,span=SPAN,state=state,clock=0.,frameClosure=0.)
        _,info=cap.cone(state,np.array([0.]))
        c,d=info["c"],info["d"]
        def rhs(th,vec):
            f,U,T,n,k=frame(np.asarray(vec[0]),d,c)
            h,_,_=ob.shape(th,WIDTH,SPAN)
            return np.r_[f,-state*h*k*n]
        sol=solve_ivp(rhs,(0.,ob.period),[0.]*4,method="DOP853",rtol=3e-13,atol=3e-14,
                      dense_output=True,max_step=.008)
        if not sol.success:raise RuntimeError(sol.message)
        r=self.r;q=self.q; cq,sq=np.cos(q),np.sin(q)
        er=np.stack((cq,sq,0*cq),axis=1);et=np.stack((-sq,cq,0*cq),axis=1);ez=np.array([0.,0.,1.])
        impact=ob.ri*np.sin(ob.sigma-WIDTH)
        delta=min(.045,.24*cap.A*(1-impact/(ob.ri*np.sin(ob.sigma))))
        a=np.tanh((cap.A-r)/delta)
        v=cap.A-delta*a;vp=1-a*a;vpp=2*a*vp/delta
        R=v/cap.P;lo=np.zeros(len(r));hi=np.full(len(r),ob.period)
        # In the lifted collar v/p exceeds the striction radius. Every
        # material angle has just one inverse under theta+asin(h/R).
        for i in range(51):
            mid=(lo+hi)/2
            h,_,_=ob.shape(mid,WIDTH,SPAN)
            pos=mid+np.arcsin(state*h/R)>cap.P*q
            hi=np.where(pos,mid,hi);lo=np.where(pos,lo,mid)
        theta=(hi+lo)/2
        h,hp,_=ob.shape(theta,WIDTH,SPAN);h*=state;hp*=state
        phi,tx,ty,tz=sol.sol(theta);C=np.stack((tx,ty,tz),axis=1)
        _,U,T,n,k=frame(phi,d,c)
        sg=h/R;cg=np.sqrt(1-sg*sg);x=R*cg
        if min(x+hp)<=0:raise RuntimeError("noninvertible physical lift")
        e=U*cg[:,None]+T*sg[:,None]
        t=-U*sg[:,None]+T*cg[:,None]
        cu=k/(x+hp)
        X=x[:,None]*U+h[:,None]*T+C
        # Exact v and q derivatives before composition. Circular reference
        # F0(v,q)=v(er+D ez) has the initial conical jet.
        D=X-v[:,None]*(er+cap.D*ez)
        Dv=e/cap.P-er-cap.D*ez
        Dq=v[:,None]*(t-et)
        Dvv=(cu*sg*sg/cap.P**2)[:,None]*n
        Dvq=t-et+(v*cu*sg*cg/cap.P)[:,None]*n
        Dqq=(v*v*cu*cg*cg)[:,None]*n-v[:,None]*cap.P*e+v[:,None]*er
        s,sp,spp=self.c,self.cp,self.cpp
        Dr=sp[:,None]*D+(s*vp)[:,None]*Dv
        jet=np.stack((s[:,None]*D,Dr,(s/r)[:,None]*Dq,
            spp[:,None]*D+(2*sp*vp+s*vpp)[:,None]*Dv+(s*vp*vp)[:,None]*Dvv,
            (sp/r-s/r**2)[:,None]*Dq+(s*vp/r)[:,None]*Dvq,(s/r**2)[:,None]*Dqq+Dr/r[:,None]),axis=1)
        self.hard=self.ax+jet
        return dict(state=state,c=c,d=d,delta=delta,width=WIDTH,span=SPAN,
                    minLiftJacobian=float(min((x+hp)/x)),endClock=float(sol.y[0,-1]-2*np.pi),
                    integralClosure=float(np.linalg.norm(sol.y[1:,-1])))
if __name__=="__main__":
    cap.Grid=ObliqueGrid
    cap.OUT=OUT
    (OUT/"physical.json").write_text(json.dumps(dict(width=WIDTH,span=SPAN,form=FORM)))
    cap.run(FORM)
