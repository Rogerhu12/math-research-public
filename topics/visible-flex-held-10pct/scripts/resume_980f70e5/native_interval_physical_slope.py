"""Rational interval enclosure of every original normalized physical slope derivative."""
import argparse
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np

BITS=512
DEN=1<<BITS


class Box:
    __slots__=('l','h')
    def __init__(self,l,h):
        self.l,self.h=l,h
    @staticmethod
    def point(x):
        if isinstance(x,Box):return x
        f=Fraction(x);p=f.numerator*DEN;q=f.denominator
        return Box(p//q,-((-p)//q))
    def __neg__(self):return Box(-self.h,-self.l)
    def __add__(self,other):
        o=self.point(other);return Box(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __sub__(self,o):return self+(-self.point(o))
    def __rsub__(self,o):return self.point(o)+(-self)
    def __mul__(self,other):
        o=self.point(other);a,b,c,d=self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h
        return Box(min(a,b,c,d)//DEN,-((-max(a,b,c,d))//DEN))
    __rmul__=__mul__
    def __truediv__(self,other):
        o=self.point(other);assert o.l*o.h>0
        return self*Box(DEN**2//o.h,-((-DEN**2)//o.l))
    def __rtruediv__(self,o):return self.point(o)/self
    def sqrt(self):
        assert self.l>=0
        lo=math.isqrt(self.l*DEN);raw=self.h*DEN;hi=math.isqrt(raw)
        return Box(lo,hi+(hi*hi<raw))
    def magnitude(self):return max(-self.l,self.h)
    def midpoint(self):return float(Fraction(self.l+self.h,2*DEN))


class Dual:
    __slots__=('v','p','t')
    def __init__(self,v,p=0,t=0):self.v,self.p,self.t=map(Box.point,(v,p,t))
    @staticmethod
    def cast(x):return x if isinstance(x,Dual) else Dual(x)
    def __neg__(self):return Dual(-self.v,-self.p,-self.t)
    def __add__(self,x):
        b=self.cast(x);return Dual(self.v+b.v,self.p+b.p,self.t+b.t)
    __radd__=__add__
    def __sub__(self,x):return self+(-self.cast(x))
    def __rsub__(self,x):return self.cast(x)+(-self)
    def __mul__(self,x):
        b=self.cast(x);return Dual(self.v*b.v,self.p*b.v+self.v*b.p,self.t*b.v+self.v*b.t)
    __rmul__=__mul__
    def inv(self):
        z=1/self.v;return Dual(z,-self.p*z*z,-self.t*z*z)
    def __truediv__(self,x):return self*self.cast(x).inv()
    def sqrt(self):
        z=self.v.sqrt();return Dual(z,self.p/(2*z),self.t/(2*z))


def derivative(lv,p,pt,W,E):
    # The literal fixed-L first derivative of R178's original momentum_integrand.
    v=Dual(p,1,0);t=Dual(pt,0,1);k=Dual(lv)-t
    e=Dual(E);w=Dual(W);T=2*k+k*k+e*v*v;u=w*T;s=1-w*v*v;sd=(1-u).sqrt()
    fc=u*(2+sd)/(2*sd*(1+sd)*(1+sd));gc=w*(v*v+s*T/(1+sd))/(s*sd)
    y=(k*k+e*v*v)/2+k*t+T*fc+(1+k)*t*gc
    return y.p,y.t


def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def number(x,up):
    return math.nextafter(float(Fraction(x,DEN)),math.inf if up else -math.inf)


def evaluate(material,stage,cert):
    doc=json.loads((cert/'return.json').read_text());d=json.loads(material.read_text());m=d['modes'];n=d['quadrature']
    assert doc['finite_certificate'] and doc['modes']==m and doc['contraction']<1
    original=stage/'root/verified-state.npz';assert sha(original)==doc['source_root']
    assert json.loads((stage/'jets/jets.json').read_text())['jets']==d['jets']
    with np.load(original) as states:
        y=states['states'][0].copy();y[m:]*=d['rho'];assert np.array_equal(y,d['state'][:2*m])
        assert np.array_equal(states['graph'].ravel(),d['graph'])
    claim_file=cert/'claim-graph.npy';assert sha(claim_file)==doc['claim'];graph=np.load(claim_file,allow_pickle=False)
    b=Box.point;vec=np.vectorize(b,otypes=[object]);g=d['g'];r,w,W,E=map(b,(g['r'],g['w'],g['w2'],g['E']))
    C=vec(np.asarray(d['original_root_cosines']));S=vec(np.asarray(d['original_root_sines']));freq=[b(f) for f in d['freq']]
    assert C.shape==(n,m+1) and S.shape==(n,m)
    rt=b(2).sqrt();weight=[-f/(rt*r) for f in freq]
    frozen=np.empty((n,m),dtype=object)
    for ang,(lv,p,pt,_,__) in enumerate(d['angular_L_P_Pt_D_A']):
        fP,fT=derivative(lv,p,pt,W,E)
        for j in range(m):frozen[ang,j]=weight[j]*(fP*S[ang,j]+fT*C[ang,j+1]*freq[j])
    rhs=-(C.T@frozen)/n
    fac=b(d['orientation'])*b(12).sqrt()*b(d['mu'])*b(d['rho'])*w/(rt*r*r*r*r*r*r*r*r*W)
    for i in range(m):
        err=b(doc['claim_row_sum_errors'][i]).h
        for j in range(m):rhs[i+1,j]+=fac*(b(graph[i,j])+Box(-err,err))
    B=np.asarray(d['B']).reshape(m+1,m+1);assert np.array_equal(B,B.T)
    K=vec(B);norm=max(sum((b(int(i==j))-K[i,j]).magnitude() for j in range(m+1)) for i in range(m+1));assert norm<DEN
    trial=vec(np.linalg.solve(B,np.vectorize(lambda z:z.midpoint(),otypes=[float])(rhs)))
    residual=rhs-K@trial
    radial=[]
    radius=b(float(.295));assert r.l==r.h==radius.l==radius.h
    for j in range(m):
        residual_max=max(residual[i,j].magnitude() for i in range(m+1))
        radial.append(-((-residual_max*DEN)//(DEN-norm)))
    output=np.empty((m+1,m),dtype=object)
    for i in range(m+1):
        for j in range(m):
            z=trial[i,j]+Box(-radial[j],radial[j]);q=z if i==0 else rt*z+(freq[i-1]*freq[i-1]/r if i-1==j else 0)
            output[i,j]=radius*q
    return output,dict(field=doc['field'],metric=doc['metric'],original_root=doc['source_root'],material=sha(material),certificate=sha(cert/'return.json'),
                       original_jets=sha(stage/'jets/jets.json'),B_identity_norm_upper=number(norm,True),
                       solved_scaled_L_error_max=number(max(radial),True),fixed_point_bits=BITS)


def run(a):
    vals=[];sources=[]
    for mat,stage,cert in zip(a.materials,a.stages,a.certificates,strict=True):
        x,s=evaluate(mat,stage,cert);vals.append(x);sources.append(s)
    assert len(vals)==2 and vals[0].shape==vals[1].shape
    assert all(sources[0][k]==sources[1][k] for k in ('field','metric'))
    diff=vals[1]-vals[0];rows=[]
    for (i,j),v in np.ndenumerate(diff):rows.append((max(0,v.l,-v.h),v.magnitude(),i,j,v.l,v.h))
    peak=max(rows,key=lambda z:z[0]);i,j=peak[2:4];second=max(z[1] for z in rows if z[2:4]!=(i,j))
    result=dict(source=sources,source_script=sha(Path(__file__)),componentwise_peak=[number(peak[0],False),number(max(z[1] for z in rows),True)],
                physical_modes=[2*i,2*(j+1)],witness_signed=[number(peak[4],False),number(peak[5],True)],
                other_entries_upper=number(second,True),unique=peak[0]>second,shape=list(diff.shape))
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('materials','stages','certificates'):parser.add_argument('--'+k,type=Path,nargs=2,required=True)
    parser.add_argument('--out',type=Path,required=True);run(parser.parse_args())
