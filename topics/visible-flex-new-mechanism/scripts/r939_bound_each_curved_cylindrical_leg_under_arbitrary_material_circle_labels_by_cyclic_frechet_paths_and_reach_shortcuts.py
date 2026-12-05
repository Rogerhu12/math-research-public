"""Necessary length windows for four prescribed material latitudes on one closed surface."""
from fractions import Fraction as F
import numpy as np
from flint import arb
from scipy.spatial import cKDTree
import r938_test_all_rotational_metrics_against_two_direct_short_hard_rim_routes_through_the_prescribed_nonround_cylinder as routes
gate=routes.gate
a=gate.a


def cyclic_feasible(dist, threshold):
    """Track every possible starting angular cell as a bit in a directed lifted grid."""
    n,m=dist.shape
    end=2*m
    open_cells=np.tile(dist<=threshold,(1,2))
    prev=[0]*end
    for i in range(n+1):
        row=open_cells[i%n]
        cur=[0]*end
        carry=0
        for j in range(end):
            if not row[j]:
                carry=0
                continue
            source=(1<<j) if i==0 and j<m else 0
            carry|=source|prev[j]
            if j:carry|=prev[j-1]
            cur[j]=carry
        prev=cur
    return any(prev[j+m] & (1<<j) for j in range(m))


def bottleneck(dist):
    lo=int(dist.min())-1
    hi=int(dist.max())
    # In the unrestricted array a monotone path can always increase both lifts by one turn.
    while hi-lo>1:
        mid=(hi+lo)//2
        if cyclic_feasible(dist,mid):hi=mid
        else:lo=mid
    return hi


def labels(first,second,scale):
    dist=gate.integer_distances(first,second)
    n,m=dist.shape
    h=int(max(dist.min(axis=0).max(),dist.min(axis=1).max()))
    rev=(-np.arange(m))%m
    free=[bottleneck(dist[:,rev]),bottleneck(dist)]
    if n!=m:raise ValueError('Phase and cyclic order must use the same two angular partitions')
    i=np.arange(n)
    marked=[min(int(dist[i,(j+sign*i)%n].max()) for j in range(n)) for sign in (-1,1)]
    if min(free)<h or any(x>y for x,y in zip(free,marked)):
        raise ArithmeticError('Inconsistent nested whole-cell distance lower bounds')
    return dict(scale=scale,hausdorff=str(F(h,scale)),ordered_by_sign=[str(F(z,scale)) for z in free],
                arbitrary_labels=str(F(min(free),scale)),rigid_phase_by_sign=[str(F(z,scale)) for z in marked],
                arbitrary_phase=str(F(min(marked),scale)))


def upper(c,points,side,r,n,layers):
    hard_points=np.array([[float(v.mid()) for v in row] for row in points])
    tree=cKDTree(hard_points)
    u=2*np.pi*np.arange(n)/n
    ell=a(float(c.v))*(a(float(c.s1))-a(float(c.s0)))
    rr=a(float(r));trials=[]
    for i in range(layers+1):
        s=c.s0+(c.s1-c.s0)*i/layers
        source=c.jets(np.full(n,s),u)[0]
        ds,js=tree.query(source)
        for j in np.argsort(ds)[:4]:
            jj=int(js[j]);rational=F(2*i-layers,layers);p=routes.oval(c,int(j),n,a(rational))
            d=sum((abs(z-w).upper()**2 for z,w in zip(points[jj],p)),arb(0)).upper().sqrt().upper()
            if d>=2*rr:continue
            extra=ell*a(F(abs(i-side*layers),layers))
            cost=2*rr*(d/(2*rr)).asin()+extra
            trials.append((float(cost.upper()),jj,int(j),i,str(cost.upper()),str(d),str(extra)))
    if not trials:return None
    _,j,k,i,val,d,x=min(trials)
    return dict(upper=val,chord=d,axial_leg=x,hard_mark=j,oval_mark=k,axial_fraction=[i,layers])


def check_case(c,hard,points,r,total,count,layers):
    n=len(points[0])
    if n!=count:raise ValueError('The angular covers must match exactly')
    rings=[]
    for side in range(2):
        end=[routes.oval(c,j,n,a(2*side-1)) for j in range(n)]
        cover=gate.covered(end,[a(float(c.P))*arb.pi()/n]*n)
        bounds=labels(hard[side],cover,gate.SCALE)
        bounds['short']=upper(c,points[side],side,r,n,layers)
        rings.append(bounds)
    eps=arb(1)/1000000;b=(1+eps).sqrt();floor=(1-eps).sqrt()
    ell=a(float(c.v))*(a(float(c.s1))-a(float(c.s0)))
    total_upper=arb(total['short_upper']) if total.get('has_upper') else None
    total_lower=a(F(total['all_phase_lower'])) if total.get('has_upper') else arb(0)
    tests={}
    for key in ('hausdorff','arbitrary_labels','arbitrary_phase'):
        low=[a(F(x[key])) for x in rings]
        hi=[arb(x['short']['upper']) if x['short'] else None for x in rings]
        minsum=sum(low,ell)
        # The previously registered two-outer-rim bound requires the hard labels up to rigid phase.
        # It is used only in the rigid-phase row. The previous short upper has no labeling requirement.
        if key=='arbitrary_phase':minsum=max(minsum.lower(),total_lower.lower())
        maxsum=None if any(z is None for z in hi) else sum(hi,ell)
        if total_upper is not None:
            maxsum=total_upper if maxsum is None else min(maxsum.upper(),total_upper.upper())
        comps=[(x,y) for x,y in zip(low,hi) if y is not None]
        if maxsum is not None:comps.append((minsum,maxsum))
        gaps=[((x**2-y**2)/(x**2+y**2)).lower() for x,y in comps if x+y>0]
        req=max([arb(0),*gaps])
        tests[key]=dict(leg_impossible=[bool(y is not None and x*floor>y*b) for x,y in zip(low,hi)],
                total_lower=str(minsum.lower()),total_upper=str(maxsum.upper()) if maxsum is not None else None,
                total_impossible=bool(maxsum is not None and minsum*floor>maxsum*b),relative_error_lower=str(req))
    return dict(physical_band_length=str(ell),parts=rings,windows=tests)

