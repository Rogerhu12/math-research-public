"""Directed whole-domain scalar gates and actual six-jet samples on the new outer annulus."""
import json
from pathlib import Path
import numpy as np
from flint import arb, ctx
import fields

ctx.prec=160
A=arb
def v(x): return A(str(x))
def sqnorm(*x): return sum(t*t for t in x).sqrt()
def fnum(x):
    if not x.is_finite(): raise ValueError("nonfinite enclosure")
    return str(x)
def positive(x):
    if not x.is_finite() or not x>0: raise ValueError(str(x))
    return x
S,X,Y,power,w,Y0=map(v,[3.2,3.3,1,128,.02,.85])
k,eps,beta,lam=map(v,[.99,.004,.3,.02])
a,d,h,L=map(v,[1.15,4.4,-1.015,.2])
q=eps/beta
p=(k*S).tanh()
sh=(k*S).sinh()
ch=(k*S).cosh()
qm=q*(beta*(Y0+w)).tanh()
ny=qm/(lam*(1-q*q).sqrt())
hx=sh.atan()/k-p+(X-S)+v(.0002)
hy=Y+qm/(1-q*q).sqrt()
hz=ch.log()/k+(X-S)+1/ch+Y*qm
Dcap=2+2*sqnorm(hx,hy,hz-h)
Dcross=2+sqnorm(sqnorm(hx,d+hy)+a-1,hz-h+L)
area=((S+w)/(v(.98)*X))**128+((Y0+w)/(v(.98)*Y))**128
corner=(v(3.23)/X)**128+(v(.89)/Y)**128
pair_bound=(1-q).sqrt()*2*(k*A.pi()/(2*(1+q).sqrt())).sin()/k-2*(k+eps/lam)*w*w
hard=[]
for j,cc,r in [(0,0,2),(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,1,2),(-1,-1,2)]:
    yy=d-Y-abs(j)*ny-a-cc
    z={-1:v(-1),0:v(0),1:v(1)}[j]-h-L
    if z<0: z=A(0)
    gap=sqnorm(positive(yy),z)-r
    positive(gap-v(.1119))
    hard.append([j,cc,fnum(gap)])
for margin in [v(9.771)-Dcap,v(8.817)-Dcross,v(.574)-area,v(.065)-corner,
               pair_bound-v(2.005),v(.991)-k/(1-q*q),
               v(.0002)-(1-(1-qm*qm).sqrt())]:
    positive(margin)
out=Path("result")
out.mkdir(exist_ok=True)
stats={}
u=2*np.pi*np.arange(4096)/4096
s=np.array([.98,.99,1.])[:,None]
for l in [1.,.8,.6,.4,.2,.1,.05,.02]:
    J,N=fields.rim_chart(s,u,l)
    T=J[...,1:3,:]
    g=T@np.swapaxes(T,-1,-2)
    b=np.einsum("...ij,...j->...i",J[...,3:6,:],N)
    det=b[...,0]*b[...,2]-b[...,1]**2
    rel=np.abs(det)/(1+np.abs(b[...,0]*b[...,2])+b[...,1]**2)
    if np.max(rel)>2e-9 or np.min(np.linalg.det(g))<=0:
        raise ValueError("six-jet collar consistency failure")
    if l==1.: g0=g.copy()
    E=np.linalg.solve(g0,g)-np.eye(2)
    if np.max(np.abs(E))>3e-9: raise ValueError("material field changed")
    stats[str(l)]={"full_metric_relative_check":float(np.max(abs(E))),
                   "flat_check":float(np.max(rel)),
                   "area_min":float(np.min(np.sqrt(np.linalg.det(g))))}
    np.savez_compressed(out/("annulus-"+str(l)+".npz"),s=s,u=u,jets=J,normal=N)
summary={"maximum_disk_inside_ball_diameter":fnum(Dcap),
 "maximum_disk_to_cylinder_inside_ball_diameter":fnum(Dcross),
 "minimum_long_chord":fnum(pair_bound),"support_fraction":fnum(area),
 "sample_planar_corner_fraction":fnum(corner),"cross":hard,"field_samples":stats}
(out/"certificate.json").write_text(json.dumps(summary,indent=2)+"\n")
print(json.dumps(summary,sort_keys=True))
