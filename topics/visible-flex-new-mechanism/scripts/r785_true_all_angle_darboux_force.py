"""Analytic Fourier-algebra bounds on the exact nonlinear Darboux source in true material coordinates."""
from math import comb
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,monotone_trans


def top(*a):return I(max(I(t).hi for t in a))
def positive(x):return I(I(x).norm())


def force_terms(side,K,L,M):
    """Absolute complex Wiener radius M for all material F,Z on all full deeper cells.
    W=1/32 is constant. w and w_r are the actual varying source fields.
    """
    W=ONE/32;rho=I(15)/44 if side==-1 else ONE
    lo=rho*(B-L0);hi=rho*(B+L0)
    J=(1-L0/B)**(-K*K)
    cp=J*(K*K*L0/lo+32/rho)
    cu=cp+K*K*J*L0/lo;ct=cp+2*K*K*J*L0/lo
    cs=K*(cp+J*L0/lo)
    # p=O(M L^9) uses the true all-angle denominator min w >= W L^5/32.
    small=32*ct*M*L**4/W
    ell=ONE+(10*L0+15*B*monotone_trans(1024/L**2,'ln')/4)/rho
    A=cu*ct+64*cp*ct+2*cs**2/lo+64/lo*(2*hi*cp**2+4*K*K*J**2/lo)
    return dict(lo=lo,hi=hi,rho=rho,W=W,J=J,cp=cp,cu=cu,ct=ct,cs=cs,small=small,A=A,ell=ell)


def hele(side,K,L,M):
    p=force_terms(side,K,L,M);W=p['W'];sm=p['small']
    if sm.hi>=I('.25').lo:raise ArithmeticError('The doubled analytic ball does not retain 1+T/w.')
    H=2*p['A']*p['ell']*M*M*L**16
    Fmax=p['rho']**2*p['J']*H/(W*L**3)
    # Directional Cauchy on the doubled ball; the same physical beta as R792 includes all out-of-band modes.
    lip=8*p['rho']**2*p['J']*p['A']*p['ell']*M*L**13/W
    physical_unprojected=p['hi']*(1+sm)*H
    return Fmax,lip,physical_unprojected,p


def exact_Fourier_source(r,w,wr,f,p,phi_f,phi_p,phiphi_f,*,E):
    """Pointwise (or true Banach-algebra) source. No finite Fourier product may silently discard its tail."""
    U=p+phiphi_f/r;T=p+E*phiphi_f/r;C=phi_p-phi_f/r;gamma=w*wr/E
    return ((wr/w)*T*U+gamma*p*(T-p)+E*C*C/r-w*wr*phi_f*phi_f/(r*r))/(1+T/w)
