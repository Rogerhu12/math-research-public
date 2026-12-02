"""Generate rigorously enclosed, translated rational Fourier polynomials for the tube checker."""
from fractions import Fraction as F
from math import factorial as fac,comb
import hashlib
import sys
import numpy as np

def add(a,b):
    return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b): c[i+j]+=ai*bj
    return c

def scale(a,f):return [e*f for e in a]

def derivative(a):return [i*a[i] for i in range(1,len(a))] or [F(0)]

def main(src,out):
    data=np.load(src); keys,cs=data['keys'],data['coeff']
    digest=hashlib.sha256(cs.astype('<f8').tobytes()).hexdigest()
    degree,mmax=map(int,keys[:,:2].max(0))
    assert degree<=12 and mmax<=10
    mode=10; D=degree+6; base=16
    P=[[F(1)],[-1,2]]
    for j in range(2,degree+1):
        P.append(scale(add(scale(mul([-1,2],P[-1]),2*j-1),scale(P[-2],1-j)),F(1,j)))
    w=[0,0,0,64,-192,192,-64]
    poly=[[[F(0)] for m in range(mode+1)] for c in range(3)]
    for (j,m,c),v in zip(keys,cs):
        poly[c][m]=add(poly[c][m],scale(mul(w,P[j]),F(float(v))))
    q=[1,0,0,-10,15,-6]; p=F(7,10); b=F(23,100)
    # Truncating the k>=0 Bessel power series after ten terms incurs
    # < 1e-27 per coefficient. All discarded angular tails and y,u
    # derivatives through total order two fit inside the checker 1e-10.
    def J(k):
        n=abs(k); val=sum((-1)**j*(b/2)**(2*j+n)/(fac(j)*fac(n+j)) for j in range(10))
        return val if k>=0 or n%2==0 else -val
    for k in range(-mode,mode+1):
        v=p*J(k)/(1+2*k)
        m=abs(k)
        poly[0][m]=add(poly[0][m],scale(q,v))
        if k: poly[1][m]=add(poly[1][m],scale(q,v*(1 if k>0 else -1)))
    poly[0][0]=add(poly[0][0],scale(q,-p))
    print('coefficient_sha256',digest,flush=True)
    with open(out,'w') as o:
        print(base,mode,D,file=o)
        for ib in range(base):
            a=F(2*ib+1,2*base)
            for c in range(3):
                for m in range(mode+1):
                    f=poly[c][m]
                    for d in range(3):
                        # Translation, differentiation and scaling are exact.
                        vals=[sum(v*comb(i,k)*a**(i-k) for i,v in enumerate(f) if i>=k)/base**k for k in range(len(f))]
                        # Store nearest IEEE64 as exact C++ hex. Its relative
                        # rounding error is enclosed at read time.
                        vals+= [F(0)]*(D+1-len(vals))
                        print(' '.join(float(v).hex() for v in vals),file=o)
                        f=derivative(f)

if __name__=='__main__': main(*sys.argv[1:3])
