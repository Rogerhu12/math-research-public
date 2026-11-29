"""R811 original marked angular labels and the eight compact normal length controls."""
import math

import numpy as np
from scipy.optimize import brentq

import r775_true_annulus_data as material


FOOT=.050069
END=.05010


def intervals(build):
    """Including the tiny zero lips also preserves their arclength parametrization."""
    out=[]
    for sheet,origin in ((1.,1.),(-1.,3.+build.ring.LU)):
        for c in (.206,.847):
            for sign in (-1.,1.):
                centre=origin+sheet*sign*(c+.05)
                orient=sheet*sign*(1. if c==.206 else -1.)
                out.append((centre-.0505,centre-.030,centre+.030,centre+.0505,orient))
    return tuple(sorted(out))


def new_angles(build):
    wings=[]
    for lo,l,r,hi,_ in intervals(build):
        wings.extend((lo,lo+.0000004,lo+.0002,l,(l+r)/2.,r,hi-.0002,hi-.0000004,hi))
    return np.asarray(wings)


def cuts(build,sigma,phase):
    sigma=np.asarray(sigma,float)
    _,T,N,k,_=build.target(phase).jets(sigma/build.ring.length)
    n=len(sigma)
    E=np.zeros((8,n,3));Ep=np.zeros_like(E)
    bounds=[]
    for j,(lo,l,r,hi,sign) in enumerate(intervals(build)):
        i0=int(np.argmin(abs(sigma-lo)));i1=int(np.argmin(abs(sigma-hi)))
        if max(abs(sigma[i0]-lo),abs(sigma[i1]-hi))>1.e-14:
            raise ValueError('The genuine marked component boundary is absent from the R811 lattice.')
        bounds.append((i0,i1))
        u=np.clip((sigma-l)/(r-l),0.,1.);a=u*(1.-u)
        f=64.*a**3;fp=192.*a*a*(1.-2.*u)/(r-l)
        E[j,:,1:]=-sign*f[:,None]*N
        Ep[j,:,1:]=-sign*(fp[:,None]*N-(f*k)[:,None]*T)
    return dict(E=E,Ep=Ep,intervals=np.asarray(bounds,int))


def cells(grid,value):
    widths=np.diff(grid).reshape((-1,)+(1,)*(value.ndim-1))
    return .5*widths*(value[:-1]+value[1:])


def vdot(x,y):
    return np.einsum('...c,...c->...',x,y)


def sum1(a):
    return math.fsum(np.asarray(a,float).ravel())


def compensated_speed_gap(source_speed,ref,increment,ref_squared_gap):
    """Difference of speeds with the original compensated squared transverse gap supplied."""
    raw=ref+increment
    speed=np.linalg.norm(raw,axis=-1)
    numerator=ref_squared_gap-2.*vdot(ref,increment)-vdot(increment,increment)
    if np.min(source_speed)<=0. or np.min(speed)<=0.:
        raise ArithmeticError('R811 nonpositive original angular speed.')
    return raw,speed,numerator/(source_speed+speed)


class BranchUnavailable(ValueError):
    """The raw R805 position is still available at independent retraction parameter zero."""


def solve_lengths(ell,sigma,raw_velocity,speed,gap,marked,hard):
    """Every integral here is the same declared positive endpoint-linear rule.

    gap equals original h minus unmodified speed at each real angular vertex.
    The scientific caller saves this complete native row before inverse transport.
    """
    Eprime=marked['Ep'];widths=np.diff(sigma)
    if np.any(widths<=0.):raise ValueError('R811 actual full material angle is not increasing.')
    chi=float(1.-material.scaled_step(np.asarray([ell]),FOOT,END)[0][0])
    coeff=[];receipts=[]
    for j,(first,last) in enumerate(marked['intervals']):
        sel=slice(first,last+1);s=sigma[sel];v0=raw_velocity[sel];v=speed[sel];e=Eprime[j,sel]
        fe=vdot(v0,e);ee=vdot(e,e)
        want=chi*sum1(cells(s,gap[sel]))
        def reading(a):
            adm=v0+a*e
            new=np.linalg.norm(adm,axis=-1)
            if np.min(new)<=0.:raise BranchUnavailable('Nonpositive corrected marked speed.')
            inc=a*(2.*fe+a*ee)/(new+v)
            rate=sum1(cells(s,(fe+a*ee)/new))
            return sum1(cells(s,inc))-want,rate
        measured=[]
        if hard or chi==0.:
            a=0.
        else:
            # The uniform analytic branch is included first. Larger finite
            # states must actually demonstrate a positive derivative on a bracket.
            for rad in (2.e-7,2.e-6,2.e-5,2.e-4,2.e-3,.02,.08):
                fl,dl=reading(-rad);fr,dr=reading(rad)
                measured.append((rad,fl,fr,dl,dr))
                if dl<=0.:
                    # Convexity of this genuine positive trapezoidal length means
                    # subsequent lower endpoints cannot restore its derivative.
                    break
                if fl<=0.<=fr:
                    if want==0.:a=0.
                    else:
                        a=brentq(lambda v:reading(v)[0],-rad,rad,xtol=1.e-300,
                                 rtol=8*np.finfo(float).eps,maxiter=180)
                    break
            else:
                raise BranchUnavailable('No strictly increasing bracket for marked angular length.')
            if not measured or not(measured[-1][1]<=0.<=measured[-1][2] and measured[-1][3]>0.):
                raise BranchUnavailable('No certified monotone finite marked length branch.')
        err,rate=reading(a)
        receipts.append(dict(interval=[int(first),int(last)],brackets=np.asarray(measured).reshape(-1,5),
                             target=want,root=a,actual_signed_residual=err,derivative=rate))
        coeff.append(a)
    a=np.asarray(coeff)
    dv=np.einsum('j,jsi->si',a,Eprime)
    corrected=raw_velocity+dv
    value=np.linalg.norm(corrected,axis=-1)
    if np.min(value)<=0.:raise BranchUnavailable('Nonpositive full corrected material speed.')
    difference=gap-(2.*vdot(raw_velocity,dv)+vdot(dv,dv))/(value+speed)
    return dict(coefficients=a,receipts=receipts,chi=chi,hard=bool(hard),ell=float(ell),
                raw=raw_velocity,speed=speed,source_minus_raw_speed=gap,
                corrected=corrected,v=value,source_minus_corrected_speed=difference)


def directions(sigma,marked,state,dV):
    """All supplied real control columns, differentiated through the same eight scalar equations."""
    chi=state['chi'];n=dV.shape[-1];a=np.zeros((8,n))
    T0=state['raw']/state['speed'][:,None];T=state['corrected']/state['v'][:,None]
    d0=np.einsum('si,sic->sc',T0,dV)
    d1=np.einsum('si,sic->sc',T,dV)
    if chi!=0. and not state['hard']:
        for j,(l,r) in enumerate(marked['intervals']):
            k=slice(l,r+1);den=state['receipts'][j]['derivative']
            if den<=0.:raise BranchUnavailable('Vanishing actual derivative of the selected branch.')
            a[j]=np.sum(cells(sigma[k],(1.-chi)*d0[k]-d1[k]),axis=0)/den
    draw=dV+np.einsum('jc,jsi->sic',a,marked['Ep'])
    vdir=np.einsum('si,sic->sc',T,draw)
    return a,vdir
