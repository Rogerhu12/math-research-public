"""Generate angle-corresponding meshes of the open R1366 exact movie."""
import argparse
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

R0=.8590125446526646
WIDTH=.006

def coefficients(t):
    a=np.array([0.,-.03280,.01365,.01193])+t*np.array([0.,.14832+.03280,.05419-.01365,-.00893-.01193])
    a[0]=-.54-3*a[2]/35
    v=np.array([0.,.20728,-.07113,.00014]);v[0]=-.41-v[2]/3
    return a,t*t*v

def make(t,radial,angular,clock):
    a,v=coefficients(t);k=2*np.arange(1,5);phi=np.linspace(0,2*np.pi,clock+1)
    cs,ss=np.cos(phi[:,None]*k),np.sin(phi[:,None]*k)
    fluct,vertical=cs@a,ss@v
    def mean(b):return np.mean(np.hypot(b+fluct[:-1],vertical[:-1]))-R0
    b=brentq(mean,.75,.92,xtol=5e-15)
    def frame(p):
        c=np.cos(p);s=np.sin(p);cc=np.cos(p[:,None]*k);sn=np.sin(p[:,None]*k)
        r=b+cc@a;rp=-sn@(k*a);rpp=-cc@(k*k*a);v0=sn@v;vp=cc@(k*v);vpp=-sn@(k*k*v)
        pos=np.column_stack([-cc@(v/k),-b*s-0.5*(np.sin(p[:,None]*(k+1))@(a/(k+1))+np.sin(p[:,None]*(k-1))@(a/(k-1))),b*c+0.5*(np.cos(p[:,None]*(k+1))@(a/(k+1))-np.cos(p[:,None]*(k-1))@(a/(k-1)))])
        d=np.column_stack([v0,-r*c,-r*s]);d2=np.column_stack([vp,-rp*c+r*s,-rp*s-r*c])
        d3=np.column_stack([vpp,-rpp*c+2*rp*s+r*c,-rpp*s-2*rp*c+r*s])
        Q=np.cross(d,d2);ql=np.linalg.norm(Q,axis=1);speed=np.linalg.norm(d,axis=1);kap=ql/speed**3
        shear=np.sum(Q*d3,axis=1)/(ql**2*kap)
        return pos,d/speed[:,None],Q/ql[:,None],shear,speed
    _,_,_,h,speed=frame(phi);u=cumulative_simpson(speed,x=phi,initial=0.)
    material=(2*np.pi*np.arange(angular)/angular+np.pi*t/2)*R0
    rows=[]
    for s in np.linspace(-WIDTH,WIDTH,radial):
        cycle=u+s*h;z=(material-cycle[0])%u[-1]+cycle[0]
        p=PchipInterpolator(cycle,phi)(z);X,T,B,H,_=frame(p)
        rows.append(X+s*(B+H[:,None]*T))
    return np.array(rows)

def write_obj(dest,v):
    m,n=v.shape[:2]
    with dest.open('w') as f:
        f.write('# R1366 open annulus, corresponding material vertex order\n')
        for x,y,z in v.reshape(-1,3):f.write(f'v {x:.15g} {y:.15g} {z:.15g}\n')
        for i in range(m-1):
            for j in range(n):
                a=i*n+j+1;b=i*n+(j+1)%n+1
                f.write(f'f {a} {a+n} {b+n}\nf {a} {b+n} {b}\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);p.add_argument('--phases',nargs='+',type=float,default=[0,.25,.5,.75,1])
    p.add_argument('--radial',type=int,default=9);p.add_argument('--angular',type=int,default=256);p.add_argument('--clock',type=int,default=16384);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    if a.radial<2 or a.angular<4 or a.clock<64 or any(t<0 or t>1 for t in a.phases):raise ValueError('phase or mesh size')
    for t in a.phases:write_obj(a.out/f'belt-{t:.5f}.obj',make(t,a.radial,a.angular,a.clock))
