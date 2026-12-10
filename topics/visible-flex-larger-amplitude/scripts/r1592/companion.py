"""Directed initial diameter lower bounds on two previous families.
Companion Jacobi column and exact Wronskian height; no repeated search."""
import io,json,hashlib,os,pathlib,zipfile
from flint import arb,ctx
ctx.prec=192
manifest=[[[16400022306,11675,"b730df33d74a69e8453ff04cbb47d0ecacde1798e3b6da160c375abfbf965d60"],[16400112203,12047,"54988aea019a426ba94dc4bdfb7d680101322ae44babd9ebf29aa8047f096f2a"],[16400502191,12325,"839046a10a1c8b042a032a1fb9ba3e936c8951e2f9e5e48a4639bbdedabfff53"],[16400930399,12883,"90c54cacf4152ce04e8c4a81ec28ec0f5f197eb6f68b0ccd8eae9675ae7d16a0"],[16400062203,12830,"96e52e60ce5f08c6b3e54d825296dc5a11dee2c2993b5c64d38cf3165cb513a4"],[16400102336,13275,"ed9323c2ae0bf36468683bfb86cbe0f44c350456648a559cce1440871588cfae"]],[[16403199466,30779,"b6ea2c46194c1f490a06f60cfca2f16036cf9d4a0567aaa1fb242de87e52d731"],[16401988548,31133,"7411aad2a35b36f31ddc1f1c7dee5f5003f42f0dcc5a94c5c4ef8836ee08afd7"],[16402238640,31378,"91d0b713fa3dc74422aad7d1ad95a9d52893ce8cc6b195b54657a29d4b3209ad"],[16403134719,32435,"57041a15539cf975058da792183ad01146a3045e7dbb3b6d7fd96f10ce7ef517"],[16402453382,32392,"a2508556bcf1a605a71a1d7dc741828cc958d8e86375b716761483636dfb228a"],[16403309353,33165,"52f1c35ceb67770e08a07f61219e2d3d678a8ef9cba9467de6ed4ac89b2e3afe"]]]
word=int(os.environ['WAIST_LABEL'])
def center(i):
    data=pathlib.Path(('two.zip','three.zip')[i]).read_bytes()
    aid,sz,sha=manifest[i][word]
    assert len(data)==sz and hashlib.sha256(data).hexdigest()==sha
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        key,=[n for n in z.namelist() if n.split('/')[-1]=='proof.json']
        val=json.loads(z.read(key))
    rec=val['record']
    assert rec['root'] and rec['w']==word and rec[('512','1024')[i]][1]
    return val['center'],rec['knots']
def test(i):
    cen,ix=center(i)
    scale=(10**13,10**14)[i];N=len(cen)-2
    p=[arb(v)/scale+(arb(0,arb(1)/10**9) if k in ix else arb(0)) for k,v in enumerate(cen)]
    L,B=p[:2];knots=p[2:]+[-B*B]
    def carry(A,C,u,v):
        q=[A,arb(0),3*(C-A),-2*(C-A)]
        P=[u,v/N]
        for l in range(99):
            P.append(-sum(q[j]*P[l-j] for j in (0,2,3) if j<=l)/(N*N*(l+1)*(l+2)))
        M=10**8
        assert all(abs(y)*(2**k)<M for k,y in enumerate(P))
        assert sum(abs(y)*(2**j) for j,y in enumerate(q))<N*N*100*101
        er=arb(M)/(2**100)
        pu=sum(P)+arb(0,er)
        pv=N*(sum(k*y for k,y in enumerate(P))+arb(0,102*er))
        return pu,pv,P,er
    g,d,y,u=arb(1),arb(0),arb(0),arb(1)
    vals=[]
    for a,c in zip(knots,knots[1:]):
        g,d,P,E=carry(a,c,g,d)
        y,u,H,F=carry(a,c,y,u)
        def at(P,E,t):
            z=arb(0)
            for v in reversed(P):z=t*z+v
            return z+arb(0,E)
        for k in range(3):
            t=arb(2*k+1)/6
            V=at(P,E,t);Y=at(H,F,t)
            assert V>0
            vals.append(2*(1+(L*Y)*(L*Y)).sqrt()/V)
    def row(w):
        G=(g+d/B+(g-d/B)*w*w)/2
        Y=(y+u/B+(y-u/B)*w*w)/2
        assert G>0
        return 2*(w*w+(L*Y)*(L*Y)).sqrt()/G
    vals.extend(row(arb(2*j+1)/192) for j in range(96))
    vals.append(2*L*(y+u/B)/(g+d/B))
    assert all(a.is_finite() and a>0 for a in vals),[j for j,a in enumerate(vals) if not a.is_finite()]
    idx=max(range(len(vals)),key=lambda j:float(vals[j].lower()))
    val=vals[idx];m=int(10000*float(val.lower()))-1
    assert val>arb(m)/10000
    K=knots[0]/L**2
    k=int(10000*float(K.lower()))-1
    assert K>arb(k)/10000
    out=dict(family=(1585,1589)[i],word=word,N=N,index=idx,D=m,K=k)
    print('LOWER',json.dumps(out))
    return out
out=[test(i) for i in range(2)]
raw=json.dumps(out).encode()
pathlib.Path('lower.json').write_bytes(raw)
print('DIGEST','lower.json',len(raw),hashlib.sha256(raw).hexdigest())
