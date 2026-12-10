"""Directed integer proof for the explicit m=2 full-kernel axial mother.
Read the H chosen by each preceding frozen budget without rerunning either fit.
Every interval endpoint is an integer in units of 10^-25.
"""
import hashlib,json,math,zipfile
from pathlib import Path
Q=10**25
def ceildiv(a,b):
    return -((-a)//b)
class I:
    def __init__(self,a,b=None):
        self.a=a;self.b=a if b is None else b
        assert self.a<=self.b
    @classmethod
    def n(cls,n):return cls(n*Q)
    def __add__(self,x):
        if not isinstance(x,I):x=I.n(x)
        return I(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,x):return self+(-x)
    def __rsub__(self,x):return (-self)+x
    def __mul__(self,x):
        if not isinstance(x,I):x=I.n(x)
        pairs=[j*k for j in (self.a,self.b) for k in (x.a,x.b)]
        return I(min(pairs)//Q,ceildiv(max(pairs),Q))
    __rmul__=__mul__
    def __truediv__(self,x):
        if not isinstance(x,I):x=I.n(x)
        assert x.a>0
        return self*I(Q*Q//x.b,ceildiv(Q*Q,x.a))
    def sq(self):
        z=0 if self.a<=0<=self.b else min(self.a*self.a,self.b*self.b)
        return I(z//Q,ceildiv(max(self.a*self.a,self.b*self.b),Q))
    def sqrt(self):
        assert self.a>=0
        lo=math.isqrt(self.a*Q);hi=math.isqrt(self.b*Q)
        return I(lo,hi+int(hi*hi<self.b*Q))
    def exp(self):
        assert 0<=self.a<=self.b<=2*Q
        total=I.n(1);term=total
        for n in range(1,65):
            term=term*self/n;total=total+term
        assert 2**66*Q<math.factorial(65)
        return I(total.a,total.b+1)
    def absmax(self):return max(abs(self.a),abs(self.b))

def box(lo,hi,N):
    return I(lo*Q//N,ceildiv(hi*Q,N))
def polynomial(y):
    d=(6-2*y-3*y.sq()).sqrt()
    E=(3+(3*y+5)/(1+d))/2
    dp=-(1+3*y)/d
    Ep=(I.n(3)/(1+d)-(3*y+5)*dp/(1+d).sq())/2
    return E,Ep
def read(name):
    path=Path(name+".zip")
    with zipfile.ZipFile(path) as fp:
        text=fp.read(next(t for t in fp.namelist() if t.endswith("mirror-return.json")))
    obj=json.loads(text)
    return dict(name=name,json_bytes=len(text),json_sha256=hashlib.sha256(text).hexdigest(),
                chosen=obj["chosen"],roots=obj["roots"],lastHeld=obj["stages"][-1]["held"])
def run(H,N):
    r=I.n(0);dm=0;curv=0;p0=None
    for j in range(N):
        y=box(j,j+1,N);x=y.sqrt();iy=1-y
        E,Ep=polynomial(y)
        rr=(r+I(0,ceildiv(E.b,2*N))).exp()
        r=r+E/(2*N)
        b=x*E; bp=E+2*y*Ep
        h=-x+iy*b;hp=-1-2*x*b+iy*bp
        v2=rr.sq()*h.sq()+H.sq()*iy
        assert v2.a>0
        v=v2.sqrt()
        km=-H*rr*(x*h+iy*(b*h+hp))/(v2*v)
        kl=H/(rr*v)
        D=2*(rr.sq()*iy+H.sq()*y).sqrt()
        supp=H*rr*(1-x*iy*b)/v
        dm=max(dm,D.b);curv=max(curv,km.absmax(),kl.absmax())
        p0=supp.a if p0 is None else min(p0,supp.a)
    return dict(N=N,D_upper=dm,C_upper=curv,P_lower=p0,CD_upper=ceildiv(dm*curv,Q),
                tenTubeProof=(dm*curv<10*Q**2 and 10*H.a>dm and p0>0))
def main():
    result=[]
    for name in ("coarse","resolved"):
        item=read(name)
        h=item["chosen"]["H"];a,b=h.as_integer_ratio()
        H=I(a*Q//b,ceildiv(a*Q,b))
        assert H.a>0
        item.update(exactH=[a,b],Q=Q,checks=[run(H,n) for n in (1024,4096)])
        result.append(item)
    Path("directed.json").write_text(json.dumps(result,allow_nan=False)+"\n")
    print("DIRECTED_ORIGINAL",json.dumps(result,allow_nan=False),flush=True)
if __name__=="__main__":main()
