"""Q180 certificate for the high, irregular physical exterior at the R607 lock.

Pass the original eight-group ZIP followed by the complete signed-sleeve and cap-table ZIPs.
With an output directory, emit the strictly increasing retained and newly
eliminated physical magnitudes in the same units as the first archive.
"""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
from zipfile import ZipFile

H = 2**41
E0 = 2**48
WD = Q(".57145548")
PURE = Q("6.961e13")
EPS = Q("1e-8")
PI_LO = Q("3.1415926535897932384626433832795028841971693993751")
DEN = 2**180


def up(x):
    x = Q(x)
    k = isqrt(x.numerator * DEN**2 // x.denominator)
    return Q(k + (k*k*x.denominator < x.numerator*DEN**2), DEN)


def root_lo(x):
    x = Q(x)
    return Q(isqrt(x.numerator * DEN**2 // x.denominator), DEN)


def member(z, name, sha):
    data = z.read(name)
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f"input changed: {name}")
    return data


def ldl(M):
    m = [r.copy() for r in M]
    pivots = []
    for i in range(len(m)):
        d = m[i][i]
        assert d > 0
        pivots.append(d)
        for j in range(i+1,len(m)):
            for k in range(i+1,len(m)):
                m[j][k] -= m[j][i]*m[i][k]/d
    return pivots


def regular(j,t,log_upper):
    # All terms of the R617 true firstR except the narrow, differentiated sleeves.
    # The remaining smooth pure portion, exact waveform error and endpoint jumps stay.
    t, tau = Q(t), Q(".0003")
    D = Q("1.370091")**2
    ext = D*(8086400000+2*36409+19500*42227)
    dtr = 2*Q("1.60")*Q(5,36)*(Q(4,3)*200100/Q(".653")**3+
                                12*65**2/Q(".653")**4)
    v = ext
    for mu, m1, db in [(Q("20.35"),Q("115.62"),709),
                        (Q("2.1964"),Q("47.861"),178)]:
        a2 = Q(4,9)*mu*Q(".00029999")**3
        v += Q(5,36)*Q("1.571")**3*Q("1.230")*D*Q("1.370091")/a2
        v += D/mu*305/t+10**6+ D/mu*((Q(5,16)*1910+
             305*(1+tau*m1/mu))/t+(20000+db+305*20001)*log_upper)
        v += dtr*log_upper+2000*tau
    c0,c1,old = Q("30.578296"),Q("21.937659"),Q(".0008")
    cw = Q("1.166")*Q("1.00001")*Q(5,54)/Q(".49")
    o = Q(2,3)*(Q("1.21583")**2+Q("1.166")**2)*up(t/old)*(c0+c1*t/old)
    w = cw/j*(c0/(2*root_lo(old)*t)+Q("1.5")*c1*log_upper/(old*root_lo(old)))
    w += 2762*(Q(10,j*j)+cw/(j*tau*root_lo(tau)))
    # e>2.718 proves the natural logarithm ceiling using rational powers.
    assert Q("2.718")**log_upper >= tau/t
    return o+Q(2,3)*(Q("1.21583")+Q("1.166"))*w+v/(18*root_lo(Q(".30"))*j)+Q(".005")


def diag_floor(lo,t):
    # Same directed lower sine as the original eight-group certificate.
    x=Q("3.141592")*t/lo
    sn=x-x**3/6+x**5/120-x**7/5040
    return 2*lo*sn-EPS


def source_magnitudes(rows):
    a=(3*root_lo(3)-1114)/1693
    b=(3*up(3)-1114)/1693
    selected, sparse, low=[],[],[]
    for j in rows:
        if j<2**28:
            low.append(j)
            continue
        left,right=j*a,j*b
        k=left//1
        assert right//1==k
        d=max(Q(0), j*(left-k-Q(1,2))+Q(".69447969872"),
              -j*(right-k-Q(1,2))-Q(".70523388664"))
        # The previous finite classification guarantees dist times j <=100.011.
        # Pay both reduced-sine cubic and arctan errors below 1e-8.
        assert 2*(4*101)**3/(6*j*j)+2*Q("2.23")**3/(3*j*j)<EPS
        delta=2*PI_LO*d-EPS
        if d>(85 if j<2**34 else 26):
            selected.append(j)
        elif j>=H and j*delta>Q("1.5e14"):
            sparse.append((j,delta))
        else:
            low.append(j)
    return selected,sparse,low


def main(eight,sleeves,caps,dst):
    with ZipFile(eight) as z:
        c = json.loads(member(z,"complete-eight-group-exterior.json",
            "1ed10ed3ab5396d6ab4ed0d1881358955868a8f43d04667844c0f2d01ce77774"))
        data=member(z,"smaller-retained.txt",
            "5b9b81cdd577dd11607b4cf85e2d7077fbff2ccbf31f20f887b78839991a972d")
    with ZipFile(sleeves) as z:
        name=next(n for n in z.namelist() if n.endswith("signed-sleeve-frequency.json"))
        sr=json.loads(member(z,name,
            "a17d054c4145bd763bf9cfa4600ebeee293bc86a6c408b8e9d916beea9f7ba14"))
    assert len(sr["bands"])==200
    assert all(Q(str(r["high"]))*r["J"]<PURE for r in sr["bands"])
    with ZipFile(caps) as z:
        cc=json.loads(member(z,"two-complete-cap-price-tables.json",
            "e1bd42aa577d9db22ac6a91e43db2d8a497f8c9e609dc254ba3dacf1102b3829"))
    capsums={k:sum(Q(int(r["totalQ160"][1]),2**160) for r in cc["single"]
                   if r["h"]==2**k) for k in (32,40)}
    assert len(cc["single"])==46
    assert all(sum(r["h"]==2**k for r in cc["single"])==2 for k in capsums)
    assert capsums[32]<Q(".025") and capsums[40]<Q(".003866")
    # Both low-shell translated complete caps cost <10^-80 at these cuts:
    # polynomial prefactor <10^13 J; exp(-.00075 J/2) beats it for J>=2^34.
    assert Q(".00075")*2**33>1000 and 10**13*2**41*10**80<2**1000
    # High retained-edge bounds at j>=2^30 and for the outer E leg.
    def edges(j):
        k=j//8
        eps=Q(1,10**80)
        assert Q(".000299227")*j-Q(".000749447")*k>1000
        assert Q("5.13e20")*10**80<2**1000
        return Q(4100**2,6*k)+4100*eps,Q(4100,3*k)+eps,96_087*17200*eps+Q(7*17200**2,2*k)
    def repeat(j,k):
        a=edges(j)
        b=edges(k)
        return Q(2,3)*Q("1.000003")*(min(a[0],b[0])+min(a[1]*b[2],b[1]*a[2]))
    assert 6000+3*repeat(2**30,2**30)<6001
    assert repeat(H,2**34)<Q(".00001")
    # Add both nonfree cap singles, the free double, and its retained double.
    # High-half cutoff on the smaller O arm is at least 2^33.
    charge=(Q("1.155")*(capsums[40]+Q(2,10**80))+Q(".00001")+
         Q(2*6001,2**33)+Q(1,2**33)+Q(6001,2**66)+Q(1,10**50))
    assert charge<Q(".006")
    rows=list(map(int,data.split()))
    O,S,rest=source_magnitudes(rows)
    assert len(rows)==61967 and rows==sorted(set(rows))
    assert (len(O),len(S),len(rest),rest[-1])==(342,240,61385,29985342918350)
    assert min(d for _,d in S)>Q("1.16143")>WD
    SA=min([E0*WD]+[j*d for j,d in S])
    SB=min([E0*root_lo(WD)]+[j*root_lo(d) for j,d in S])
    assert SA>Q("1.57e14") and SB>Q("1.978e13")
    lo=c["lo"][:-1]
    ts=[7190,6887,4464,850,425,85,26]
    floors=[diag_floor(a,b) for a,b in zip(lo,ts)]
    assert len(floors)==7 and floors[-1]>163
    w=[up(1/d) for d in floors]
    we=up(1/WD)
    P=[[Q(int(v[1]),2**160) for v in row] for row in c["prices"]]
    for i,j in ((4,5),(5,4),(5,5),(5,6),(6,5),(6,6)):
        P[i][j]-=Q("25.64")
    q0=regular(H,".000000003",12); q1=regular(H//4,".000000008",11)
    assert q0<Q(".168") and q1<Q(".275")
    # At H/64 through H/4 use full first-insertion leakage and the actual
    # absent directional head. On the closest part apply the weighted sleeve.
    rarc=(Q(2,3)*Q(".348909128983")+
          Q(".01")*(Q(".348909128983")+
          (Q("15.547262")+Q("8.161577"))/2+Q("15.547262"))/3)
    assert rarc<Q(".33")
    assert 2*Q("65.708")/H < 1/(6*up(3)*150000000+Q("846.5"))
    assert PURE/(Q("1.57e14"))<Q(".444")
    s=1-(q0+Q(".006")+EPS)*we*we-PURE/SA
    # The near ordinary nonresonant divisor is >= .01 H/64 -4.46.
    du=Q(".01")*H/64-Q("4.46")
    h=(q1+Q(".006")+Q(".33"))*we*w[-1]+Q("8.56")*we/root_lo(du)
    h+=PURE*w[-1]/SB+Q("5e-8")
    m = [[Q(i==j)-w[i]*w[j]*(Q(1,2)*(P[i][j]+P[j][i])+
          (2126 if i==j and i<5 else 0)) for j in range(7)] for i in range(7)]
    arms=[-EPS*w[i]*we for i in range(6)]+[-h]
    m=[r+[k] for r,k in zip(m,arms)]+[arms+[s]]
    receipt={}
    for tag,shifts in [("weak",[Q(".020")/d for d in floors]+[Q(".020")/WD]),
                       ("relative",[Q(".001")]*8)]:
        piv=ldl([[x-(shifts[i] if i==j else 0) for j,x in enumerate(r)]
                 for i,r in enumerate(m)])
        receipt[tag]=[float(x) for x in piv]
    def canon(seq):return ("".join(str(x)+"\n" for x in seq)).encode()
    new=sorted(O+[j for j,d in S])
    assert sorted(new+rest)==rows
    for name,seq,sha in [
        ("newly-eliminated",new,"e6664a9910e7b58105e9f1d483fdf70ce6e176ba98883f990be2fd8422c78a5e"),
        ("retained",rest,"58a70c8c1fb9c919c1af4ddc12451c615f10f332db021cff91823e43f5c45f2b")]:
        b=canon(seq)
        assert hashlib.sha256(b).hexdigest()==sha
        if dst: (dst/(name+".txt")).write_bytes(b)
    receipt.update(ordinary=len(O),sparse=len(S),slow=len(rest),dimension=len(rest)+3,
        largest=rest[-1],mass=sr["seams"],squareNormalized=float(1-s),
        mixedNormalized=float(h),weightedMin=float(SA),oneArmMin=float(SB))
    result=json.dumps(receipt,sort_keys=True)
    if dst: (dst/"weighted-sparse-exterior.json").write_text(result+"\n")
    print(result)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("eight",type=Path)
    parser.add_argument("sleeves",type=Path)
    parser.add_argument("caps",type=Path)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    if args.output:args.output.mkdir(parents=True,exist_ok=True)
    main(args.eight,args.sleeves,args.caps,args.output)
