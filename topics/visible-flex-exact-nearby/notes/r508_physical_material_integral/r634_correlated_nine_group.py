"""Directed union of the original seven groups, the all-high group, and an eighth ordinary band."""
from fractions import Fraction as Q
from pathlib import Path
from zipfile import ZipFile
import io,json,sys,hashlib
from math import isqrt
def dig(x):return hashlib.sha256(x).hexdigest()
DEN=2**180
def low(x):
    y=Q(x);return Q(isqrt(y.numerator*DEN**2//y.denominator),DEN)
def up(x):
    y=Q(x);r=low(y);return r if r*r==y else r+Q(1,DEN)
def ldl(a):
    a=[r.copy() for r in a]
    d=[]
    for i in range(len(a)):
        t=a[i][i];assert t>0,(i,float(t));d.append(t)
        for j in range(i+1,len(a)):
            for k in range(i+1,len(a)):
                a[j][k]-=a[j][i]*a[i][k]/t
    return d
def canon(rows):
    return ''.join(str(j)+'\n' for j in rows).encode()
def diag_floor(l,t):
    x=Q(3141592,1000000)*t/l
    return 2*l*(x-x**3/6+x**5/120-x**7/5040)-Q('1e-8')
def run(parent,arm,dst):
    thresholds=[4855,3735,3075,2120,850,385,85,26]
    first=1700
    tag="correlated-nine"
    assert Q(2,3)*Q("1.000003")*Q("1.21582")**2*1718+Q("4.46") < first
    assert 2*Q("2.23")**3/(3*40000**2)<Q("1e-8")
    with ZipFile(parent) as z:
        raw=z.read("retained.txt")
        assert dig(raw)=="58a70c8c1fb9c919c1af4ddc12451c615f10f332db021cff91823e43f5c45f2b"
        old=list(map(int,raw.split()))
        with ZipFile(io.BytesIO(z.read("eight.zip"))) as o:
            t=o.read("complete-eight-group-exterior.json")
            assert dig(t)=="1ed10ed3ab5396d6ab4ed0d1881358955868a8f43d04667844c0f2d01ce77774"
            graph=json.loads(t)
    D=2**160
    q=lambda v: Q(int(v[1]),D)
    p=[[q(v) for v in r] for r in graph['prices']]
    for i,j in [(4,5),(5,4),(5,5),(5,6),(6,5),(6,6)]:p[i][j]-=Q('25.64')
    g=json.loads(arm.read_text())
    for i in range(3):
        for j in range(3):
            p[i][j]=min(p[i][j],q(g['oldNear'][i][j]))
    P=[[q(v) for v in g['row']]]+[[q(c)]+r for c,r in zip(g['col'][1:],p,strict=True)]
    assert P[0][0]==q(g['col'][0])
    starts=[g['lo'],45000,64000,68500,75000,2**19,2**28,2**34,2**48]
    assert g["lo"]==40000 and g["hi"]==44999
    assert all(2*t<l for t,l in zip(thresholds,starts,strict=False))
    ds=[diag_floor(l,t) for l,t in zip(starts[:-1],thresholds,strict=True)]
    w=[up(1/d) for d in ds];eps=Q('1e-8');ed=Q('.57145548');ew=up(1/ed)
    h=[eps*wi*ew for wi in w[:6]]
    h += [Q('.030001')*ew*w[6],(Q('.640')+Q('.030001')+Q('.33')+Q('.561284')/3)*w[-1]*ew+Q('8.56')*ew/low(Q('.010')*(2**32)-Q('4.46'))+Q('5e-8')]
    F=[[Q(i==j)-w[i]*w[j]*((P[i][j]+P[j][i])/2+(first if i==j and i<6 else 0)) for j in range(8)]+[-h[i]] for i in range(8)]
    F.append([-v for v in h]+[Q('.1')])
    piv={}
    for name,ss in [('weak',[Q('.020')/d for d in ds]+[Q('.020')/ed]),('relative',[Q('.001')]*9),('firstTwo',[Q('.010')]*2+[Q(0)]*7)]:
        a=[[v-(ss[i] if i==j else 0) for j,v in enumerate(r)] for i,r in enumerate(F)]
        piv[name]=[float(v) for v in ldl(a)]
    alphaL=(3*low(3)-1114)/1693;alphaH=(3*up(3)-1114)/1693
    retained=[j for j in old if j<2**38]
    assert len(retained)==61261 and dig(canon(retained))=="5dbd6fe81304cf6c8db1a6729cc591ded96bc7faffb6d79743d14a0ddec510ce"
    keep=[];added=[]
    for j in retained:
        if not starts[0]<=j<2**28:
            keep.append(j);continue
        k=next(i for i in range(6) if starts[i]<=j<starts[i+1])
        a=j*alphaL;b=j*alphaH;i=a//1;assert i==b//1
        lo=max(Q(0),j*(a-i-Q(1,2))+Q('.69447969872'),-j*(b-i-Q(1,2))-Q('.70523388664'))
        (added if lo>thresholds[k] else keep).append(j)
    assert sorted(keep+added)==retained and len(set(keep+added))==len(retained)
    result=dict(armsSHA=dig(arm.read_bytes()),thresholds=thresholds,first=first,pivots=piv,counts=[len(added),len(keep),len(keep)+3],digests=[dig(canon(added)),dig(canon(keep))])
    assert result["counts"] == [7710,53551,53554]
    assert result["digests"] == ["c0bb328e3a2b8853b860f0466f26db79b57bf41ec10007d6cc8288eaf0a1a9c0","9394d270c5831849ea8b7d159410b1a131bf9fb3ddb6499fa3f20fab8e9a6cef"]
    assert result["armsSHA"] == "473cde06e831dd02144593b17a91ce870ddbf5df17cac5f42ebdf12a8443aba7"
    dst.mkdir(exist_ok=True,parents=True)
    (dst/(tag+'-add.txt')).write_bytes(canon(added));(dst/(tag+'-keep.txt')).write_bytes(canon(keep))
    (dst/(tag+'-result.json')).write_text(json.dumps(result,sort_keys=True)+'\n')
    print(json.dumps(result))
if __name__=='__main__':
    p,arm,out=sys.argv[1:]
    run(Path(p),Path(arm),Path(out))
