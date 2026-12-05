"""All-circle distance lower bounds for a closed carrier containing the prescribed separating cylindrical band."""
from math import isqrt
from fractions import Fraction as F
import numpy as np
from flint import arb, acb
import r938_move_the_intrinsic_pole_before_immersing_the_complete_nonround_spherical_cap_and_transport_its_true_two_jets as hard
import r938_fit_a_smooth_ambient_barrier_inside_the_complete_diameter_slabs_of_two_reflected_nonround_polar_caps as barrier
a=barrier.a
SCALE=2**24


def covered(points, errors):
    coords=[];radii=[]
    for x,err in zip(points,errors,strict=True):
        ints=[round(float(v.mid())*SCALE) for v in x]
        if max(map(abs,ints))>=4*SCALE:raise ArithmeticError('Integer squared-distance budget')
        # Enclose both the representative and its entire angular cell in the same Euclidean ball.
        delta=sum(abs(v-a(F(n,SCALE))).upper()**2 for v,n in zip(x,ints)).upper().sqrt()
        rad=barrier.upper(err+delta,SCALE)*SCALE
        if rad.denominator!=1:raise ArithmeticError('Integer covering radius')
        coords.append(ints);radii.append(int(rad))
    return np.array(coords,dtype=np.int64),np.array(radii,dtype=np.int64)


def integer_distances(first,second):
    x,r=first;y,s=second
    v=x[:,None]-y[None,:];dd=np.sum(v*v,axis=-1)
    lower=np.array([isqrt(int(le)) for le in dd.ravel()],dtype=np.int64).reshape(dd.shape)
    return np.maximum(0,lower-r[:,None]-s[None,:])


def cylindrical_cells(c,m):
    e,P=a(float(c.e)),a(float(c.P));t=e.sqrt();phase=a(float(c.phase))
    M=[[a(f) for f in row] for row in c.matrix]
    center=[a(float(v)) for v in c.center]
    ell=a(float(c.v))*(a(float(c.s1))-a(float(c.s0)))
    bands=[[],[]]
    for j in range(m):
        arg=2*arb.pi()*j/m+phase;z=acb(arg.cos(),arg.sin())
        p=P*(e/z+(1-e*e)*(z*t).atanh()/t)
        for i,az in enumerate((-ell/2,ell/2)):
            local=[p.real,p.imag,az]
            bands[i].append([base+sum(v*w for v,w in zip(row,local)) for base,row in zip(center,M)])
    bound=P*arb.pi()/m
    rr=[covered(s,[bound]*m) for s in bands]
    middle=[]
    for d in range(m):
        angle=max(min(d,m-d)-1,0)*2*arb.pi()/m
        length=(ell**2+(P*angle)**2).sqrt().lower()
        n=int(np.floor(float(length)*SCALE))-2
        if not a(F(n,SCALE))<length:raise ArithmeticError('Rounded intrinsic cylinder distance')
        middle.append(max(0,n))
    k=np.arange(m)
    return rr,np.asarray(middle,dtype=np.int64)[(k[:,None]-k)%m]


def hard_cells(native,ring,cap,n):
    rows,u2,_=hard.ends.lower_rims(native,ring,n)
    half=arb.pi()/n
    low=covered([row[0] for row in rows],[half*row[2]+half**2*u2/2 for row in rows])
    e=hard.Exact(cap);cut=a(float(cap.cut));radius=a(float(cap.S))*cut.sin()*half
    up=covered([e.point(cut,2*arb.pi()*j/n) for j in range(n)],[radius]*n)
    return low,up


def full_passage(c,low,up,m,metric_length):
    cylinders,middle=cylindrical_cells(c,m)
    first=integer_distances(low,cylinders[0]);last=integer_distances(cylinders[1],up)
    n=len(low[0])
    if len(up[0])!=n:raise ValueError('The two hard angular partitions must agree')
    via=np.stack([(first[i,:,None]+middle).min(axis=0) for i in range(n)])
    dist=np.stack([(via[i,:,None]+last).min(axis=0) for i in range(n)])
    # The lower mark is the center of each lower cell. A constant relative phase lies
    # within half a cell of one integer offset, covering the upper partner of EVERY mark.
    marks=np.arange(n)
    shift=[]
    for sign in (-1,1):
        shift.append([int(dist[marks,(k+sign*marks)%n].max()) for k in range(n)])
    minimum=min(min(row) for row in shift)
    L=a(metric_length)
    return dict(hard_cells=n,middle_cells=m,scale=SCALE,free_ends_lower=str(F(int(dist.min()),SCALE)),
                best_registration_lower=str(F(minimum,SCALE)),registered_minima=[str(F(min(row),SCALE)) for row in shift],
                one_ppm_selected_g_excluded=bool(a(F(minimum,SCALE))>(1+arb(1)/1000000).sqrt()*L),
                angular_phase_lower_units=shift,condition='Embedded separating band and marked rotational meridians')
