"""Rational outward replay of the two real Cauchy comparisons (no field solve)."""
import hashlib, io, json, math, sys, zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np

Q = 10**42
def lo(x):
    z = Fraction(x) * Q
    return z.numerator // z.denominator
def hi(x):
    return -lo(-Fraction(x))
def up(x, y):
    return -((-x*y)//Q)
def down(x, y):
    return x*y//Q
def divu(x, y):
    assert y > 0
    return -((-x*Q)//y)
def divl(x, y):
    assert y > 0
    return x*Q//y
def su(x):
    assert x >= 0
    return math.isqrt(x*Q)+1
def sl(x):
    assert x >= 0
    return math.isqrt(x*Q)
def exp_bounds(x):
    if x < 0:
        l,h = exp_bounds(-x)
        return divl(Q,h), divu(Q,l)
    if x > Q:
        l,h = exp_bounds((x+1)//2)
        l0,_ = exp_bounds(x//2)
        return down(l0,l),up(h,h)
    l=h=ls=hs=Q
    for j in range(1,31):
        l=l*x//(j*Q)
        h=-((-h*x)//(j*Q))
        ls+=l
        hs+=h
    return ls, hs+2*(-((-h*x)//(31*Q)))
def eu(x):
    return exp_bounds(x)[1]
def fp(z):
    return -((-z)//10**26)/10**16

def calc(table,clock,fpath):
    sha=lambda x: hashlib.sha256(x).hexdigest()
    raw=Path(table).read_bytes()
    assert sha(raw)=='ff832e0317f504dbe70be15e72a8cfee4f73340f649110204bb67a5406d7586c'
    a=np.load(io.BytesIO(raw))
    raw=Path(clock).read_bytes()
    assert sha(raw)=='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599'
    q=json.loads(raw)
    with zipfile.ZipFile(fpath) as z: raw=z.read('negative-gauss-time-budgets.npz')
    assert sha(raw)=='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
    with np.load(io.BytesIO(raw)) as v:
        fl,fr,terms,f=v['left'],v['right'],v['terms'],v['upper']
    assert a.shape==(3484,24) and np.all(np.isfinite(a))
    assert np.all(np.isfinite(terms)) and np.all(terms>=0) and np.all(f>=0)
    ql=np.array([v['l'] for v in q]); qr=np.array([v['r'] for v in q])
    nodes=np.unique(np.r_[a[:,0],a[:,1],fl,fr,ql,qr])
    nodes=nodes[(nodes>=a[0,0])&(nodes<=a[-1,1])]
    mid=5.45176731631273
    assert mid in nodes
    x,y=nodes[:-1],nodes[1:]
    ir,ic,ig=[v.searchsorted(x,'right')-1 for v in (a[:,0],ql,fl)]
    for ix,l,r in [(ir,a[:,0],a[:,1]),(ic,ql,qr),(ig,fl,fr)]:
        assert np.all(ix>=0) and np.all(l[ix]<=x) and np.all(y<=r[ix])
    force=[]
    for k,r,ref in [(0,'0','1.885001e-9'),(2,'.0054','2.545088e-9')]:
        A=eu(hi(-294*Fraction(r)));B=eu(hi(-288*Fraction(r)))
        ff=[]
        for v,t in zip(f[k],terms[k]):
            v0=up(hi('1.000003'),up(A,hi(t[0]))+up(B,hi(t[1]))+sum(hi(e) for e in t[2:]))
            ff.append(min(hi(v),v0)+hi(ref))
        force.append(ff)
    ret=[]
    for op in [False,True]:
        for sign,ii in [(-1,np.where(y<=mid)[0][::-1]),(1,np.where(x>=mid)[0])]:
            h0=hi('.01') if op else 0
            E=hi('.00001') if op else 0
            Z=h0; height=up(hi('2.70'),Z)+divu(up(Z,Z),2*Q)
            D=divl(Q,hi('5.227'))-divu(E,lo('.393'))
            Dmin=D
            r0=a[ir[ii[0]]]
            L=6*Q if op else hi(r0[16]); qb=Q if op else lo(r0[17])
            rend=Fraction(str(4.671418214845624 if sign==-1 else 6.230920331077978))
            dl=True; droot=20*Q
            for i in ii:
                row=a[ir[i]];v=q[ic[i]]
                h=hi(float(y[i]))-lo(float(x[i]))
                u=hi(v['u'][1]); k0=lo(v['q'][0]); k1=hi(v['q'][1])
                j=hi(v['qt'][1]) if sign==1 else hi(-v['qt'][0])
                mix=max(0,(u if sign==1 else hi(-v['u'][0]))+divu(j,2*(k1 if j<0 else k0)))
                m=hi(max(row[2:4])); cap=E+hi('.002'); f0=force[0][ig[i]]
                f1=up(hi(row[14]),f0)+up(hi(row[15]),divu(force[1][ig[i]],lo('.0018')))
                g=max(0,hi(row[12 if sign==1 else 13])+mix)+up(u,up(cap,3*m+cap))
                E=up(E+up(h,f1),eu(up(g,h)))
                assert E<cap
                M=m+E;P=hi(row[19])+up(E,2*m+E)
                ell=up(u,4*P+up(M,M)+(Q if sign<0 else 0))+mix
                L=up(L,eu(up(ell,h)))
                ea=eu(up(up(u,P),h));qb=divl(qb,ea)
                D=divl(D,ea)-up(h,divu(L,qb))
                if k0>0:D=max(D,lo(row[8])-divu(E,sl(k0)))
                assert D>0
                Dmin=min(Dmin,D)
                # Only cells intersecting the true endpoint box contribute to the root lower bound.
                delta=Fraction('2e-12')
                if Fraction(float(x[i]))<=rend+delta and Fraction(float(y[i]))>=rend-delta:
                    droot=min(droot,D);dl=False
                coeff=su(max(0,k1))+divu(up(hi('1.726'),hi('1.142')),sl(lo('.630')))+divu(Q,lo(row[8]))
                rf=divu(up(hi('1.726'),f0),down(sl(lo('.630')),lo('.386')))
                Z+=up(up(hi('2.70'),h),up(coeff,E)+rf)
                height+=up(h,up(hi(v['w'][1]),up(su(Q+up(M,M)),Z)))
            assert not dl
            capE,capZ,minD=({
                (False,-1):('.00034757','.00084456','.188413'),(False,1):('.00008681','.00011235','.191314'),
                (True,-1):('.00109760','.01281447','.188294'),(True,1):('.00013774','.01033870','.191288')
            })[op,sign]
            assert E<lo(capE) and Z<lo(capZ) and Dmin>hi(minD)
            ret.append(dict(open=op,sign=sign,speedUpper=fp(E),frameUpper=fp(Z),
                            densityLower=-fp(-Dmin),rootDensityLower=-fp(-droot),heightUpper=fp(height)))
    return ret

if __name__=='__main__':
    print(json.dumps(calc(*sys.argv[1:]),indent=2))
