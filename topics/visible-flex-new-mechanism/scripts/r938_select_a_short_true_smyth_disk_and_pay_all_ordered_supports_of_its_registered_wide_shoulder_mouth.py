"""Directed eligibility of a genuine shortened Smyth disk and the complete finite lower Fourier rim."""
from fractions import Fraction
import numpy as np
from flint import arb
import r938_check_all_pairs_of_rolling_centers_on_both_complete_finite_wide_rims_in_the_same_physical_pose as c

w=c.w
def ar(v):
    q=Fraction(v)
    return arb(q.numerator)/q.denominator

def box(q):
    return [w.down(float(q.lower())),w.up(float(q.upper()))]

def picking(v,indices):
    return [[side[indices] for side in component] for component in v]

def lower_delta(Q,r):
    a,m,l=Q.shape
    B=c.inv(r)
    def margin(sign):
        e=c.add(B, l if sign==1 else c.neg(l))
        n=c.add(B, a if sign==1 else c.neg(a))
        return min(float(e[0].min()),float(n[0].min()),float(c.sub(c.mul(e,n),w.square(m))[0].min()))
    # If this is positive, there is a transverse hard correction making 0<S_aux<I/r.
    end=float(c.sub(c.mul(l,c.sub(B,l)),w.square(m))[0].min())
    return dict(min_ell=float(l[0].min()),max_ell=float(l[1].max()),positive_auxiliary_margin=end,
                original_shape_below_bound=margin(-1),original_shape_above_negative_bound=margin(1))

def analytic_disk(Q,rq,H,scale,cut):
    rho=ar(rq);h=ar(H);s=ar(scale);a=ar(cut);B=ar(Fraction(3068,1000))/s
    if a>ar(Fraction(34,100))*s or not (B*rho<1) or not (a*B<arb.pi()/2):
        raise ValueError('Outside the true Smyth Gauss disk theorem')
    N,C=Q.N,Q.C
    sin1,cos1=box((B*a).sin()),box((B*a).cos());p=box(h-rho);ac=box(a)
    pole=[0.,0.], [0.,0.], p
    lp=c.dot(N,c.vsub(C,pole))
    nh=c.cap.norm_box([N[0],N[1],[0.,0.]])
    ch=c.cap.norm_box([C[0],C[1],[0.,0.]])
    negz=c.neg(N[2]);gap=c.sub(p,C[2])
    if min(float(negz[0].min()),float(gap[0].min()))<=0:raise ArithmeticError('Hard left orientation or center altitude changed')
    lateral=c.add(c.mul(nh,ac),c.mul(negz,box(B*a*a/2)))[1]
    l=w.down(lp[0]-np.minimum(ac[1],lateral))
    right=c.sub(c.mul(cos1,gap),c.mul(sin1,ch))[0]
    hub=(a*a+(h-rho)**2).sqrt() if h-rho-B*a*a/2>0 else h+rho+a
    return dict(pole_height=str(H),physical_scale=str(scale),physical_cut=str(cut),
                left_to_entire_disk=float(l.min()),entire_disk_to_left=float(right.min()),
                original_left_cells_at_lower_bounds=[int(np.argmin(l)),int(np.argmin(right))],
                entire_disk_center_origin_upper=box(hub)[1],horizontal_normal_excursion_upper=sin1[1],
                disk_internal_radius_lower=box(1/B)[0],all_cross_orders=bool(l.min()>0 and right.min()>0))

def self_support(Q,n,rq,limit,old_pairs=None):
    # Phi(u,v)=N(u).(C(u)-C(v)). For v reached from u, Phi_v=(N(v)-N(u)).C_v(v).
    # A double integral of N'(w).C'(v) settles a complete near strip including the diagonal.
    a=np.arange(n,dtype=int);good=-1;slope=[]
    for k in range(0,int(np.ceil(n*limit/(2*np.pi)))+2):
        v=min(float(c.dot(Q.Nu,picking(Q.Cu,(a+k)%n))[0].min()),
              float(c.dot(Q.Nu,picking(Q.Cu,(a-k)%n))[0].min()))
        if v<=0:break
        slope.append(v);good=k
    # A connecting lifted subarc of cells with circular index distance <=good uses only
    # these cells. All inner double integral pairs then have index difference <=good.
    step=w.up(float((arb.pi()/n).upper()))
    unresolved=[];bad=None;lowest=np.inf;tested=0
    def pairblocks():
        if old_pairs is None:
            for i in range(0,n,16):
                yield np.repeat(a[i:i+16],n),np.tile(a,len(a[i:i+16]))
        else:
            for p in np.array_split(old_pairs,max(1,(len(old_pairs)+1535)//1536)):
                if len(p):
                    yield np.repeat(2*p[:,0],4)+np.tile([0,0,1,1],len(p)),np.repeat(2*p[:,1],4)+np.tile([0,1,0,1],len(p))
    for i,j in pairblocks():
        d=abs(i-j);far=np.minimum(d,n-d)>good
        i,j=i[far],j[far]
        if not len(i):continue
        tested+=len(i)
        ni=picking(Q.N,i);nj=picking(Q.N,j);ci=picking(Q.C,i);cj=picking(Q.C,j)
        m=c.dot(picking(Q.Nmid,i),c.vsub(picking(Q.Cmid,i),picking(Q.Cmid,j)))
        gap=c.vsub(ci,cj)
        du=c.dot(picking(Q.Nu,i),gap)
        dv=c.dot(c.vsub(nj,ni),picking(Q.Cu,j))
        pad=w.up(step*w.up(c.maximum(du)+c.maximum(dv)))
        lower=np.maximum(w.down(m[0]-pad),c.dot(ni,gap)[0])
        lowest=min(lowest,float(lower.min()))
        b=int(np.argmin(m[1]))
        if m[1][b]<0 and (bad is None or m[1][b]<bad[0]):
            bad=[float(m[1][b]),int(2*i[b]+1),int(2*j[b]+1),2*n]
        k=lower<=0
        if k.any():unresolved.append(np.column_stack((i[k],j[k])))
    left=np.vstack(unresolved) if unresolved else np.empty((0,2),dtype=int)
    # Previously resolved blocks stay resolved when the table doubles. A prior unresolved
    # tuple is removed only by a new complete near proof or by its four directed children.
    return dict(cells=n,near_index_distance=good,near_derivative_lower=min(slope) if slope else None,
                examined_distant=len(left) if tested==0 else tested,
                far_lower=(float(lowest) if np.isfinite(lowest) else None),
                unresolved=len(left),negative_midpoint=bad,all_left_self_supports=bool(not len(left) and good>=0)),left

def record_level(Y,n,rq,previous,opts):
    tab=w.TrigTable(n,len(Y.modes));pts=w.TrigTable(2*n,len(Y.modes))
    Q=c.FourierRim(Y,0,n,tab,pts);r=box(ar(rq));Q.radius(r)
    self0,pairs=self_support(Q,n,rq,opts['local_angular_limit'],previous)
    geom=lower_delta(Q,r)
    left_bound=float(c.cap.norm_box(Q.C)[1].max())
    cuts=[]
    for h in opts['heights']:
        for scale in opts['scales']:
            for a in opts['cuts']:
                if Fraction(a)>Fraction(34,100)*Fraction(scale):continue
                z=analytic_disk(Q,rq,h,scale,a)
                z['full_hull_origin_upper']=w.up(max(left_bound,z['entire_disk_center_origin_upper'])+r[1])
                cuts.append(z)
    return dict(radius=str(rq),cells=n,curvature=geom,inner_ball_centers_left_origin_upper=left_bound,
                original_rim_origin_upper=float(c.cap.norm_box(Q.X)[1].max()),
                support=self0,whole_disks=cuts),pairs
