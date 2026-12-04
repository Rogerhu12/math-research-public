"""Enclose a coupled end rotation and translation from the same physical latitude frame error."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from flint import arb
import r938_read_the_two_coupled_frames_and_the_registered_spin_from_the_saved_wide_mirror_boxes as spin


def rational(v):
    return spin.ar(Q.from_float(float(v)))


def matmul(a,b):
    return [[spin.dot(row,list(col)) for col in zip(*b,strict=True)] for row in a]


def mv(a,b):
    return [spin.dot(row,b) for row in a]


def jacobian_cross(x):
    u,v,w=x;z=arb(0)
    return [[z,-w,v],[w,z,-u],[-v,u,z]]


def terms(rate2,H):
    # The two cancellation-sensitive factors are sinc(H*rho) and
    # (1-sinc(H*rho))/rho^2. The latter directly gives the variance factor.
    rate=spin.norm([rate2.sqrt()]) if rate2>0 else max(arb(0),rate2.upper()).sqrt().union(arb(0))
    x=H*rate
    if x.upper()<arb(1):
        def series(shift):
            terms=14;u=H**shift;result=arb(0)
            for k in range(terms):
                result+=(-1)**k*u/factorial(2*k+shift+1)
                u*=H*H*rate2
            error=abs(u).upper()/factorial(2*terms+shift+1)
            return result+(-error).union(error)
        S=series(0);K=series(2)
        # 2*(sin(H*rho/2)/rho)^2 = H²*sinc(H*rho/2)²/2.
        zz=H*H*rate2/4;u=arb(1);half=arb(0)
        for j in range(14):
            half+=(-1)**j*u/factorial(2*j+1);u*=zz
        er=abs(u).upper()/factorial(29);half+=(-er).union(er)
        C=(H*half)**2/2
    else:
        if not rate>0:return None
        S=x.sin()/x;K=(1-S)/rate2;C=2*(x/2).sin()**2/rate2
    var=K*(1+S)
    if not var>0:return None
    return H*S,C,K,var.sqrt()


def spectral_bounds(matrix):
    # Floats select a nearly orthogonal rotation only. Each resulting vector
    # and the change-of-basis loss are evaluated again as directed intervals.
    x=np.array([[float(v.mid()) for v in row] for row in matrix])
    if not np.isfinite(x).all():return None
    axes=np.linalg.svd(x,full_matrices=False)[0].T
    U=[[rational(w) for w in row] for row in axes]
    G=matmul(U,[list(q) for q in zip(*U,strict=True)])
    low=min((G[i][i]-sum(abs(G[i][k]).upper() for k in range(3) if k!=i)).lower() for i in range(3))
    if not low>0:raise ArithmeticError('The directed singular-vector basis is not invertible')
    T=matmul(U,matrix);V=matmul(T,[list(q) for q in zip(*T,strict=True)])
    high=max((V[i][i]+sum(abs(V[i][k]).upper() for k in range(3) if k!=i)).upper() for i in range(3))
    witness=spin.norm(T[0])/spin.norm(U[0])
    return witness.lower(),(high/low).sqrt().upper()


def measure(P,V,angular,allowance,g):
    # Fields use outer spatial N=e x T. In the right-handed B=[e,T,N]
    # convention the constant angular velocity is (0,-angular,-V).
    z=arb(0);one=arb(1);w=[z,-angular,-V];H=arb.pi()/4
    r2=spin.norm([angular,V])**2
    terms_=terms(r2,H)
    if terms_ is None:return None
    S,C,k,rho=terms_;W=jacobian_cross(w);W2=matmul(W,W)
    D,N,T=g['D'],g['N'],g['T']
    e0=[z,one,z];e1=[-one,z,z]
    T0=[-T[0],z,-N[0]];T1=[z,T[1],N[1]]
    N0=[-N[0],z,T[0]];N1=[z,N[1],-T[1]]
    F0=[list(q) for q in zip(e0,T0,N0,strict=True)];F1=[list(q) for q in zip(e1,T1,N1,strict=True)]
    def E(sign):
        return [[(one if i==j else z)+sign*S*W[i][j]+C*W2[i][j] for j in range(3)] for i in range(3)]
    B0=matmul(F0,E(1));B1=matmul(F1,E(-1))
    A=[[b-a for a,b in zip(l,r,strict=True)] for l,r in zip(B0,B1,strict=True)]
    n=[r[0] for r in W]
    Jp=[(S if i==0 else z)+C*t for i,t in enumerate(n)]
    Jm=[(-S if i==0 else z)+C*t for i,t in enumerate(n)]
    residual=[d-P*(a-b) for d,a,b in zip(D,mv(F0,Jp),mv(F1,Jm),strict=True)]
    corr=mv(A,[k*t for t in n])
    M=[[*a,(c+P*v)/(P*rho)] for a,c,v in zip(A,residual,corr,strict=True)]
    b=spectral_bounds(M)
    if b is None:return None
    cost=2*H*allowance
    return (b[0]-cost).lower(),(b[1]-cost).upper()
