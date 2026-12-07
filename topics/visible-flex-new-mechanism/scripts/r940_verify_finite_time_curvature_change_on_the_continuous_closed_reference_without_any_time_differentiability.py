"""Price whole curvature-vector change directly at finite times and on a genuine full starting interval."""
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from r940_certify_chord_work_on_a_fixed_smooth_closed_cap_with_registered_position_and_hard_velocity_errors import geom,normup,S,H,W

R=F(407,500)
def record(f):
    return dict(value=float(f),rational=[str(f.numerator),str(f.denominator)])
def terms(total,hardv,ed,nf,wi,errv,vmax,gmax):
    P,V,delta,e,h,D=geom(total,hardv,ed,nf,R,326,18)
    i,j=ed.T;wi=wi.astype(np.int64)
    deg=np.bincount(np.r_[i,j],minlength=len(P));bound=int(deg.max())*W*int(abs(delta).max())
    if bound>=2**61:raise ArithmeticError('integer force range')
    force=np.zeros_like(P);np.add.at(force,i,wi[:,None]*delta);np.add.at(force,j,-wi[:,None]*delta)
    signed=sum(int(a)*int(b) for a,b in zip(force[nf:].ravel(),V.ravel()))
    sign=1 if signed>=0 else -1;work=F(abs(signed),W*S*S)
    fm=[normup(q) for q in force];fh=F(sum(fm[nf:]),W*S);f0=F(sum(fm[:nf]),W*S)
    f1=F(sum(a*int(b) for a,b in zip(fm[:nf],D)),W*S*H)
    f2=F(sum(a*int(b)**2 for a,b in zip(fm[:nf],D)),2*W*S*H**2)
    h4=0;reg0=0;reg1=0;q0=0;q1=0;q2=0
    for v,xe,hs,md in zip(wi,e,h,np.minimum(D[i],D[j])):
        w=abs(int(v));k=int(hs);z=2*int(md)+k;err=int(xe)
        h4+=w*k**4;reg0+=w*err*k;reg1+=w*err*k*z
        if sign*int(v)<0:
            q0+=w*k*k;q1+=w*k*k*z;q2+=w*k*k*z*z
    C0=work-fh*errv-vmax*f0-gmax*(f1+F(reg0,W*S*H))
    C1=F(h4,W*H**4)/(12*R)+f2+F(reg1,2*W*S*H*H)
    return C0,C1,fh,F(q0,W*H**2),F(q1,2*W*H**3),F(q2,4*W*H**4),sign
def finite(term,gmax):
    const,linear,fh,z0,z1,z2,sign=term;const-=gmax**2*z0/2;linear+=gmax*z1
    if const<=0:return F(0)
    lo=0;hi=1000000
    # The tested interval may exceed 2/r; such a lower bound would reject.
    for _ in range(23):
        m=(lo+hi+1)//2;x=F(m,100000)
        if const>=linear*x+z2*x*x/2:lo=m
        else:hi=m-1
        if lo>=hi:break
    return F(lo,100000)
def main(inp,out):
    inp=Path(inp);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    frames=np.load(next(inp.rglob('directed-native-entire-disk-and-both-normal-centers.npz')))
    X=frames['X']/1e8;T=frames['T']/1e8;N=frames['N']/1e8;E=np.cross(N,T)
    rad=np.repeat([236,244,249,253,255],256);ang=np.tile(np.arange(0,1024,4),5)
    rows=[]
    for key in [320,1050,3600]:
        z=np.load(next(inp.rglob('registered-edge-work-'+str(key)+'.npz')))
        i0=z['upper_ids'];ii=rad[i0];kk=ang[i0];nf=len(z['free_vertex_ids']);P=z['point'];edge=z['edges'];w=z['integer_stress']
        v0=z['true_hard_velocity'];X0=X[ii,kk]
        if abs(X0-P[nf:]).max()>1e-13:raise ArithmeticError('world anchor mismatch')
        base=terms(P,v0,edge,nf,w,F(80,S),F(4),F(23,4))
        b,c,fh,q0,q1,q2,sign=base
        windows={}
        for threshold in [F(5),F(8),F(10),F(12),F(14),F(15)]:
            g=F(23,4)
            # |(Fu)_u|=|Fuu| <= P sqrt(Ps^2+P^2 B^2)<=23.
            # Thus the hard secant velocity differs from Fu by <=23 t/2.
            loss=F(23,2)*fh+(g*g*q0+2*g*threshold*q1+threshold**2*q2)/2
            if loss and b>threshold*c:windows[str(threshold)]=record(min(F(1,2),(b-threshold*c)/loss))
        phases=[]
        for step in [1,2,4,8,16,32,64,96,128]:
            j=(kk+step)%1024
            Y=X[ii,j]-X0;dt=np.c_[T[ii,j]-T[ii,kk],E[ii,j]-E[ii,kk]]
            # Floating arithmetic only selects the vectors. Round these
            # bounded products and enlarge by the directed frame/position
            # errors and by coordinate rounding.
            vo=F(max(normup(q) for q in np.rint(Y*S).astype(np.int64))+34,S)
            go=F(max(normup(q) for q in np.rint(dt*S).astype(np.int64))+63,S)
            tau_up=F(355*step,113*512)
            vo=min(vo,4*tau_up);go=min(go,F(23,4)*tau_up)
            term=terms(P,Y,edge,nf,w,F(34,S),vo,go);val=finite(term,go)
            phases.append(dict(step=step,angle='pi*'+str(step)+'/512',curvature_change_lower=record(val),
                  per_angle_lower=record(val/tau_up),hard_displacement_upper=float(vo),hard_differential_upper=float(go)))
        row=dict(graph=key,edges=len(edge),startup_windows=windows,finite_phases=phases)
        rows.append(row);print('FINITE_CHORD_WORK',json.dumps(row),flush=True)
    (out/'finite-times-and-full-interval-curvature-work.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
