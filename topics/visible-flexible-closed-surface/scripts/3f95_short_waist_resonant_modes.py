"""Inverse meridian design for a periodic third harmonic infinitesimal bending."""
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
N=3;K=N*N-1;A=.75;C=1.25;P=6

def reference(v,b,side):
    d=2-v*v;y=side*v*np.sqrt(d)
    r=1+A*y+b*y**6
    rr=A-24*b*y**5+30*b*y**7
    return 2*side*K*rr/(r*d**1.5)

def shoot(b,side,dense=False):
    # Z=(1-cos x) avg p and v=sqrt(1-cos x); using p,avg p is regular at v=0.
    def ode(v,S):
        p,h=S;f=reference(v,b,side)
        return [f*h,(2/v)*(p-h) if v else 2*f/3]
    sol=solve_ivp(ode,(0,1),[1,1],method='DOP853',rtol=3e-13,atol=3e-15,dense_output=dense)
    if not sol.success:raise RuntimeError(sol.message)
    return sol if dense else sol.y[0,-1]

def roots():
    return [brentq(lambda b:shoot(b,sgn),*edge,xtol=2e-14) for sgn,edge in [(1,(-.41,-.34)),(-1,(.185,.255))]]

def geometry(b):
    p=np.arange(4096)*2*np.pi/4096;y=np.cos(p);si=np.sin(p);bb=np.where(y>=0,b[0],b[1]);r=1+A*y+bb*y**6
    ry=A+6*bb*y**5;ryy=30*bb*y**4;z=C*si;rp=-si*ry;zp=C*y
    speed=np.hypot(rp,zp)
    kg=C*(ry-y*(1-y*y)*ryy)/speed**3
    D=2*np.max(np.hypot(r,z))
    pos=np.stack([r,z],axis=1);nor=np.stack([zp,-rp],axis=1)/speed[:,None]
    peak=0.;pair=[]
    for i in range(len(p)):
        d=pos-pos[i];dd=np.sum(d**2,axis=1);dd[i]=1
        rs=2*np.abs(np.sum(d*nor[i],axis=1))/dd
        if rs.max()>peak:peak=rs.max();pair=[i,int(rs.argmax())]
    return D,abs(kg).max(),peak,pair,r.min(),max(speed)

if __name__=='__main__':
    b=roots()
    print('roots',b,'signs',[[shoot(v,s) for v in q] for q,s in [((-.375,-.373),1),((.220,.223),-1)]])
    print('geometry',geometry(b))
    print('Grönwall L1',[quad(lambda v:abs(reference(v,bb,s)),0,1)[0] for bb,s in zip(b,(1,-1))])
