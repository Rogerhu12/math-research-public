"""R607 dephased full physical exterior with no retained orders at or above 2^38."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
from zipfile import ZipFile

import r634_sparse_weighted_sleeves as old


H = 2**38
K = 2**42
CAP_SHA = "e1bd42aa577d9db22ac6a91e43db2d8a497f8c9e609dc254ba3dacf1102b3829"
ROSTER_SHA = "58a70c8c1fb9c919c1af4ddc12451c615f10f332db021cff91823e43f5c45f2b"
OLD_SHA = "d64a97a3d20898655e99d005b2c753f0f9de452372e508ea66d8197f52b9e032"
TINY = Q(1,10**80)


def delta_floor(j):
    a = (3*old.root_lo(3)-1114)/1693
    b = (3*old.up(3)-1114)/1693
    ja,jb = j*a,j*b
    k = ja//1
    assert k==jb//1
    d = max(0, j*(ja-k-Q(1,2))+Q(".69447969872"),
            -j*(jb-k-Q(1,2))-Q(".70523388664"))
    assert 2*(4*101)**3/(6*j*j)+2*Q("2.23")**3/(3*j*j)<old.EPS
    return 2*old.PI_LO*d-old.EPS


def later(j, k, summed_caps):
    def edges(a):
        v = a//8
        assert Q(".000299227")*a-Q(".000749447")*v>1000
        return Q(4100**2,6*v)+4100*TINY,Q(4100,3*v)+TINY,96087*17200*TINY+Q(7*17200**2,2*v)
    ax,bx=edges(j),edges(k)
    ordered=Q(2,3)*Q("1.000003")*(min(ax[0],bx[0])+min(ax[1]*bx[2],bx[1]*ax[2]))
    assert 6000+3*ordered<6001
    cut=k//2
    assert cut>=2**31
    return ordered+Q("1.155")*(summed_caps+2*TINY)+Q(12002,cut)+Q(1,cut)+Q(6001,cut**2)+Q(1,10**50)


def price(eight, caps, roster, shapes, destination):
    assert hashlib.sha256(Path(old.__file__).read_bytes()).hexdigest()==OLD_SHA
    raw=roster.read_bytes()
    assert hashlib.sha256(raw).hexdigest()==ROSTER_SHA
    retained=list(map(int,raw.split()))
    with ZipFile(eight) as z:
        original=json.loads(old.member(z,"complete-eight-group-exterior.json",
            "1ed10ed3ab5396d6ab4ed0d1881358955868a8f43d04667844c0f2d01ce77774"))
        all_old=list(map(int,old.member(z,"smaller-retained.txt",
            "5b9b81cdd577dd11607b4cf85e2d7077fbff2ccbf31f20f887b78839991a972d").split()))
    with ZipFile(caps) as z:
        cap=json.loads(old.member(z,"two-complete-cap-price-tables.json",CAP_SHA))
    O,S,R=old.source_magnitudes(all_old)
    assert R==retained and (len(R),len(O),len(S))==(61385,342,240)
    add=[j for j in R if j>=H]
    keep=[j for j in R if j<H]
    Efinite=sorted([j for j,v in S]+add)
    assert all(delta_floor(j)>Q("1.16143") for j in Efinite if j<K)
    assert all(delta_floor(j)>old.WD for j in Efinite)
    assert len(add)==124 and len(keep)==61261 and keep[0]==0 and keep[-1]<H
    # Infinite E is unchanged above 2^48; its original floor is WD and
    # its arithmetic separation proof uses 65.708. Below, check each new leg.
    alpha_lo=(3*old.root_lo(3)-1114)/1693
    alpha_hi=(3*old.up(3)-1114)/1693
    for j in Efinite:
        left,right=j*alpha_lo,j*alpha_hi
        half=left//1+Q(1,2)
        assert max(abs(left-half),abs(right-half))*j<Q("65.708")
    assert 2*Q("65.708")/H < 1/(6*old.up(3)*150000000+Q("846.5"))
    shape_bytes=shapes.read_bytes()
    assert hashlib.sha256(shape_bytes).hexdigest()=="6c2ca703941301ef751f24f214955cadafe5e1b72325cfad69f9ae1f760d5f08"
    shapes=json.loads(shape_bytes)
    mass=Q(str(shapes["jointAbsolute"]))
    assert shapes["seams"]==1943 and mass<Q(".561284")
    assert Q("3e6")*10**80<2**1000
    assert Q(".000299227")*(H+H//4)>1000
    wave = mass/3+TINY
    sums={}
    for p in (32,40):
        r=[Q(int(x["totalQ160"][1]),2**160) for x in cap["single"] if x["h"]==2**p]
        assert len(r)==2
        sums[p]=sum(r)
    assert sums[32]<Q(".025") and sums[40]<Q(".003866")
    assert Q(".00075")*2**31>1000 and Q("1e13")*K*10**80<2**1000
    q0=old.regular(H,".000000010",11)
    q1=old.regular(H//4,".00000002512",10)
    q2=old.regular(K,".000000001585",13)
    assert q0<Q(".35390") and q1<Q(".640") and q2<Q(".1324")
    mu=later(H,H//64,sums[32])
    mu2=later(K,K,sums[40])
    assert mu<Q(".030") and mu2<Q(".006")
    # A Hermitian compression to both exceptional bands shares one norm
    # bound. Its smaller high square has the independent tighter bound.
    s=Q(".35390")+Q(".030")+Q(".561284")/3+old.EPS
    c=Q(".1324")+Q(".006")+Q(".561284")/3+old.EPS
    assert q0+mu+wave+old.EPS<s and q2+mu2+wave+old.EPS<c
    kappa=Q(".100")
    a=(1-kappa)*old.WD
    b=(1-kappa)*Q("1.16143")
    assert b>s and (b*c+s*s)/(b+c)<a
    lo=original["lo"][:-1]
    ts=[7190,6887,4464,850,425,85,26]
    floors=[old.diag_floor(n,t) for n,t in zip(lo,ts,strict=True)]
    w=[old.up(1/d) for d in floors]
    we=old.up(1/old.WD)
    # Common original midpoint/ordinary rectangles, keeping both orientations.
    P=[[Q(int(v[1]),2**160) for v in row] for row in original["prices"]]
    for i,j in [(4,5),(5,4),(5,5),(5,6),(6,5),(6,6)]:
        P[i][j]-=Q("25.64")
    assert 2**28<H//64 and 2**34<H//4
    assert Q(".000299227")*H-Q(".000749447")*(H//4)>1000
    du=Q(".010")*(H//64)-Q("4.46")
    h=[old.EPS*wi*we for wi in w[:5]]
    h.append(Q(".030001")*w[5]*we)
    h.append((Q(".640")+Q(".030001")+Q(".33")+Q(".561284")/3)*w[6]*we+
             Q("8.56")*we/old.root_lo(du)+Q("5e-8"))
    F=[[Q(i==j)-w[i]*w[j]*((P[i][j]+P[j][i])/2+(2126 if i==j and i<5 else 0))
        for j in range(7)] for i in range(7)]
    F=[r+[-hh] for r,hh in zip(F,h,strict=True)]+[[-z for z in h]+[kappa]]
    gates={}
    for tag,sh in [("weak",[Q(".020")/d for d in floors]+[Q(".020")/old.WD]),
                   ("relative",[Q(".001")]*8),("first-dual",[Q(".025")]+[0]*7)]:
        piv=old.ldl([[v-(sh[i] if i==j else 0) for j,v in enumerate(row)]
                      for i,row in enumerate(F)])
        gates[tag]=[float(n) for n in piv]
    assert Q(40)/floors[0]/old.root_lo(3)<Q(".000534")
    assert 50/old.root_lo(3)<29
    def canon(a):
        return "".join(str(j)+"\n" for j in a).encode("ascii")
    manifest={}
    for name,v in [("hermite-additional",add),("hermite-retained",keep)]:
        data=canon(v)
        path=destination/(name+".txt")
        path.write_bytes(data)
        manifest[name]=[len(v),hashlib.sha256(data).hexdigest()]
    assert keep+add==R
    result=dict(rawCoordinates=len(keep)+3,remainingAfterTwo=len(keep)+1,largestRetained=keep[-1],
                minFiniteLowerBelowK=float(min(delta_floor(j) for j in Efinite if j<K)),
                undifferentiated=float(mass),regular=[float(i) for i in (q0,q1,q2)],
                capAndAllOrdered=[float(mu),float(mu2)],E=[float(s),float(c),float((b*c+s*s)/(b+c)),float(a)],
                arms=[float(x) for x in h],pivots=gates,lists=manifest)
    txt=json.dumps(result,indent=2,sort_keys=True)+"\n"
    (destination/"full-hermite-exterior.json").write_text(txt)
    print(txt,end="")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("eight","caps","roster","shapes","destination"):
        p.add_argument(name,type=Path)
    x=p.parse_args()
    x.destination.mkdir(exist_ok=True,parents=True)
    price(x.eight,x.caps,x.roster,x.shapes,x.destination)
