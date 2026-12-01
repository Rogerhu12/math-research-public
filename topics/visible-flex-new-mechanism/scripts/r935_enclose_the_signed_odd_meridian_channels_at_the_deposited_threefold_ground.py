"""Directed odd meridian comparison across the previously isolated threefold root interval."""
from fractions import Fraction as Q
import mpmath as mp
from r935_isolate_the_unique_twofold_ground_zero_with_regular_pole_polynomials import (
    trim,scale,plus,product,derivative,positive_certificate)


def propose(b,k,n,digits,bits):
    with mp.workdps(digits):
        beta=mp.mpf(b.numerator)/b.denominator;p=k*k-1
        M=mp.matrix(n+2);rhs=mp.matrix(n+2,1)
        for i in range(n):
            v=(1-mp.cos(mp.pi*(2*i+1)/(2*n)))/2;S=1-v;U=beta+(1-beta)*v
            c0=-(k+1)*(k+2)*U**2+p*S*beta*(1-beta)-2*p*v*(1-beta)*U
            c1=(6*S-4*(k+1)*v)*U**2;c2=4*v*S*U**2
            for j in range(n+1):
                M[i,j]=c0*v**j+(c1*j*v**(j-1) if j else 0)+(c2*j*(j-1)*v**(j-2) if j>=2 else 0)
            M[i,n+1]=S*U**2
        M[n,0]=1;rhs[n]=1
        for j in range(n+1):M[n+1,j]=4*j+k+2+2*(k-1)*(1-beta)
        a=mp.lu_solve(M,rhs);d=1<<bits
        return [Q(int(mp.nint(a[j]*d)),d) for j in range(n+1)]


def residual(b,k,co):
    A=list(co);A[0]=Q(1)
    v=[0,1];S=[1,-1];U=[b,1-b];U2=product(U,U);p=k*k-1
    slope=4*sum(derivative(A))+(k+2+2*(k-1)*(1-b))*sum(A)
    A[-1]+=slope/4;A.append(-slope/4)
    c0=plus(scale(U2,-(k+1)*(k+2)),scale(S,p*b*(1-b)),scale(product(v,U),-2*p*(1-b)))
    raw=plus(product(c0,A),product(product(plus(scale(S,6),scale(v,-4*(k+1))),U2),derivative(A)),
             scale(product(product(product(v,S),U2),derivative(derivative(A))),4))
    if sum(raw):raise ArithmeticError('unmatched real polar slope')
    out=[];s=Q(0)
    for q in raw[:-1]:s+=q;out.append(s)
    return A,trim(out)


def odd_gaps(old,cfg):
    if not old.get('complete'):return dict(complete=False,reason='no deposited root interval')
    left,right=map(Q,old['bracket'])
    M=max(map(Q,old['one_sided_integral_upper']))
    branches=[]
    for k in (5,7):
        trials=[];certified=False
        for n in cfg['orders']:
            co=propose((left+right)/2,k,n,cfg['digits'],cfg['bits'])
            ab=[residual(left+(right-left)*j/3,k,co) for j in range(4)]
            r=[v[1] for v in ab]
            p=plus(scale(r[1],27),scale(r[0],-8),scale(r[3],-1));q=plus(scale(r[2],27),scale(r[0],-1),scale(r[3],-8))
            bs=[r[0],scale(plus(scale(p,2),scale(q,-1)),Q(1,18)),scale(plus(scale(q,2),scale(p,-1)),Q(1,18)),r[3]]
            sg=(bs[0][0]>0)-(bs[0][0]<0)
            apos=[positive_certificate(ab[j][0],cfg['cells']) for j in (0,3)]
            signed=[positive_certificate(scale(row,sg),cfg['cells']) for row in bs] if sg else []
            codim=(k*k-1)*M<1
            certified=bool(sg and all(t['positive'] for t in apos+signed) and (sg<0 or codim))
            trials.append(dict(degree=n,A=co and list(map(str,co)),positive_A=apos,bernstein_sign_checks=signed,
                               sign=int(sg),codimension_one_positive=bool(codim),excludes_zero=certified))
            if certified:break
        branches.append(dict(k=k,trials=trials,excludes_zero=certified))
    return dict(bracket=old['bracket'],channels=branches,complete=all(t['excludes_zero'] for t in branches))
