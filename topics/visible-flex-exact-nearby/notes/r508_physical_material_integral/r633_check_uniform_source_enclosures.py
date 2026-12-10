"""Outward dyadic verification of all real nonlinear annular source prices."""
import argparse
import gzip
import hashlib
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path
import numpy as np

Q = 1 << 112
GEOMETRY = 'fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec'
TABLE = '68ad933602a420074d1bd9c2745505073c02ca5a2d412165f3e0abe75fe05188'


def ceildiv(x, y): return -(-x // y)
def mult(a, b): return ceildiv(a*b, Q)
def quot(a, b): return ceildiv(a*Q, b)
def root(a): return isqrt(a*Q) + int(isqrt(a*Q)**2 < a*Q)
def upper(a):
    x=max(Fraction(a),Fraction(float(a)))
    return ceildiv(x.numerator*Q,x.denominator)
def lower(a):
    x=min(Fraction(a),Fraction(float(a)))
    return x.numerator*Q//x.denominator

def jet(v,x=0,y=0,xy=0): return (v,x,y,xy)
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(a,b):
    u,x,y,xy=a; v,p,q,pq=b
    return (mult(u,v), mult(x,v)+mult(u,p),mult(y,v)+mult(u,q),
            mult(xy,v)+mult(x,q)+mult(y,p)+mult(u,pq))
def const(v): return jet(v)
def scale(a,v): return mul(a,const(v))
def cap(a,v): return (v,*a[1:])
def inverse(w,wlo,twice):
    # Upper W^(-p) using only integer floor square roots and directed division.
    rt=isqrt(wlo*Q); high=quot(Q,rt if twice in (1,3) else wlo)
    if twice==3:high=quot(high,wlo)
    d=ceildiv(twice*quot(high,wlo),2)
    dd=ceildiv((twice+2)*quot(d,wlo),2)
    return jet(high,mult(d,w[1]),mult(d,w[2]),mult(d,w[3])+mult(mult(dd,w[1]),w[2]))


def rational_bounds(row,sh,sk):
    u=upper; g=row['G']; b=row['B'];w=u(g['w']);w2=mult(w,w)
    X0=u(b['X'])+u('.010301');M0=u(b['M'])+u('.00001801');C0=u(b['C'])+u('.00001001');K0=u(g['K'])
    p,q,v=map(u,('1.54','.72','2.23'));W0=u('7.2781'); r=s=u('.001')
    e=term=Q
    for j in range(1,15):
        term=ceildiv(mult(term,2*s),j); e+=term
    e+=ceildiv(2*mult(term,2*s),15)
    de=mult(2*s,e)
    dx=mult(de,X0+Q)+mult(e,r+mult(s,p+r));dc=mult(de,C0+Q)+mult(e,r+mult(s,p+r))
    dm=mult(de,M0)+mult(e,r+mult(s,q+r));dk=mult(de,K0)+mult(e,s)
    dw=2*r+mult(de,mult(p,p)+mult(q,q))+2*mult(e,mult(r,p+q+r))
    df=mult(C0,dx)+mult(X0,dc)+mult(dx,dc)+2*mult(M0,dm)+mult(dm,dm)+mult(K0,dw)+mult(dk,W0+dw)
    wlo=lower(g['W'])-dw
    assert wlo>0
    gh,gk=1-sh,1-sk; E=jet(e,2*e*gh,2*e*gk,4*e*gh*gk)
    H=jet(r,sh*Q,sk*Q); rate=jet(s,gh*Q,gk*Q)
    V=jet(v+r,sh*Q,sk*Q); P=jet(p+r,sh*Q,sk*Q); FQ=jet(q+r,sh*Q,sk*Q)
    def field(a,da,pv,unit):return cap(mul(E,add(add(const(a+unit),H),mul(rate,pv))),a+da)
    X=field(X0,dx,P,Q);C=field(C0,dc,P,Q);M=field(M0,dm,FQ,0)
    K=cap(mul(E,add(const(K0),rate)),K0+dk)
    W=cap(add(scale(V,2*Q),mul(E,add(mul(P,P),mul(FQ,FQ)))),W0+dw)
    F=cap(add(add(mul(X,C),mul(M,M)),mul(K,W)),u(row['F'][1])+df)
    J=inverse(W,wlo,3);L=inverse(W,wlo,2); A=scale(E,w2);N=mul(mul(A,J),F)
    if sh:
        radial=scale(mul(J,add(C,M)),w); angle=scale(mul(J,add(M,X)),w)
        value=add(scale(mul(add(const(K0),rate),J),2*w2),scale(mul(N,L),3*Q))
    else:
        radial=scale(inverse(W,wlo,1),w); angle=const(0)
        v1=scale(mul(J,add(mul(P,C),mul(FQ,M))),w2)
        v2=scale(mul(mul(A,J),add(add(X,C),scale(mul(K,V),2*Q))),2*Q)
        value=add(add(v1,v2),mul(N,add(const(Q),scale(mul(V,L),6*Q))))
    return wlo,(N[3],radial[2],angle[2],value[2])


def verify(geometry,archive,summary):
    raw=geometry.read_bytes();assert hashlib.sha256(raw).hexdigest()==GEOMETRY
    geo=json.loads(gzip.decompress(raw),parse_float=str)
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==TABLE
    table=np.load(archive); prices=json.loads(summary.read_bytes())['prices']; widths=[]
    assert len(geo['rows'])==4119 and len(geo['nodes'])==4120
    for l,r in zip(geo['nodes'],geo['nodes'][1:]):
        # Both input node conventions must be enclosed, including source binary64 JSON.
        widths.append(upper(r)-lower(l))
    mean=[Q//2,Q//2]+[ceildiv(root(quot(Q,(2*j+1)*Q)+quot(Q,(2*j-3)*Q)),2*j-1) for j in range(2,7)]
    dmean=[Q,Q]+[quot(2*Q,isqrt((2*j-1)*Q**2)) for j in range(2,7)]
    def covers(x,y):return Fraction(float(x))*Q>=y
    report={}
    for name,sh,sk in [('scalar-scalar',1,1),('scalar-metric',1,0),('metric-metric',0,0)]:
        v2=w2=z2=zw2=0; minw=Q; maxv=0; moments=[0]*7;flux=[]
        four=table[name];seven=table[name+'-seven-height-duals']
        for i,(row,h) in enumerate(zip(geo['rows'],widths,strict=True)):
            wlo,cols=rational_bounds(row,sh,sk);minw=min(minw,wlo);v,a,b,c=cols;maxv=max(maxv,v)
            assert all(covers(x,y) for x,y in zip(four[i],cols,strict=True)),(i,name,'density')
            v2+=mult(h,mult(v,v));w2+=mult(h,sum(mult(x,x) for x in (a,b,c)))
            z2+=ceildiv(mult(mult(mult(h,h),h),mult(v,v)),12)
            zw=mult(root(h),a)+quot(mult(mult(h,root(h)),c+1062*b),isqrt(12*Q**2));zw2+=mult(zw,zw)
            if i in (0,4118):flux.append(a)
            for j in range(7):
                row_bound=min(mult(mult(h,v),mean[j]),mult(a,dmean[j]+(Q if j<2 else 0))+mult(mult(h,c+1062*b),mean[j]))
                assert covers(seven[i,j],row_bound),(i,name,j)
                moments[j]=max(moments[j],row_bound)
        s=prices[name];assert Fraction(float(s['minW']))*Q<=minw
        for key,value in [('strongMax',maxv),('strongL2',root(v2)),('weakBody',root(w2)),('zeroEndDerivativeDual',root(z2))]:
            assert covers(s[key],value),(name,key)
        assert all(covers(x,y) for x,y in zip(s['sevenMomentMaxima'],moments,strict=True))
        assert all(covers(x,y) for x,y in zip(s['weakBoundaryFlux'],flux,strict=True))
        report[name]={'unrestrictedValueZ':float(Fraction(root(z2),Q)),'retainedWeakZComparison':float(Fraction(root(zw2),Q)),
                      'publishedValueZ':s['zeroEndDerivativeDual'],'annularScalarEntriesVerified':4119*4,'retainedSevenRowsVerified':4119*7}
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('geometry',type=Path);p.add_argument('archive',type=Path);p.add_argument('summary',type=Path)
    a=p.parse_args();print(json.dumps(verify(a.geometry,a.archive,a.summary),sort_keys=True))
