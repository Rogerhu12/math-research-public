"""Directed whole-position comparison and reach checks for the exact-parallel R395 family."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import hashlib
import importlib.util
import json
from math import comb
from pathlib import Path

import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


C=module("3f95_short_waist_cooriented_child_cover")
S,H,I,rat,box=C.S,C.H,C.I,C.rat,C.box
N=20
ETA=Q(1,8)


def add(a,b):
    return [x+y for x,y in zip(a,b)]


def scaled(c,a):
    return [c*x for x in a]


def product(a,b):
    return C.times(a,b)


def invert(a):
    p=I(1)/a[0]
    return [p,-a[1]*p.square(),2*a[1].square()*S.powi(p,3)-a[2]*p.square()]


def root(a):
    z=a[0].sqrt()
    d=a[1]/(2*z)
    return [z,d,(a[2]-2*d.square())/(2*z)]


def poly(coeff,x):
    q=rat(coeff[-1])
    for a in reversed(coeff[:-1]):
        q=rat(a)+x*q
    return q


def mean_constants():
    binomial=[Q(1)]
    for k in range(1,N+1):
        binomial.append(binomial[-1]*(Q(3,2)-k)/k)
    return binomial,[v*Q(comb(2*k,k),4**k) for k,v in enumerate(binomial)]


BIN,AVG=mean_constants()
# Each discarded binomial coefficient has magnitude at most one. Derivatives
# through order two cost at most n^2. The next-term ratio is below one half.
TAIL=rat(2*(N+1)**2*ETA**(N-1)).h
REM=I(-TAIL,TAIL)


def mean_jet(m):
    if np.max(m[0].h)>float(ETA):
        raise ArithmeticError("increase the proved binomial radius")
    h=poly(AVG,m[0])+REM
    hm=poly([i*AVG[i] for i in range(1,N+1)],m[0])+REM
    hmm=poly([i*(i-1)*AVG[i] for i in range(2,N+1)],m[0])+REM
    return [h,hm*m[1],hmm*m[1].square()+hm*m[2]],hm


def antiderivative_tables(n):
    table=[S.D.trig_table(n,6*j,False) for j in range(1,N+1)]
    out=[I(0)]
    for k in range(1,N+1):
        out.append(sum((rat(BIN[k]*Q(2*(-1)**j*comb(2*k,k-j),4**k*6*j))*table[j-1]
                        for j in range(1,k+1)),I(0)))
    return out


def primitive(m,fourier):
    j=fourier[-1]
    jm=N*fourier[-1]
    for k in range(N-1,-1,-1):
        j=fourier[k]+m*j
        if k:jm=k*fourier[k]+m*jm
    # On the period the mean-subtracted primitive of sin^(2n) has magnitude
    # at most pi/3, independently of n. The same polynomial tail bound suffices.
    return j+2*REM,jm+2*REM


def inv_matrix(a):
    k=len(a)
    x=[list(row)+[Q(int(i==j)) for j in range(k)] for i,row in enumerate(a)]
    for i in range(k):
        j=next(j for j in range(i,k) if x[j][i])
        x[i],x[j]=x[j],x[i]
        x[i]=[v/x[i][i] for v in x[i]]
        for j in range(k):
            if i!=j:
                f=x[j][i]
                x[j]=[u-f*v for u,v in zip(x[j],x[i])]
    return [row[k:] for row in x]


B5=inv_matrix([[Q(comb(5,i))*Q(j,5)**i*(1-Q(j,5))**(5-i) for i in range(6)] for j in range(6)])


class Field:
    def __init__(self,path,zero=False):
        with np.load(path,allow_pickle=False) as f:
            assert str(f["target"])=="R395-original-angular-mean-and-original-inner-marks"
            assert str(f["basis"])=="waist-v-.045-1-clamped-z-b-c"
            self.c=f["c"].copy()
            n=int(f["spans"])
        assert self.c.shape==(n-1,3)
        if zero:self.c.fill(0.)
        self.sha=hashlib.sha256(self.c.tobytes()).hexdigest()
        self.ctrl=np.pad(self.c,((3,3),(0,0)))
        self.breaks=list(map(Q,np.linspace(0.,1.,n+1)))
        self.knots=[Q(0)]*5+self.breaks+[Q(1)]*5
        self.edges=[Q(9,200)+Q(191,200)*x for x in self.breaks]

    @lru_cache(maxsize=None)
    def bernstein(self,span,col):
        idx=5+span
        k=self.knots
        samples=[]
        for j in range(6):
            x=k[idx]+Q(j,5)*(k[idx+1]-k[idx])
            v=[Q(a) for a in self.ctrl[idx-5:idx+1,col]]
            for step in range(1,6):
                for i in range(5,step-1,-1):
                    lo=idx-5+i
                    alpha=(x-k[lo])/(k[lo+6-step]-k[lo])
                    v[i]=(1-alpha)*v[i-1]+alpha*v[i]
            samples.append(v[-1])
        cells=[[sum(a*b for a,b in zip(row,samples)) for row in B5]]
        for d in range(2):
            prev=cells[-1]
            cells.append([(5-d)*(b-a)/(self.edges[span+1]-self.edges[span]) for a,b in zip(prev,prev[1:])])
        return cells

    def jets(self,span,v):
        if span<0:
            return [[I(0)]*3 for _ in range(3)]
        at=(v-rat(self.edges[span]))/rat(self.edges[span+1]-self.edges[span])
        return [[S.bezier(c,at) for c in self.bernstein(span,col)] for col in range(3)]


def normalized(phys,v,flat,early,cap,field,span):
    r0,z0,b0,c0=[list(phys[3*i:3*i+3]) for i in range(4)]
    dr,dz,db,dc=C.extra(phys,v,flat,early,cap)
    r=add(r0,dr)
    z=add(z0,dz)
    b=add(scaled(rat(S.eps),b0),db)
    c=add(scaled(rat(S.eps),c0),dc)
    if not flat:
        zz,bb,cc=field.jets(span,v)
        z,b,c=add(z,zz),add(b,bb),add(c,cc)
    target=add(product(r0,r0),scaled(rat(S.eps**2/2),add(scaled(64,product(b0,b0)),scaled(9,product(c0,c0)))))
    m=product(add(scaled(64,product(b,b)),scaled(9,product(c,c))),invert(product(r,r)))
    mean,hm=mean_jet(m)
    scale=product(root(target),invert(product(r,mean)))
    return (product(r,scale),z,product(b,scale),product(c,scale)),m,mean,hm,target


def flat_or_wall(shoot,sub,kind):
    v=S.rows([box(a,b) for a,b in sub])
    if kind=="flat":
        return v,list(S.flat(v))
    pva=[shoot.enclose(a,b) for a,b in sub]
    p,avg=[S.rows([box(*z) for z in a]) for a in zip(*pva)]
    return v,list(S.physical(v,p,avg,True,sub[0][1]<=S.d))


def metrics(phys,jets,m,mean,hm,g0,th,table):
    cn,sn=th[:2]
    r,z,b,c=jets
    _,V,U,_,_,_=C.physical(jets,cn,sn)
    fv=S.dot(V,U)
    gu=S.norm2(U)
    inv_speed=I(1)/(1+m[0]*sn.square()).sqrt()
    j,jm=primitive(m[0],table)
    xv=-m[1]*(jm-j*hm/mean[0])*inv_speed
    xu=mean[0]*inv_speed
    e0=phys[1].square()+phys[4].square()+rat(S.eps**2/2)*(10*phys[7].square()+phys[10].square())
    a=(S.norm2(V)+2*fv*xv+gu*xv.square()-e0)/e0
    f=(fv+gu*xv)*xu/(e0*g0[0]).sqrt()
    error=(a.square().sqrt()+(a.square()+4*f.square()).sqrt())/2
    return float(np.max(error.h))


def main(o):
    field=Field(o.field)
    if field.sha!=o.expected:
        raise ValueError(("physical coefficients",field.sha,o.expected))
    shoot=S.F.Bound()
    def data(f,sub,kind,span):
        v,phys=flat_or_wall(shoot,sub,kind)
        lo,hi=sub[0][0],sub[-1][1]
        exact=normalized(phys,v,kind=="flat",hi<=Q(21,100),lo>=Q(706,1000) and hi<=Q(906,1000),f,span)
        return phys,exact
    count=len(field.edges)-1
    pe,ex=data(field,[(Q(1),Q(1))],"outer",count-1)
    r,z,b,c=ex[0]
    point=(r[0]-3*b[0],I(0),I(0))
    assert float(np.min(point[0].l))>1.58
    # Native zero-control parent at a single genuine lower wall point, phase 0, cos(3u)=1.
    ref=Field(o.field,True)
    sample=Q(14,100)
    span=next(i for i in range(count) if field.edges[i]<=sample<=field.edges[i+1])
    phys,ex=data(ref,[(sample,sample)],"outer",span)
    _,V,_,_,_,_=C.physical(ex[0],I(1),I(0))
    den=phys[1].square()+phys[4].square()+rat(S.eps**2/2)*(10*phys[7].square()+phys[10].square())
    ray=S.norm2(V)/den-1
    witness=max(float(np.min(ray.l)),float(np.min(-ray.h)))
    assert witness>.0149,witness
    edges=sorted(set(field.edges+[Q(i,o.rad) for i in range(o.rad+1)]+[x for l,h,*_ in shoot.pieces for x in (l,h)]+[S.d,Q(21,100),Q(706,1000),Q(906,1000)]))
    p=Path(__file__)
    identity=dict(coeff=field.sha,field=hashlib.sha256(o.field.read_bytes()).hexdigest(),
       sources={name:hashlib.sha256(path.read_bytes()).hexdigest() for name,path in
        (("proof",p),("cooriented",Path(C.__file__)),("closed",Path(H.__file__)),
         ("original",Path(S.__file__)),("shoot",Path(S.F.__file__)),("interval",Path(S.D.__file__)))},
       goal=o.goal,rad=o.rad)
    if o.prior:
        prev=json.loads(o.prior.read_text())
        assert prev["identity"]==identity and o.angles>=prev["angles"]
        pending=[(k,Q(a),Q(b)) for k,a,b in prev["pending"]]
        paid=prev["paid"]
        old_mass=Q(prev["paid_mass"])
    else:
        pending=[(kind,a,b) for kind in ("flat","outer") for a,b in zip(edges,edges[1:])]
        paid=[np.inf,np.inf,0.,0.,np.inf,0.,np.inf,np.inf]
        old_mass=Q(0)
    assert old_mass+sum(b-a for k,a,b in pending)==2
    th=[S.D.trig_table(o.angles,k,cosine) for k,cosine in ((3,True),(3,False),(1,True),(1,False))]
    tables=antiderivative_tables(o.angles)
    zero=[[I(0)]*3 for _ in range(6)]
    remaining=[];tested=0;added=Q(0)
    for kind,lo,hi in pending:
        for i in range(o.split):
            a=lo+(hi-lo)*i/o.split
            b=lo+(hi-lo)*(i+1)/o.split
            span=-1 if b<=S.d else next(i for i in range(count) if field.edges[i]<=a and b<=field.edges[i+1])
            phys,ex=data(field,[(a,b)],kind,span)
            jets,m,mean,hm,target=ex
            raw=[*jets[0],*jets[1],*scaled(I(1)/rat(S.eps),jets[2]),*scaled(I(1)/rat(S.eps),jets[3])]
            stats=H.one(raw,-1,th,point,zero,zero[0])
            stats[5]=metrics(phys,jets,m,mean,hm,target,th,tables)
            if not np.isfinite(stats).all():
                raise ArithmeticError(("nonfinite interval result",kind,a,b,stats))
            tested+=o.angles
            if (stats[0]>0 and stats[1]>.370000000001 and stats[2]<2 and stats[3]<3.422499999
                    and stats[4]>0 and stats[5]<o.goal and stats[6]>.370000000001 and stats[7]>.862500000001):
                paid=[(min if i in (0,1,4,6,7) else max)(x,y) for i,(x,y) in enumerate(zip(paid,stats))]
                added+=b-a
            else:
                remaining.append([kind,str(a),str(b)])
    mass=old_mass+added
    assert mass+sum(Q(b)-Q(a) for k,a,b in remaining)==2
    if not np.isfinite(paid).all():raise ArithmeticError("no finite paid cells")
    out=dict(identity=identity,angles=o.angles,split=o.split,paid=paid,prior=hashlib.sha256(o.prior.read_bytes()).hexdigest() if o.prior else None,
             pending=remaining,paid_mass=str(mass),parent_point_lower=witness,complete=not remaining)
    o.out.write_text(json.dumps(out))
    print(json.dumps(dict(coeff=field.sha,witness=witness,paid=paid,remaining=len(remaining),paid_mass=str(mass),tested=tested,complete=not remaining,
          receipt=hashlib.sha256(o.out.read_bytes()).hexdigest())),flush=True)


if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("field",type=Path)
    a.add_argument("out",type=Path)
    a.add_argument("--expected",required=True)
    a.add_argument("--rad",type=int,default=450)
    a.add_argument("--angles",type=int,default=192)
    a.add_argument("--split",type=int,default=1)
    a.add_argument("--goal",type=float,default=.0148)
    a.add_argument("--prior",type=Path)
    main(a.parse_args())
