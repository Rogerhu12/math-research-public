"""Directed certificates for the two original Riccati selections."""
from fractions import Fraction as F
import json,hashlib,zipfile
from pathlib import Path
from directed import I,Q,ceildiv,box

def add(p,q):
    a=[F(0)]*max(len(p),len(q))
    for i,c in enumerate(p):a[i]+=c
    for i,c in enumerate(q):a[i]+=c
    return a
def mul(p,q):
    a=[F(0)]*(len(p)+len(q)-1)
    for i,c in enumerate(p):
        for j,d in enumerate(q):a[i+j]+=c*d
    return a
def scale(p,k):return [k*t for t in p]
def der(p):return [i*p[i] for i in range(1,len(p))] or [F(0)]
def by1my(p):
    out=[];prev=0
    for c in p[:-1]:
        prev+=c;out.append(prev)
    assert p[-1]==-prev
    return out
def cv(x):
    x=F(x)
    return I(x.numerator*Q//x.denominator,ceildiv(x.numerator*Q,x.denominator))
def prep(p):return tuple(map(cv,p))
def val(p,x):
    v=I.n(0)
    for k in p[::-1]:v=v*x+k
    return v
def centered(p,dp,x):
    mid=I((x.a+x.b)//2)
    return val(p,mid)+(x-mid)*val(dp,x)
def expall(x):
    def point(k):
        a=I(abs(k))/8
        y=a.exp()
        y=y.sq().sq().sq()
        return I.n(1)/y if k<0 else y
    return I(point(x.a).a,point(x.b).b)
def params(coeff):
    a,b,c=(F(x) for x in coeff);y=[0,1];om=[1,-1]
    T=add([4,-6],mul([0,1,-1],[a-b+c,2*b-8*c,8*c]))
    B=add(add([F(4)],scale(mul(om,add(T,mul([0,2],der(T)))),-1)),
          scale(mul(y,mul(T,T)),-F(1,4)))
    assert B[0]==0
    B=B[1:];Tb=by1my(add(T,[2]));Db=by1my(add(B,[-3]))
    return tuple((prep(p),prep(der(p)),prep(der(der(p)))) for p in (B,Tb,Db))
def run(word,N):
    B,Tb,Db=params(word["coeff"]);H=cv(word["H"])
    logR=I.n(0);D=0;C=0;P=10**100;bmin=10**100
    for j in range(N):
        y=box(j,j+1,N);x=y.sqrt();iy=1-y
        v=[(centered(p,dp,y),centered(dp,dpp,y)) for p,dp,dpp in (B,Tb,Db)]
        (B0,Bp),(t,tp),(u,up)=v
        assert B0.a>0
        bmin=min(bmin,B0.a)
        d=(B0/12).sqrt()
        E=t/4+u/(12*(d+cv(F(1,2))))
        Ep=tp/4+up/(12*(d+cv(F(1,2))))-u*Bp/(288*d*(d+cv(F(1,2))).sq())
        inc=E/(2*N)
        R=expall(logR+I(min(0,inc.a),max(0,inc.b)))
        logR=logR+inc
        h=x*(-1+iy*E);hp=-1+(1-3*y)*E+2*y*iy*Ep
        v2=R.sq()*h.sq()+H.sq()*iy;assert v2.a>0
        sp=v2.sqrt()
        km=-H*R*(x*h+iy*(x*E*h+hp))/(v2*sp);kl=H/(R*sp)
        diam=2*(R.sq()*iy+H.sq()*y).sqrt()
        sup=H*R*(1-y*iy*E)/sp
        C=max(C,km.absmax(),kl.absmax());D=max(D,diam.b);P=min(P,sup.a)
    return dict(n=N,Q=Q,D_upper=D,C_upper=C,P_lower=P,B_lower=bmin,
          CD_upper=ceildiv(D*C,Q),goal=(P>0 and 10*H.a>D and C*D<10*Q**2))
def main():
    out=[]
    for name in ("41","73"):
        with zipfile.ZipFile(name+".zip") as f:
            raw=f.read(next(z for z in f.namelist() if z.endswith("/changed-return.json")
                            or z=="changed-return.json"))
        obj=json.loads(raw);word=obj["selected"]
        res=dict(name=name,word=word,rawSha256=hashlib.sha256(raw).hexdigest(),
                 checks=[run(word,N) for N in (1024,4096)])
        out.append(res);print("CERT_SELECTED",json.dumps(res),flush=True)
    Path("selected.json").write_text(json.dumps(out,allow_nan=False)+"\n")
if __name__=="__main__":main()
