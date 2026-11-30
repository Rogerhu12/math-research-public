"""Cartesian periodic controls, the R921 angular arclength map and a shared positive Fourier clock."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
import numpy as np
from r859_material_two_jets_with_variations import Jet,variable
from r938_registered_positive_axis_and_both_directed_hard_collar_frames import base,columns,PHI,EPS,L
from r938_balanced_three_moment_clock_and_cartesian_angular_primitive import (
    ZERO,N,YGRID,series,avg,dot,basis,compose,eval_coeff,hard_derivatives,bank as seed_coefficients)
from r938_two_buffered_spaces_without_the_retired_R924_reference import profile

NROOT=20
DEG=42
LABELS=[('cartesian_raw_ring',j,mode,k) for j in range(3)
        for mode in ('cos1','sin1','cos2','sin2') for k in range(3)]
VERSION='R938-R921-periodic-Cartesian-ring-on-both-buffered-radii-v1'


def real_table(coeff,y):
    e=basis(y,coeff[ZERO].shape[1]-1)
    return Jet(coefficients={k:eval_coeff(v,y,e,0) for k,v in coeff.items()})


def sample_coeff(v,count,deg,known=None):
    return series(v,count,deg,known)


@lru_cache(maxsize=64)
def bank(sb,qb,db):
    s=np.frombuffer(sb,'<f8');q=np.frombuffer(qb,'<f8').reshape(3,4,3)
    d=np.zeros_like(q) if db is None else np.frombuffer(db,'<f8').reshape(q.shape)
    n=len(s);y=np.broadcast_to(YGRID,(n,N));_,seed,_=seed_coefficients(sb,columns(np.zeros(36)),None)
    P=[real_table(v,y) for v in seed]
    raw=(variable(s[:,None],(1,0,0))-EPS)/(L-2*EPS)
    u=raw.where(raw.value>0.,0.).where(raw.value<1.,1.)
    gate=64*u**3*(1-u)**3
    # Position uses cos(n theta)-1 and sin(n theta), with theta=0 at the original fixed axis.
    tangent=(-np.sin(y),np.cos(y),-2*np.sin(2*y),2*np.cos(2*y))
    for j in range(3):
        weight=gate*comb(2,j)*u**j*(1-u)**(2-j)
        for m in range(4):
            for k in range(3):
                if q[j,m,k] or d[j,m,k]:
                    P[k]+=weight*Jet(coefficients={ZERO:q[j,m,k],(0,0,1):d[j,m,k]})*tangent[m]
    return projected_clock(P,y)


def exact_positive_floor(root,clock):
    """Exact rational fallback for the stored binary clock, including FFT projection and division errors."""
    def pair(z):return Q.from_float(float(z.real)),Q.from_float(float(z.imag))
    def product(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    r={0:(pair(root[0])[0],Q(0))}
    for j in range(1,len(root)):
        x,y=pair(root[j]);r[j]=(x,y);r[-j]=(x,-y)
    c=[]
    for k in range(len(clock)):
        terms=[product(w,r[k-j]) for j,w in r.items() if k-j in r]
        c.append((sum(z[0] for z in terms),sum(z[1] for z in terms)))
    eps=Q(1,2**30);mean=eps+c[0][0]
    debt=abs(pair(clock[0])[0]-1)
    for k in range(1,len(clock)):
        x,y=pair(clock[k]);u,v=c[k]
        debt+=2*(abs(x-u/mean)+abs(y-v/mean))
    lower=eps/mean-debt
    if lower<=0:raise ArithmeticError('rounded Fourier coefficients do not establish positive clock')
    return np.nextafter(float(lower),0.)


def projected_clock(P,y):
    n=len(y);p2=dot(P,P)
    if not np.isfinite(p2.value).all():raise ValueError('nonfinite raw Cartesian squared speed')
    reg=2.**-30
    speed=(p2+reg**2).sqrt()
    root_coeff=sample_coeff(speed.sqrt(),n,NROOT)
    root=real_table(root_coeff,y)
    # A regularized positive finite speed for every angle, with the hard unit speed fixed.
    speed_hat=(reg+root*root)/(reg+np.sqrt(1.+reg**2))
    mean=avg(speed_hat,n)
    rho=sample_coeff(speed_hat/mean,n,2*NROOT,1.)
    prim=[sample_coeff(v/mean,n,DEG,0.) for v in P]
    actual_mean=np.asarray(mean.value).reshape(-1)
    size=256;yy=np.broadcast_to(2*np.pi*np.arange(size)/size,(n,size))
    e=basis(yy,DEG);weight=eval_coeff(rho[ZERO],yy,e,0)
    derivative=np.stack([eval_coeff(v[ZERO],yy,e,0) for v in prim],axis=-1)
    residual=np.sum(derivative*derivative,axis=-1)-weight*weight
    coeff=np.fft.rfft(residual,axis=1)/size
    spectral=np.abs(coeff[:,0])+2*np.sum(np.abs(coeff[:,1:]),axis=1)
    derivative_bound=2*np.sum(np.abs(rho[ZERO][:,1:])*np.arange(1,2*NROOT+1),axis=1)
    measured_lower=np.min(weight,axis=1)-np.pi/size*derivative_bound
    for i in np.flatnonzero(measured_lower<=0):
        measured_lower[i]=exact_positive_floor(root_coeff[ZERO][i],rho[ZERO][i])
    if not np.isfinite(spectral).all():
        raise ValueError('nonfinite Cartesian angle comparison')
    data=dict(minimum_raw_sample_speed=float(np.sqrt(np.maximum(0.,p2.value.min()))),
              lower_density=float(np.min(measured_lower)),positive_polynomial_floor=float(reg/(reg+np.sqrt(1+reg**2))/max(actual_mean)),
              angular_relative_gram_spectral_estimate=float(np.max(spectral/measured_lower**2)),
              squared_speed_coefficient_one_norm_max=float(max(spectral)),
              radial_nodes=n,corrected_raw_means=[float(np.max(np.abs(avg(z,n).value))) for z in P],
              speed_root_degree=NROOT,speed_degree=2*NROOT,raw_tangent_degree=DEG,
              arithmetic='binary64 Fourier coefficient estimate at these radial labels; no outward rounding')
    return rho,prim,data


@lru_cache(maxsize=80)
def inverse(sb,qb,pk):
    return solve_angle(bank(sb,qb,None)[0],np.frombuffer(pk,'<f8'))


def solve_angle(clock,p):
    c=clock[ZERO];angle=np.mod(p-PHI,2*np.pi)[None,:]
    y=np.broadcast_to(angle,(len(c),angle.shape[1])).copy();lo=np.zeros_like(y);hi=np.full_like(y,2*np.pi)
    for _ in range(64):
        e=basis(y,2*NROOT);err=eval_coeff(c,y,e,-1)-angle;speed=eval_coeff(c,y,e,0)
        if np.any(speed<=0):raise ArithmeticError('finite material inverse lost positive speed')
        if np.max(abs(err))<=6.e-15:break
        lo=np.where(err<0,y,lo);hi=np.where(err>=0,y,hi);step=y-err/speed
        y=np.where(np.abs(err)<=4.e-15,y,np.where((step>=lo)&(step<=hi),step,(lo+hi)/2))
    residue=float(np.max(abs(eval_coeff(c,y,basis(y,2*NROOT),-1)-angle)))
    if residue>4.e-13 or not np.isfinite(residue):raise ArithmeticError('unresolved true finite angular map')
    return y,residue


@lru_cache(maxsize=72)
def cached(sb,pk,qb,db):
    s=np.frombuffer(sb,'<f8');p=np.frombuffer(pk,'<f8');variation=db is not None
    rho,P,_=bank(sb,qb,db);y,_=inverse(sb,qb,pk);e=basis(y,DEG);theta=Jet(y)
    order=3 if variation else 2
    for _ in range(2):
        a=compose(rho,y,e,theta,-1,order)
        theta-=Jet(coefficients={k:z for k,z in a.c.items() if k!=ZERO})/compose(rho,y,e,theta,0,order)
    gamma,D,G,_,_,_=base(sb)
    h=compose(rho,y,e,theta,0,order);hp=compose(rho,y,e,theta,1,order)
    X=[compose(c,y,e,theta,-1,order) for c in P]
    B=[compose(c,y,e,theta,0,order)/h for c in P]
    Bp=[(compose(c,y,e,theta,1,order)-v*hp)/(h*h) for c,v in zip(P,B,strict=True)]
    def transform(v):return [D*dot(row,v) for row in G]
    X=[v+g for v,g in zip(transform(X),gamma,strict=True)];B=transform(B);Bp=transform(Bp)
    out=np.array([np.stack([np.broadcast_to(v.at(j,0,int(variation)),y.shape) for v in vec],axis=-1)
             for vec,j in ((X,0),(X,1),(B,0),(X,2),(B,1),(Bp,0))])
    for i in np.flatnonzero((s<=EPS)|(s>=L-EPS)):
        if variation:out[:,i]=0.;continue
        h=[hard_derivatives(s[i],p,s[i]>=L-EPS,j) for j in range(3)]
        out[:,i]=[h[0][0],h[0][1],h[1][0],h[0][2],h[1][1],h[2][0]]
    if not np.isfinite(out).all():raise ArithmeticError('nonfinite resolved Cartesian ring')
    return out


def field(s,p,q,d=None):
    s=np.asarray(s,float);p=np.mod(np.asarray(p,float),2*np.pi);q=np.asarray(q,float)
    if np.min(s)<-1.e-13 or np.max(s)>L+1.e-13 or q.shape!=(36,) or not np.isfinite(np.r_[s,p,q]).all():
        raise ValueError('invalid Cartesian material configuration')
    s=np.clip(s,0.,L);return cached(columns(s),columns(p),columns(q),None if d is None else columns(d))


def diagnostics(s,p,q):
    sb,qb=columns(s),columns(q);data=dict(bank(sb,qb,None)[2])
    data.update(inverse_residual=inverse(sb,qb,columns(p))[1],ideal_R921_angular_equation=True,
                measured_finite_angular_equation_required=True,continuous_full_shell_qualification=False)
    return data
