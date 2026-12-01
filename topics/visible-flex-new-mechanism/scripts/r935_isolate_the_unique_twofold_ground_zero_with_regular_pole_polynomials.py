"""Isolate the continuum twofold ground zero using exact regular-pole polynomial signs."""
from fractions import Fraction as Q
from math import comb
import mpmath as mp


def trim(p):
    p=list(p)
    while len(p)>1 and not p[-1]:p.pop()
    return p


def scale(p,x):
    return [a*x for a in p]


def plus(*terms):
    result=[Q(0)]*max(map(len,terms))
    for p in terms:
        for j,a in enumerate(p):result[j]+=a
    return trim(result)


def product(a,b):
    result=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):result[i+j]+=x*y
    return trim(result)


def derivative(p):
    return [j*p[j] for j in range(1,len(p))] or [Q(0)]


def bernstein(p):
    n=len(p)-1
    return [sum(Q(comb(i,j),comb(n,j))*p[j] for j in range(i+1)) for i in range(n+1)]


def positive_certificate(p,limit):
    # Paths encode exact halves of [0,1]; a positive minimum of controls proves the whole cell.
    stack=[('',bernstein(trim(p)))];leaves=[];lo=None;paid=0
    while stack and paid<limit:
        path,b=stack.pop();paid+=1
        if min(b)>0:
            v=min(b);lo=v if lo is None else min(lo,v);leaves.append(path);continue
        if b[0]<=0 or b[-1]<=0:
            return dict(positive=False,paid=paid,nonpositive_edge=path,completed_leaves=leaves)
        line=b;left=[];right=[]
        while len(line)>1:
            left.append(line[0]);right.append(line[-1])
            line=[(x+y)/2 for x,y in zip(line,line[1:])]
        left.append(line[0]);right.append(line[0])
        stack.extend([(path+'1',right[::-1]),(path+'0',left)])
    return dict(positive=not stack,paid=paid,lower=str(lo),pending=[p for p,_ in stack],completed_leaves=leaves)


def residual(b,A):
    # v=z^2, polynomial derivatives below are with respect to v.
    S=[Q(1),Q(-1)];U=[b,1-b];u2=product(U,U);v=[Q(0),Q(1)]
    T=plus(scale(u2,-24),scale(product(v,U),-24*(1-b)),
           scale(product(S,plus(scale(U,1-b),scale(v,-(1-b)**2))),12))
    av=derivative(A);avv=derivative(av)
    M=plus(scale(product(product(S,u2),plus(scale(av,2),scale(product(v,avv),4))),4),
           scale(product(product(v,u2),av),-48),product(T,A))
    if sum(M)!=0:raise ArithmeticError('the exact polar numerator is not divisible by 1-v')
    quot=[];last=Q(0)
    for a in M[:-1]:
        last+=a;quot.append(last)
    return trim(quot or [Q(0)])


def propose(b,degree,digits,bits):
    # An inhomogeneous collocation solve proposes A(0)=1 and a constant right-hand side.
    # The proof below only sees a rational polynomial, with an exactly restored pole slope.
    with mp.workdps(digits):
        beta=mp.mpf(b.numerator)/b.denominator
        N=degree
        matrix=mp.matrix(N+2);rhs=mp.matrix(N+2,1)
        for i in range(N):
            v=(1-mp.cos(mp.pi*(2*i+1)/(2*N)))/2;s=1-v
            u=beta+(1-beta)*v;u2=u*u
            c2=16*s*u2*v
            c1=(8*s-48*v)*u2
            c0=-24*u2-24*v*u*(1-beta)+12*s*(u*(1-beta)-v*(1-beta)**2)
            for j in range(N+1):
                matrix[i,j]=c0*v**j
                if j:matrix[i,j]+=c1*j*v**(j-1)
                if j>=2:matrix[i,j]+=c2*j*(j-1)*v**(j-2)
            matrix[i,N+1]=4*s*u2
        matrix[N,0]=1;rhs[N]=1
        for j in range(N+1):matrix[N+1,j]=2*j+2-beta
        sol=mp.lu_solve(matrix,rhs)
        den=1<<bits
        A=[Q(int(mp.nint(sol[j]*den)),den) for j in range(N+1)]
    A[0]=Q(1)
    adjust=(2*sum(derivative(A))+(2-b)*sum(A))/2
    A[-1]+=adjust;A.append(-adjust)
    if 2*sum(derivative(A))+(2-b)*sum(A)!=0:raise ArithmeticError('pole matching failed')
    return trim(A)


def test(b,cfg):
    attempts=[]
    for n in cfg['collocation_degrees']:
        A=propose(b,n,cfg['digits'],cfg['coefficient_bits'])
        az=positive_certificate(A,cfg['max_boxes'])
        p=residual(b,A)
        sense=(p[0]>0)-(p[0]<0)
        mz=positive_certificate(scale(p,sense),cfg['max_boxes']) if sense else dict(positive=False)
        attempts.append(dict(degree=n,A_positive=az['positive'],signed_quotient_positive=mz['positive']))
        if az['positive'] and mz['positive']:
            return dict(b=str(b),ground_sign=-sense,A=[str(x) for x in A],
                        coordinates='even polynomial in v=z^2, ascending powers',A_test=az,
                        signed_regular_quotient=mz,collocation_attempts=attempts)
    return dict(b=str(b),ground_sign=None,collocation_attempts=attempts)


def isolate(cfg,record):
    center=Q(cfg['frozen_binary_b'])
    left=None;right=None;cache={}
    def sample(b):
        nonlocal left,right
        if b not in cache:
            d=test(b,cfg);cache[b]=d;record(d)
            if d['ground_sign']==-1 and (left is None or left<b):left=b
            if d['ground_sign']==1 and (right is None or b<right):right=b
            if left is not None and right is not None and left>=right:
                raise ArithmeticError('opposite proven signs contradict ground root uniqueness')
        return cache[b]['ground_sign']
    for b in (Q(2,11),Q(1,4)):sample(b)
    for k in cfg['original_center_offsets']:
        width=Q(1,2**k)
        for b in (center-width,center+width):
            if (left is None or b>left) and (right is None or b<right):sample(b)
    if left is not None and right is not None:
        wanted=Q(1,2**cfg['target_bits'])
        for _ in range(cfg['max_refinements']):
            if right-left<=wanted:break
            l,r=left,right
            if sample((l+r)/2) is None:
                sample((2*l+r)/3);sample((l+2*r)/3)
                if (l,r)==(left,right):break
    if left is None or right is None:return dict(isolated=False)
    return dict(isolated=True,bracket=[str(left),str(right)],width=str(right-left),
          true_minus_frozen=[str(left-center),str(right-center)],
          m4_invertible_range=bool(Q(2,11)<=left<right<=Q(1,4)),
          continuum_parameter='unique ground zero on the analytic H56 quartic family')
