"""Evaluate all physical azimuths of the saved n=2 first bending field. This is an infinitesimal selection calculation, not a nonlinear obstruction."""
import json
import sys
from pathlib import Path
import numpy as np
import r940_change_the_entire_intermediate_cap_profile_while_preserving_the_poles_and_test_three_orders_on_each_closed_reference as modified


def angular_peak(a,b,c):
    # Dualize the spectral norm by a unit tangent ray and then maximize over
    # azimuth exactly. s is the squared first component of that tangent ray.
    lin=2*c*(a-c)+4*b*b
    quad=(a-c)**2-4*b*b
    s=np.zeros_like(a)
    np.divide(-lin,2*quad,out=s,where=quad<0)
    s=np.clip(s,0,1)
    inner=(c+(a-c)*s)**2+4*b*b*s*(1-s)
    best=np.maximum(a*a,c*c)
    use=(quad<0)&(inner>best)
    ray=np.where(use,s,(a*a>=c*c).astype(float))
    return np.sqrt(np.where(use,inner,best)),ray


def evaluate(o,pth,params):
    with np.load(pth) as D:
        q=np.r_[0.,D['q']]
        V=np.vstack(([1.,-.5,0.,0.,0.,0.],D['field1_mode2']))
    z=o.top*np.sin(q);zq=o.top*np.cos(q)
    R,p,dd=o.profile(z);w=np.hypot(1,p)
    mer=dd/w**3;around=-1/(R*w)
    u,v,h=V[:,:3].T;uz=V[:,3]/zq
    da=-3*dd*u/(R*w);dc=-3*w*u/R**2
    db=1.5*(-uz/R+p*u/R**2)
    speed=np.sqrt(u*u+h*h)
    center_support=(R-z*p)/w
    support_change=(u-p*h-(R*p+z)*uz)/w
    Q=np.linspace(0,np.pi/2-1e-7,2500)
    ztest=o.top*np.sin(Q);rt,_,_=o.profile(ztest)
    diam=2*max(o.top,np.max(np.hypot(rt,ztest)))
    B=10/diam;r=1/B
    A=np.inf;hit=None
    for sign in (-1,1):
        a=B+sign*mer;c=B+sign*around
        if min(a.min(),c.min())<=0:
            A=0.;hit=['initial focal failure',int(sign)]
            break
        pk,s=angular_peak(da/a,db/np.sqrt(a*c),dc/c)
        i=np.argmax(pk)
        if 1/pk[i]<A:
            A=float(1/pk[i]);hit=[int(sign),float(q[i]),float(s[i]),float(mer[i]),float(around[i])]
    Astar=float(np.min(np.divide(center_support-r,abs(support_change),
                         out=np.full(len(q),np.inf),where=abs(support_change)>1e-14)))
    idx=int(np.argmax(speed));maxv=float(speed[idx])
    return dict(**params,D_sample=float(diam),B=float(B),linear_focal_amplitude=A,
                binding=hit,linear_support_amplitude=Astar,max_material_speed=maxv,
                where_speed=float(q[idx]),linearized_displacement=float(min(A,Astar)*maxv),
                relative_to_required_displacement=float(min(A,Astar)*maxv/(.3*diam)),
                max_deviation_from_tangential_mode_ratio=float(np.max(abs(v+u/2))))


def main(cfg,out):
    out.mkdir(exist_ok=True);rows=[]
    for group,variants in cfg['groups'].items():
        for v in variants:
            if group=='waist':
                o=modified.s.Closed(v['seam'],.018,v['tau'],v['aspect'])
                o.bend=o.left;o.mu=v['mu']
            else:
                o=modified.Surface(v['seam'],.018,v['tau'],v['aspect'],v['bulge'],v['skew'])
            row=evaluate(o,Path(group)/v['fine'],v)
            rows.append(row)
            print('SPINDLE_ACTUAL_ANGULAR_BENDING_BUDGET',json.dumps(row),flush=True)
    (out/'ranked-first-directions.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_bytes()),Path(sys.argv[2]))
