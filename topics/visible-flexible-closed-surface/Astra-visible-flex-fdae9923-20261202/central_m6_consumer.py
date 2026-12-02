"""Integer checks for the nominal m6 Frenet trace and the conditional focal bound."""
from fractions import Fraction as F
from math import isqrt
S=1<<80
cut=lambda a,d: a//d if a>=0 else -((-a)//d)
Q=lambda a,d=1:cut(a*S,d)
M=lambda a,b:cut(a*b,S)
pi=Q(3141592653589793238462643383279502884197,10**39)
def cosine(x):
    v=t=S; q=-M(x,x)
    for j in range(1,17):
        t=cut(M(t,q),2*j*(2*j-1));v+=t
    return v
def trace(B):
    N=4096; h=cut(2*pi,6*N);rho=Q(35808,100000);rs=Q(10000275,10000000)
    R=[S,0,0,0,S,0,0,0,S]
    for j in range(N):
        v=cut(pi*(2*j+1),N); v=v-2*pi if v>pi else v; C=cosine(v)
        c=M(Q(2,100),S+M(Q(65,100),2*M(C,C)-S))
        q=cut(M(rho,c)*S,rs);q=M(q,q)
        Z=M(h,M(rs,S+cut(q,2)-cut(M(q,q),8)+cut(M(M(q,q),q),16)))
        X=M(h,M(rho,M(B,C)))
        for i in (0,3,6):
            a,b,c=R[i:i+3]
            for k in (1,2,3,4):
                a,b,c=cut(M(Z,b),k),cut(-M(Z,a)+M(X,c),k),cut(-M(X,b),k)
                R[i]+=a;R[i+1]+=b;R[i+2]+=c
    return R[0]+R[4]+R[8]-2*S
lo,hi=trace(Q(19,100)),trace(Q(31,100))
print('nominal trace minus two',F(lo,S),F(hi,S),float(F(lo,S)),float(F(hi,S)),flush=True)
assert Q(-47,10**6)<lo<Q(-45,10**6) and Q(52,10**6)<hi<Q(54,10**6)
N=4096;D=5000100000;smallest=None;where=None
for j in range(N):
    v=(N-j)*10**10
    s=isqrt(v//N)
    while s*s*N<v:s+=1
    h=j+1;P=1550031000+15600*s
    gap=7058*(7*N+26*h)*D**2-1000000*h*P**2
    assert gap>0
    if smallest is None or gap<smallest:smallest=gap;where=j
print('all-angle focal rational remainder',smallest,'cell',where,flush=True)
print('nominal integer computations only; the target scalar interval and the ODE truncation proof are separate',flush=True)
