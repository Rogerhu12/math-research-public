"""Certify the weighted whole-angular critical reflection for two actual cap pressures."""
import argparse
import hashlib
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

"""Physical curvature switch bounds from the original negative-bank zeroth coefficient."""
from fractions import Fraction as F
from pathlib import Path
import bisect, hashlib, json, math, struct

MID = F("5.45176731631273")
ROOTS = [[F.from_float(x) for x in y] for y in [(4.67141821484552,4.67141821484573),(6.23092033107630,6.23092033107966)]]
def read_sealed_banks(directory):
    from r623_adaptive_cap_wave import BANK_SHA
    wanted={f"material-eight-shard-{i}-47927124421":s for i,s in enumerate(BANK_SHA)}
    files=sorted(directory.rglob("rows.bin"))
    actual={p.parent.name:hashlib.file_digest(p.open("rb"),"sha256").hexdigest() for p in files}
    if actual!=wanted or len(files)!=24:raise ValueError("different original banks")
    rows=[]
    for n in files:
        b=n.read_bytes();p=10
        assert b[:10]==b"MTERM001\x08\x04"
        while p<len(b):
            h=struct.unpack_from("<10d",b,p);p+=80;v=[]
            for j in range(32):
                q,=struct.unpack_from("<H",b,p);p+=2
                if 12<=j<16:
                    v.append(struct.unpack_from("<d",b,p)[0] if q else 0.)
                p+=8*q
            if h[0]<float(ROOTS[1][1]) and h[1]>float(ROOTS[0][0]):
                a,bb=map(F.from_float,h[:2]);v=list(map(F.from_float,v))
                # 2(S=260)*exp(-.07158*709)/(1-exp(-.07158)) <1e-16.
                # The original named approximation adds this complete tail twice.
                err=F(110001,10000)*F(h[5])+F(1,10**14)
                rows.append((a,bb,v,err))
        assert p==len(b)
    rows.sort();assert all(x[1]==y[0] for x,y in zip(rows,rows[1:]))
    return rows

def real_bounds(row,left,right):
    a,b,c,err=row
    l,r=max(left,a),min(right,b)
    assert l<=r
    x=(l+r-a-b)/(b-a)
    y=sum(c[k]*x**k for k in range(4))
    e=err+sum(k*abs(t) for k,t in enumerate(c))*(r-l)/(b-a)
    return y-e,y+e

def price(rows):
    starts=[x[0] for x in rows]
    out={}
    for side,sgn,mu,bracket in zip(("south","north"),(1,-1),(F("20.35"),F("2.1964")),ROOTS):
        l0,r0=bracket
        lengths=[F.from_float(.25*2.**(-i/4)) for i in range(153)]
        intervals=[]
        for ell in lengths:
            l,r=l0+sgn*ell,r0+sgn*ell
            i=max(0,bisect.bisect_right(starts,l)-1);j=bisect.bisect_right(starts,r)
            assert i<j and rows[i][0]<=l<=r<=rows[j-1][1]
            p=max(real_bounds(row,l,r)[1] for row in rows[i:j])
            lower=max(-p/4-F("2e-7"),mu*ell if ell<F(".00079") else F(0))
            assert lower>0
            intervals.append([float(ell),float(lower)*.99999999])
        # Complete same-half real bound includes the moving end root.
        l,r=(l0,MID) if sgn==1 else (MID,r0)
        vals=[real_bounds(row,l,r)[0] for row in rows if row[1]>=l and row[0]<=r]
        # W_base<4.426, so J_base=W^(-3/2)>.107. The native value is -2*kappa_base*J_base.
        hi=max(-v/F(".214")+F("2e-7") for v in vals)
        out[side]=dict(zmax=math.sqrt(float(hi))*1.00000001,sw=intervals)
    return out


UNIT=1<<150
def ceil(q):
    return -(-q.numerator // q.denominator)
def upper(x):
    return F(ceil(F(x)*UNIT),UNIT)
def root(x):
    q=F(x)*UNIT**2
    n=math.isqrt(q.numerator//q.denominator)
    return F(n+(n*n<q),UNIT)
def d(s):
    return F(str(s))
def native_hit(path):
    return hashlib.file_digest(open(path,"rb"),"sha256").hexdigest()

SIDES=("south","north")
G1=(d("6.088852")*d("1.00040"),d("1.923982")*d("1.00040"))
G0=(d("6.646967")*d("1.00052"),d("2.180195")*d("1.00052"))
E=[[d(x) for x in v] for v in ((.00293021,.00061813,.00045645,.00034085,.00028289),(.00102771,.00044347,.00042696,.00047835,.00051542))]
B=[[d(x) for x in v] for v in ((.000241,.001393,.002739,.004086,.005437),(.000072,.000200,.000392,.000588,.000783))]
EPS=(d(".000000756"),d(".000001949"))
KD=[[d(x) for x in v] for v in ((1.38857,4.47646,8.21419,11.47309,12.73621),(.68041,2.38537,3.17554,3.60891,3.84033))]
R=(d("1.719"),d("1.399"))
VOLUME=(d("1.09360"),d("1.004634968"))
A0=(d("2.361861"),d(".813586444"))
C0=(58,49)
FREQ=[0,1,2,3,4,5]+[1<<i for i in range(3,23)]
ENDS=[x-1 for x in FREQ[1:]]+[(1<<23)-1]
CUTS={0:"3089.379",1:"2149.228",8:"333.846",256:"39.100",1024:"22.875",16384:"6.214",524288:"2.018"}
def tent(e,j):
    h=d(".00589998")
    if j:
        # Any positive binary-rational width below the material collar is a trial.
        h=min(h,F.from_float(float(6*A0[e]/(9*C0[e]*j*j))**(1/3)))
    assert h>0
    return upper(R[e]+VOLUME[e]*(A0[e]/h+C0[e]*9*j*j*h*h/12+100*h))

def prepare(switches,cap,free):
    strong,weak,tents,weights=[],[],[],[]
    for e,side in enumerate(SIDES):
        gram=cap[side]
        f=np.array(gram["form"]);err=np.array(gram["entryRadius"])
        # Self-adjoint real form. Gershgorin majorization on the low coordinate block.
        for j in range(5):
            upper_row=R[e]+F(f[j,j])+F(err[j,j])+sum(
                max(abs(F(f[j,k])),abs(F(f[k,j])))+max(F(err[j,k]),F(err[k,j]))
                for k in range(5) if k!=j)
            assert upper_row+d("1e-11") < KD[e][j] and F(gram["residual"][j])<E[e][j]
        prior=np.load(free/(side+"-cap-trial-and-all-primitive.npz"),allow_pickle=False)
        arr=prior["rootModelFreePressure"]
        assert arr.shape==(772,5)
        for j in range(5):
            assert sum(F(x)**2 for x in arr[129:,j])<d("2.2e-11")**2
        raw=[(F(x),F(y)) for x,y in switches[side]["sw"]]
        assert all(l>0 and k>0 for l,k in raw)
        se,we=[],[]
        la=root(d("19.7"));ld=root(d("4.7"));di=root(52)
        for lo,hi in zip(FREQ,ENDS):
            s,w=[],[]
            for ell,k in raw:
                ksqrt=root(1/k)
                w.append(G0[e]*(ell*la+(1+21*ell if lo==0 else di/(3*lo))*ksqrt))
                if ell<d(".000299"):
                    s.append(G1[e]*(ell*(ld*(69000+3*hi*d("19.7"))+2*la)+ksqrt*la))
            se.append(upper(min(s)));we.append(upper(min(w)))
        strong.append(se);weak.append(we);tents.append([tent(e,j) for j in ENDS])
    def make(e,g,tau,eta):
        assert tau>0 and eta>0
        return [root((1+eta)*E[e][g]**2*((1+tau)*KD[e][i] if i<5 else
                (1+1/tau)*tents[e][i])+(1+1/eta)*(B[e][g]+EPS[e]+d("2.2e-11"))**2)
                for i in range(len(FREQ))]
    trans=[[min(upper(d(".3951")*min(strong[0][i]*weak[1][j],strong[1][j]*weak[0][i])),
                *(d(v) for k,v in CUTS.items() if min(l,m)>=k))
            for j,m in enumerate(FREQ)] for i,l in enumerate(FREQ)]
    return weak,trans,make

def rational_schur(M,trial):
    # The positive binary64 proposal only selects a strictly positive rational comparison.
    c=[F.from_float(float(x)) for x in trial]
    assert min(c)>0
    p=[upper(sum(y*x for y,x in zip(row,c))) for row in M]
    return root(max(sum(row[j]*v for row,v in zip(M,p))/cj for j,cj in enumerate(c)))


def translated_tail_gate():
    # With Z=3x, physical material X=3theta. Both R619 contour orientations.
    r=d(".00048");a=d(".000096");p=d("3.391")
    lower=d(".919527")*d(".8103879867")/(d("5.225")*d("1.00023"))
    beta=d(".0000091")
    assert lower*a-p*a**3/(3*(r*r-a*a))>beta
    # For a physical unit low cosine, |f| <=sqrt(2) exp(4*3.391a)<1.42.
    assert 2 < d("1.42")**2*(1-8*p*a)
    l=d(".005999")
    dT=root(60/F(12))*l
    k=root(1/l+l/3)
    low=d("1.42")*(k+3*4*p*dT)
    # cos uses (e+ + e-)/sqrt(2); put both high signs in the low positive prefactor.
    assert root(2)*1034*low*(k+3*p*dT)<10**6
    n=1<<23
    gap=2*(beta-F(1,n+1))
    # exp(beta*n) > its positive degree-160 Taylor sum. Consecutive squared
    # summands have quotient <=exp(-gap), with 1-exp(-gap)>=gap/(1+gap).
    ex=sum((beta*n)**j/math.factorial(j) for j in range(161))
    tail=10**6*(n+1)/ex*root((1+gap)/gap)
    assert tail<d("1.394e-18")
    return tail

def run(work,out):
    translated_tail_gate()
    sw=price(read_sealed_banks(work/"original"))
    capfiles=list((work/"free").rglob("cap-bilinear-test.json"))
    assert len(capfiles)==1
    f=capfiles[0]
    free=f.parent
    assert native_hit(f)=="f597e2049518f2e3000fe0798ba681a78ace43865f22b280bc4ae02751a67313"
    weak,T,make=prepare(sw,json.loads(f.read_text()),free)
    assert [native_hit(free/(name+"-cap-trial-and-all-primitive.npz")) for name in SIDES]==[
        "d5830832459a90fc3b31351d20ef22dbed91a1f24637330346175f9ed4f82ced",
        "9d241bb3e5098941b0896a40dae1875b1f7744eb630af31a6d99ef8ce8974129"]
    fT=np.array(T,dtype=float)
    epsTail=d("1e-15")
    configs=[];single=[];double=[];win=[]
    for e in range(2):
        opts=[];wg=[]
        for g in range(5):
            boxes=[]
            ws=None
            for ta in map(d,(.05,.1,.2,.4,.7,1,2,4,8,16,32,64)):
                for et in map(d,(.1,.2,.4,.5,.7,1,1.5,2,4,8,16)):
                    coeff=make(e,g,ta,et)
                    p=root(sum((q*w)**2 for q,w in zip(coeff,weak[e])))
                    w=upper(p+weak[e][-1]*epsTail)
                    if ws is None or w<ws: ws=w
                    if ta in (1,4,16,64) and et in (d(".1"),d(".5"),1,2):
                        boxes.append((ta,et,coeff))
            opts.append(boxes);wg.append(ws)
        single.append(wg);configs.append(opts)
    for n in range(5):
        row=[];wrow=[]
        for s in range(5):
            best=float("inf")
            for t0,e0,b0 in configs[0][s]:
                for t1,e1,b1 in configs[1][n]:
                    m=fT*np.outer(np.array(b0,dtype=float),np.array(b1,dtype=float))
                    v=np.ones(len(FREQ))
                    for _ in range(5):
                        v=m.T@(m@v);v/=v.max()
                    guess=math.sqrt(np.max((m.T@(m@v))/v))
                    if guess<best: best=guess;world=(b0,b1,v,(t0,e0,t1,e1))
            b0,b1,v,w=world
            m=[[upper(vij*b0[i]*b1[j]) for j,vij in enumerate(ri)] for i,ri in enumerate(T)]
            rad=rational_schur(m,v)+d("3089.379")*epsTail*(max(b0)+max(b1)+epsTail)
            row.append(upper(rad));wrow.append([str(x) for x in w])
        double.append(row);win.append(wrow)
    def up10(x):
        if isinstance(x,list):return [up10(v) for v in x]
        k=ceil(x*10**12)
        return str(k//10**12)+"."+str(k%10**12).zfill(12)
    z=[F(sw[k]["zmax"])*d("1.00000001") for k in SIDES]
    o={"weakMiddle":up10(single),"scaledWeakInward":up10([[z[k]*x for x in single[k]] for k in range(2)]),
       "double":up10(double),"parameters":win,"lefts":FREQ,"rights":ENDS,"tailL2Upper":"1e-15"}
    out.write_text(json.dumps(o,sort_keys=True)+"\n")
    print("R634_CRITICAL_CAP_RESIDUALS",json.dumps(o),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("work",type=Path);p.add_argument("out",type=Path)
    a=p.parse_args();run(a.work,a.out)
