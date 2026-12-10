"""Rational twelve-band test with the actual three-dimensional physical return."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from bisect import bisect_right
from math import isqrt, factorial
from pathlib import Path
import json, sys

def checked(path, expected):
    buf=Path(path).read_bytes()
    assert sha256(buf).hexdigest()==expected
    return buf

def roots(x):
    y=Q(x)*2**360
    a=isqrt(y.numerator//y.denominator)
    return Q(a,2**180),Q(a+1,2**180)

def qs(s):
    return list(map(Q,s.split()))

S=qs('1.74524 1.70730 1.72081')
N=qs('85.65185 87.15860 88.36411')
I=range(3)
h=qs('1 .01651 .000031')+[Q('1e-7')]*9
bands=[24576,27500,32000,38000,45000,64000,68500,75000,2**19,2**28,2**34,2**48]
cuts=qs('4878.14688 2852.57395 1968.27786 1738.90626 1011.10315 1089.79399 789.98021 503.26027 257.30261 73.9939 18.37138')
micros=[[18915574817,5660041411,4356242068,3443836201,1040992306,1,1],
        [5632997450,4652747668,2728040426,1731744325,242470352,1,1],
        [4327337264,2726947212,2063407474,1313247359,185294141,1,1],
        [3413781212,1729021029,1312990419,1204253001,231390001,1,1],
        [1020018371,239302682,183321835,210971001,62203001,297744747,1],
        [1,1,1,1,332065158,96137055,62172152],
        [1,1,1,1,1,62200102,59398200]]

def corner(v):
    a,b,c,d,e,f,g,h,i=v
    det=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    assert -282 < det < Q('-38.34')
    r=[t/det for t in [e*i-f*h,c*h-b*i,b*f-c*e,f*g-d*i,a*i-c*g,
                        c*d-a*f,d*h-e*g,b*g-a*h,a*e-b*d]]
    def price(trans,weighted):
        n,s=(S,N) if trans else (N,S)
        def y(i,j):return r[3*j+i if trans else 3*i+j]
        w=[sum(n[j]*abs(y(i,j)) for j in I) for i in I]
        u=[s[i]/w[i] if weighted else 1 for i in I]
        g=sum(n[j]*n[k]*abs(sum(u[i]*y(i,j)*y(i,k) for i in I)) for j in I for k in I)
        return g*(sum(s[i]**2/u[i] for i in I) if weighted else 1)
    return sum(x*x for x in r),price(False,False),price(True,False),min(price(False,True),price(True,True))

def boxes():
    lo=qs('3.4469 2.8956 1.9698 4.7112 -4.0777 -5.5529 0.5384 -4.0264 -0.5121')
    hi=qs('4.7311 4.1924 3.4822 6.1408 -2.6123 -3.8171 2.1936 -2.2896 1.5401')
    mx=list(map(max,zip(*(corner(v) for v in product(*zip(lo,hi))))))
    assert all(v<t*t for v,t in zip(mx,qs('1.22 146 3.146 375.5')))
    assert Q('375.5')**2<3*217**2
    for j,r in zip(bands[1:4],h[1:4]):
        s=Q('.00141')*(j-24576)
        lower=sum(s**k/factorial(k) for k in range(70))
        assert (r*lower)**6>Q(j+1,24577)
    print('corner upper norms',*[float(roots(y)[1]) for y in mx])

def form(path,sep=False):
    arms=json.loads(checked(path,'395e8beeb79d5b56c2fb7fe61bd6ebbe34c95f5d809cc07305dd623e247c652a'))
    assert arms['starts']==[22000]+bands[:10]
    def price(i,j):
        if sep and min(i,j)<7 and max(i,j)==8:return Q("1e-6")
        if max(i,j)<9 and min(i,j)<7:
            return Q(int(arms['upper'][i+1][j+1]),2**160)
        if min(i,j)<4:
            assert max(i,j)>=9 and 64*bands[min(i,j)+1]<bands[max(i,j)]
            return Q('1e-8')
        p=Q(micros[i-4][j-4],10**6)
        if min(i,j)>=8 and max(i,j)>=9 and abs(i-j)<=1:p-=Q('25.64')
        return p
    d=[]
    for l,t in zip(bands,cuts):
        assert 0<2*t<l
        x=Q('3.141592')*t/l
        d.append(2*l*(x-x**3/6+x**5/120-x**7/5040)-Q('2e-8'))
    e=Q('.57145548')
    mix=[Q('1e-8')]*9+[Q('.030001'),Q('1.000001')+Q('.561284')/3
        +Q('8.56')*roots(d[-1]/(Q('.010')*2**32-Q('4.46')))[1]+Q('5e-8')*roots(d[-1]*e)[1]]
    a=[[(v-822*(i<9) if i==j else 0)-(price(i,j)+price(j,i))/2 for j in range(11)]
       +[-mix[i]] for i,v in enumerate(d)]
    a.append([-x for x in mix]+[e/10])
    return [[t-217*h[i]*h[j] for j,t in enumerate(row)] for i,row in enumerate(a)]

def solve(a,c):
    # Reverse symmetric elimination; augment with one column h.
    n=len(a)
    r=[row[:]+[h[i]] for i,row in enumerate(a)]
    for i in range(n):r[i][i]-=c
    piv=[]
    for i in reversed(range(n)):
        d=r[i][i]
        assert d>0
        piv.append(d)
        for j in range(i):
            t=r[j][i]/d
            for k in [*range(i),n]:
                r[j][k]-=t*r[i][k]
    v=[]
    for i in range(n):v.append((r[i][-1]-sum(t*u for t,u in zip(r[i],v)))/r[i][i])
    return piv,v

def roster(path):
    original=list(map(int,checked(path,'31e47b09dff888a82ebbb6baa753fc43dec3aa1120e0a750335bab4564cf0c4f').split()))
    assert len(original)==37380 and original==sorted(set(original)) and original[-1]<2**38
    al,ah=[(3*y-1114)/1693 for y in roots(3)]
    kept=[];new=[];count=[0]*11
    for j in original:
        if j<24576:
            kept.append(j)
            continue
        i=bisect_right(bands,j)-1
        a,b=j*al,j*ah
        k=a//1
        assert k==b//1
        v=max(0,j*(a-k-Q(1,2))+Q('.69447969872'),-j*(b-k-Q(1,2))-Q('.70523388664'))
        if v>cuts[i]:
            new.append(j)
            count[i]+=1
        else:kept.append(j)
    assert len(kept)==34660 and sorted(kept+new)==original
    print('removed',count)
    for seq in (kept,new):
        print(len(seq),sha256(''.join(str(j)+'\n' for j in seq).encode()).hexdigest())

if __name__=='__main__':
    boxes()
    a=form(sys.argv[1])
    lam=Q('.0205')
    piv,_=solve(a,lam)
    print('pivots',*[float(t) for t in piv])
    _,v=solve(a,Q(0))
    eta=sum(z*t for z,t in zip(h,v))
    m=roots(sum(z*z for z in v))[1]
    r=(m+roots(eta/lam)[1])/(2*roots(3)[0])
    print('supports',float(eta),float(m),float(r))
    assert eta<Q('.004221') and m<Q('.304') and r<Q('.219')
    roster(sys.argv[2])
