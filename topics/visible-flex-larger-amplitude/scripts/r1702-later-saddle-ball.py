"""Exact sector flux, equal-length low descent and high interior ball at a later latitude."""
from fractions import Fraction as F
from hashlib import sha256
import json, pathlib
def sine(a):return 2*a/(1+a*a)
def cosine(a):return (1-a*a)/(1+a*a)
def radial(a):return 1/a-a/3
def enclose(i,N,w):
    a,b=F(i,N),F(i+1,N)
    j=sine(a); k=cosine(a); m=cosine(b)
    x=w*radial(b)+j
    y=2*w+2-2*k
    base=x*x+y*y
    if base>F(81,5) or i==0:return base,0
    p=2-m
    R=F(15,14)*(1/a+a)
    lo,hi=0,201
    while hi-lo>1:
        mid=(hi+lo)//2
        d=F(mid,1000)
        cost=2*d+F(11,7)*(F(1007,1000)*p*d+F(51,100)*R*d*d)
        if d<m and cost<j:lo=mid
        else:hi=mid
    d=F(lo,1000)
    return (x+d*(m-d/2))**2+(y+2*d*j)**2,lo
N=4096
output=[]
for threshold in [1000,990,980,975,970,960,950]:
    low,i0,d0,failed=F(10000),None,None,0
    for i in range(N):
        g,d=enclose(i,N,F(threshold,1000))
        if g<low: low,i0,d0=g,i,d
        if g<=16:failed+=1
    output.append([threshold,i0,d0,failed,low.numerator,low.denominator])
    print("BOUND",threshold,i0,d0,failed,low,float(low),flush=True)
s=(json.dumps(output,separators=(',',':'))+'\n').encode()
pathlib.Path("enclosures.json").write_bytes(s)
print("DIGEST",len(s),sha256(s).hexdigest())
