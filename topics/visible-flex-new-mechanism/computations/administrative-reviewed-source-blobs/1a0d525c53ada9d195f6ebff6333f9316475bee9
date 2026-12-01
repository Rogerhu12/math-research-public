"""Exact endpoint and material budgets for rigid disks on the original flat B11 annulus."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial,isqrt
import numpy as np
from r940b_exact_seven_radial_tangents_on_the_flat_upper_annulus_of_the_two_returned_endpoint_bodies import circle
from r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks import LENGTH,key


def atan_interval(x):
    z=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(40))
    return z,z+x**81/81


def trig_error(x,target,odd):
    n=56
    v=sum((-1)**j*x**(2*j+odd)/factorial(2*j+odd) for j in range((n-odd)//2+1))
    return abs(v-target)+abs(x)**(n+1)/factorial(n+1)


def root_upper(x):
    d=1<<50;n=isqrt((x.numerator*d*d)//x.denominator)
    return Q(n+int(n*n*x.denominator<x.numerator*d*d),d)


L=Q(float(LENGTH))
_a,_b=atan_interval(Q(1,5));_c,_d=atan_interval(Q(1,239))
PLO,PHI=16*_a-4*_d,16*_b-4*_c


def polar(tag):
    w,p,sg=tag;v=atan_interval(w);co,si=circle(p)
    return [2*L*v[0]/PHI,2*L*v[1]/PLO],(sg*co,sg*si)


def separation(r,u,s,v):
    radial=max(Q(0),r[0]-s[1],s[0]-r[1]);angular=max(abs(x-y) for x,y in zip(u,v,strict=True))
    return max(radial,min(r[0],s[0])*angular)


def prepare(labels,model,receipt):
    centres=[];directions=[];radii=[];clear=[];errors=[]
    for w,p,sg in labels:
        r,(co,si)=polar((w,p,sg))
        lab=key(('upper-disk',float(sum(r)/2),float(np.arctan2(float(si),float(co)))))
        rr=Q(lab[1]);theta=Q(lab[2])
        err=max(abs(rr-q) for q in r)+r[1]*(trig_error(theta,co,0)+trig_error(theta,si,1))
        centres.append(lab);directions.append((co,si));radii.append(r);errors.append(err)
        clear.extend([r[0]-Q(305,1000)-err,Q(113,100)-r[1]-err])
    for i,j in combinations(range(len(centres)),2):
        # Exact polar chord squared is (ri-rj)^2 + ri*rj*|ui-uj|^2.
        distance=separation(radii[i],directions[i],radii[j],directions[j])-errors[i]-errors[j]
        clear.append(distance/2)
    if not clear or min(clear)<=0:raise ArithmeticError('no disjoint strictly interior finite disk system')
    initial=Q(receipt['initial_diameter_upper']);m=initial*Q(receipt['material_over_whole_D_lower'])
    E=initial*Q(receipt['image_over_whole_D_lower'])
    h=min(Q(float(v)) for v in model['squared_radii'])
    Ds=[Q(v['upper']) for v in receipt['endpoint_diameters']]
    K=[1+3*PHI*D*root_upper(1/h)/L for D in Ds]
    geom=min(clear);rmax=geom
    if m>3*initial/10:rmax=min(rmax,(m-3*initial/10)/(sum(K)+3*K[0]/5))
    elif m>0:rmax=min(rmax,m/(2*sum(K)))
    if E>0:rmax=min(rmax,E/(2*sum(K)))
    scale=1<<45
    r=Q((rmax*scale/2).__floor__(),scale)
    error=Q(-(-max(errors)*scale).__floor__(),scale)
    if not r>4*error:raise ArithmeticError('no certified positive plateau about the exact witnesses')
    return centres,r,dict(initial=initial,material=m,image=E,K=K,
        clearance_lower=Q((geom*scale).__floor__(),scale),
        exact_witness_to_binary_center_upper=error)


def account(bounds,r):
    K=bounds['K'];du=bounds['initial']+2*K[0]*r
    m=max(Q(0),bounds['material']-sum(K)*r);e=max(Q(0),bounds['image']-sum(K)*r)
    digits=1<<48
    up=Q(-(-du*digits).__floor__(),digits)
    down=lambda x:Q((x*digits).__floor__(),digits)
    mm=down(m/up);ee=down(e/up)
    return dict(radius=str(r),initial_diameter_upper=str(up),material_over_whole_D_lower=str(mm),
                image_over_whole_D_lower=str(ee),material_threshold=mm>=Q(3,10),strict_image=ee>0,
                position_error_uppers=[str(Q(-(-k*r*digits).__floor__(),digits)) for k in K])


def outside(candidates,centres,radius,error):
    sites=[polar(c) for c in centres];accepted=[]
    for c in candidates:
        r,u=polar(c)
        if all(separation(r,u,s,v)>radius+error for s,v in sites):accepted.append(c)
    return accepted
