"""Check the full eleven-group comparison and partition the actual nine-group trace list."""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import sys

SCALE = 2**180
CUTS = [30000,35000,40000,45000,64000,68500,75000,2**19,2**28,2**34,2**48]
THRESHOLDS = [9420,4700,3400,1630,1380,1120,710,385,85,26]


def root_lower(x):
    x=Q(x)
    return Q(isqrt(x.numerator*SCALE*SCALE//x.denominator),SCALE)


def root_upper(x):
    y=root_lower(x)
    return y if y*y==x else y+Q(1,SCALE)


def checked(path, expected):
    buf=path.read_bytes()
    if sha256(buf).hexdigest()!=expected:
        raise ValueError(path)
    return buf


def ldl(matrix):
    a=[r.copy() for r in matrix]
    piv=[]
    for k in range(len(a)):
        pivot=a[k][k]
        if pivot<=0:
            raise ArithmeticError((k,float(pivot)))
        piv.append(pivot)
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                a[i][j]-=a[i][k]*a[k][j]/pivot
    return piv


def main(arm_file, old_graph_file, retained_file, out):
    a=json.loads(checked(arm_file,"5fe3b66d2d399b8d9082b6c597ee1bba4cc39baffd47a4602060fb2cfe7c1cc7"))
    old=json.loads(checked(old_graph_file,"1ed10ed3ab5396d6ab4ed0d1881358955868a8f43d04667844c0f2d01ce77774"))
    keep0=checked(retained_file,"9394d270c5831849ea8b7d159410b1a131bf9fb3ddb6499fa3f20fab8e9a6cef")
    if a["starts"]!=CUTS[:9] or old["lo"]!=CUTS[3:]:
        raise ValueError("four directional endpoints")
    prices=[]
    q=lambda n: Q(int(n),2**160)
    for i in range(10):
        row=[]
        for j in range(10):
            if max(i,j)<8 and min(i,j)<6:
                upper=q(a["upper"][i][j])
            elif i>=3 and j>=3:
                oi,oj=i-3,j-3
                upper=q(old["prices"][oi][oj][1])
                if (oi,oj) in [(4,5),(5,4),(5,5),(5,6),(6,5),(6,6)]:
                    upper-=Q("25.64")
            else:
                assert min(i,j)<3 and max(i,j)>=8 and CUTS[min(i,j)+1] < CUTS[max(i,j)]/64
                upper=Q("1e-8")
            row.append(upper)
        prices.append(row)
    ds=[]
    for t,l in zip(THRESHOLDS,CUTS[:-1],strict=True):
        x=Q("3.141592")*t/l
        assert 2*t<l
        ds.append(2*l*(x-x**3/6+x**5/120-x**7/5040)-Q("1e-8"))
    assert 2*Q("2.23")**3/(3*CUTS[0]**2)<Q("1e-8")
    w=[root_upper(1/d) for d in ds]
    ed=Q(".57145548"); ew=root_upper(1/ed)
    h=[Q("1e-8")*wi*ew for wi in w[:8]]
    h += [Q(".030001")*ew*w[8],
          (Q(".640")+Q(".030001")+Q(".33")+Q(".561284")/3)*ew*w[9]
          +Q("8.56")*ew/root_lower(Q(".010")*2**32-Q("4.46"))+Q("5e-8")]
    F=[[Q(i==j)-w[i]*w[j]*((prices[i][j]+prices[j][i])/2+(1700 if i==j and i<8 else 0))
        for j in range(10)]+[-h[i]] for i in range(10)]
    F.append([-v for v in h]+[Q(".1")])
    shifts={
        "weak":[Q(".020")/d for d in ds]+[Q(".020")/ed],
        "relative":[Q(".001")]*11,
        "firstFour":[Q(".011")]*4+[Q(".001")]*7,
        "physicalFour":[Q(548)/d for d in ds[:4]]+[Q(0)]*7}
    piv={}
    for name,sv in shifts.items():
        mat=[[v-(sv[i] if i==j else 0) for j,v in enumerate(r)] for i,r in enumerate(F)]
        piv[name]=[float(v) for v in ldl(mat)]
    lo=(3*root_lower(3)-1114)/1693
    hi=(3*root_upper(3)-1114)/1693
    kept=[];added=[];counts=[0]*8
    for n in map(int,keep0.split()):
        if n<CUTS[0] or n>=2**28:
            kept.append(n)
            continue
        k=next(i for i in range(8) if CUTS[i]<=n<CUTS[i+1])
        a,b=n*lo,n*hi; digit=a//1
        assert b//1==digit
        d=max(Q(0),n*(a-digit-Q(1,2))+Q(".69447969872"),
              -n*(b-digit-Q(1,2))-Q(".70523388664"))
        if d>THRESHOLDS[k]:
            added.append(n)
            counts[k]+=1
        else:
            kept.append(n)
    original=list(map(int,keep0.split()))
    assert sorted(kept+added)==original and len(set(original))==53551
    assert len(kept)==44913 and counts==[2097,3745,342,1487,232,181,554,0]
    assert all(a<=b for a,b in zip(THRESHOLDS[2:8],[4855,3735,3075,2120,850,385],strict=True))
    out.mkdir(parents=True,exist_ok=True)
    def write(name,seq):
        b=''.join(str(j)+'\n' for j in seq).encode()
        (out/name).write_bytes(b)
        return sha256(b).hexdigest()
    info={"starts":CUTS,"thresholds":THRESHOLDS,"pivots":piv,"counts":counts,
          "retainedTrace":len(kept),"rawDimension":len(kept)+3,
          "listSHA256":[write("eleven-retained.txt",kept),write("eleven-add.txt",added)]}
    print(json.dumps(info,sort_keys=True))


if __name__=="__main__":
    main(*(Path(x) for x in sys.argv[1:]))
