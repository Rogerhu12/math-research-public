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
    u=np.arange(m)*2*np.pi/m
    xs=c.jets(np.full(m,c.s0),u)[0];ys=c.jets(np.full(m,c.s1),u)[0]
    d0=cdist(X,xs);d1=cdist(ys,Y)
    l=np.argmin(d0,axis=0);h=np.argmin(d1,axis=1)
    dl=d0[l,np.arange(m)];dr=d1[np.arange(m),h]
    diff=abs(np.angle(np.exp(1j*(u[:,None]-u))))
    dmid=np.hypot(c.v*(c.s1-c.s0),c.P*diff)
    def blw(d):
        return np.where(d<2*r,2*r*np.arcsin(np.minimum(1.,d/(2*r))),np.inf)
    sums=blw(dl)[:,None]+dmid+blw(dr)[None,:]
    finite=np.flatnonzero(np.isfinite(sums))
    if not len(finite):return []
    picked=finite[np.argsort(sums.ravel()[finite])[:12]]
    return [(int(l[i]),int(i),int(j),int(h[j])) for i,j in zip(*np.unravel_index(picked,sums.shape))]


def evaluate(c,lo,up,r,cover,certificate,metric_length):
    n=len(lo);X=np.asarray([[float(z.mid()) for z in p] for p in lo])
    Y=np.asarray([[float(z.mid()) for z in p] for p in up])
    rr=a(float(r));ell=a(float(c.v))*(a(float(c.s1))-a(float(c.s0)))
    def chord(p,q):
        return sum((x-y)**2 for x,y in zip(p,q)).sqrt().upper()
    candidates=[]
    for k,i,j,l in kin(c,X,Y,cover,r):
        d=min(abs(j-i),cover-abs(j-i))
        m=(ell**2+(a(float(c.P))*2*arb.pi()*d/cover)**2).sqrt().upper()
        ds=[chord(lo[k],oval(c,i,cover,-1)),chord(oval(c,j,cover,1),up[l])]
        if all(v<2*rr for v in ds):
            candidates.append((m+sum(2*rr*(v/(2*rr)).asin() for v in ds),ds,m,(k,i,j,l)))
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

