"""Exact finite turning-angle alternatives for the same circumference, material gap, and Gaussian waist jet."""
from fractions import Fraction as Q
import numpy as np
from bbc97128_matched_waist_core import raw_constants

# Each row is c2,...,cM in rho(theta)=R+sum c_j cos(2j theta). c1 is fixed by the exact gap.
CHOICES={
    'M9': [123066,176512,-80656,-40276,37739,-1186,-9426,4619],
    'M12': [114393,203788,-86001,-69434,53589,16104,-25180,1763,6568,-2609,162],
    'M9-low-shear':[149704,100001,-62259,18686,3804,-15552,7289,-231],
}
def profile_coefficients(choice):
    z=[Q(x,10**6) for x in CHOICES[choice]];odd=lambda j:Q(2,1-4*j*j) if j%2 else Q(0)
    c1=(Q(13,25)-sum(odd(j)*a for j,a in enumerate(z,2)))/odd(1)
    return [Q(43,50),c1,*z]
def planar(c):
    y=[Q(0)]*13;z=y.copy();y[0]=-c[0];z[0]=c[0]
    ny=[Q(0)]*13;nz=ny.copy();ny[0]=c[0];nz[0]=-c[0]
    # gamma'=( -rho*cos theta, -rho*sin theta), inward n_F=(sin theta,-cos theta).
    for j,A in enumerate(c[1:],1):
        for k,sign in [(2*j-1,-1),(2*j+1,1)]:
            y[k//2]-=A/(2*k);z[k//2]+=sign*A/(2*k)
            ny[k//2]+=sign*A/2;nz[k//2]-=A/2
    gap=sum(z)+sum(a*(1 if j%2==0 else -1) for j,a in enumerate(y))
    if gap!=Q(13,25):raise ArithmeticError('lost exact linear gap')
    return y,z,ny,nz
def positive_bounds(c,n=512):
    # R1305 gives .858<R<.862. tan(theta/2)=i/n on the closed quadrant and max grid distance <=1/n.
    lo=None;hi=None
    for i in range(n+1):
        t=Q(i,n);a=(1-t*t)/(1+t*t);b=2*t/(1+t*t);c2=a*a-b*b;s2=2*a*b;p,q=Q(1),Q(0);v=c[0]
        for j,A in enumerate(c[1:],1):
            p,q=p*c2-q*s2,q*c2+p*s2;v+=A*p
        lo=v if lo is None else min(lo,v);hi=v if hi is None else max(hi,v)
    err=sum(2*j*abs(A) for j,A in enumerate(c[1:],1))/n+Q(1,500)
    if lo-err<=Q(1,4):raise ArithmeticError('unresolved curvature radius')
    return lo-err,hi+err
def recipe(ref,sha,choice,waist_gauss_factor=1.):
    R,v,K=raw_constants(ref,2048);K*=waist_gauss_factor
    if not .858<R<.862:raise ValueError('wrong reference radius')
    c=profile_coefficients(choice);y,z,ny,nz=planar(c);low,high=positive_bounds(c)
    roundq=lambda x:Q(round(x*2**46),2**46)
    # The only transcendental part of rho is its first constant R; a circular first mode supplies it exactly.
    # The already published lift keeps the tiny speed and acceleration rounding residuals in all six jets.
    delta=R-float(c[0]);Y=np.asarray(ny,float);Z=np.asarray(nz,float);Y[0]+=delta;Z[0]-=delta
    return dict(reference_sha256=sha,axis_target='13/25',turning_angle_radius=choice,radius_coefficients=list(map(str,c)),
                monotone_radius_dot_lower=str(low),determinant_lower=str(low**2),curvature_radius_upper=str(high),
                gamma_y=list(map(str,y)),gamma_z=list(map(str,z)),speed_polynomial=str(roundq(v)),lift_end='1/5',
                acc_y=list(map(str,map(roundq,v*v*K*Y))),acc_z=list(map(str,map(roundq,v*v*K*Z))))
