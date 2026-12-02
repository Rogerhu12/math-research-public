"""Certify all signed Fourier-Hermite residuals of the original two keep Codazzi equations.

Each line of the output is [cell,[b,v,cleared_b_residual,cleared_v_residual]]. Each quantity has
11 decreasing strip widths (.055 to .005); each strip records the base, first two derivative norms and
nonconstant norm. Integers are outward upper endpoints in units of 10^-15.
"""
import argparse,math,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from keep_rim_laurent import weights
from keep_codazzi_collar import sha
BITS=160;F=1<<BITS
W=weights(Q(11,200)/64,64*1300)[::64]
def up(q):
    d=1<<120;return Q(-((-q.numerator*d)//q.denominator),d)
def pack(arr,ng,nb):
    # Carry the signed base digit across each row and its zero padding.
    d=1<<(8*nb);buf=bytearray();carry=0;zeros=bytes(nb*(ng-arr.shape[1]))
    for row in arr:
        for c in row:
            z=int(c)+carry;buf.extend((z%d).to_bytes(nb,'little'));carry=z//d
        if zeros:
            buf.extend(zeros if carry==0 else bytes([255])*len(zeros))
    return int.from_bytes(buf,'little')+(carry<<(8*len(buf)))
def conv(a,b):
    nr=a.shape[0]+b.shape[0]-1;ng=a.shape[1]+b.shape[1]-1;L=nr*ng
    if a.shape[1]==1 or b.shape[1]==1:
        aa,bb=(a,b) if a.shape[1]==1 else (b,a);out=np.zeros((nr,ng),dtype=object)
        for i,cc in enumerate(aa[:,0]):
            if cc:out[i:i+bb.shape[0]]+=bb*cc
        return out
    # Every exact convolution digit lies strictly between -base/2 and base/2.
    n=max(abs(int(z)) for z in a.flat).bit_length()+max(abs(int(z)) for z in b.flat).bit_length()+min(a.size,b.size).bit_length()+3
    nb=(n+7)//8;d=1<<(8*nb);h=d//2
    c=pack(a,ng,nb)*pack(b,ng,nb);mod=d**L if c<0 else 0;buf=(c+mod).to_bytes(L*nb,'little');carry=0;rows=[]
    for j in range(L):
        z=int.from_bytes(buf[j*nb:(j+1)*nb],'little')+carry
        x=(z+h)%d-h;carry=(z-x)//d;rows.append(x)
    return np.array(rows,dtype=object).reshape(nr,ng)

class P:
    def __init__(self,a,phase=0,err=Q(0)):
        self.a=np.asarray(a,dtype=object);self.phase=phase;self.m=(self.a.shape[1]-1)//2;self.err=up(err);self._mag=None
    def mags(self):
        return [sum(abs(int(x)) for x in self.a[:,j]) for j in range(2*self.m+1)]
    def norm(self,w,j=0):
        return sum(q*w[abs(2*(k-self.m))]*abs(2*(k-self.m))**j for k,q in enumerate(self.mags()))/F
    def mag(self):
        if self._mag is None:self._mag=up(self.norm(W))
        return self._mag
    @classmethod
    def init(cls,a,ph=0):
        a=np.asarray(a,dtype=object);aa=np.zeros(a.shape,dtype=object);ee=Q(0);m=(a.shape[1]-1)//2
        for ix,z in np.ndenumerate(a):
            z=Q(z);v=round(z*F);aa[ix]=v;ee+=abs(z-Q(v,F))*W[abs(2*(ix[1]-m))]
        return cls(aa,ph,ee)
    def __add__(a,b):
        if not isinstance(b,P):b=P.init([[b]])
        assert a.phase==b.phase
        m=max(a.m,b.m);r=max(len(a.a),len(b.a));z=np.zeros((r,2*m+1),dtype=object)
        for o in (a,b):z[:len(o.a),m-o.m:m+o.m+1]+=o.a
        return P(z,a.phase,a.err+b.err)
    __radd__=__add__
    def __neg__(a):return P(-a.a,a.phase,a.err)
    def __sub__(a,b):return a+(-b)
    def __mul__(a,b):
        if not isinstance(b,P):
            if isinstance(b,int):return P(a.a*b,a.phase,a.err*abs(b))
            b=P.init([[b]])
        cc=conv(a.a,b.a)
        if a.phase and b.phase:cc=-cc
        out=np.array([(int(z)+(F//2))//F for z in cc.flat],dtype=object).reshape(cc.shape)
        m=a.m+b.m;rounding=sum(sum(abs(int(z)-int(y)*F) for z,y in zip(cc[:,j],out[:,j],strict=True))*W[abs(2*(j-m))] for j in range(2*m+1))/F**2
        return P(out,(a.phase+b.phase)%2,a.err*b.mag()+b.err*a.mag()+a.err*b.err+rounding)
    __rmul__=__mul__
    def dx(a):
        z=np.array([i*a.a[i] for i in range(1,len(a.a))],dtype=object) if len(a.a)>1 else np.zeros((1,a.a.shape[1]),dtype=object)
        return P(z,a.phase,a.err*(len(a.a)-1))
    def da(a):
        k=np.arange(-2*a.m,2*a.m+1,2,dtype=object)
        return P(a.a*k*(-1 if a.phase else 1),1-a.phase,a.err*2*a.m)
def state(z,dy,z1,dy1,dr,m,phase):
    def words(x):
        x=list(map(Q,x));return ([(-v if phase else v) for v in x[:0:-1]]+x)
    a,b,c,d=map(words,(z,dy,z1,dy1))
    return P.init([a,[dr*v for v in b],[3*(y-x)-dr*(2*u+v) for x,u,y,v in zip(a,b,c,d)],[2*(x-y)+dr*(u+v) for x,u,y,v in zip(a,b,c,d)]],phase)
def qm(R,W0,windows,lo,hi):
    x=P.init([[hi],[lo-hi]]);u=x*(1/R);u2=u*u
    w=(15*W0/8)*u*(1-Q(2,3)*u2+Q(1,5)*u2*u2);wp0=(15*W0/(8*R))*(1-u2)*(1-u2);base=w;wp=wp0
    for ty,l,h,a in windows:
        if hi<=l or lo>=h:continue
        assert l<=lo<=hi<=h
        t=(x-l)*(1/(h-l));g=t*(1-t);bl=64*g*g*g;bd=(192/(h-l))*g*g*(1-2*t)
        if ty=='relative':bl,bd=-base*bl,-(wp0*bl+base*bd)
        w=w+a*bl;wp=wp+a*bd
    E=1+w*w;Qm=x*w*wp;return x,E,Qm
P.__rsub__=lambda a,b:-a+b
def main(a):
    z=np.load(a.ref);rs=z['r'];ys=z['y'];ds=z['dy'];m=ys.shape[2]-1
    assert sha(a.raw)=='ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3' and sha(a.geometry)=='80c24803e6f149743bd1f71e247acb3478ae9266e8fd1cc58f1984fb87ad3f30'
    raw=json.loads(a.raw.read_bytes());R,W0=(Q(float.fromhex(raw[k])) for k in ('R_hex','W_hex'))
    g=json.loads(a.geometry.read_bytes());windows=[(ty,Q(l),Q(h),Q(a)) for ty,l,h,a in g['macro_affine']['windows']]
    rad=[{float(Q(57,200)):Q(57,200),float(Q(7,25)):Q(7,25)}.get(x,Q(x)) for x in rs]
    bands=[Q('.055'),Q('.05'),Q('.045'),Q('.04'),Q('.035'),Q('.03'),Q('.025'),Q('.02'),Q('.015'),Q('.01'),Q('.005')]
    weights2=[weights(q/64,64*675)[::64] for q in bands]
    assert ys.shape==ds.shape==(len(rad),2,113) and rad[0]==R and all(x>y for x,y in zip(rad,rad[1:]))
    out=a.out.open("w");ii=range(len(rad)-1)
    for i in ii:
        hi,lo=rad[i:i+2];r,E,q=qm(R,W0,windows,lo,hi);E2=E*E;dr=lo-hi
        b=state(ys[i,0],ds[i,0],ys[i+1,0],ds[i+1,0],dr,m,0);v=state(ys[i,1],ds[i,1],ys[i+1,1],ds[i+1,1],dr,m,1)
        pb,vp=b.da(),v.da();v2=v*v;b2=b*b;Ev2=E*v2+256*q*b2;qe=E*q
        rb=E2*(r*(b.dx()*(1/dr))-v*pb+b*vp)+b*Ev2
        rv=E2*(r*(v.dx()*(1/dr))-v*vp)-256*qe*b*pb+(E2-qe)*v+v*Ev2
        def store(x):
            # Orthogonal sine/cos phase retained; weighted base and first two raw derivatives, and nonconstant size.
            mags=x.mags(); kk=[abs(2*(k-x.m)) for k in range(2*x.m+1)];den=1<<128
            out=[]
            for ww in weights2:
                weighted=[z*(ww[k].numerator*(den//ww[k].denominator)) for z,k in zip(mags,kk)]
                def bound(n):return -((-n*10**15)//(F*den))+math.ceil(x.err*max(1,2*x.m)**order*10**15)
                rr=[]
                for order in range(3):rr.append(bound(sum(n*(k**order) for n,k in zip(weighted,kk))))
                order=0;rr.append(bound(sum(n for n,k in zip(weighted,kk) if k)))
                out.append(rr)
            return out
        data=[store(x) for x in (b,v,rb,rv)];print(json.dumps([i,data],separators=(',',':')),file=out,flush=True)
    out.close()
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('raw','geometry','ref','out'):p.add_argument('--'+key,type=Path,required=True)
    main(p.parse_args())
