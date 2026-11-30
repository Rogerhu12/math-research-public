"""A complete Cartesian material disk for C, with the given physical seam jets and an exact polynomial planar collar."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb,factorial
import numpy as np
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import L,radial,reference
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


HARD=1.13
DEPTH=1.24
LOWER=2.37
UPPER=2.87
TOTAL=LOWER+DEPTH+L+UPPER+DEPTH-HARD
BAND=1/128.
FREE=('lower-flat','lower','tube','upper','upper-flat')


def ramp(t,lo,hi):
    a=np.clip((t-lo)/(hi-lo),0.,1.);v=a*(1-a)
    return (a**5*(126+a*(-420+a*(540+a*(-315+70*a)))),630*v**4/(hi-lo),
            2520*v**3*(1-2*a)/(hi-lo)**2)


def old_from_disk(u):
    # x_star-u has a third-order zero on the held boundary. Its derivative has a signed fourth-degree formula.
    s=(TOTAL+HARD)/TOTAL
    diff=s*(1-u)**3*(3*u*u+9*u+8)/8
    first=-(15*s/8)*(1-u*u)**2
    second=(15*s/2)*u*(1-u*u)
    w,wp,wpp=ramp(u,1-3*BAND,1-2*BAND)
    return u+w*diff,1+wp*diff+w*first,wpp*diff+2*wp*first+w*second


def material_x(k,t):
    t=np.asarray(t);zeros=np.zeros_like(t);one=np.ones_like(t)
    if k=='lower-flat':return t/TOTAL,one/TOTAL,zeros
    if k=='tube':return (LOWER+DEPTH+L-t)/TOTAL,-one/TOTAL,zeros
    if k=='upper-flat':return 1+(HARD-t)/TOTAL,-one/TOTAL,zeros
    if k not in ('upper','lower'):raise ValueError('unknown patch')
    val,scatter=np.unique(t,return_inverse=True);rr=reference(k,val,0*val)
    z=rr[:,[0,1,3],2];r=rr[:,[0,1,3],0]
    if k=='upper':
        a=z-r;a[:,0]+=LOWER+DEPTH+L+UPPER
    else:
        a=z+r;a[:,0]+=DEPTH-radial(np.array([L]))[3][0]
    return tuple((a[scatter,j]/TOTAL) for j in range(3))


def disk_coordinate(k,t):
    x,xt,xtt=material_x(k,t);u=x.copy();ids=(x>1-3*BAND)&(x<=1)
    up=np.ones_like(x);upp=np.zeros_like(x)
    if np.any(ids):
        raw=x[ids];v=raw.copy()
        for _ in range(6):
            h,g,_=old_from_disk(v);v-=(h-raw)/g
        h,g,g2=old_from_disk(v)
        if np.max(abs(h-raw))>2e-13 or np.min(g)<=0:raise ValueError('uncertified finite radial inversion')
        u[ids]=v;up[ids]=1/g;upp[ids]=-g2/g**3
    return u,up*xt,upp*xt**2+up*xtt


def physical_labels(u):
    x=old_from_disk(u)[0]
    lo=np.array([0.,0.,0.,0.,HARD]);hi=np.array([.32,1.,L,1.,1.66]);orientation=np.array([1,-1,-1,1,-1])
    ends=np.array([float(material_x(k,np.array([hi[i] if orientation[i]>0 else lo[i]]))[0][0])
                   for i,k in enumerate(FREE)])
    which=np.searchsorted(ends[:-1],x)
    for i,k in enumerate(FREE):
        ids=np.flatnonzero(which==i)
        if not len(ids):continue
        target,inverse=np.unique(x[ids],return_inverse=True)
        if k=='lower-flat':t=TOTAL*target
        elif k=='upper-flat':t=HARD+(1-target)*TOTAL
        elif k=='tube':t=LOWER+DEPTH+L-TOTAL*target
        else:
            a=lo[i]+0*target;b=hi[i]+0*target
            left=material_x(k,a[:1])[0][0];right=material_x(k,b[:1])[0][0]
            t=a+(b-a)*(target-left)/(right-left)
            for _ in range(45):
                value,first,_=material_x(k,t);r=value-target
                if np.max(abs(r))<3e-14:break
                positive=orientation[i]*r>0
                b=np.where(positive,t,b);a=np.where(positive,a,t);new=t-r/first
                t=np.where(abs(r)<3e-14,t,np.where((new>a)&(new<b),new,(a+b)/2))
            if np.max(abs(material_x(k,t)[0]-target))>5e-13:raise ArithmeticError('actual shoulder inverse did not converge')
        yield k,ids,t[inverse]


@lru_cache(maxsize=1)
@measured('C_exact_quintic_cardinal_basis_on_a_unit_square_power_and_Bernstein_coefficients')
def cardinal():
    # Offsets -2,...,3 about the cell floor, independently in both disk coordinates.
    A=[];B=[]
    for k in range(-2,4):
        power=[Q(comb(5,j)*sum((-1)**i*comb(6,i)*(3-k-i)**(5-j) for i in range(4-k)),factorial(5)) for j in range(6)]
        bern=[sum(Q(comb(h,j),comb(5,j))*power[j] for j in range(h+1)) for h in range(6)]
        A.append(power);B.append(bern)
    return np.array(A,float).T,np.array(B,float).T,B
