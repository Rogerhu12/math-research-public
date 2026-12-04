"""Verify horizontal curvature on the actual stored dyadic control rings using integer dot products and directed trigonometric endpoints."""
from fractions import Fraction as Q
import numpy as np
from flint import arb,ctx
from scipy.interpolate import BSpline
import r938_build_an_entire_wide_support_from_positive_horizontal_curvature_controls_and_the_original_donor_jets as green

def restore(p):
    g=green.Model.__new__(green.Model);g.F=p['F'];g.D=p['D'];g.knots=p['knots'];g.free=p['freerows']
    g.angles=g.D.shape[1];g.n=len(g.free)*g.angles;g.mfull=np.arange(g.F.shape[-1]);g.m=np.arange(p['lower'].shape[-1])
    g.lo=type('Boundary',(),dict(z=float(p['z0'])))();g.hi=type('Boundary',(),dict(z=float(p['z1'])))()
    g.span=g.hi.z-g.lo.z;g.t=np.r_[np.zeros(5),g.knots,np.ones(5)]
    g.b=BSpline(g.t,np.eye(len(g.t)-6),5);return g

def verify(co,N):
    if N<2*co.shape[1]:raise ValueError('The trigonometric net aliases')
    ctx.prec=135;S=2**25;A=2**29;pi=arb.pi();n=np.arange(N)
    cv=np.rint(S*np.cos(2*np.pi*n/N)).astype(np.int64);sv=np.rint(S*np.sin(2*np.pi*n/N)).astype(np.int64)
    for j in range(N):
        a=2*pi*j/N
        if not (abs(S*a.cos()-int(cv[j]))<1 and abs(S*a.sin()-int(sv[j]))<1):
            raise ValueError('An integer trigonometric endpoint lacks its directed enclosure')
    m=np.arange(co.shape[1]);ct=cv[(m[:,None]*n[None])%N];st=sv[(m[:,None]*n[None])%N]
    out=[]
    for row in co:
        R=[Q(float(v.real))*(1-k*k) for k,v in enumerate(row)]
        I=[-Q(float(v.imag))*(1-k*k) for k,v in enumerate(row)]
        ir=np.array([round(q*A) for q in R],np.int64);ii=np.array([round(q*A) for q in I],np.int64)
        norm=sum(abs(int(i)) for i in list(ir)+list(ii))
        if S*norm>=2**62:raise OverflowError('The fixed-point curvature grid exceeds its exact int64 budget')
        products=ir@ct+ii@st
        # Coefficients round by <=1/A, roots by <1/S. Use an outward allowance for every signed term.
        e=Q(norm+(S+1)*2*len(row),S*A)
        second=sum((abs(v)+abs(w))*k*k for k,(v,w) in enumerate(zip(R,I)))
        err=second*Q(44,7)**2/(8*N*N)
        lower=Q(int(products.min()),S*A)-e-err;upper=Q(int(products.max()),S*A)+e+err
        out.append((lower,upper))
    return dict(grid=N,definition='dyadic Fourier coefficients of every final clamped control ring',degree=len(row)-1,
        minimum_lower=str(min(x[0] for x in out)),maximum_upper=str(max(x[1] for x in out)),positive=all(x[0]>0 for x in out),
        bounds=[[float(x),float(y)] for x,y in out])
