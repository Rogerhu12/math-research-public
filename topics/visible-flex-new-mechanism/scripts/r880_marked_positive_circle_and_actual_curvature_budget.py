"""Directed signed curvature, true designed arclength and the two rigid-disk arc tests."""
from fractions import Fraction as Q
from math import factorial
from types import SimpleNamespace

from r860_enclosed_material_metric_and_hard_traces import (
    Target, I, add, sub, mul, div, pw, bern, exppoint, qfloat, sqrtI)
from r860_whole_positive_outer_collar import CUT


def plus(a,b):
    n=max(len(a),len(b))
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]


def times(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def scale(a,c):
    return [c*x for x in a]


def derivative(a):
    return [i*x for i,x in enumerate(a) if i] or [Q(0)]


def polynomial(a,x):
    out=I(0)
    for c in reversed(a):
        out=add(c,mul(x,out))
    return out


def material_polynomial(coeff,t0):
    # Exact source: .3*64*(t*(1-t))^3*(1-smooth5(t/t0))*T_k(2t-1).
    smooth=[Q(1),0,0,-10/t0**3,15/t0**4,-6/t0**5]
    window=scale(times([0,0,0,1,-3,3,-1],smooth),64*qfloat(.3))
    T=[Q(1)];prev=[Q(0)];combined=[Q(0)]
    for k,coef in enumerate(coeff):
        combined=plus(combined,scale(T,coef))
        prev,T=T,([-1,2] if k==0 else plus(times([-2,4],T),scale(prev,-1)))
    ans=times(combined,window)
    while len(ans)>1 and not ans[-1]:
        ans.pop()
    return ans


def exp_range(box):
    if box==(Q(0),Q(0)):
        return I(1)
    return exppoint(box[0])[0],exppoint(box[1])[1]


def packed(box):
    return [[str(x.numerator),str(x.denominator)] for x in box]


def weights(h):
    T=Q(3,4);n=1+T*T
    f=[-2*T*T/n,(1-T*T)*T*T/n,2*T**4/(3*n)]
    p=[-2*T/n**2,2*T*(1-T*T)/n**2,2*T**3/n**2]
    entries=[]
    for j,(F,P) in enumerate(zip(f,p,strict=True),1):
        x=j*h
        v=sum((-1)**k*x**(2*k)/factorial(2*k) for k in range(18))
        err=x**36/factorial(36)
        entries.append((mul(2,sub(1,(v-err,v+err))),F,P,Q(P,j*j)))
    return entries


def signed_test(length,V,h,M,constants):
    lhs=I(0)
    for factor,F,P,Pjj in constants:
        lhs=add(lhs,mul(factor,sub(add(F,mul(P,length)),mul(Pjj,V))))
    mag=(max(Q(0),V[0],-V[1]),max(abs(x) for x in V))
    denom=add(mul(2,pw(length,2)),mul(h*h,mul(mag,length)))
    budget=mul(M,denom); angle=add(mul(M,length),Q(24,25)*h)
    gap=sub(lhs,budget)
    return dict(h=str(h),M=str(M),angle=packed(angle),linear_obstruction=packed(lhs),
                curvature_budget=packed(budget),excess=packed(gap),
                hemisphere=angle[1]<Q(157,100),
                strict_necessary_condition_fails=angle[1]<Q(157,100) and gap[0]>0)


class Material:
    def __init__(self,cut,design):
        v,v1,mass=map(Q.from_float, map(float,cut[-3:]))
        if len(cut)!=9 or not (v>0 and mass>0):
            raise ValueError('missing actual positive cut jet')
        d0=CUT/16
        while 2*(2*d0)**4>=mass/4:
            d0/=2
        # PositiveCollar has positive endpoint and nonnegative deep integrals.
        # This direct coarse interval avoids reading or recomputing any dyadic cell.
        self.coeff=(Q(0),60*mass/(CUT-d0))
        self.target=Target(SimpleNamespace(v=v,v1=v1,d0=d0,coeff=self.coeff))
        self.A,self.B=(material_polynomial(row,self.target.t0) for row in design)
        self.Ap=derivative(self.A);self.Bp=derivative(self.B);self.Bpp=derivative(self.Bp)
        self.key=[[str(x) for x in v] for v in (self.A,self.B)]

    def primitive(self,t):
        if t<0 or t>self.target.t0:
            raise ValueError('point outside central material')
        return bern(self.target.anti,t/self.target.t0)

    def step(self,a,t,arc):
        if not (a<t and Q.from_float(float(t))==t):
            raise ValueError('a strictly increasing exact binary material label is required')
        e0=self.primitive(a);e1=self.primitive(t)
        dm=sub(e1,e0)
        if dm[0]<=0:raise ArithmeticError('unresolved positive reference length')
        length=e1 if self.A==[0] else add(arc,mul(exp_range(polynomial(self.A,(a,t))),dm))
        m0,R0=self.target.central(float(t))
        E=exp_range(polynomial(self.A,t));G=exp_range(polynomial(self.B,t))
        ap=polynomial(self.Ap,t);bp=polynomial(self.Bp,t);bpp=polynomial(self.Bpp,t)
        m=mul(m0[0],E);D=mul(R0[0],G)
        mt=mul(E,add(m0[1],mul(m0[0],ap)))
        Dt=mul(G,add(R0[1],mul(R0[0],bp)))
        Dtt=mul(G,add(add(R0[2],mul(2,mul(bp,R0[1]))),mul(R0[0],add(bpp,pw(bp,2)))))
        if min(m[0],D[0])<=0:raise ArithmeticError('unverified positive actual material')
        U=div(Dt,m);V=mul(D,U)
        K=div(sub(mul(Dt,mt),mul(Dtt,m)),mul(D,pw(m,3)))
        return length,dict(t=str(t),m=packed(m),D=packed(D),U=packed(U),
                           V=packed(V),K=packed(K),arclength=packed(length)),V,K


def stationary_pair(mesh,options):
    import numpy as np
    ft=Q.from_float
    phi=np.asarray(mesh['material_phi']);n=len(phi)
    s=options['static_count']
    if mesh['phase']!=0 or s<4 or n<9:raise ValueError('incorrect phase, radial or angular labels')
    k=2*s//3;j=n//2
    idx=np.flatnonzero(np.asarray(mesh['label'])==2)
    if len(idx)!=(3*s+1)*n:raise ValueError('unexpected stationary mesh indexing')
    i0,i1=map(int,(idx[k*n],idx[k*n+j]))
    faces=np.asarray(mesh['faces'])
    if not (np.any(faces==i0) and np.any(faces==i1)):raise ValueError('a stationary witness is unused')
    xyz=np.asarray(mesh['points'])[[i0,i1]]
    if xyz[0,2]!=xyz[1,2]:raise ValueError('original endpoints belong to different real rings')
    points=[[ft(float(x)) for x in row] for row in xyz]
    squared=sum((a-b)**2 for a,b in zip(*points,strict=True))
    lower=sqrtI(squared)[0]
    delta=ft(float(phi[j]))-ft(float(phi[0]))
    am=max(abs(Q(333,106)-delta),abs(Q(355,113)-delta))/2
    if not 0<=am<Q(1,2):raise ValueError('unexpected angular separation')
    diff=Q(22,7)*(Q(1,2)-Q(3*k,4*s))
    r0=ft(1.05+.001);radius=r0+ft(.070)*(1-diff**2/2)
    continuous=2*radius*(1-am**2/2)
    return dict(stationary_nodes=[i0,i1], true_material_phi=[str(ft(float(phi[i]))) for i in (0,j)],
                turn_parameter=[k,s], Cartesian=[[str(x) for x in row] for row in points],
                archived_squared_chord=str(squared),archived_chord_lower=str(lower),
                corresponding_continuous_chord_lower=str(continuous),common_lower=str(min(lower,continuous)))
