"""Complete initial-diameter enclosure on the stored new periodic world.
For each regular refined grid every unordered pair is covered by an integer
box tree. Global pure second derivatives pay for inter-grid material."""
from pathlib import Path
from math import comb,factorial
from fractions import Fraction
import heapq,json
import numpy as np
from flint import arb,ctx
from forward_bounds import I,isum,normlast,down,up

FILE='full_quantized_registered_cartesian_torus_before_its_exact_area_normalization.npz'
def ar(x):return arb(x.numerator)/x.denominator
def ai(x):return I(down(float(x.lower())),up(float(x.upper())))
def coeffs(s):
    return [sum((-1)**j*comb(6,j)*(s+3-r-j)**5 for j in range(4-r))/factorial(5) for r in range(-2,4)]

def nodes(C,k,Q):
    weights=[[ai(ar(v)) for v in coeffs(Fraction(i,k))] for i in range(k)]
    cloud=[];err=0.
    for i in range(k):
        a=isum(C.roll(-r,0)*w for r,w in zip(range(-2,4),weights[i]))
        for j in range(k):
            y=isum(a.roll(-r,1)*w for r,w in zip(range(-2,4),weights[j]))
            z=np.rint((y.l+y.h)*(.5*Q)).astype(np.int64)
            if abs(z).max()>2**27:raise ArithmeticError('int64 quadratic distance budget')
            e=normlast(y-I(z.astype(float)/Q));err=max(err,float(e.h.max()));cloud.append(z.reshape(-1,3))
    return np.vstack(cloud),err

class Tree:
    def __init__(self,P):
        self.P=P;self.nodes=[];self.order=np.arange(len(P));self.build(0,len(P))
    def build(self,a,b):
        ix=self.order[a:b];p=self.P[ix];lo=p.min(axis=0);hi=p.max(axis=0);node=len(self.nodes)
        self.nodes.append([lo,hi,a,b,None,None]);d=np.argmax(hi-lo)
        if b-a>40:
            cut=(b-a)//2;ii=np.argpartition(p[:,d],cut);self.order[a:b]=ix[ii]
            self.nodes[node][4:]=[self.build(a,a+cut),self.build(a+cut,b)]
        return node
    def upper(self,i,j):
        a,b=self.nodes[i],self.nodes[j];q=np.maximum(abs(a[0]-b[1]),abs(a[1]-b[0]))
        return int(q@q)
    def diameter(self):
        P=self.P;best=0;pair=None;queue=[];visits=0;leaves=0
        for i in np.linspace(0,len(P)-1,9,dtype=int):
            for _ in range(5):
                d=P-P[i];ds=(d*d).sum(axis=1);j=int(np.argmax(ds))
                if ds[j]>best:best=int(ds[j]);pair=(int(i),j)
                i=j
        def put(i,j):
            upper=self.upper(i,j)
            if upper>best:heapq.heappush(queue,(-upper,i,j))
        put(0,0)
        while queue:
            neg,i,j=heapq.heappop(queue);visits+=1
            if -neg<=best:break
            A,B=self.nodes[i],self.nodes[j]
            if A[4] is None and B[4] is None:
                ia=self.order[A[2]:A[3]];ib=self.order[B[2]:B[3]]
                d=P[ia,None]-P[ib];d2=(d*d).sum(axis=2);a,b=np.unravel_index(np.argmax(d2),d2.shape)
                if d2[a,b]>best:best=int(d2[a,b]);pair=(int(ia[a]),int(ib[b]))
                leaves+=1
            elif i==j:
                put(A[4],A[4]);put(A[4],A[5]);put(A[5],A[5])
            elif B[4] is None or (A[4] is not None and max(A[1]-A[0])>=max(B[1]-B[0])):
                put(A[4],j);put(A[5],j)
            else:
                put(i,B[4]);put(i,B[5])
        return best,pair,visits,leaves

def main():
    ctx.prec=160;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);a=np.load(p/FILE)
    raw=a['controls'][0];den=int(a['denominator']);Q=2**25
    if den!=2**32 or np.max(abs(raw))>=2**52:raise ArithmeticError('exact controls')
    C=I(raw.astype(float)/den);n,m=raw.shape[:2];hess=[]
    for i in (0,1):
        v=C-2*C.roll(1,i)+C.roll(2,i);hess.append(arb(float(normlast(v).h.max()))*[n,m][i]**2)
    hist=[];lower=arb(0);upper=arb(int(a['dnum']))/int(a['dden'])
    for k in (3,6,9):
        pts,e=nodes(C,k,Q);d,id0,visits,leaves=Tree(pts).diameter()
        chord=arb(d).sqrt()/Q;er=arb(e);interp=sum(h/u**2 for h,u in zip(hess,(n*k,m*k)))/8
        lo=(chord-2*er).lower();hi=(chord+2*er+2*interp).upper();lower=max(lower,lo);upper=min(upper,hi)
        hist.append(dict(k=k,points=len(pts),square=d,pair=id0,directed_nodal_error=str(er),bilinear_interpolation_error=str(interp),nodes=visits,leaf_blocks=leaves,lower=str(lo),upper=str(hi)))
        if upper-lower<arb(1)/2300:break
    import math
    v=math.ceil(float(upper.upper())*10**10)+1
    if not arb(v)/10**10>upper:raise ArithmeticError('rational ceiling')
    r=dict(complete_initial_diameter_lower=str(lower),complete_initial_diameter_upper=str(upper),practical_rational_upper=[v,10**10],
           required_radius_sufficient_upper=str(arb(v)/10**11),pure_coordinate_hessians=[str(h) for h in hess],refinements=hist)
    (out/'full_initial_diameter_of_the_direct_dyadic_torus.json').write_text(json.dumps(r,indent=2))
    print('complete-direct-diameter',r,flush=True)
if __name__=='__main__':main()
