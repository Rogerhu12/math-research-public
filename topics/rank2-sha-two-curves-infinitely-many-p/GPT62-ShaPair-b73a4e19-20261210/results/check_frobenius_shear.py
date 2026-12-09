from fractions import Fraction
from math import comb

def mod(x,p):
    x=Fraction(x)
    return x.numerator*pow(x.denominator,-1,p)%p

def test(p,D):
    k=(p-3)//4; b=3*k+2; M=(p*p-2)//4
    u=D*comb((p-1)//2,k)*(-D)**k%p
    invu=pow(u,-1,p)
    h=[Fraction(1)]
    for n in range(1,M+1):
        h.append(h[-1]*Fraction(D*(2*n-1),2*n))
    sqrt=[mod(h[n]-(D*h[n-1] if n else 0),p) for n in range(M+1)]
    rpoly=[0]*(k+1)
    for j in range(k+1):
        rpoly[k-j]=D*invu*comb((p-1)//2,j)*(-D)**(2*k-j)%p
    count=0
    for n in range(M+1):
        x=mod(h[n]/(4*n+1),p)
        r=sum(rpoly[a]*sqrt[n-a] for a in range(min(k,n)+1))%p
        corr=0
        if n%p==b:
            m=n//p
            corr=D*invu*mod(h[m]/(4*m+3),p)%p
        assert (r-x)%p==corr,(p,D,n,r,x,corr)
        count+=1
    # Verify the p^2-block coefficient of the logarithm at the resonant low digit.
    assert mod(h[b]/p,p)==2*D*invu%p
    count+=1
    return count

if __name__=='__main__':
    n=sum(test(p,D) for p in (7,11,19,23,31,43,47,59,67)
          for D in (1,137**2,219**2))
    print(f'{n} exact modular identities verified')
