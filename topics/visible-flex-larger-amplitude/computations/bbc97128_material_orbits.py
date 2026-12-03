"""Quarter-turn material witnesses for a closed three-reflection cylinder-capped design."""
import argparse
import json
from fractions import Fraction as Q
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import minimize_scalar
from bbc97128_weak_cylindrical import CurvedRaw

def scan(path,nt,nu):
    raw=CurvedRaw(path)
    if nu%4 or nu<32 or nt<4:raise ValueError('invalid grid')
    W=getattr(raw.endcap,'width',raw.rho)
    grid=np.unique(np.r_[np.linspace(0,1,nt+1),1-np.linspace(0,W,33)/raw.l])
    u=np.linspace(0,np.pi/2,nu//4+1)
    X=raw.at(grid,u);V=raw.at(grid,u,0,1);w=np.linalg.norm(V,axis=0)
    arc=cumulative_simpson(w,x=u,axis=1,initial=0.)
    maximum=[0,None];axial=[0,None];upper=0
    for j,t in enumerate(grid):
        # Reflected raw angle: v(b)=pi/2-v(u); v(pi-b)=pi/2+v(u).
        A=arc[j];comp=np.interp(A[-1]-A,A,u)
        Y=raw.at([t],comp)[:,0];Y[2]*=-1
        x=X[:,j];d=np.sqrt((abs(x[0])-abs(Y[0]))**2+(abs(x[1])-abs(Y[2]))**2+(abs(x[2])-abs(Y[1]))**2)
        i=d.argmax()
        if d[i]>maximum[0]:maximum=[float(d[i]),[float(t),float(u[i]),float(comp[i])]]
        if d[0]>axial[0]:axial=[float(d[0]),float(t)]
        upper=max(upper,np.sqrt((x[0]-Y[0])**2+(x[2]+Y[1])**2+(x[1]-Y[2])**2).max())
    def at_axis(t):
        x=raw.at([t],[0.,np.pi/2])[:,0]
        return float(np.hypot(abs(x[0,0])-abs(x[0,1]),abs(x[2,0])-abs(x[1,1])))
    center=axial[1];lo=max(0,center-1/nt);hi=min(1,center+1/nt)
    if hi>lo:
        opt=minimize_scalar(lambda t:-at_axis(t),method='bounded',bounds=[lo,hi],options=dict(xatol=1e-12))
        if -opt.fun>axial[0]:axial=[float(-opt.fun),float(opt.x)]
    exact={}
    if raw.l*(1-axial[1])>W and axial[1]<1:
        raw.tw=Q(axial[1]).limit_denominator(100000);d2=raw.witness2()
        exact=dict(exact_axis_t=str(raw.tw),exact_axis_witness_squared=str(d2),exact_axis_lower=float(d2)**.5)
    # On the true polar disk the material angular speed is exactly r.
    rp=np.linspace(0,raw.rho,19);x=raw.endcap.polar(raw.p,rp,u)[0]
    y=raw.endcap.polar(raw.p,rp,u+np.pi/2)[0];cp=np.sqrt((abs(x[0])-abs(y[0]))**2+(abs(x[1])-abs(y[2]))**2+(abs(x[2])-abs(y[1]))**2)
    return dict(path=str(path),grid=[nt,nu],axis_best=axial,orbit_best=maximum,material_witness_sample=max(maximum[0],axial[0],float(cp.max())),
                fixed_alignment_max_on_sample=float(max(upper,np.sqrt((x[0]-y[0])**2+(x[2]+y[1])**2+(x[1]-y[2])**2).max())),cap_orbit_peak=float(cp.max()),**exact)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source',nargs='+');p.add_argument('--nt',type=int,default=240);p.add_argument('--nu',type=int,default=768);d=p.parse_args()
    for path in d.source:print(json.dumps(scan(path,d.nt,d.nu)),flush=True)
