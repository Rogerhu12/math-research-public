"""Uniform position transfer from the declared binary helical reference to its unit-speed thick mother."""
from fractions import Fraction as F
from math import factorial
import numpy as np
from r938_a_circular_helical_tube_and_the_shared_area_and_curvature_density import (
    primitive_data,rule,L,R,TURN,RAMP,EDGE,SIGMA,N0)


def native(x):
    return F(float(x))


def pascal_power(a,b,k):
    from math import comb
    return [F(comb(k,i))*a**(k-i)*b**i for i in range(k+1)]


def addpoly(coeff,p,factor=F(1)):
    for i,v in enumerate(p):coeff[i]+=factor*v


def atan_small(x,n):
    v=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
    e=x**(2*n+1)/(2*n+1)
    return v-e,v+e


def complex_taylor(z,k):
    re=F(0);im=F(0);power=F(1)
    for a in range(k+1):
        if a%4==0:re+=power
        elif a%4==1:im+=power
        elif a%4==2:re-=power
        else:im-=power
        power*=z/(a+1)
    return re,im,abs(power)


def apply_i(a,b,k):
    return ((a,b),(-b,a),(-a,-b),(b,-a))[k%4]


def transfer():
    # Rational Machin intervals fix the true pi; all stored input floats below are exact dyadic data.
    a,b=atan_small(F(1,5),32);c,d=atan_small(F(1,239),12)
    pi_lo=16*a-4*d;pi_hi=16*b-4*c
    pi_b=native(np.pi);p=(pi_lo+pi_hi)/2;ep=(pi_hi-pi_lo)/2
    r=native(TURN);ramp=native(RAMP);H=native(EDGE);Hstar=(p*r+ramp)/2
    dH=abs(H-Hstar)+ep*r/2
    ea=4*dH/r+2*(abs(pi_b-p)+ep)
    ez=6*(ea+abs(pi_b-p)+ep)/pi_b+F(1,10**18)
    om=F(13,5);omega=native(np.hypot(1.,N0))
    polys,knots=primitive_data(N0)
    speed_error=F(0)
    for j,(pol,_) in enumerate(polys):
        phase=om*pi_b*j/6;cr,ci,ct=complex_taylor(phase,96)
        z=om*pi_b/6
        error=F(0)
        for k,actual in enumerate(pol.coef):
            er,ei=apply_i(cr,ci,k);fac=z**k/factorial(k)
            error+=(abs(native(actual.real)-er*fac)+abs(native(actual.imag)-ei*fac)+2*ct*abs(fac))*(1+ez)**k
        K=len(pol.coef)
        error+=(z*(1+ez))**K/factorial(K)
        speed_error=max(speed_error,error)
    speed_error+=om*ea
    x,w=rule()
    nodes=[(1+native(xi))/2 for xi in x];weights=[native(wi)/2 for wi in w]
    if min(nodes)<0 or max(nodes)>1 or min(weights)<=0:raise ValueError('not a positive convex-interval rule')
    mass=sum(weights);mom=weights.copy();moment=F(0)
    for k in range(145):
        moment=max(moment,abs(sum(mom)-F(1,k+1)))
        mom=[v*t for v,t in zip(mom,nodes,strict=True)]
    Q=F(0);err_phases=[];max_beta=F(0)
    bounds=[(-Hstar,-Hstar+ramp),(Hstar-ramp,Hstar)]
    for left,right in zip(knots[:-1],knots[1:],strict=True):
        l,u=native(left),native(right);span=u-l;m=(l+u)/2
        B=[F(0)]*7
        if m<=-Hstar:
            lo=None;hi=-Hstar
        elif m<-Hstar+ramp:
            lo,hi=bounds[0];z0=(l+Hstar)/ramp;dz=span/ramp
            for i,factor in ((4,F(5,2)),(5,F(-3)),(6,F(1))):
                addpoly(B,pascal_power(z0,dz,i),ramp*factor/r)
        elif m<=Hstar-ramp:
            lo=-Hstar+ramp;hi=Hstar-ramp;B[:2]=[(l+Hstar-ramp/2)/r,span/r]
        elif m<Hstar:
            lo,hi=bounds[1];z0=(Hstar-l)/ramp;dz=-span/ramp;B[0]=p
            for i,factor in ((4,F(5,2)),(5,F(-3)),(6,F(1))):
                addpoly(B,pascal_power(z0,dz,i),-ramp*factor/r)
        else:
            lo=Hstar;hi=None;B[0]=p
        excursion=max(F(0),F(0) if lo is None else lo-l,F(0) if hi is None else u-hi)
        slope=sum(k*abs(B[k]) for k in range(1,7))/span
        phase_error=excursion*(slope+1/r)+ep
        amp=om*sum(map(abs,B[1:]));max_beta=max(max_beta,amp)
        trunc=amp**25/factorial(25)
        coeff_l1=sum(amp**k/factorial(k) for k in range(25))
        # For any partial span, Q(lambda*x) has no larger coefficient l1.
        # The omitted ideal exponential term is bounded both under the integral and under the positive rule.
        err=mass*speed_error+(1+mass)*(trunc+om*phase_error)+coeff_l1*moment
        Q+=span*err
        err_phases.append(phase_error)
    Q+=(native(R)+native(SIGMA))*speed_error
    axis=np.array([N0,1.,0.])/float(omega);ax=[F(12,13),F(5,13),F(0)]
    def cross(x,y):
        return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]
    ce=F(0)
    for j,v in enumerate(np.eye(3)):
        pr=axis[j]*axis;other=v-pr;rot=np.cross(axis,v)
        e=[F(int(i==j)) for i in range(3)]
        ideal=([ax[j]*a for a in ax],[a-ax[j]*b for a,b in zip(e,ax,strict=True)],cross(ax,e))
        for got,exact in zip((pr,other,rot),ideal,strict=True):
            ce=max(ce,*[abs(native(u)-w) for u,w in zip(got,exact,strict=True)])
    angle_error=om*ea+abs(omega-om)*(pi_hi+ea)
    # Length, ideal center primitive and the two radial coordinates are individually <1.
    # Sum Cartesian component bounds with coefficient magnitudes <2 and all three frame terms.
    if native(L)+2*(native(R)+native(SIGMA))>=1 or ce>=F(1,1000):
        raise ValueError('outside the stated helical scale')
    position=12*Q+30*ce+12*angle_error
    # Publishing a modest rational overbound avoids giant moment numerators in JSON.
    scale=2**55
    ceil=lambda z:str(F(-(-z.numerator*scale//z.denominator),scale))
    return dict(position_upper=ceil(position),velocity_error_upper=ceil(speed_error),
                primitive_error_upper=ceil(Q),absolute_quadrature_moment_error_upper=ceil(moment),
                angle_upper=ceil(angle_error),max_centered_phase_l1_upper=ceil(max_beta),
                coefficient_error_upper=ceil(ce),knots=len(knots),positive_weights=len(weights),
                largest_piece_angle_roundoff_upper=ceil(max(err_phases)))
