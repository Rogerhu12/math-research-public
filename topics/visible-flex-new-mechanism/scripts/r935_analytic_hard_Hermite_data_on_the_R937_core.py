"""Outward analytic hard-density 0/1/2 data for the shared R937 core and its literal Hermite interior."""
from fractions import Fraction as Q
from math import comb
from r894_certified_mass_energy_on_registered_tangent_boxes import interval
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import zero,one,poscube
from r933_directed_shared_hermite_and_fourier_density import (
    CZ,complex_box,real,scale,add,scalar,product,total,Piecewise)

A=Q(1,1024);B=1-A/39;L=B-A;W=Q(39,50)
def scalar3(x):return (interval(x),zero,zero,zero)
def plus(x,y):return tuple(a+b for a,b in zip(x,y,strict=True))
def scaled(x,a):return tuple(t*a for t in x)
def times(x,y):return tuple(sum((x[i]*y[n-i] for i in range(n+1)),zero) for n in range(4))
def exponent(x,p):
    k=x[0]
    if k.lo<=0:raise ArithmeticError('formal positive meridian branch lost')
    if p==Q(1,3):v=poscube(k)
    elif p==Q(-1,2):v=one/k.sqrt()
    elif p==Q(-2,3):v=one/poscube(k).sq()
    else:raise ValueError('unsupported analytic power')
    z=scaled((zero,*x[1:]),one/k);power=scalar3(1);ans=scalar3(1);coef=Q(1)
    for j in range(1,4):
        power=times(power,z);coef*=Q(p-j+1,j)
        ans=plus(ans,scaled(power,coef))
    return scaled(ans,v)


def rho_data():
    # Taylor series in the normalized core u about its upper endpoint.
    w=(interval(A),interval(-39*L),zero,zero)
    g=plus(scalar3(2),scaled(w,-1));c=exponent(g,Q(1,3))
    w2=times(w,w);w3=times(w,w2)
    f=plus(scalar3(1),scaled(times(w3,g),-1))
    fp=plus(scaled(times(w2,g),3),scaled(w3,-1))
    z=plus(scalar3(1),scaled(times(w,c),-1))
    zp=plus(c,scaled(times(w,exponent(g,Q(-2,3))),Q(-1,3)))
    f2=times(f,f);f3=times(f2,f)
    radius=plus(scalar3(Q(41,50)),scaled(times(f3,z),Q(-1,50)))
    rp=scaled(plus(scaled(times(times(f2,fp),z),3),times(f3,zp)),Q(-1,50))
    dz=scaled(fp,Q(1,100));inv_speed=exponent(plus(times(rp,rp),times(dz,dz)),Q(-1,2))
    return plus(radius,scaled(times(dz,inv_speed),Q(21,200)))


def edges(delta):
    R,a,b,c=rho_data();mu=-R*a
    d1=-a.sq()-2*R*b;d2=-6*a*b-6*R*c
    result=[]
    for m,m1,m2 in [(interval(L*W*Q(33,40)),zero,zero),(mu,d1,d2)]:
        h=(m-delta).sqrt();hx=m1/(2*h)
        result.append((h,hx,(m2-2*hx.sq())/(2*h)))
    return result


def hermite(J,i,a,b,delta):
    h=b-a;out={};m=(J.shape[-1]-1)//2;ends=edges(delta)
    for k in range(-m,m+1):
        left=[complex_box(z) for z in J[i,:,k+m]]
        right=[complex_box(z) for z in J[i+1,:,k+m]]
        if i==0:left[:]=[real(z) if not k else CZ for z in ends[0]]
        if i+2==len(J):right[:]=[real(z) if not k else CZ for z in ends[1]]
        l0,l1,l2=left;r0,r1,r2=right
        c1=scale(l1,h);c2=scale(l2,h*h/2)
        v=add(r0,scale(add(add(l0,c1),c2),-1))
        dv=add(scale(r1,h),scale(add(c1,scale(c2,2)),-1))
        ddv=add(scale(r2,h*h),scale(c2,-2))
        coeff=(l0,c1,c2,add(add(scale(v,10),scale(dv,-4)),scale(ddv,Q(1,2))),
              add(add(scale(v,-15),scale(dv,7)),scale(ddv,-1)),
              add(add(scale(v,6),scale(dv,-3)),scale(ddv,Q(1,2))))
        for j,z in enumerate(coeff):out[(j,k)]=z
    return out



def exact_density(data,delta):
    cuts=[Q(float(v)) for v in data['cuts']]
    j=data['receipt']['common_square_root_jets'];out=[]
    m=(j.shape[-1]-1)//2
    if (j.shape[-1]!=2*m+1 or (j[:,:,m].imag!=0).any() or
        any((j[:,:,m-k]!=j[:,:,m+k].conj()).any() for k in range(1,m+1))):
        raise ValueError('positive real square requires exact stored Hermitian data at every common knot')
    for i,(a,b) in enumerate(zip(cuts[:-1],cuts[1:],strict=True)):
        h=hermite(j,i,a,b,delta)
        out.append(total(product(h,h),scalar(delta)))
    return Piecewise(cuts,out)
