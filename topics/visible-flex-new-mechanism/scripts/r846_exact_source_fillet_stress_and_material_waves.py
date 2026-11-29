"""Physical terminal fillet, its two signed tractions, and two independent full-ring wave normalizations."""
import numpy as np
from numpy.polynomial.legendre import leggauss

import r688_true_caps_and_reference_sections as native

L=.174
START=.602
FOOT=START+.0005*L
END=.776-.0005*L
MID=(FOOT+END)/2
W=.009
CENTRES=(1.234,1.268)
KSTAR=.0052/(.102*.998)
KT=-2*np.pi
SCALE=.0003


def radial(ell):
    """Literal analytic f*, df*/du, d²f*/du²; hard material ends have three zero traces."""
    ell=np.asarray(ell,float)
    result=np.zeros((3,)+ell.shape)
    live=(ell>FOOT)&(ell<END)
    if not np.any(live):return result
    v=(ell[live]-FOOT)/(END-FOOT)
    j=1-v
    arg=(1-(v/j)**2)/256
    active=arg>-745.
    out=np.zeros((3,len(v)))
    u=v[active];j=1-u
    w=np.exp(arg[active])
    # Factoring preserves the small positive polynomial near the right stop.
    x=64*(u*j)**3
    dx=192*(u*j)**2*(1-2*u)
    ddx=384*u*j*((1-2*u)**2-u*j)
    t=-u/(128*j**3);dt=-(1+2*u)/(128*j**4)
    out[:,active]=[w*x,w*(dx+t*x)/(END-FOOT),
                   w*(ddx+2*t*dx+(t*t+dt)*x)/(END-FOOT)**2]
    result[:,live]=out
    return result


def angular(s,period):
    s=np.mod(np.asarray(s,float),period);out=np.zeros((3,)+s.shape)
    for centre,sign in zip(CENTRES,(1.,-1.),strict=True):
        v=(s-centre)/W;m=abs(v)<1.;a=v[m];z=1-a*a
        out[0,m]+=sign*z**4
        out[1,m]+=sign*(-8*a*z**3/W)
        out[2,m]+=sign*(-8*z**2*(1-7*a*a)/W**2)
    return out


def angle(ell):
    # Reflect the *original* positive source angle to avoid subtracting two nearly equal angles.
    t=(np.asarray(ell)-START)/L
    w=np.minimum(t,1-t)
    y=np.pi/2*native.sym_step(w)
    k=np.pi/(2*L)*(native.mollifier_cdf((w-.001)/.0005)
                   -native.mollifier_cdf((w-.999)/.0005))/.998
    return np.where(t>.5,np.sin(y),np.cos(y)),np.where(t>.5,np.cos(y),np.sin(y)),k


def panel(cuts,order):
    cuts=np.unique(cuts);x,w=leggauss(order)
    width=np.diff(cuts)[:,None]/2
    return (cuts[:-1,None]+width*(1+x)).ravel(),(width*w).ravel()


def coefficients(build,order):
    e,w=panel(np.r_[FOOT,END,START+L*np.array([.001,.0015,.25,.5,.75,.95,.98,.99,.995,.9985,.999])],order)
    c,p,kap=angle(e);f,fu,_=radial(e);Q=build.profile.read(build.radius_at(e))[1]
    # At floating underflow the elementary wave's value and its two derivatives are recorded as zero.
    live=(f!=0)|(fu!=0)
    if np.any(c[live]<=0):raise ArithmeticError('Unresolved original end angle for a live wave.')
    A=np.zeros_like(e);D=np.zeros_like(e)
    A[live]=(fu[live]/np.sqrt(c[live]))**2
    D[live]=kap[live]*(f[live]/c[live])**2/(1+KSTAR*Q[live])
    s,ws=panel(np.r_[CENTRES[0]-W,CENTRES[0],CENTRES[0]+W,CENTRES[1]-W,CENTRES[1],CENTRES[1]+W],order)
    ch,dch,_=angular(s,build.ring.length)
    k=build.ring.jets(s/build.ring.length)[3]
    if np.max(abs(k-KSTAR))>1.e-11:raise ValueError('Material shoulder is not the original positive source.')
    I=w@A;H=-KT*I
    J=I*(ws@(k*ch**2))+(w@D)*(ws@(dch**2))
    mu=ws@(k*ch)
    if not (H>0 and J>0 and np.isfinite(H+J) and abs(mu)<1.e-13):
        raise ArithmeticError('Unresolved signed source work normalization.')
    return dict(order=order,H=H,J=J,I=I,alpha=np.sqrt(H/J),linear_angular_moment=mu,
                f_underflow_labels=e[~live],radial_labels=e,radial_weights=w,
                positive_meridian_integrand=A,angular_radial_integrand=D,
                source_s=s,angular_weights=ws,k=k,chi=ch,chi_s=dch)


def both(rings):
    key=[rings.level]
    name='r846_two_independent_complete_source_stress_normalizations'
    if rings.p.filename(name,key).is_file():return rings.p.get(name,key,None)
    data=[rings.p.get('r846_native_full_fillet_and_true_shoulder_stress_integrals',key+[n],
                      lambda n=n:coefficients(rings.build,n)) for n in (24,44)]
    return rings.p.get(name,key,lambda:dict(alpha=np.array([r['alpha'] for r in data]),
                H=np.array([r['H'] for r in data]),J=np.array([r['J'] for r in data]),
                reciprocal_quadrature_defects=np.array([r['J']*t['alpha']**2-r['H']
                                          for r,t in zip(data,reversed(data),strict=True)])))
