"""A directed two-height enclosure of the whole selected static projective elliptic surface."""
from fractions import Fraction as Q
from functools import lru_cache
from heapq import heappush, heappop
from r935_all_initial_quartic_normal_balls_by_two_meridian_variables import I
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F
from r935_the_two_parities_of_the_forced_projective_meridian import constants


def reciprocal(x):
    if x.a<=0:raise ArithmeticError('positive denominator required')
    return I(1/x.b,1/x.a)


def close_middle(model,axis,prior,budget,target):
    alpha,scale=constants(model['projective_half_parameter'])
    b=F(model['b']);ax,ay,az=map(F,axis)
    A=min(ax,ay)**2;B=max(ax,ay)**2;C=az**2
    aa=b+(1-b)*alpha**2;ab=2*alpha;ac=1-b+b*alpha**2
    coefficients=(aa,ab,ac-aa,-ab,-ac)
    @lru_cache(maxsize=50000)
    def level(l,r):
        z=I(l,r);zz=z.sq()
        h=I((l+alpha)/(1+alpha*l),(r+alpha)/(1+alpha*r))
        den=(1+alpha*z).sq()
        inv=reciprocal(den)
        base=b+(1-b)*h.sq()
        P=(1-zz)*base
        dp=-2*z*base+2*(1-b)*(1-zz)*h*(scale**2)*inv
        n=(4*P*(1/B)+dp.sq()*(1/C)).sqrt().a
        return z,P,dp,P.sqrt(),n,inv,(I(1),z,zz,zz*z)
    def cell(zz,ww):
        z,P,dp,rz,n,_,zp=level(*zz)
        w,_,_,rw,_,inv,wp=level(*ww)
        first=I(0);second=I(0)
        for j in range(1,len(coefficients)):
            first+=coefficients[j]*sum(zp[j-1-i]*wp[i] for i in range(j))
            second+=coefficients[j]*sum((j-1-i)*zp[j-2-i]*wp[i] for i in range(j-1))
        dv=2*alpha+alpha**2*(z+w)
        f=(first-P*dv)*inv
        q=(second-P*alpha**2-dp*dv)*inv
        radii=rz.b+rw.b
        x0=f.sq().a/radii**2 if radii else Q(0)
        ratio=max(1/A,max(abs(q.a-x0),abs(q.b-x0))/(A*x0+C))
        tau=n/(2*ratio)
        dia=B*radii**2+C*(w-z).sq().b
        mid1=sum(zz)/2;mid2=sum(ww)/2
        rad=level(mid1,mid1)[3].a+level(mid2,mid2)[3].a
        dlow=B*rad**2+C*(mid2-mid1)**2
        return tau,dia,dlow
    lower_radius=Q(prior['middle_reach_lower'])
    upper_diameter=Q(prior['middle_diameter_upper'])
    active={};tauheap=[];dheap=[]
    count=0;witness_d2=4*C;witness=[Q(-1),Q(1)]
    def add(zz,ww):
        nonlocal count,witness_d2,witness
        radius,diam,achieved=cell(zz,ww)
        token=count;count+=1
        active[token]=(zz,ww)
        heappush(tauheap,(radius,token));heappush(dheap,(-diam,token))
        if achieved>witness_d2:
            witness_d2=achieved;witness=[sum(zz)/2,sum(ww)/2]
    def current():
        while tauheap[0][1] not in active:heappop(tauheap)
        while dheap[0][1] not in active:heappop(dheap)
        t,ti=tauheap[0];nd,di=dheap[0]
        return max(t,lower_radius),min(upper_diameter,I(-nd).sqrt().b),ti,di
    add((Q(-1),Q(1)),(Q(-1),Q(1)))
    iteration=0
    while count+2<=budget:
        t,d,rt,rd=current()
        if t>=target*d:break
        i=rd if iteration%5==4 else rt;iteration+=1
        zz,ww=active.pop(i)
        if zz[1]-zz[0]>=ww[1]-ww[0]:
            m=sum(zz)/2;add((zz[0],m),ww);add((m,zz[1]),ww)
        else:
            m=sum(ww)/2;add(zz,(ww[0],m));add(zz,(m,ww[1]))
    t,d,rt,rd=current()
    return dict(profile= 'binary quartic and rational positive boost in the stored descriptor',
                method='one ordered pair of heights covers every actual azimuth on both elliptic levels',
                rectangles_assessed=count,remaining_partition_size=len(active),fraction_target=str(target),
                previous_global_bounds=[str(lower_radius),str(upper_diameter)],
                whole_static_radius_lower=str(t),whole_static_diameter_upper=str(d),
                diameter_witness_levels=list(map(str,witness)),whole_static_diameter_lower=str(I(witness_d2).sqrt().a),
                ratio_lower=str(t/d),one_tenth_proved=bool(10*t>=d),stronger_requested_target_proved=bool(t>=target*d),
                minimum_raw_radius_cell=[list(map(str,v)) for v in active[rt]],
                maximum_raw_diameter_cell=[list(map(str,v)) for v in active[rd]])
