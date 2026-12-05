"""Compare every material phase with true short routes using only two hard rims and a rigid cylinder."""
from fractions import Fraction as F
import numpy as np
from flint import arb,acb
from scipy.spatial.distance import cdist
import r938_bound_the_distances_between_all_marked_hard_rim_pairs_through_an_exact_nonround_cylindrical_band as gate
import r938_insert_a_true_constant_speed_nonround_cylinder_between_two_registered_polar_rims_and_compute_its_separation_cost as core
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as hard
a=gate.a


def restore(rec):
    q=rec['dyadic_quaternion'];A,B,C,D=q
    n=sum(v*v for v in q)
    matrix=[[n-2*(B*B+C*C),2*(A*B-C*D),2*(A*C+B*D)],
            [2*(A*B+C*D),n-2*(A*A+C*C),2*(B*C-A*D)],
            [2*(A*C-B*D),2*(B*C+A*D),n-2*(A*A+B*B)]]
    R=[[F(z,n) for z in row] for row in matrix]
    s0,s1=rec['interval']
    return core.Cylinder(rec['center'],R,q,rec['e'],rec['material_speed'],rec['phase'],s0,s1,
                         float(F(rec['physical_length'])/(F(s1)-F(s0))))


def oval(c,j,m,sign):
    e,P=a(float(c.e)),a(float(c.P))
    th=2*arb.pi()*j/m+a(float(c.phase));z=acb(th.cos(),th.sin())
    ell=(a(float(c.s1))-a(float(c.s0)))*a(float(c.v))
    g=P*(e/z+(1-e**2)*(z*e.sqrt()).atanh()/e.sqrt())
    vec=[g.real,g.imag,sign*ell/2]
    return [a(float(k))+sum(a(v)*w for v,w in zip(row,vec)) for k,row in zip(c.center,c.matrix)]


def kin(c,X,Y,m,r):
    from scipy.spatial import cKDTree
    count=12
    u=np.arange(m)*2*np.pi/m
    centers=c.jets(np.full(m,c.mid),u)[0]
    axial=c.v*(c.s1-c.s0)
    marks=np.arange(count+1)
    heights=axial*(marks/count-.5)
    points=centers[None]+heights[:,None,None]*c.R[:,2]
    dl,l=cKDTree(X).query(points);dr,h=cKDTree(Y).query(points)
    diff=c.P*abs(np.angle(np.exp(1j*(u[:,None]-u))))
    def blw(d):
        return np.where(d<2*r,2*r*np.arcsin(np.minimum(1.,d/(2*r))),np.inf)
    left,right=blw(dl),blw(dr);proposals=[]
    for a in marks:
        for b in marks:
            sums=left[a,:,None]+np.hypot(heights[a]-heights[b],diff)+right[b,None,:]
            pick=int(sums.argmin());value=float(sums.flat[pick])
            if not np.isfinite(value):continue
            i,j=np.unravel_index(pick,sums.shape)
            proposals.append((value,(int(l[a,i]),int(i),int(j),int(h[b,j]),int(a),int(b),count)))
    return [representative for _,representative in sorted(proposals)[:18]]


def evaluate(c,lo,up,r,cover,certificate,metric_length):
    n=len(lo);X=np.asarray([[float(z.mid()) for z in p] for p in lo])
    Y=np.asarray([[float(z.mid()) for z in p] for p in up])
    rr=a(float(r));ell=a(float(c.v))*(a(float(c.s1))-a(float(c.s0)))
    def chord(p,q):
        return sum((x-y)**2 for x,y in zip(p,q)).sqrt().upper()
    candidates=[]
    for k,i,j,l,sa,sb,N in kin(c,X,Y,cover,r):
        d=min(abs(j-i),cover-abs(j-i))
        m=((ell*a(F(sa-sb,N)))**2+(a(float(c.P))*2*arb.pi()*d/cover)**2).sqrt().upper()
        ds=[chord(lo[k],oval(c,i,cover,a(F(2*sa-N,N)))),chord(oval(c,j,cover,a(F(2*sb-N,N))),up[l])]
        if all(v<2*rr for v in ds):
            candidates.append((m+sum(2*rr*(v/(2*rr)).asin() for v in ds),ds,m,(k,i,j,l,sa,sb,N)))
    if not candidates:return dict(has_upper=False)
    U,ds,m,ids=min(candidates,key=lambda q:float(q[0].upper()));U=U.upper()
    low=a(F(certificate['best_registration_lower']));eps=arb(1)/1000000
    fac=((1+eps)/(1-eps)).sqrt().upper()
    ratio=(low**2-U**2)/(low**2+U**2)
    # Under a rigid displacement of the cylinder of at most d on the whole band, the two outer
    # distances in every lower leg each lose at most d. The two upper BLW chords each gain at most d.
    def fairly_close(d):
        ext=[z+a(d) for z in ds]
        return all(z<2*rr for z in ext) and low-2*a(d)>fac*(m+sum(2*rr*(z/(2*rr)).asin() for z in ext))
    lowd,highd=F(0),F(1,4)
    if fairly_close(lowd):
        for _ in range(38):
            mid=(lowd+highd)/2
            if fairly_close(mid):lowd=mid
            else:highd=mid
    return dict(has_upper=True,hard_count=n,cylinder_count=cover,indices=ids,chord_upper=list(map(str,ds)),
                exact_cylinder_segment_upper=str(m),short_upper=str(U),radius_lower=float(r),
                all_phase_lower=str(low),any_rotational_metric_excluded=bool(low>fac*U),
                one_ppm_gap=str((low-fac*U).lower()),rigid_cylinder_movement=str(lowd),
                relative_error_lower=str(max(arb(0),ratio.lower())),
                selected_metric_excluded=bool(U<(1-eps).sqrt()*a(F(metric_length))))


def slope_windows(c,low,up,n,r):
    lo,hi=[np.asarray([[float(v.mid()) for v in p] for p in group]) for group in (low,up)]
    u=2*np.pi*np.arange(n)/n
    xy=core.section(u+c.phase,c.e,1.)[0]
    base=np.column_stack((xy.real,xy.imag,np.zeros(n)))@c.R.T
    axis=c.R[:,2];half=c.v*(c.s1-c.s0)/2
    z0=c.center+c.P*base-half*axis;z1=c.center+c.P*base+half*axis
    # Centers of the known hard-mark pair that most tightly constrain the separation of the rigid oval.
    return lo,hi,base,axis

