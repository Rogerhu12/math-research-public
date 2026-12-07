"""Whole-azimuth necessary meridian lengths from a physical q=23/20 Enneper rim to either receiver."""
from fractions import Fraction as F
from pathlib import Path
import json,time,sys,hashlib
import numpy as np
from flint import arb,ctx,fmpq
def Q(x):
    a=F(x);return arb(fmpq(a.numerator,a.denominator))
ctx.prec=160
q=Q(F(23,20))
def safe_acos_lower(v):
    h=v.upper()
    if h>=1:return Q(0)
    if h<-1:raise ArithmeticError('inconsistent normalized dot product')
    return h.acos().lower()
def loss(x):return (x-x.sin()).lower()
def full_h(a,H,sign,r):
    one=Q(1);p=q-q**3/3;w=one+q*q;d=(q*q-one)/w;v=2*q/w;Z=H+q*q
    # |D|>2pi r makes the two endpoint direction cones disjoint in arclength.
    if not Z>2*arb.pi()*r:raise ArithmeticError('overlapping end cones')
    bounds=[];arg=None
    for i in range(2048):
        h=Q(F(i,1024)-1).union(Q(F(i+1,1024)-1))
        distance=(a*a+p*p-2*a*p*h+Z*Z).sqrt()
        alpha=safe_acos_lower((-d*(a*h-p)-v*Z)/distance)
        beta=safe_acos_lower(sign*(a-p*h)/distance)
        bound=(distance+r*(loss(alpha)+loss(beta))).lower()
        if arg is None or bound<bounds[arg]:arg=i
        bounds.append(bound)
    return dict(lower=str(bounds[arg]),worst_h=[str(F(arg,1024)-1),str(F(arg+1,1024)-1)],boxes=len(bounds),per_box=np.array([float(z) for z in bounds]))
def main(out):
    ctx.prec=160;t=time.perf_counter();w=1+q*q;P=q*w;dp=(1+3*q*q)/w;chi=2*q.atan()
    Dminimum=(2*(q+q**3/3)/Q(F(4,5))).lower();rmin=(Dminimum/10).lower()
    profiles=[];losses=[];arrays={}
    for label,r in [('single_disk_necessary',rmin),('comparison_049',Q(F(49,100))),('comparison_050',Q(F(1,2)))]:
        peak=(P*P+(dp*r)**2).sqrt().lower()
        val=dict(name=label,r=str(r),minimum_circumference_radius_before_the_first_turn=str(peak),
                 open_plane_frame_width=str((r*chi).lower()),folded_plane_frame_width=str((r*arb.pi()).lower()))
        profiles.append(val)
        for name,a,H,sgn in [('positive_ring',F(8,5),F(23,10),1),('negative_disk',F(19,20),F(14,5),-1)]:
            row=full_h(Q(a),Q(H),sgn,r);arrays[label+'_'+name]=row.pop('per_box')
            row.update(name=name,rlevel=label,a=str(a),H=str(H),radial_tangent_sign=sgn);losses.append(row)
    # Independent explicit spatial six-jet input on an incoming equiangular rim. At each pose
    # native radial arclength s in the receiver collar increases out of the core.
    u=2*np.pi*np.arange(256)/256;rad=float(q);t0=np.exp(1j*u);t3=np.exp(-3j*u);w0=1+rad**2
    def vec(x,z):return np.stack((x.real,x.imag,z),axis=-1)
    C=np.cos(2*u);S=np.sin(2*u)
    pos=vec(rad*t0-rad**3*t3/3,rad**2*C);fr=vec(t0-rad**2*t3,2*rad*C);fu=vec(1j*(rad*t0+rad**3*t3),-2*rad**2*S)
    frr=vec(-2*rad*t3,2*C);fru=vec(1j*(t0+3*rad**2*t3),-4*rad*S);fuu=vec(-rad*t0+3*rad**3*t3,-4*rad**2*C)
    W=np.stack((pos,fr/w0,fu,frr/w0**2-2*rad*fr/w0**3,fru/w0,fuu))
    frame=np.stack((W[1],W[2]/float(P),np.cross(W[1],W[2]/float(P))),axis=1)
    norms=np.max(abs(frame@frame.swapaxes(1,2)-np.eye(3)));assert norms<3.e-15
    arrays.update(u=u,actual_incoming_full_W=W,actual_incoming_physical_frame=frame)
    out.mkdir(exist_ok=True)
    p=out/'each-receiver-azimuth-length-and-the-actual-enneper-rim-unit-radius-two-jet.npz';np.savez_compressed(p,**arrays)
    rep=dict(metric_radius=str(P),circumference_derivative=str(dp),center_curvature='2',single_disk_initial_diameter_lower=str(Dminimum),frame_and_first_turn=profiles,
             all_receiver_orientations=losses,orthonormal_error=float(norms),member=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
             elapsed=time.perf_counter()-t,scope='Every admissible meridian length must satisfy this budget. Long meridians may remain inside a body of smaller diameter. No static shoulder is claimed.')
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n');print('ENNEPER_RECEIVER_STEERING',json.dumps(rep),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
