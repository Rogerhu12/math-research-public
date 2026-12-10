"""Finite physical continuation from explicit common two-mode cone lines.

Both drop locations and both slope ratios vary; rounded drops share specified
near-uniform normal-curvature transitions and a finite curved waist approach.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from two_drop_sphere_23 import J,NODES,WEIGHTS,shoot,actual,geometry

OUT=Path("smooth_drop_native");OUT.mkdir(exist_ok=True)


def ramp(t,e=.09):
    t=np.clip(t,0.,1.)
    def left(u):
        x=u/e
        return e*x**4*(2.5+x*(-3+x)),x**3*(10+x*(-15+6*x))
    l,dl=left(np.minimum(t,e))
    h,dh=left(np.minimum(1-t,e))
    value=np.where(t<e,l,np.where(t>1-e,1-e-h,t-e/2))
    deriv=np.where(t<e,dl,np.where(t>1-e,dh,1.))
    return value/(1-e),deriv/(1-e)


class Shape:
    def __init__(self,g,d,turn,vec):
        self.g=g;self.d=d
        self.lam1,self.R,self.lam2,self.ratio=np.exp(vec)
        self.w1=g/self.lam1;self.w2=self.w1/self.lam2
        self.rt=self.R+d+self.R*self.ratio
        self.turn=turn*self.R;self.th=np.arctan(self.w2)
        self.parts=[(0.,1-d,0),(1-d,1+d,1),(1+d,self.R-d,2),
                    (self.R-d,self.R+d,3),(self.R+d,self.rt,4),(0.,1.,5)]
    def calc(self,i,t):
        t=np.asarray(t)
        if i==5:
            h,dh=ramp(t);theta=self.th+(.5*np.pi-self.th)*h
            # Split at the two polynomial knots before integrating radius.
            total=np.zeros_like(t)
            for l,r in [(0.,.09),(.09,.91),(.91,1.)]:
                b=np.maximum(l,np.minimum(r,t))
                v=.5*((b+l)[...,None]+(b-l)[...,None]*NODES)
                theta0=self.th+(.5*np.pi-self.th)*ramp(v)[0]
                total+=.5*(b-l)*(np.cos(theta0)@WEIGHTS)
            return self.rt+self.turn*total,np.cos(theta),np.sin(theta),(.5*np.pi-self.th)*dh/self.turn,np.ones_like(t)*self.turn
        r=t;one=np.ones_like(r);zero=np.zeros_like(r)
        if i==0:
            w=self.g*r
            nu=w/np.hypot(1.,w);cur=self.g/(1+w*w)**1.5
        elif i==1:
            v,dv=ramp((r-(1-self.d))/(2*self.d));dw=dv/(2*self.d)
            n0=self.g*r/np.hypot(1.,self.g*r);n1=self.w1/np.hypot(1.,self.w1)
            nu=(1-v)*n0+v*n1
            cur=(1-v)*self.g/(1+(self.g*r)**2)**1.5+dw*(n1-n0)
        elif i==2:nu=one*self.w1/np.hypot(1.,self.w1);cur=zero
        elif i==3:
            v,dv=ramp((r-(self.R-self.d))/(2*self.d))
            n1=self.w1/np.hypot(1.,self.w1);n2=self.w2/np.hypot(1.,self.w2)
            nu=(1-v)*n1+v*n2;cur=dv*(n2-n1)/(2*self.d)
        else:nu=one*self.w2/np.hypot(1.,self.w2);cur=zero
        p=np.sqrt(1-nu**2)
        return r,p,nu,cur,1/p


def seed(L,R):
    j2=J*J;mu=j2-(j2-J)*L
    U=R*mu/(1+(R-1)*mu)
    l2=5/(5+U[0]-U[1]);d=-1/(4+l2*(U[0]-4))
    assert l2>0 and d>0
    return np.log([L,R,l2,d])


def simple(model):
    h=0.;cur=0.;levels=[]
    for a,b,i in model.parts:
        t=np.linspace(a,b,37)
        if i==0:t[0]=1e-7
        r,p,c,k,u=model.calc(i,t)
        cur=max(cur,float(abs(k).max()),float(abs(c/r).max()))
        dz=(c[1:]*u[1:]+c[:-1]*u[:-1])*.5*np.diff(t)
        z=h+np.r_[0,np.cumsum(dz)]
        h=z[-1];levels.extend(zip(r,z))
    r,z=np.array(levels).T
    d=2*np.hypot(r,z-h).max()
    return float(cur*d),float(d)


def main():
    allrows=[]
    targets=[(.015,.025),(.045,.10),(.080,.20),(.140,.35),(.200,.52),(.250,.72),
             (.300,.90),(.350,1.05)]
    for g in (.6,1.1):
        for start in [(7/4,11/5),(2.,8/3),(1.9,2.55)]:
            x=seed(*start)
            for d,turn in targets:
                prev=x.copy()
                def align(c,n):
                    model=Shape(g,d,turn,c);y=shoot(model,n)
                    return y[:,1]/np.hypot(y[:,0],y[:,1])
                def objective(c):
                    m=Shape(g,d,turn,c)
                    # Beyond the geometrically feasible zone, seek better bodies;
                    # near a joint zero the two true lines retain priority.
                    excess=max(simple(m)[0]-10.2,0.)
                    return np.r_[align(c,18),.00015*(c-prev),.000035*excess]
                opt=least_squares(objective,x,bounds=(np.log([1.18,1.82,.22,.007]),
                    np.log([3.75,5.9,12.,2.5])),max_nfev=35,ftol=2e-10,xtol=2e-10,gtol=2e-10)
                x=opt.x
                def exactish(c):return np.r_[align(c,48),.000045*(c-opt.x)]
                if max(abs(align(x,48)))<.14:
                    fix=least_squares(exactish,x,bounds=(np.log([1.18,1.82,.22,.007]),
                        np.log([3.75,5.9,12.,2.5])),max_nfev=25,ftol=2e-11,xtol=2e-11,gtol=2e-11)
                    x=fix.x
                m=Shape(g,d,turn,x);check=align(x,96)
                geo=geometry(m) if max(abs(check))<.003 else None
                rec=dict(gamma=g,seed=start,width=d,turn=turn,coef=np.exp(x).tolist(),
                         calls=opt.nfev,res=check.tolist(),ref=simple(m),geometry=geo)
                allrows.append(rec)
                (OUT/'smooth.json').write_text(json.dumps(allrows,allow_nan=False))
                brief={k:v for k,v in rec.items() if k!='geometry'}
                if geo:
                    brief.update({k:v for k,v in geo.items() if k!='films'})
                    brief['small']=geo['films'][0];brief['strong']=geo['films'][-1]
                print('SMOOTH23 '+json.dumps(brief,allow_nan=False),flush=True)
    print('ALL_SMOOTH23',len(allrows),flush=True)


if __name__=='__main__':main()
