"""Directed 256-bit signed initial Fourier errors for the shifted keep reference, including its complete .11-strip tail."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_codazzi_collar import sha,read,en
from keep_wide_rim_domain import algebra

from keep_rim_laurent import weights
D=1<<256
def upper_exp_decay(x):
    term=total=Q(1)
    for k in range(1,241):term*=x/k;total+=term
    return Q(-((-total.denominator*D)//total.numerator),D)
class Box:
    def __init__(self,l,u):self.l,self.u=l,u
    @classmethod
    def value(cls,q):
        t=Q(q)*D;return cls(t.numerator//t.denominator,-((-t.numerator)//t.denominator))
    def __add__(x,y):return Box(x.l+y.l,x.u+y.u)
    def __neg__(x):return Box(-x.u,-x.l)
    def __sub__(x,y):return x+-y
    def __mul__(x,y):
        a=[x.l*y.l,x.l*y.u,x.u*y.l,x.u*y.u];return Box(min(a)//D,-((-max(a))//D))
    def __truediv__(x,y):
        assert y.l>0;return x*Box(D*D//y.u,-((-D*D)//y.l))
    def sqrt(x):
        assert x.l>0;return Box(math.isqrt(x.l*D),math.isqrt(x.u*D)+1)
zero=Box.value(0);one=Box.value(1);two=Box.value(2)
def grid(N):
    c=zero
    for j in range(N.bit_length()-3):c=((one+c)/two).sqrt()
    s=(one-c*c).sqrt();u,v=one,zero;cs=[];sn=[]
    for j in range(N):cs.append(u);sn.append(v);u,v=u*c-v*s,v*c+u*s
    assert u.l<=D<=u.u and v.l<=0<=v.u;return cs,sn

def evaluate(z,C,S):
    N=len(C);terms=[]
    for k in range(1,z.m+1):
        a,b=int(z.r[z.m+k]),int(z.i[z.m+k]);assert a==int(z.r[z.m-k]) and b==-int(z.i[z.m-k]);
        if a:terms.append((k,2*a,C))
        if b:terms.append((k,-2*b,S))
    ans=[];assert not z.i[z.m]
    for j in range(N):
        l=u=int(z.r[z.m])*D
        for k,v,tab in terms:
            t=tab[j*k%N];a,b=v*t.l,v*t.u;l+=min(a,b);u+=max(a,b)
        ans.append(Box(l//z.d,-((-u)//z.d)))
    return ans

def main(a):
    wide=read(a.domain);raw=read(a.raw);assert sha(a.raw)==wide['raw'] and sha(a.domain)=='1205fafe118555fb45ad8b7cce5eb4df2b7ee27d830b0757bbe7c511fc6399ba'
    E,P,H,J,A,_=algebra(raw,(Q(wide['mu_lower'])+Q(wide['mu_upper']))/2);N=4096;K=1336;C,S=grid(N);pv,hv,jv,av=[evaluate(t,C,S) for t in (P,H,J,A)];large=Q(wide['strip']);ds=upper_exp_decay(N*large)
    # sqrt(P) is the true speed on the real line; its .11-strip modulus is <1 from the same Laurent input.
    from keep_wide_rim_domain import expo
    ep=expo(large);r=Q(ep.r,1<<128);step=Q(1);ww=[];den=1<<160
    for k in range(P.m+1):ww.append(step);z=step*r;step=Q(-((-z.numerator*den)//z.denominator),den)
    assert P.norm(ww)<1
    mean=sum((p.sqrt() for p in pv),zero)/Box.value(N);alias=Box.value(2*ds/(1-ds));mu=Box(mean.l-alias.u,mean.u+alias.u);ee=Box.value(E);eb=ee.sqrt();B=[];V=[]
    for p,h,j,b in zip(pv,hv,jv,av):
        qq=ee*mu*mu*h-p*p*p;sq=qq.sqrt();pp=p*p.sqrt();B.append(eb*pp/(Box.value(16)*sq));V.append(ee*mu*pp/h*(j/sq-b/(two*qq)))
    with np.load(a.ref) as ref:initial=ref['y'][0];assert initial.shape in ((2,225),(2,385))
    bands=[Q('.075'),Q('.07'),Q('.065'),Q('.06')];wts=[weights(s/128,128*K)[::128] for s in bands];out={}
    for label,rows,tab,sg,goal,cb in [('b',B,C,1,0,Q(3)),('v',V,S,-1,1,Q(778))]:
        alias=2*cb*upper_exp_decay((N-K)*large)/(1-ds);ret=[Q(0)]*len(bands)
        for k in range(0,K+1,2):
            l=u=0
            for j,v in enumerate(rows):
                t=tab[j*k%N];es=(v.l*t.l,v.l*t.u,v.u*t.l,v.u*t.u);l+=min(es);u+=max(es)
            lo,hi=Q(l,N*D**2),Q(u,N*D**2)
            if sg<0:lo,hi=-hi,-lo
            word=Q(initial[goal,k//2]) if k//2<initial.shape[1] else Q(0);err=max(abs(lo-word),abs(hi-word))+alias
            for n,wt in enumerate(wts):ret[n]+=(1 if k==0 else 2)*wt[k]*err
        out[label]={}
        for s,p in zip(bands,ret):
            d=large-s;tail=2*cb*upper_exp_decay((K+1)*d)/(1-upper_exp_decay(d));out[label][str(s)]=dict(retained=en(p),tail=en(tail),total=en(p+tail))
    result=dict(source=sha(Path(__file__)),true_domain=sha(a.domain),reference=sha(a.ref),raw=sha(a.raw),samples=N,last_coefficient=K,interval_scale_bits=256,errors=out);a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('domain','raw','ref','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
