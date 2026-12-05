"""Directed complete cap-to-cone normal tests and material length bounds on tilted conical bands."""
from fractions import Fraction as F
from math import isqrt
import numpy as np
from scipy.spatial.distance import cdist
from flint import arb
import r939_build_both_material_rims_and_all_spatial_jets_of_an_exact_nonround_conical_separator_inside_the_hard_diameter_budget as cone
import r939_bound_each_curved_cylindrical_leg_under_arbitrary_material_circle_labels_by_cyclic_frechet_paths_and_reach_shortcuts as four
a=cone.a
S=cone.gate.SCALE


def integer_cap(x,normal,cell,rho,r,sign,mirror):
    rad=a(float(r));pts=[[v+rad*sign*n for v,n in zip(row,N)] for row,N in zip(x,normal)]
    if mirror:pts=[[p,q,-z] for p,q,z in pts]
    xyz,ep=cone.gate.covered(pts,[arb(0)]*len(pts))
    _,whole=cone.gate.covered(pts,[h*(1+abs(sign)*rad/rho) for h in cell])
    return xyz,ep,whole


def segments(c,cert,n,r,sg):
    d=arb.pi()/n;v=arb(cert['angular_velocity_upper']);turn=arb(cert['curvature_upper'])*a(c.lo)
    one=a(float(r))*sg
    low=[];high=[]
    for j in range(n):
        t=2*arb.pi()*j/n;low.append(c.true_point(t,a(c.lo),one));high.append(c.true_point(t,a(c.hi),one))
    cover=v*(a(c.hi)+abs(one)*turn)*d
    p0,er0=cone.gate.covered(low,[arb(0)]*n);p1,er1=cone.gate.covered(high,[arb(0)]*n)
    _,whole0=cone.gate.covered(low,[cover]*n);_,whole1=cone.gate.covered(high,[cover]*n)
    return p0,p1,np.maximum(er0,er1),np.maximum(whole0,whole1)


def minimum(hard,segs,r):
    Y,er,cell=hard;X,Z,se,whole=segs
    # d·(Y−segment) is bounded below by the smaller of its two endpoint projections.
    # The direction is obtained numerically and truncated to a rigorously verified unit ball.
    E=Z-X;ee=(E*E).sum(axis=1);U=32768
    if np.any(ee<=0):raise ArithmeticError('Collapsed radial segment')
    low=10*S;hit=10*S;ids=[]
    for i in range(0,len(Y),32):
        A=Y[i:i+32,None,:]-X;B=A-E
        uv=np.clip((A*E).sum(axis=-1)/ee,0.,1.)
        V=A-uv[...,None]*E
        W=np.trunc(U*V/np.maximum(np.linalg.norm(V,axis=-1)[...,None],1.e-9)).astype(np.int64)
        if np.any((W*W).sum(axis=-1)>U*U):raise ArithmeticError('The chosen segment separator is outside the unit ball')
        d=np.minimum((A*W).sum(axis=-1),(B*W).sum(axis=-1))//U
        low=min(low,int((d-cell[i:i+32,None]-whole).min()))
        guess=np.linalg.norm(V,axis=-1)
        y,j=np.unravel_index(guess.argmin(),guess.shape)
        den=2**20;z=int(round(uv[y,j]*den))
        v=[int(v)*den-z*int(w) for v,w in zip(A[y,j],E[j])]
        ub=(isqrt(sum(q*q for q in v))+den)//den+int(er[i+y]+se[j])
        if ub<hit:hit=ub;ids=[int(i+y),int(j),z,den]
    R=a(float(r))
    return dict(whole_lower=str(F(max(0,low),S)),representative_upper=str(F(hit,S)),indices=ids,
                clear=bool(a(F(low,S))>R),intrusion=bool(a(F(hit,S))<R))


def cap_balls(c,cert,pre,n,r):
    points,nu,cell,rho=pre
    seg={sg:segments(c,cert,n,r,sg) for sg in (-1,0,1)};rows=[]
    for mirror in (False,True):
        raw=integer_cap(points,nu,cell,rho,r,0,mirror)
        for sg in (-1,1):
            h=integer_cap(points,nu,cell,rho,r,sg,mirror)
            rows.append(dict(mirror=mirror,sign=sg,cap_source=minimum(h,seg[0],r),
                cone_source=minimum(raw,seg[sg],r),aligned=minimum(h,seg[-sg],2*r),
                reversed=minimum(h,seg[sg],2*r)))
    return dict(rows=rows,both_orders_clear=all(g[k]['clear'] for g in rows for k in ('cone_source','cap_source')),
         some_intrusion=any(g[k]['intrusion'] for g in rows for k in ('cone_source','cap_source')),
         aligned_clear=all(g['aligned']['clear'] for g in rows),aligned_excluded=any(g['aligned']['intrusion'] for g in rows),
         reversed_excluded=any(g['reversed']['intrusion'] for g in rows))


def side_upper(c,points,side,r,n):
    rr=a(float(r));t=np.arange(n)*2*np.pi/n;ga=c.raw(t)[0]@c.R.T
    hard=np.asarray([[float(v.mid()) for v in row] for row in points])
    bound=None
    for k in range(13):
        rho=(a(c.hi)*(12-k)+a(c.lo)*k)/12
        G=c.apex+float(rho.mid())*ga;d=cdist(hard,G)
        j,i=np.unravel_index(d.argmin(),d.shape)
        y=c.true_point(2*arb.pi()*int(i)/n,rho)
        step=sum(abs(x-z).upper()**2 for x,z in zip(points[j],y)).upper().sqrt().upper()
        if step>=2*rr:continue
        along=abs(rho-(a(c.hi) if side==0 else a(c.lo)))
        dist=(2*rr*(step/(2*rr)).asin()+along).upper()
        if bound is None or dist<bound[0]:
            bound=(dist,dict(hard=int(j),angle=int(i),radial=[int(k),12],chord=str(step),radial_length=str(along),upper=str(dist)))
    return None if bound is None else bound[1]


def phase_box(c,hard,positions,cert,count,r):
    v=arb(cert['angular_velocity_upper']);d=arb.pi()/count
    rings=[];integer=[]
    for j,rho in enumerate((a(c.hi),a(c.lo))):
        pts=[c.true_point(2*arb.pi()*i/count,rho) for i in range(count)]
        cover=cone.gate.covered(pts,[rho*v*d]*count)
        D=cone.gate.integer_distances(hard[j],cover)
        integer.append(D)
        info=four.labels(hard[j],cover,S)
        # The cone partition is raw longitude; a constant raw-phase correspondence is not its arc label.
        rings.append(dict(free=info['arbitrary_labels'],hausdorff=info['hausdorff'],
                          upper=side_upper(c,positions[j],j,r,count)))
    speed0=(a(c.theta)-abs(a(c.e))-abs(a(c.f))).sin().lower()
    ell=a(c.hi)-a(c.lo);cut=(a(c.lo)/a(c.hi)).acos()
    mid=[]
    for j in range(count):
        angle=speed0*2*arb.pi()*max(0,min(j,count-j)-1)/count
        # A straight developed chord is globally valid for the short angular range; above
        # the obstacle tangent transition use its supporting unit-gradient potential.
        if angle.upper()<cut.lower():
            half=abs((angle/2).sin()).lower();length=(ell**2+4*a(c.lo)*a(c.hi)*half**2).sqrt().lower()
        else:
            length=max(ell.lower(),((a(c.hi)**2-a(c.lo)**2).sqrt()+a(c.lo)*(angle-cut)).lower())
        q=int(np.floor(float(length)*S))-2
        if not a(F(q,S))<length:raise ArithmeticError('Directed conical passage')
        mid.append(max(0,q))
    k=np.arange(count);central=np.asarray(mid)[(k[:,None]-k)%count]
    d0,d1=integer
    one=np.stack([(d0[j,:,None]+central).min(axis=0) for j in k])
    joint=np.stack([(one[j,:,None]+d1.T).min(axis=0) for j in k])
    all_orders=[four.bottleneck(joint[:,(-k)%count]),four.bottleneck(joint)]
    ph=[min(int(joint[k,(j+sg*k)%count].max()) for j in k) for sg in (-1,1)]
    individual=[a(F(x['free'])) for x in rings]
    tops=[arb(x['upper']['upper']) if x['upper'] else None for x in rings]
    totals=sum(individual,ell)
    # If every exterior shortcut is available, its two endpoints on the two different conical
    # rims may have different angles. It bounds the sum of independent meridian lengths via g.
    total_hi=None if any(z is None for z in tops) else sum(tops,ell)
    free=max(totals.lower(),a(F(min(all_orders),S)));rigid=max(free,a(F(min(ph),S)))
    pairs=[(x,y) for x,y in zip(individual,tops) if y is not None]
    def excess(total):
        z=pairs+([(total,total_hi)] if total_hi is not None else [])
        return max([arb(0)]+[((x*x-y*y)/(x*x+y*y)).lower() for x,y in z])
    return dict(legs=rings,arc_depth_lower=str(speed0),central_radial_length=str(ell),outer_lift_lower=str(F(min(all_orders),S)),
        hard_rigid_phase_lower=str(F(min(ph),S)),sum_lower=str(free),sum_upper=str(total_hi),
        any_boundary_labels_error=str(excess(free)),retaining_outer_hard_phases_error=str(excess(rigid)))
