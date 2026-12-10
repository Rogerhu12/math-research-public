"""Recover the full exterior comparison and two partitions of the literal prior roster."""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json
import sys

SCALE = 2**180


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


CUTS = [24576,27500,32000,38000,45000,64000,68500,75000,2**19,2**28,2**34,2**48]
OLD_CUTS = [30000,35000,40000,45000,64000,68500,75000,2**19,2**28]
OLD_THRESH = [9420,4700,3400,1630,1380,1120,710,385]
PLANS = [
    ("small",[5189,2995,2149,1864,1152,1280,951,654,385,85,26],0,
     [1758,2810,1720,652,336,13,27,217,0]),
    ("joint",[5270,3082,2236,1951,1238,1280,950,654,385,85,26],548,
     [1739,2784,1692,622,273,13,28,217,0]),
]


def main(arm_path,graph_path,roster_path,destination):
    arms=json.loads(checked(arm_path,"395e8beeb79d5b56c2fb7fe61bd6ebbe34c95f5d809cc07305dd623e247c652a"))
    graph=json.loads(checked(graph_path,"1ed10ed3ab5396d6ab4ed0d1881358955868a8f43d04667844c0f2d01ce77774"))
    original=list(map(int,checked(roster_path,"fa76ce247276bc3acd81dbf1cf8267a126ba724565a7947109cb5a33bddb34ec").split()))
    assert len(original)==44913 and sorted(set(original))==original
    assert arms["starts"]==[22000]+CUTS[:10] and graph["lo"]==CUTS[4:]
    prices=[]
    for i in range(11):
        row=[]
        for j in range(11):
            if max(i,j)<9 and min(i,j)<7:
                p=Q(int(arms["upper"][i+1][j+1]),2**160)
            elif i>=4 and j>=4:
                k,l=i-4,j-4
                p=Q(int(graph["prices"][k][l][1]),2**160)
                if (k,l) in [(4,5),(5,4),(5,5),(5,6),(6,5),(6,6)]:
                    p-=Q("25.64")
            else:
                assert min(i,j)<4 and max(i,j)>=9 and 64*CUTS[min(i,j)+1]<CUTS[max(i,j)]
                p=Q("1e-8")
            assert p>=0
            row.append(p)
        prices.append(row)
    alpha=((3*root_lower(3)-1114)/1693,(3*root_upper(3)-1114)/1693)
    eps=Q("2e-8")
    assert 2*Q("2.23")**3/(3*CUTS[0]**2)<eps
    destination.mkdir(exist_ok=True,parents=True)
    def literal(name,rows):
        b="".join(str(n)+"\n" for n in rows).encode()
        (destination/name).write_bytes(b)
        return sha256(b).hexdigest()
    for name,thresholds,fee,expected in PLANS:
        for i in range(9):
            for j in range(8):
                if max(CUTS[i],OLD_CUTS[j])<min(CUTS[i+1],OLD_CUTS[j+1]):
                    assert thresholds[i]<=OLD_THRESH[j]
        d=[]
        for l,t in zip(CUTS[:-1],thresholds,strict=True):
            assert 2*t<l
            x=Q("3.141592")*t/l
            d.append(2*l*(x-x**3/6+x**5/120-x**7/5040)-eps)
        w=[root_upper(1/y) for y in d]
        ed=Q(".57145548");ew=root_upper(1/ed)
        h=[Q("1e-8")*v*ew for v in w[:9]]+[Q(".030001")*w[9]*ew,
              (Q(".640")+Q(".030001")+Q(".33")+Q(".561284")/3)*ew*w[10]
              +Q("8.56")*ew/root_lower(Q(".010")*2**32-Q("4.46"))+Q("5e-8")]
        f=[[Q(i==j)-w[i]*w[j]*((prices[i][j]+prices[j][i])/2+(1700 if i==j and i<9 else 0))
            for j in range(11)]+[-h[i]] for i in range(11)]
        f.append([-v for v in h]+[Q(".100")])
        shifts={"weak":[Q(".020")/v for v in d+[ed]],"relative":[Q(".001")]*12}
        if fee:
            shifts["joint"]=[Q(fee)/v for v in d[:5]]+[Q(0)]*7
        piv={k:[float(v) for v in ldl([[x-(vv[i] if i==j else 0) for j,x in enumerate(r)] for i,r in enumerate(f)])]
              for k,vv in shifts.items()}
        kept=[];new=[];count=[0]*9;pos=0
        for n in original:
            if n<CUTS[0] or n>=2**28:
                kept.append(n)
                continue
            i=next(i for i in range(9) if CUTS[i]<=n<CUTS[i+1])
            a,b=n*alpha[0],n*alpha[1];k=a//1
            assert k==b//1
            lower=max(Q(0),n*(a-k-Q(1,2))+Q(".69447969872"),-n*(b-k-Q(1,2))-Q(".70523388664"))
            if lower>thresholds[i]:
                new.append(n);count[i]+=1
                sa=(a+Q(1,2))//1
                assert sa==(b+Q(1,2))//1
                pos+=int(sa%2==0)
            else:
                kept.append(n)
        assert count==expected and sorted(new+kept)==original
        data={"cuts":CUTS,"thresholds":thresholds,"counts":count,"joint":fee,"positiveNew":pos,
              "negativeNew":len(new)-pos,"rawDimension":len(kept)+3,"pivots":piv,
              "retainedSHA":literal(name+"-retained.txt",kept),"addedSHA":literal(name+"-added.txt",new)}
        output=json.dumps(data,sort_keys=True)+"\n"
        (destination/(name+"-comparison.json")).write_text(output)
        print(name,output,end="")


if __name__=="__main__":
    main(*(Path(x) for x in sys.argv[1:]))
