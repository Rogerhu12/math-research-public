"""Certify the first even meridional area mode of the actual doubly inserted torus in one dimension."""
import json
from fractions import Fraction
from math import comb,factorial
from pathlib import Path

from flint import arb,ctx

ctx.prec=112
a=arb
PI=a.pi()
TAU=2*PI
U=a(0,1)
B=a(2148)/1000
RHO=a(1012)/1000
AMP=(a(2023)/1000)*4**384/comb(768,384)
L=TAU*a(3035)/1000
EPS=a(3)/100000
SIDE=a(36)/100


def hull(lo,hi):
    return (lo+hi)/2+U*(hi-lo)/2


def initial_side_length():
    sixth=Fraction(factorial(10)*factorial(2),4**6*factorial(5)*factorial(1)*factorial(6))
    p2=(6*PI*EPS)**2*sixth.numerator/sixth.denominator
    return SIDE+p2/(2*SIDE)+hull(-(4*PI*EPS)**4/(8*SIDE**3),a(0))


def angle_grid(n):
    delta=PI/n
    grid=[]
    for i in range(n):
        u=hull(delta*i,delta*(i+1))
        c=u.cos();s=u.sin()
        v=c**768
        rho=RHO+AMP*v
        x=c*(RHO+AMP*v/769)
        grid.append((rho,x,s*s))
    return delta,grid


def cert(ell,delta,grid):
    ls=2*(initial_side_length()+PI*B+a(2)/10000+ell)
    k=TAU/ls
    ymax=RHO+AMP/769
    fmin=1-ymax/B;fmax=1+ymax/B
    assert fmin>0
    Amax=(1/B-k)*ls/4
    lam=(fmin/fmax)*(TAU/L)**2
    area=ls*L
    integ=[];period=a(0);J=a(0)
    for rho,x,sinsq in grid:
        den=1+k*x
        u=rho/den*delta
        J+=delta*rho*sinsq/den**3
        integ.append((period,u,delta*rho*(ls+TAU*x)))
        period+=u
    Le=2*period
    J*=2
    Z=a(0)
    for left,inc,mass in integ:
        arg=4*PI*(left+hull(a(0),a(1))*inc)/Le
        Z+=mass*arg.cos()
    Z*=2/area
    gap=Amax**2*ls*J/Le**2
    dist=4*PI*(gap/(area*lam)).sqrt()
    result=Z-dist
    eigmax=max(float((L/(ls*fmin)).upper()),float((ls*fmax/L).upper()))
    assert L/(ls*fmin)<3 and ls*fmax/L<3
    # Equal tori use M=I. The same comparison works when the two flat
    # metrics differ slightly, as their squared distortion is at most K.
    eps=a(1)/10**6;K=(1+eps)/(1-eps)
    E=(K-1)/K.sqrt();R=a(1)/10;h=a(1)/10**7
    cp=a(3).sqrt()/(2*PI);freq=2*a(3).sqrt()*K.sqrt()
    assert 2*R<1/(2*a(3).sqrt())
    w=2*h*K.sqrt()+E*(cp/((3*PI).sqrt()*R)+( (2*R/h).log()/(2*PI)).sqrt()+(2*PI/a(2).log()).sqrt())
    fourier=2*eps+2*PI*freq*w
    assert result>a(5)/100 and fourier<a(3)/10000
    width=(fourier/result).asin()/(4*PI)
    return dict(ell=str(ell),ls=str(ls),excess_primitive_bound=str(Amax),trial_period=str(Le),
                flux_energy=str(gap),odd_poincare=str(lam),real_trial_mode=str(Z),harmonic_mode_error=str(dist),
                harmonic_mode_lower=str(result.lower()),uniform_map_error=str(w),one_ppm_fourier=str(fourier),
                component_phase_width=str(width.upper()),flat_max_eigen_estimate=eigmax)


def main():
    delta,grid=angle_grid(8192)
    vals=[]
    # Every raw initial inserted length from zero through one quarter,
    # including .03 and the initially period-regulated .03099… .
    for j in range(64):
        vals.append(cert(hull(a(j)/256,a(j+1)/256),delta,grid))
    exact=[cert(a(3)/100,delta,grid),cert(hull(a(28)/1000,a(36)/1000),delta,grid)]
    out=Path('result');out.mkdir(exist_ok=True)
    (out/'initial-one-dimensional-Hodge-mode-and-uniform-material-phase.json').write_text(json.dumps(dict(whole=vals,individual=exact),indent=2)+'\n')
    print('PHASE_MODE_WHOLE', min(float(a(v['harmonic_mode_lower']).lower()) for v in vals),
          max(float(a(v['component_phase_width']).upper()) for v in vals),flush=True)
    for v in exact:print('PHASE_MODE_INPUT',v,flush=True)


if __name__=='__main__':main()
