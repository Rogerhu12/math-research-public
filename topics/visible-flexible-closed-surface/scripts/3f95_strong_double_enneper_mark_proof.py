"""Directed relative Gram of literal two-coordinate markings on the entire moving family."""
from pathlib import Path
from fractions import Fraction as Q
from bisect import bisect_right
import importlib.util
import argparse
import hashlib
import json
import numpy as np

def load(name):
    path=Path(__file__).with_name(name+'.py')
    sp=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod

G=load('3f95_strong_thick_double_enneper')
Mark=load('3f95_strong_double_enneper_marked_jets').Mark
I=G.I
K=Q(9,20)


def insert(T,P,x,p=5):
    k=bisect_right(T,x)-1
    s=T.count(x)
    C=P[:k-p+1]
    for i in range(k-p+1,k-s+1):
        w=(x-T[i])/(T[i+p]-T[i])
        C.append([w*b+(1-w)*a for a,b in zip(P[i-1],P[i])])
    C.extend(P[k-s:])
    return T[:k+1]+[x]+T[k+1:],C


def segments(X,n):
    T=[Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5
    P=[[Q(float(v)) for v in row] for row in X]
    for k in range(1,n):
        for h in range(4): T,P=insert(T,P,Q(k,n))
    assert len(P)==5*n+1
    return [P[5*j:5*j+6] for j in range(n)]


def radtable(X,n,N):
    assert N%n==0
    M=N//n
    q=I(2*np.arange(M)+1)/(2*M)
    a=q[:,None]
    out=[]
    for ctrl in segments(X,n):
        C=ctrl
        levels=[]
        dt=G.rat(Q(29,20)/n)
        for d in range(2):
            z=[]
            for row in C:
                lo=[G.rat(v).l for v in row];hi=[G.rat(v).h for v in row]
                z.append(I(np.asarray(lo),np.asarray(hi)))
            for _ in range(len(z)-1):
                z=[(1-a)*v+a*w for v,w in zip(z,z[1:])]
            deriv=[[Q(n*(len(C)-1))*Q(20,29)*(w-v) for v,w in zip(aa,bb)] for aa,bb in zip(C,C[1:])]
            sup=[G.rat(max(abs(row[j]) for row in deriv)).h for j in range(len(C[0]))]
            err=(dt*I(np.array(sup))/(2*M)).h
            levels.append(z[0]+I(-err,err))
            C=deriv
        out.append(levels)
    return [I(np.concatenate([q[i].l for q in out]),np.concatenate([q[i].h for q in out])) for i in range(2)]


def maxabs(q):
    return np.maximum(abs(q.l),abs(q.h))


def nonneg(q):
    return I(np.maximum(0,q.l),np.maximum(0,q.h))


def span(x):
    return I(np.maximum(0,x.l),np.minimum(1,x.h))


class Original:
    def __init__(self,N=8192):
        self.N=N
        x,self.c,self.s,self.r,_,_=G.meridian(N)
        self.tables=[]
        for power,f in [(5,K*K/5),(3,2*K/3)]:
            C=G.shoulder_poly(power,f)
            evals=G.values(C,x)
            deriv=[]
            for i in range(3):
                d=[(len(C)-1)*(b-a) for a,b in zip(C,C[1:])]
                deriv.append(float(G.rat(max(map(abs,d))).h))
                C=d
            self.tables.append((evals,deriv))

    def coeff(self,x):
        # indices below use powers of two, hence the product with N is exact.
        N=self.N
        i=np.maximum(0,np.minimum(N,np.floor(x.l*N).astype(int)))
        j=np.maximum(0,np.minimum(N,np.ceil(x.h*N).astype(int)))
        r=I(self.r.l[i],self.r.h[j])
        c=I(self.c.l[j],self.c.h[i]);s=-I(self.s.l[i],self.s.h[j])
        k=(i+j)//2
        delta=maxabs(x-I(k)/N)
        tab=[]
        for values,M in self.tables:
            row=[]
            for d in (0,1):
                dl=G.up(M[d+1]*delta)
                # values[d+1] is the physical-s derivative. Bound its
                # variation using M[d+1]=sup |d/da d^(d+1)/da^(d+1)|.
                dl=I(dl)/G.rat(G.L**(d+1))
                bound=(G.rat(G.L)*(I(maxabs(values[d+1][k]))+dl)*I(delta)).h
                row.append(values[d][k]+I(-bound,bound))
            tab.append(row)
        return r,c,s,*tab

    def metric(self,x,co3=None,si3=None,co6=None,si6=None):
        r,rs,zs,(p,ps),(b,bs)=self.coeff(x)
        e=1+ps.square()+bs.square()/2
        g=r.square()+25*p.square()+4.5*b.square()
        if co3 is None:return e,g
        E=e+2*zs*bs*co3+(-2*rs*ps+bs.square()/2)*co6
        F=(-3*b*zs)*si3+(5*p*rs+r*ps-1.5*b*bs)*si6
        GG=g+(10*r*p-4.5*b.square())*co6
        return E,F,GG


def audit(path,N=1024,M=256):
    if (N&(N-1)) or (M&(M-1)): raise ValueError('dyadic cells required')
    F=Mark(path);n,m=F.n,F.m
    a,da=radtable(F.controls[0],n,N)
    b,db=radtable(F.controls[1],n,N)
    tr=[(G.trig_table(M,k,True),G.trig_table(M,k,False)) for k in range(m+1)]
    # The trigonometric domain is theta=3u on [0,pi]. k=0 is literal.
    tr[0]=(I(1.),I(0.))
    O=Original(max(8192,N))
    u_max=0.
    w_lower=0.
    witness=None
    for i in range(0,N,12):
        j=min(N,i+12)
        ids=np.arange(i,j)
        t=I(ids,ids+1)[:,None]/N
        def synth(q,kind,deriv):
            result=I(0.)
            first=int(kind=='sin')
            for p in range(q.l.shape[1]):
                k=p+first
                v=tr[k][0 if kind=='cos' else 1]
                if deriv: v=(3*k if first else -3*k)*tr[k][0 if first else 1]
                result+=q[i:j,p:p+1]*v
            return result
        dy=synth(a,'cos',False);du=synth(b,'sin',False)
        y=span(t+dy/G.rat(G.L))
        i1=1+synth(da,'cos',False);i2=synth(a,'cos',True)
        j1=synth(db,'sin',False);j2=1+synth(b,'sin',True)
        cc=[];ss=[]
        for k in (1,2):
            C,S=tr[k]
            d=3*k*du
            c=G.small_trig(d,True);s=G.small_trig(d)
            cc.append(C*c-S*s);ss.append(S*c+C*s)
        E,F0,G0=O.metric(y,cc[0],ss[0],cc[1],ss[1])
        e,g=O.metric(t)
        e1=(E*i1.square()+2*F0*i1*j1+G0*j1.square())/e-1
        f1=(E*i1*i2+F0*(i1*j2+j1*i2)+G0*j1*j2)/(e*g).sqrt()
        g1=(E*i2.square()+2*F0*i2*j2+G0*j2.square())/g-1
        up=((I(maxabs(e1+g1))+((e1-g1).square()+4*f1.square()).sqrt())/2).h
        u_max=max(u_max,float(np.max(up)))
        # Every point of this cell supplies at least this Rayleigh diagonal.
        lower=np.maximum.reduce([e1.l,-e1.h,g1.l,-g1.h])
        if np.max(lower)>w_lower:
            ix,iy=np.unravel_index(np.argmax(lower),lower.shape)
            w_lower=float(lower[ix,iy])
            witness=[int(ids[ix]),int(iy)]
    return dict(field=F.sha,chart_proof=F.proof,radial=N,angular=M,whole_upper=u_max,
                point_lower=w_lower,witness_cell=witness,source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('field',type=Path)
    ap.add_argument('--radial',type=int,default=1024)
    ap.add_argument('--angles',type=int,default=256)
    a=ap.parse_args()
    print(json.dumps(audit(a.field,a.radial,a.angles),sort_keys=True))
