from math import comb
from fractions import Fraction

def vfrac(q,p,k):
    a,b=q.numerator,q.denominator
    while b%p==0:
        assert a%p==0,(q,p)
        a//=p;b//=p
    return a*pow(b,-1,p**k)%(p**k)
def mul(a,b,n,mod):
    c=[0]*n
    for i,x in enumerate(a[:n]):
        if x:
            for j,y in enumerate(b[:n-i]):
                if y:c[i+j]=(c[i+j]+x*y)%mod
    return c
def power(a,k,n,mod):
    r=[1]+[0]*(n-1)
    while k:
        if k&1:r=mul(r,a,n,mod)
        k//=2
        if k:a=mul(a,a,n,mod)
    return r

checks=0
for p in (7,11,19,23,31,43,47,59,67):
  n0=(p+1)//4; N=p*(p-2); J=(N-p)//4+1; maxn=(N+1)//4
  for D in (1,137**2,219**2):
    mod=p*p
    h=lambda n:Fraction(comb(2*n,n)*D**n,4**n)
    u=-Fraction((-1)**n0*comb(2*n0,n0)*D**n0,2*(p+1))
    us=-h(n0)
    qD=(pow(D,p-1,mod)-1)//p%p
    q2=(pow(2,p-1,mod)-1)//p%p
    A=[vfrac(h(n)/(4*n+1),p,2) for n in range(J)]
    Ap=power(A,p,J,mod)
    Av=[A[j//p] if j%p==0 else 0 for j in range(J)]
    Delta=[]
    for x,y in zip(Ap,Av):
        diff=(x-y)%mod;assert diff%p==0
        Delta.append(diff//p);checks+=1
    assert vfrac((us-u)/p,p,1)==vfrac(us,p,1)*(1-q2*pow(2,-1,p))%p;checks+=1
    for m in range((maxn-n0)//p+1):
        assert vfrac(h(n0+p*m),p,2)==vfrac(h(n0)*h(m),p,2)*(1+p*m*(qD-4))%mod;checks+=1
    for n in range(1,maxn+1):
        e=4*n-1;j=n-n0
        xp=Ap[j] if j>=0 else 0
        if e%p==0:
            num=(-vfrac(h(n),p,2)*pow(e//p,-1,mod)-vfrac(u,p,2)*xp)%mod
            assert num%p==0;direct=num//p
        else:
            num=(-vfrac(u,p,2)*xp)%mod;assert num%p==0
            direct=(-vfrac(h(n)/e,p,1)+num//p)%p
        reg=0 if e%p==0 else -vfrac(h(n)/e,p,1)
        xw=Av[j]%p if j>=0 else 0
        theta=(j//p)*xw%p if j>=0 and j%p==0 else 0
        de=Delta[j] if j>=0 else 0
        expected=(reg+vfrac(us,p,1)*((1-q2*pow(2,-1,p))*xw+(qD-4)*theta)-vfrac(u,p,1)*de)%p
        assert direct==expected,(p,D,n,direct,expected)
        checks+=1
        if e%p==0:
            num=(-vfrac(h(n),p,2)*pow(e//p,-1,mod)-vfrac(us,p,2)*xp)%mod
            assert num%p==0;direct2=num//p
        else:
            num=(-vfrac(us,p,2)*xp)%mod;assert num%p==0
            direct2=(-vfrac(h(n)/e,p,1)+num//p)%p
        expected2=(reg+vfrac(us,p,1)*((qD-4)*theta-de))%p
        assert direct2==expected2;checks+=1
print('exact arithmetic assertions:',checks)
