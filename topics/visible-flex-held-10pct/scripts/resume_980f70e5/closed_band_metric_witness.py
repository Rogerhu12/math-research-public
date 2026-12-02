"""Evaluate a single real angular Gram row on the clamped, fixed-g R199 band with directed intervals."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from cartesian_band_curvature import Jet,scalar,times,add,endpoint,velocity_change
from cartesian_band_domain import read,sha,up,low
from cartesian_rim_registration import iv,number


def subcoeff(k,jj,level):
    b=iv.hermite_bernstein(k,jj,1)
    for _ in range(level):
        n=b[0].shape[2];b=iv.split_all(b);order=np.ravel(np.column_stack((np.arange(n),n+np.arange(n))));b=tuple(x[:,:,order] for x in b)
    return b[0].min(axis=0),b[1].max(axis=0)


def controls(par):
    # At theta=0 the cosine controls have zero first derivative and the sine control vanishes.
    rows=par['coefficients_hex'];coef=[sum(Q(float.fromhex(r[j])) for r in rows) for j in (1,2)]
    return [scalar(x) for x in coef]+[Jet(number(0),number(sum(r[0]*Q(float.fromhex(r[3])) for r in rows)))]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('field','geometry','tensor','cap','curvature','positions','registration','params','shoulder','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--index',type=int,default=146);ap.add_argument('--level',type=int,default=3);a=ap.parse_args()
    cert=read(a.curvature);reg=read(a.registration);pos=read(a.positions);par=read(a.params);sh=read(a.shoulder);cap=read(a.cap/'cap.json')
    for key,p in [('tensor',a.tensor),('field',a.field),('geometry',a.geometry),('cap',a.cap/'cap.json'),('positions',a.positions),('registration',a.registration),('parameters',a.params)]:assert cert[key]==sha(p)
    assert cert['certified'] and cert['whole_surface']['shoulder']==sha(a.shoulder) and 0<a.index<par['spans'] and 0<=a.level<=6
    cur=read(a.cap/'curvature.json');re=read(a.cap/'registered-cap.json');assert cap['curvature']==sha(a.cap/'curvature.json') and cap['registered']==sha(a.cap/'registered-cap.json')
    with np.load(a.tensor) as z:
        knots=z['knots'][-par['spans']-1:];jj=z['jets'][:,:,-len(knots):];odd=z['odd'];even=z['even'];rs=Q(z['radius_jets'][1,0,-1]);assert z['radius_jets'][2,0,-1]==0
    # At the positive true material reflection ray the two horizontal outward meridians are exactly +e_x (R193).
    on_ray=dict(pos,relative_frame_angle_upper=0.);ray=lambda freq,kind:iv.exact(0. if kind else 1.)
    qe,qd,le,ld,_=endpoint(a.field,a.geometry,jj[:,:,-1],odd,even,rs,on_ray,reg,cur,re,ray)
    with np.load(a.field) as z:R=Q(z['R'].item())
    k0=Q(knots[0]);width=Q(knots[-1])-k0;w=scalar(width);m=len(odd)
    ps=controls(par);ez=[scalar(0),scalar(0),scalar(1)];et=[Jet(number(0),number(-1)),scalar(1),scalar(0)]
    def ytheta(i):return sum(Q(float(q))*int(k) for q,k in zip(jj[0,m:2*m,i],odd,strict=True))
    # At theta=0 cap X_theta=(0,R,0)+(V_x,V_y,0), since f_theta=b=0, c=R; R193 bounds |V|.
    v=Q(reg['cartan_rim_errors']['V']);gap=iv.add(number(R-ytheta(-1)),(-float(v),float(v)))
    full=iv.exact(0.);prefix=iv.exact(0.);n=2**a.level
    edges=sorted(set([*range(0,len(knots)-1,8),a.index,len(knots)-1]))
    for i,j in zip(edges,edges[1:]):
        kk=knots[i:j+1];lo,hi=subcoeff(kk,jj[:,:,i:j+1],a.level);counter=np.arange(n,dtype=float)/n
        raw=iv.sub(iv.exact(kk[1:,None]),iv.exact(kk[:-1,None]));step=iv.scale(raw,1/n)
        loc=iv.add(iv.exact(kk[:-1,None]),iv.mul(raw,iv.exact(counter)));left=iv.div(iv.sub(loc,number(k0)),w.v);right=iv.add(left,iv.div(step,w.v));t=Jet((np.maximum(0.,left[0].ravel()),np.minimum(1.,right[1].ravel())))
        one=1-t;H=t*t*(3-2*t);L=-t*t*one;U=t*t*one*one;B=(2*t-1)*U
        lam=1+(le-1)*H+w*ld*L;qu=add(add(times(qe,H),times(qd,w*L)),add(times(et,-ps[0]*U-ps[1]*B),times(ez,ps[2]*U)))
        sx=iv.interval_sum_terms((lo[:m],hi[:m]),0);sz=iv.interval_sum_terms((lo[2*m:],hi[2*m:]),0)
        sy_t=iv.interval_sum_terms(iv.mul((lo[m:2*m],hi[m:2*m]),iv.exact(odd[:,None])),0)
        vel=velocity_change(lam,qu,[Jet(sx),Jet(number(0),sy_t),Jet(sz)])
        hsum=iv.interval_sum_terms(iv.mul(tuple(np.repeat(x.ravel(),n) for x in step),vel[1].t),0)
        full=iv.add(full,hsum)
        if j<=a.index:prefix=iv.add(prefix,hsum)
    t=(Q(knots[a.index])-k0)/width;P=10*t**3-15*t**4+6*t**5;source=ytheta(a.index)
    actual=iv.add(number(source),iv.add(prefix,iv.mul(number(P),iv.sub(gap,full))))
    # The original certified same-g shoulder gives (1-eps)g_tt <= |S_theta|^2 <= (1+eps)g_tt.
    eps=Q(sh['physical_metric_upper']);ratio=iv.div(iv.square(actual),number(source**2));error=iv.sub(iv.mul(ratio,(number(1-eps)[0],number(1+eps)[1])),number(1))
    rec=dict(source=sha(Path(__file__)),band_curvature=sha(a.curvature),registration=sha(a.registration),shoulder=sha(a.shoulder),field=sha(a.field),geometry=sha(a.geometry),tensor=sha(a.tensor),parameters=sha(a.params),radial_index=a.index,material_s_exact=str(Q(knots[a.index])),angle='0',radial_bisections=a.level,subcells=n*(len(knots)-1),actual_angular_speed_interval=list(map(float,actual)),true_relative_angular_metric_error_interval=list(map(float,error)),integral_derivative_interval=list(map(float,full)),endpoint_angular_gap_interval=list(map(float,gap)),scope='One actual original-g row on the unchanged R199 collar, shared by every R200 marker version at the initial time. It is a lower witness for the supremum, not a bound on any new optimized collar.')
    a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n');print(json.dumps(rec['true_relative_angular_metric_error_interval']))
if __name__=='__main__':main()
