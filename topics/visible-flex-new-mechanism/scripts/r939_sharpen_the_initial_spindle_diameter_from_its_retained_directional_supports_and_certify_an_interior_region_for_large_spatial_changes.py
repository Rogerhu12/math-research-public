"""Use exact spherical triangle maxima and certified old supports to allow larger changes of the initial surface."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def triangle(vertices,values):
    """Maximum squared positive linear support on the unit directions inside a three-ray cone."""
    d=vertices;w=values
    cross_rows=[cross(d[(i+1)%3],d[(i+2)%3]) for i in range(3)]
    det=dot(d[0],cross_rows[0])
    if not det:raise ArithmeticError('degenerate face triangle')
    # l.num/det is the linear functional agreeing with each raw support.
    num=tuple(sum(w[i]*cross_rows[i][j] for i in range(3)) for j in range(3))
    result=max(F(w[i]**2,dot(d[i],d[i])) for i in range(3) if w[i]>=0)
    if all(dot(v,num)>=0 for v in cross_rows):
        result=max(result,F(dot(num,num),det**2))
    for i,j in ((0,1),(1,2),(2,0)):
        aa=dot(d[i],d[i]);bb=dot(d[j],d[j]);ab=dot(d[i],d[j]);g=aa*bb-ab**2
        alpha=bb*w[i]-ab*w[j];beta=aa*w[j]-ab*w[i]
        if alpha>=0 and beta>=0:result=max(result,F(alpha*w[i]+beta*w[j],g))
    return result


def full_sphere(support):
    n=max(max(abs(v) for v in d) for d in support);peak=F(0);holder=None
    for axis in range(3):
        for sign in (-1,1):
            def face(x,y):
                v=[0,0,0];v[axis]=sign*n;v[(axis+1)%3]=x;v[(axis+2)%3]=y
                return tuple(v)
            for x in range(-n,n):
                for y in range(-n,n):
                    corners=[face(x,y),face(x+1,y),face(x+1,y+1),face(x,y+1)]
                    wd=[support[d] for d in corners]
                    if min(wd)<0:raise ArithmeticError('center is outside support envelope')
                    mid=tuple(a+b for a,b in zip(corners[0],corners[2]))
                    hmid=min(wd[0]+wd[2],wd[1]+wd[3])
                    double=[tuple(2*z for z in d) for d in corners]
                    for k in range(4):
                        v=triangle((double[k],double[(k+1)%4],mid),(2*wd[k],2*wd[(k+1)%4],hmid))
                        if v>peak:peak=v;holder=[axis,sign,x,y,k]
    return peak,holder


def ball_bound(q):
    return (arb(q.numerator)/q.denominator).sqrt()


def run(cfg,out):
    ctx.prec=180
    with np.load('saved/signed-initial-support.npz') as z:
        Q=int(z['Q']);direction=z['directions'];upper=z['upper']
    s={}
    for d,h in zip(direction,upper):
        d=tuple(map(int,d));s[d]=min(s.get(d,int(h)),int(h))
    if any(tuple(-v for v in d) not in s for d in s):raise ValueError('incomplete direction sphere')
    width={d:h+s[tuple(-v for v in d)] for d,h in s.items()}
    width2,where=full_sphere(width);Dold=ball_bound(width2/Q**2)
    movement=sum(F(x) for x in cfg['later_initial_motion'])
    delta=arb(movement.numerator)/movement.denominator;D=Dold+2*delta
    ds=np.array(list(s),dtype=float);h=np.array(list(s.values()),dtype=float)/Q
    N=np.linalg.norm(ds,axis=1)
    lp=linprog([0.,0.,0.,1.],A_ub=np.column_stack((-ds,-N)),b_ub=-h,bounds=[(None,None)]*4,method='highs')
    if not lp.success:raise ArithmeticError('failed to propose a spatial center')
    c=np.rint(lp.x[:3]*Q).astype('int64');center=tuple(map(int,c))
    displaced={d:v-dot(center,d) for d,v in s.items()}
    sphere2,where_sphere=full_sphere(displaced)
    old_far=ball_bound(sphere2/Q**2);far=old_far+delta
    stop=arb(cfg['design_diameter'])
    safe=(stop-far).lower()
    if safe>stop/2:safe=(stop/2).lower()
    rec=dict(older=47502187220,source_artifact=15924873874,directions=len(s),triangles=6*32*32*4,
        old_D=str(Dold),witness_domain=where,later_position=str(delta),D0=str(D),
        r_if_divided_by_ten=str(D/10),radius_available_at_observed_peak=str(1/arb('1.398923882')),
        center_numerators=list(center),denominator=Q,farthest_old_upper=str(old_far),farthest_current_upper=str(far),
        farthest_domain=where_sphere,design_diameter=cfg['design_diameter'],replacement_ball_radius_lower=str(safe))
    np.savez_compressed(out/'complete-certified-support-envelope.npz',directions=np.array(list(s)),
        upper=np.array(list(s.values())),Q=Q,center_integer=c,exact_directional_width_squared_num=str(width2.numerator),
        exact_directional_width_squared_den=str(width2.denominator),exact_radius_squared_num=str(sphere2.numerator),
        exact_radius_squared_den=str(sphere2.denominator))
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('CERTIFIED_SPINDLE_SUPPORT_CONES',json.dumps(rec),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
