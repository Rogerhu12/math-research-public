"""Certify a compact meridian correction and its exact rotational shoulder."""
import argparse
import hashlib
import importlib
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from c9e73f4a_native_cartesian import restored
from c9e73f4a_normal_fit import METRIC, digest
from c9e73f4a_core_metric_bound import add, mul, poly
gram = importlib.import_module('199e704e_normal_cauchy_gram')
vector = importlib.import_module('199e704e_normal_vector')

METRIC_PARENT = '8bb6da01458089261021c35f78fbfdc18a8f4dc8ad5a19db40aa565eb49a356a'
COEFF = [0,0,0,-129835,-19535,14843,0,0,0,0,17352,214967,257372,179300,132601,268467,427478,450612,318266,95721,-151867,-359488,-450612,-441220,-347235,-184553,31692,286374,450612,405389,31758,0,0,-94599,0,0,0]
DESIGN = dict(base=METRIC_PARENT,lo=274,hi=342,step=2,coefficient_denominator=10**10,coefficients=COEFF)
KEY = hashlib.sha256((json.dumps(DESIGN,separators=(',',':'))+'\n').encode()).hexdigest()
EDGES = [Q(j,1000) for j in range(274,343,2)]
CAP = Q('3.805')
def correction(l,r):
    if r<=EDGES[0] or l>=EDGES[-1]:
        return poly(Q(0))
    if any(l<k<r for k in EDGES):
        raise ValueError('crossed correction knot')
    step=EDGES[1]-EDGES[0]; out=poly(Q(0))
    for j,c in enumerate(COEFF[3:-3]):
        if not c or l>=EDGES[j+4] or r<=EDGES[j]:
            continue
        for k in range(5):
            a=EDGES[j+k]
            if a>l: continue
            x=poly(l-a,r-l)
            out=add(out,Q(c*(-1)**k*comb(4,k),6*10**10)/step**3*mul(x,mul(x,x)))
    return out

def derivative(f,span):
    return poly(*(i*f[i]/span for i in range(1,len(f)))) if len(f)>1 else poly(Q(0))

def bernstein(f):
    n=len(f)-1
    return [sum(f[j]*Q(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]

def certify(l,r,A,R,d,level=0):
    v=r-l; rad=add(R,d); rv=derivative(rad,v); rvv=derivative(rv,v); av=derivative(A,v)
    a2=mul(A,A); acc=add(mul(rvv,A),-mul(rv,av))
    # k_mer^2 < CAP^2 iff CAP^2 A^4(A^2-rv^2) - (rvv*A-rv*Av)^2 > 0.
    rad2=mul(rad,rad); r2=mul(R,R)
    signs=[A,add(rad,poly(-Q('0.90'))),add(Q('0.6')**2*a2,-mul(rv,rv)),
           add(CAP**2*mul(mul(a2,a2),add(a2,-mul(rv,rv))),-mul(acc,acc)),
           add((1+Q(90,10**6))*r2,-rad2),add(rad2,-(1-Q(90,10**6))*r2)]
    mins=[min(bernstein(p)) for p in signs]
    if min(mins)>0: return 1,level,mins
    if level>=15 or any(max(bernstein(p))<=0 for p in signs):
        raise ValueError('failed on %s with %s'%(tuple(map(float,(l,r))),[float(x) for x in mins]))
    m=(l+r)/2; values=[]
    for i,ends in enumerate(((l,m),(m,r))):
        sub=[gram.restricted(a,Q(i,2),Q(1,2)) for a in (A,R,d)]
        values.append(certify(*ends,*sub,level+1))
    return values[0][0]+values[1][0],max(a[1] for a in values),[min(v) for v in zip(*(a[2] for a in values))]

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('inputs',type=Path)
    ap.add_argument('--left',default='.151');ap.add_argument('--right',default='.514');opt=ap.parse_args()
    if KEY!='2559619f7fdd2bd189bdcbf9636d456e5dbb6360cb9a22f4dd96a31b15c37b9d':raise ValueError('design identity')
    args=SimpleNamespace(**{name:opt.inputs/file for name,file in vector.FILES.items()})
    if digest(args.frozen)!=METRIC:raise ValueError('different reference')
    _,ch,c=restored(args);edges,prof=gram.profile(ch,c)
    left,right=Q(opt.left),Q(opt.right)
    if not (Q(0)<=left<=EDGES[0]<EDGES[-1]<=right<Q('0.9965')):raise ValueError('unsupported band')
    cuts=sorted(set([left,right]+[p for p in edges+EDGES if left<p<right]));ans=[]
    # At the exact decimal latitude 0.3, compare the previous revolution with this design.
    a=Q(3,10);b=min(x for x in cuts if x>a)
    def curvature_squared(A,R):
        span=b-a; rv=derivative(R,span); rvv=derivative(rv,span); av=derivative(A,span)
        return (rvv[0]*A[0]-rv[0]*av[0])**2/(A[0]**4*(A[0]**2-rv[0]**2))
    A,R=prof(a,b);before=curvature_squared(A,R);after=curvature_squared(A,add(R,correction(a,b)))
    if not (Q('5.176')**2<before<Q('5.177')**2 and Q('3.795')**2<after<Q('3.796')**2):
        raise ArithmeticError('single-latitude comparison failed')
    for l,r in zip(cuts,cuts[1:]):
        A,R=prof(l,r);ans.append(certify(l,r,A,R,correction(l,r)))
    print(json.dumps(dict(target=KEY,left=str(left),right=str(right),k_mer=str(CAP),
            first_pieces=len(cuts)-1,cells=sum(a[0] for a in ans),depth=max(a[1] for a in ans),
            lower_diagnostics=[float(np.nextafter(float(min(c)),-np.inf)) for c in zip(*(a[2] for a in ans))],
            radius_lower='.90',speed_upper='.6',relative_metric_ppm=90,normal_radius='.26')))

if __name__=='__main__':main()
