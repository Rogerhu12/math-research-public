"""Actual bf5e higher-order polar core with exact rational coefficients and Gram bounds."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import subprocess
import sys
import tempfile

from bf5e_polar_witness import CONTROL, SOURCE, SOURCES

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

REPO = Path(__file__).resolve().parents[4]
POLY = "keep_macro_cartesian_jets.py"


def original(name):
    return subprocess.check_output(["git", "show", "HEAD:" + SOURCE + name], cwd=REPO)


def input_data():
    raw = original(CONTROL)
    assert sha256(raw).hexdigest() == SOURCES[CONTROL]
    words = json.loads(raw)["polar_delta_hex"]
    dl, d2, d3, d4, d5, dz = [Q(float.fromhex(v)) for v in words]
    lam = Q(1887837746971938391, 2251799813685248000) + dl
    pars = {2: Q(7536911404105491, 22517998136852480000) + d2,
            3: Q(2719939245359903, 90071992547409920000) + d3, 4: d4, 5: d5}
    return words, lam, pars


def original_six(words):
    # The hash-guarded source is evaluated unchanged. A separate expression reads
    # its existing build() result, before any angular/Fourier projection.
    reader = """
const fs=require('fs'), vm=require('vm');
const source=fs.readFileSync('./keep_extended_taylor_port.cjs','utf8');
const context=vm.createContext({require,module:{exports:{}},words:JSON.parse(fs.readFileSync(0,'utf8'))});
vm.runInContext(source,context);
const result=vm.runInContext(`(()=>{const [dl,d2,d3,d4,d5]=words.map(binary);
 return build(d4,d5,lambda.add(dl),p2.add(d2),p3.add(d3)).X.map(poly=>
 [...poly.entries()].filter(([key,coef])=>coef.n).map(([key,coef])=>[...two(key),coef.toString()]));})()`,context);
process.stdout.write(JSON.stringify(result));
"""
    with tempfile.TemporaryDirectory() as wk:
        for name, expected in SOURCES.items():
            if name == CONTROL:
                continue
            data = original(name)
            assert sha256(data).hexdigest() == expected
            Path(wk, name).write_bytes(data)
        values = json.loads(subprocess.check_output(["node", "-e", reader], cwd=wk,
                              input=json.dumps([float.fromhex(w) for w in words]).encode()))
    return [{(i,j):Q(v) for i,j,v in row} for row in values]


def base_geometry(p, lam):
    one={(0,0):Q(1)}; x={(1,0):Q(1)}; y={(0,1):Q(1)}
    ss=p.add(p.mul(x,x),p.mul(y,y))
    w=p.sc(p.add(one,p.sc(ss,-Q(2,3)/p.R**2),p.sc(p.mul(ss,ss),Q(1,5)/p.R**4)),p.K)
    w2=p.mul(w,w)
    g=[p.add(one,p.mul(p.mul(x,x),w2)),p.mul(p.mul(x,y),w2),p.add(one,p.mul(p.mul(y,y),w2))]
    kx,ky=p.K*lam,p.K/lam
    X=[p.add(x,{(3,0):(p.K**2-kx**2)/6}),p.add(y,{(0,3):(p.K**2-ky**2)/6}),
       {(2,0):-kx/2,(0,2):-ky/2}]
    return g,X,kx,ky,x,y


def residual(p,g,X):
    return [p.add(a,p.sc(b,-1)) for a,b in zip(g,p.gram(X))]


def advance(p,g,X,kx,ky,x,y,pars,m):
    F=[p.select(v,2*m) for v in residual(p,g,X)]
    f=p.sc(p.add(p.der(p.der(F[0],1),1),p.der(p.der(F[2],0),0),
                 p.sc(p.der(p.der(F[1],0),1),-2)),Q(1,2))
    first=kx/(6*p.R**2) if m==2 else -kx/(30*p.R**4) if m==3 else Q(0)
    co=[first+pars.get(m,0)*p.K*p.END**(2-2*m)/(2*m*(2*m-1))]
    for i in range(m):
        n=2*(m-i)
        co.append((f.get((n-2,2*i),0)-ky*n*(n-1)*co[-1])/(kx*(2*i+1)*(2*i+2)))
    zh={(2*m-2*i,2*i):v for i,v in enumerate(co) if v}
    uh=p.integ(p.add(p.sc(F[0],Q(1,2)),p.sc(p.mul(x,p.der(zh,0)),kx)),0)
    vh=p.integ(p.add(p.sc(F[2],Q(1,2)),p.sc(p.mul(y,p.der(zh,1)),ky)),1)
    return [p.add(v,w) for v,w in zip(X,(uh,vh,zh))]


def spectral_upper(p,res,r):
    # Signed Fourier coefficients per homogeneous degree; odd powers of sin
    # contribute to imaginary coefficients and even powers to real ones.
    sup=[]
    for field in res:
        coeff={}
        for (a,b),v in field.items():
            n=a+b
            for m in range(n%2,n+1,2):
                half=(n-m)//2
                s=sum((-1)**(half-j+b//2)*comb(a,j)*comb(b,half-j)
                      for j in range(max(0,half-b),min(a,half)+1))
                key=(n,m,b%2)
                coeff[key]=coeff.get(key,0)+v*Q((2 if m else 1)*s,2**n)
        sup.append(sum(abs(v)*r**n for (n,_,_),v in coeff.items()))
    return max(sup[0]+sup[1],sup[1]+sup[2])


def lower(p,res,r):
    # Exact material-axis Cartesian Rayleigh quotients at rational points.
    values=[]
    for co,si in [(Q(1),Q(0)),(Q(0),Q(1)),(Q(3,5),Q(4,5)),(Q(4,5),Q(3,5))]:
        v=[p.at(f,r*co,r*si) for f in res]
        values.append(abs(si*si*v[0]-2*si*co*v[1]+co*co*v[2]))
        omega=p.K*(1-Q(2,3)*(r/p.R)**2+Q(1,5)*(r/p.R)**4)
        values.append(abs(co*co*v[0]+2*co*si*v[1]+si*si*v[2])/(1+(r*omega)**2))
    return max(values)


def installed_increment(p,base,new,x,y,r):
    """Exact north-chart Cartesian increment at rational x,y,r, with the common height canceled."""
    if x*x+y*y!=r*r or r<0:
        raise ValueError("expected the actual material radius")
    def step(q):
        q=min(Q(1),max(Q(0),q))
        return q**3*(10-15*q+6*q*q)
    chi=step((r-Q(1,2000))/Q(1,2000))*step((Q(27,5000)-r)/Q(1,2500))
    return tuple(chi*p.at(p.add(f,p.sc(b,-1)),x,y) for f,b in zip(new,base))


def digest_polys(polys):
    stream="".join(f"{axis},{i},{j}:{v}\n" for axis,field in enumerate(polys)
                   for (i,j),v in sorted(field.items()))
    return sha256(stream.encode()).hexdigest()


def main():
    arg=argparse.ArgumentParser();arg.add_argument("--order",type=int,default=8)
    opt=arg.parse_args()
    if opt.order<6:
        raise ValueError("use at least six orders for vendor comparison")
    import types
    p=types.ModuleType("r229_frozen_polynomials")
    source=original(POLY)
    print("R229 source SHA",sha256(source).hexdigest(),flush=True)
    assert sha256(source).hexdigest()=="02c5cd7a998c182fa25b3fefdc164d006374936cee28b0dec86b047391fae82a"
    exec(compile(source,POLY,"exec"),p.__dict__)
    words,lam,pars=input_data();expected=original_six(words)
    print("six original column sizes",[len(f) for f in expected],flush=True)
    g,X,kx,ky,x,y=base_geometry(p,lam)
    for m in range(2,opt.order+1):
        old=X
        X=advance(p,g,X,kx,ky,x,y,pars,m)
        if m<6:continue
        if m==6:assert X==expected
        if m==6:
            baseline=X
        res=residual(p,g,X)
        assert all(all(i+j>2*m for i,j in f) for f in res)
        b=p.END
        print("order",m,"coefficient count",[len(f) for f in X],"positions SHA",digest_polys(X),flush=True)
        for rad in [b,Q(1,200)]:
            U=spectral_upper(p,res,rad);L=lower(p,res,rad)
            print("radius",str(rad),"bound",p.outward(U,True),"true ray lower",p.outward(L,False),
                  "upper fraction SHA",sha256(str(U).encode()).hexdigest(),flush=True)
        if m>=7:
            companion=[p.add(v,p.sc(w,-1)) for v,w in zip(X,baseline)]
            inner,outer,width=Q(1,2000),Q(27,5000),Q(1,2500)
            def cartbounds(fields):
                return [sum(abs(c)*outer**(n-k)*
                            (1 if k==0 else n if k==1 else n*(n-1))
                            for pol in fields for (i,j),c in pol.items()
                            for n in [i+j] if n>=k) for k in range(3)]
            for rtest in (Q(1,2000),Q(1,1000),Q(1,200),outer):
                xx,yy=Q(3,5)*rtest,Q(4,5)*rtest
                val=installed_increment(p,baseline,X,xx,yy,rtest)
                exact=tuple(p.at(f,xx,yy) for f in companion)
                assert val==((0,0,0) if rtest in (inner,outer) else exact)
            raw=cartbounds(companion)
            q1=Q(15,8)/width
            q2=60/width**2+q1/inner
            installed=[raw[0],raw[1]+q1*raw[0],
                       raw[2]+2*q1*raw[1]+q2*raw[0]]
            baseH=cartbounds(baseline)[2]
            gram_bound=spectral_upper(p,residual(p,g,baseline),outer)+4*installed[1]+installed[1]**2
            assert installed[0]<Q("1e-23") and installed[1]<Q("1e-19")
            assert installed[2]<Q("1e-15") and baseH<1 and gram_bound<Q("1e-18")
            print("installed C0 C1 C2, original Hessian, whole support Gram",
                  [p.outward(v,True) for v in installed+[baseH,gram_bound]],flush=True)
        delta=[p.add(v,p.sc(w,-1)) for v,w in zip(X,old)]
        def jet(d,h):
            return sum(abs(v)*b**(n-d)*n**h*
                       (1 if d==0 else n if d==1 else n*(n-1))
                       for pol in delta for (i,j),v in pol.items() for n in [i+j])
        print("maximum sums of shell increments rows dr=0..2 cols du=0..2",
              [[p.outward(jet(d,h),True) for h in range(3)] for d in range(3)],flush=True)


if __name__=="__main__":
    main()
