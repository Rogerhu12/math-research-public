"""Enclose only the true outer-center material edges and their tangent directions."""
import json
import math
from pathlib import Path
from functools import lru_cache
import numpy as np
import star
from star import actual,bank,g,s,R,rat,sq,arb,sc,v,dot,n2,frames,deviation,ep,eq
zero=rat(0);one=rat(1);Q=10**7
m=rat(10);mu=10**7
pdir,qdir=frames(mu,mu)
def zvec():return (zero,zero,zero)
def unit(a):return sc(a,1/n2(a).sqrt())
def pos(x):return max(zero,x.lower()).union(max(zero,x.upper()))
def shape_edge(x,k,e,d):
    y=pos(g.L-x);dc,ss=deviation(k,y)
    T=v(sc(e,1+dc),d,ss)
    if x.upper() < -g.L.upper() or x.lower()>g.L.upper():theta=zero
    else:
        theta=2*k*(2*x).cos()/(1-sq(k*g.sine(x))).sqrt()
        if x.lower() < -g.L.lower() or x.upper()>g.L.lower():theta=theta.union(zero)
    D=sc(v(sc(e,-ss),d,1+dc),theta)
    return T,D
def mobile(sl,sh,vl,vh,sd,vd):
    P,N=actual((mu,mu,sl,sh,vl,vh)); x=g.interval(sl+vl,sh+vh);y=g.interval(sl-vh,sh-vl)
    Tx,Dx=shape_edge(x,m*g.A,ep,pdir);Ty,Dy=shape_edge(y,-g.A/m,eq,qdir)
    ex=sd+vd;ey=sd-vd
    D=v(sc(g.cross(Dx,Ty),-ex),g.cross(Tx,Dy),-ey)
    dn=sc(v(D,N,-dot(N,D)),1/(1-sq(g.A*g.A*g.sine(x)*g.sine(y))).sqrt())
    return v(P,N,R),v(sc(v(sc(Tx,ex),Ty,ey),g.S),dn,R)
def static(k,ul,uh,pl,ph,du,dp):
    u=g.interval(ul,uh);p=g.interval(pl,ph);P,N=s.material(k,u,p)
    B=v(P,N,R)
    if k=='arc':return B,None
    ph=s.phi0+p;U=(ph.cos(),ph.sin(),zero);V=(-ph.sin(),ph.cos(),zero)
    up=(zero,zero,one);down=(zero,zero,-one);edge=v(v(s.C,U,s.r),up,s.he)
    edge_phi=sc(V,s.r);ns=sc(v(edge,s.C,-1),1/s.B)
    if k=='plane':
        near=(rat(11,1000),rat(11,1000),zero)
        A=v(v(edge,down,R),near,-1);G=sc(edge_phi,u)
    elif k=='rounding':
        h=v(sc(down,1-u),ns,u);length=n2(h).sqrt()
        if length.lower()<=0:return B,None
        nu=v(ns,down,-1);ng=sc(edge_phi,u/s.B)
        A=sc(v(nu,N,-dot(nu,N)),2*R/length)
        G=v(edge_phi,v(ng,N,-dot(ng,N)),2*R/length)
    elif k=='first':
        z=(s.he+rat(8,1000)*u)/s.B;rad=(1-sq(z)).sqrt()
        A=sc(v(up,U,-z/rad),(s.a+R)*rat(8,1000)/s.B)
        G=sc(V,(s.a+R)*rad)
    else:raise ValueError(k)
    return B,v(sc(A,du),G,dp)
def material(id_,l,h):
    k,sl,sh,vl,vh,ind=id_
    if k in ('wide','narrow'):
        raw=[sl,sh,vl,vh];raw[2*ind:2*ind+2]=[l,h]
        b,t=mobile(*raw,int(ind==0),int(ind==1))
        U,V=((-1350000,755000),(-50000,50000)) if k=='wide' else ((730000,806000),(-3000,3000))
        sign=1 if (vl==V[0] if ind==0 else sl==U[0]) else -1
        _,ins=mobile(*raw,sign*int(ind==1),sign*int(ind==0))
        return b,t,ins
    raw=[sl,sh,vl,vh];raw[2*ind:2*ind+2]=[l,h]
    b,t=static(k,*raw,int(ind==0),int(ind==1))
    if k=='arc':return b,t,None
    sign=(1 if (vl==-3000 if ind==0 else sl==0) else -1)
    _,ins=static(k,*raw,sign*int(ind==1),sign*int(ind==0))
    return b,t,ins
def directed_vector(z):
    box=bank.integer_box(z)
    if box is None:return None,None
    lo,hi=map(lambda a:np.array(a,dtype=np.int64),box);mid=(lo+hi)//2;rad=max(0,int(sum(int(i)**2 for i in np.maximum(mid-lo,hi-mid))))
    return mid.tolist(),math.isqrt(rad)+int(math.isqrt(rad)**2<rad)
def entry(c,e,d,f,k,typ,lo,hi,inside=None,ei=Q):return [*c,e,*d,f,k,typ,lo,hi,*(inside or [0]*3),(Q if ei is None else ei),int(inside is not None)]
def main():
    edges=[]
    for name,U,V in [('wide',(-1350000,755000),(-50000,50000)),('narrow',(730000,806000),(-3000,3000))]:
        for v0 in V:edges.append((name,*U,v0,v0,0))
        for u in U:edges.append((name,u,u,*V,1))
    for name in ('plane','rounding','first'):
        for p in (-3000,3000):edges.append((name,0,1000000,p,p,0))
    for name in ('plane','rounding','first'):
        for u in (0,1000000):edges.append((name,u,u,-3000,3000,1))
    edges.append(('arc',0,1000000,0,0,0))
    rows=[];totals=[];emax=0;dmax=0
    for k,ed in enumerate(edges):
        lo,hi=ed[1+2*ed[-1]:3+2*ed[-1]];q=[(lo,hi)];n=0
        for x in (lo,hi):
            b,_,ins=material(ed,x,x);c,e=directed_vector(b)
            if e is None:raise ArithmeticError(('bad endpoint',ed,x))
            iv,ie=directed_vector(unit(ins)) if ins is not None and n2(ins).lower()>0 else (None,Q)
            rows.append(entry(c,e,[0]*3,Q,k,0,x,x,iv,ie))
        while q:
            lo,hi=q.pop();b,tan,ins=material(ed,lo,hi);c,e=directed_vector(b);d,f=None,None
            if tan is not None and n2(tan).lower()>0:d,f=directed_vector(unit(tan))
            iv,ie=directed_vector(unit(ins)) if ins is not None and n2(ins).lower()>0 else (None,Q)
            if e is not None and e<=18000 and (tan is None or f is not None and f<=300000):
                rows.append(entry(c,e,d or [0]*3, Q if f is None else f,k,int(f is not None),lo,hi,iv,ie))
                n+=1;emax=max(emax,e);dmax=max(dmax,0 if f is None else f);continue
            mid=(lo+hi)//2
            if hi-lo<=96:
                if c is None:raise ArithmeticError((ed,lo,hi))
                rows.append(entry(c,e,[0]*3,Q,k,0,lo,hi));n+=1;emax=max(emax,e);continue
            q.extend([(lo,mid),(mid,hi)])
        totals.append([ed,n]);print(ed,n,flush=True)
    out=Path('edge');out.mkdir(exist_ok=True)
    np.savetxt(out/'hard-edges.txt',np.array(rows,dtype=np.int64),fmt='%d')
    (out/'edge-geometry.json').write_text(json.dumps(dict(edges=totals,rows=len(rows),scale=Q,position_error=emax,normalized_tangent_error=dmax),indent=2))
if __name__=='__main__':main()

# Independent stored-cell decoder follows.
import sys
from pathlib import Path
def decode_columns(file):
    data=Path(file).read_bytes();N=195
    if len(data)!=N**3 or set(data)-{0,1,3}:raise ValueError('unexpected exact classifier mask')
    for name,bit,want in [('safe',2,1297196),('possible',1,1453517)]:
        output=Path('column-'+name+'.txt').open('w');actual=0
        for i in range(N):
            for j in range(N):
                start=(i*N+j)*N
                col=[z for z,val in enumerate(data[start:start+N]) if val&bit]
                if col:
                    actual+=len(col);output.write(f'{i} {j} {col[0]}\n')
                    if len(col)>1:output.write(f'{i} {j} {col[-1]}\n')
        output.close()
        if actual!=want:raise ValueError((name,actual,want))
if __name__=='__main__' and len(sys.argv)==2:decode_columns(sys.argv[1])
