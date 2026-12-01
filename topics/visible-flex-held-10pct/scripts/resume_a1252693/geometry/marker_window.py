"""Exact rational interval bounds for the four radial R148 bump generators."""
from fractions import Fraction as Q

def mul(a,b):
    products=[x*y for x in a for y in b]
    return min(products),max(products)

def add(a,b):
    return a[0]+b[0],a[1]+b[1]

def scale(a,k):
    return mul(a,(k,k))

def power(a,k):
    assert a[0]>=0
    return a[0]**k,a[1]**k

def ceiling(a):
    return max(abs(v) for v in a)

limits=[Q(0)]*3
for j in range(1,5):
    p=2+Q(j,5)
    for k in range(256):
        t=(Q(k,256),Q(k+1,256))  # t=r^(1/5)
        s=power(t,10)              # s=r^2
        v=(1-s[1],1-s[0])
        t_j=power(t,j)
        Htan=mul(mul(t_j,power(v,3)),add((p,p),scale(s,-(p+8))))
        polynomial=add(add(scale(power(v,2),p*(p-1)),scale(mul(v,s),-8*(2*p+1))),
                       scale(power(s,2),48))
        Hrad=mul(mul(t_j,power(v,2)),polynomial)
        height=mul(power(t,10+j),power(v,4))
        grad=mul(power(t,5),Htan)
        limits=[max(limits[0],ceiling(height)),max(limits[1],ceiling(grad)),
                max(limits[2],ceiling(Htan),ceiling(Hrad))]
print([float(x) for x in limits])

