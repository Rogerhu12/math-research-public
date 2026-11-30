"""Physical R395 shoulder with two fixed harmonics of the spherical tangent latitude."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
BASE_SHA = '955468fbf5d4ec1aa06e520924febbc8bc10f4640b78f06147abdccd54b2ccfe'
BASE_PATH = HERE/'3f95_r262_waist_twofold_shoulder.py'
if hashlib.sha256(BASE_PATH.read_bytes()).hexdigest()!=BASE_SHA:
    raise ValueError('Unexpected compensated shoulder source')
spec = importlib.util.spec_from_file_location('twofold_dual_harmonic',BASE_PATH)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
R = base.R0
A = 3/10
B = 3/400


def angle(x,sin,cos):
    """Return latitude and its first three derivatives with respect to xi."""
    s2,c2,s6,c6 = sin(2*x),cos(2*x),sin(6*x),cos(6*x)
    return (A*s2+B*s6, 2*A*c2+6*B*c6,
            -4*A*s2-36*B*s6, -8*A*c2-216*B*c6)


def spherical(x):
    v,d,dd,_=angle(x,np.sin,np.cos)
    c,h=np.cos(v),np.sin(v)
    w=np.hypot(c,d)
    cx,sx=np.cos(x),np.sin(x)
    T=np.array([-c*sx,c*cx,h])
    N=np.array([-c*cx+d*h*sx,-c*sx-d*h*cx,d*c])/w
    return T,N,w,(c*c+2*d*d)*h+c*dd,v,d,c,h


class Rolled(base.Rolled):
    def frame(self,u):
        x=self.xi(u)
        T,N,w,U,v,d,c,h=spherical(x)
        _,_,dd,ddd=angle(x,np.sin,np.cos)
        binormal=np.cross(T,N)
        e=(-N+self.lam*binormal)/self.k
        n=np.cross(e,T)
        Up=c*d*(c*c-2*h*h+2*d*d)+3*h*d*dd+c*ddd
        logw=d*(dd-c*h)/w**2
        beta=-self.k*U/(w**3*self.lam)
        bu=-(self.k/w)**2*(Up-3*U*logw)/(w**2*self.lam)
        return self.ode.sol(x)[1:]-self.center,e,T,n,beta,bu

    def jets(self,r,angle_u):
        if not 1<=r<=R:
            raise ValueError('Expected the closed flat material collar')
        def ruling(u):
            _,_,_,_,b,_=self.frame(u)
            z=(r-R)*(r+R)
            l=z/(R+np.sqrt(R**2+(1+b*b)*z))
            return l,np.arctan2(-l*b,R+l)
        u=angle_u if r==R else brentq(lambda u:u+ruling(u)[1]-angle_u,
            angle_u-.3,angle_u+.3,xtol=1e-14)
        l,_=ruling(u)
        g,e,t,n,b,bu=self.frame(u)
        delta=angle_u-u
        cd,sd=np.cos(delta),np.sin(delta)
        er,et=cd*e+sd*t,-sd*e+cd*t
        gr,gu=b*cd+sd,r*(-b*sd+cd)
        k=self.lam/(R+l*(1-bu+b*b))
        return np.array([g+l*(e-b*t),er,r*et,
                         k*gr*gr*n,et+k*gr*gu*n,-r*er+k*gu*gu*n])


def seam_tables(roll,material_angles):
    jet=base.field.Jet
    x=jet(np.array([roll.xi(float(u)) for u in material_angles]),1.,0.)
    v,d,dd,_=angle(x,jet.sin,jet.cos)
    h,c=v.sin(),v.cos()
    w=(c*c+d*d).sqrt()
    T=[-c*x.sin(),c*x.cos(),h]
    N=[(-c*x.cos()+d*h*x.sin())/w,(-c*x.sin()-d*h*x.cos())/w,d*c/w]
    binormal=base.field.cross(T,N)
    e=[(-a+roll.lam*b)/roll.k for a,b in zip(N,binormal)]
    normal=base.field.cross(e,T)
    beta=(-roll.k/roll.lam)*((c*c+2*d*d)*h+c*dd)/(w*w*w)
    radial2=[roll.lam/R*beta*beta*p for p in normal]
    rate=roll.k/w.x
    def rows(vector,order):
        if order==0:
            a=[p.x for p in vector]
        elif order==1:
            a=[p.d*rate for p in vector]
        else:
            a=[(p.dd-p.d*w.d/w.x)*rate**2 for p in vector]
        return np.stack(a,axis=-1)
    gamma=roll.ode.sol(x.x)[1:].T-roll.center
    return ([gamma,R*rows(T,0),R*rows(T,1)],
            [rows(e,j) for j in range(3)],[rows(radial2,j) for j in range(3)])


# This module owns its dependency instance. These three functions select the
# new exact cuff in both the Cauchy ODE and the six-jet archive consumer.
base.spherical=spherical
base.Rolled=Rolled
base.seam_tables=seam_tables
Shoulder=base.Shoulder


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--modes',type=int,nargs='+',default=[72])
    parser.add_argument('--angles',type=int,default=304)
    parser.add_argument('--step',type=float,default=.00032)
    parser.add_argument('--cells',type=int,default=144)
    parser.add_argument('--observation',type=int,nargs=2,default=(289,457))
    args=parser.parse_args()
    for mode in args.modes:
        print(json.dumps(base.run(mode,args.angles,args.step,args.cells,args.out)),flush=True)
        path=args.out/f'compensated-m{mode}.npz'
        print(json.dumps(base.observe(path,*args.observation)),flush=True)
