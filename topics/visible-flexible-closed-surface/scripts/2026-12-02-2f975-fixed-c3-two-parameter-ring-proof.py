"""Directed two-parameter enclosure of the C3 space-time field on the two curved v=1/40 circles."""
import argparse
from fractions import Fraction as Q
import importlib
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

M=importlib.import_module('2026-12-02-2f975-fixed-c3-two-angular-phases')
K=importlib.import_module('2026-12-02-2f975-fixed-r436-curved-circle-proof')
C,T,S,I=K.C,K.T,K.S,K.I
ratio=C.rat

def wide(x):
    return I(-x.h,x.h)

def trig(p,n,k,cos):
    # Centre is 2*pi*p/n. Half-width is pi/n for the adjacent subcells
    # used here only when explicitly supplied by trigbox.
    idx=(4*p*k+(n if cos else 0))%(4*n)
    a=idx%(2*n);a=np.minimum(a,2*n-a)
    return S.D.small_trig(I(a)*S.D.PI/(2*n))*I(np.where(idx<=2*n,1.,-1.))

def trigbox(p,n,k,cos):
    # Consecutive midpoints have p spaced by two, so the half-cell is 2*pi/n.
    return trig(p,n,k,cos)+wide((2*abs(k))*S.D.PI/n)

def table(p,n,ks,odd=False):
    c=trigbox(p,n,1,True);s=trigbox(p,n,1,False)
    pairs=[(trigbox(p,n,int(k),True),trigbox(p,n,int(k),False)) for k in ks]
    ph=[]
    for a in range(3):
        cc=[];ss=[]
        for k,(ci,si) in zip(ks,pairs,strict=True):
            ci,si=((ci,si),(-si,ci),(-ci,-si),(si,-ci))[a+int(odd)]
            cc.append(ci*int(k)**a);ss.append(si*int(k)**a)
        ph.append(T.stack([I(np.full(len(p),int(a==0 and not odd)))]+cc+ss))
    return c[None,:],s[None,:],ph

def clamp(x,lo=0,hi=1):
    return I(np.clip(x.l,lo,hi),np.clip(x.h,lo,hi))

def power(t,n):
    if n==0:return I(1)
    if n==1:return t
    a=power(t,n//2).square()
    return a*t if n%2 else a

class Jet:
    def __init__(self,c):self.c=c
    def __add__(self,y):
        if not isinstance(y,Jet):return Jet((self.c[0]+y,*self.c[1:]))
        return Jet(tuple(a+b for a,b in zip(self.c,y.c,strict=True)))
    __radd__=__add__
    def __neg__(self):return Jet(tuple(-t for t in self.c))
    def __sub__(self,y):return self+(-y)
    def __mul__(self,y):
        if not isinstance(y,Jet):return Jet(tuple(z*y for z in self.c))
        a,r,u,b,m,d=self.c;c,s,v,e,n,f=y.c
        return Jet((a*c,r*c+a*s,u*c+a*v,b*c+2*r*s+a*e,m*c+r*v+u*s+a*n,d*c+2*u*v+a*f))
    __rmul__=__mul__
    def apply(self,v,a,b):
        _,r,u,d,e,f=self.c
        return Jet((v,r*a,u*a,d*a+r.square()*b,e*a+r*u*b,f*a+u.square()*b))
    def sqrt(self):
        v=self.c[0].sqrt();return self.apply(v,I(1)/(2*v),I(-1)/(4*v.square()*v))
    def step(self,a,b):
        t=clamp((self.c[0]-a)/(b-a));u=1-t
        val=clamp(power(t,3)*(10+t*(-15+6*t)))
        return self.apply(val,30*t.square()*u.square()/(b-a),60*t*u*(1-2*t)/(b-a).square())

def trigsmall(x):
    if max(float(np.max(abs(x.l))),float(np.max(abs(x.h))))>.01:raise ArithmeticError('small-angle enclosure')
    q=x.square()
    si=x*(1+q*(-ratio(Q(1,6))+q*(ratio(Q(1,120))-q*ratio(Q(1,5040)))))
    cm=q*(-ratio(Q(1,2))+q*(ratio(Q(1,24))+q*(-ratio(Q(1,720))+q*ratio(Q(1,40320)))))
    e=wide(ratio(Q(1,10**21)))
    return si+e,cm+e

def prim(t,th):
    q=th.square();co=I(0);si=I(0)
    for n in range(3,0,-1):co=(co+ratio(Q((-1)**n,math.factorial(2*n)*(6*n+1))))*q
    for n in range(3,-1,-1):si=si*q+ratio(Q((-1)**n,math.factorial(2*n+1)*(6*n+4)))
    e=wide(ratio(Q(1,10**20)))
    return t*(co+e),t*th*(si+e)

def warp(base,cw,sw,ch,sh,k):
    # Each input world derivative is expressed in the same cylindrical
    # orthonormal frame at u=w+h. Its entries already include frame derivatives.
    x,y,z=(Jet(tuple(q[i] for q in base)) for i in range(3))
    dest=[x,y,z];cu=cw*ch-sw*sh;su=sw*ch+cw*sh
    rho=(x*x+y*y).sqrt()
    rg=1+(-rho.step(ratio(Q(11,10)),ratio(Q(13,10))))
    hh=ratio(Q(S.c)*Q(S.fz))
    for side in (1,-1):
        d=z-side*hh
        gate=rg*d.step(ratio(Q(-4,25)),ratio(Q(-2,25)))*(1+(-d.step(ratio(Q(2,25)),ratio(Q(4,25)))))
        if all(np.all(z0.l==0) and np.all(z0.h==0) for z0 in gate.c):continue
        for i in range(3):
            ca=(I(1),ratio(Q(-1,2)),ratio(Q(-1,2)))[i];sa=(I(0),I(3).sqrt()/2,-I(3).sqrt()/2)[i]
            ex=cu*ca+su*sa;ey=cu*sa-su*ca
            a=x*ex+y*ey-ratio(Q(51,100))
            t=I(np.maximum(0.,a.c[0].l),np.maximum(0.,a.c[0].h))
            kk=side*k;th=kk*power(t,3);tp=3*kk*t.square();tpp=6*kk*t
            si,cm=trigsmall(th);co=1+cm
            sin_j=a.apply(si,co*tp,-si*tp.square()+co*tpp)
            cm_j=a.apply(cm,-si*tp,-co*tp.square()-si*tpp)
            aa,bb=prim(t,th)
            dx=gate*(a.apply(aa,cm,-si*tp)-d*sin_j)
            dz=gate*(a.apply(bb,si,co*tp)+d*cm_j)
            dest[0]=dest[0]+dx*ex;dest[1]=dest[1]+dx*ey;dest[2]=dest[2]+dz
    return [tuple(v.c[i] for v in dest) for i in range(6)]

class Circle:
    def __init__(self,f,native,reference,overlay,arc,temp):
        self.f=f;self.ar=T.Arc(arc);self.parts=[]
        bare=T.Coeff
        try:
            T.Coeff=lambda p,count:K.Local(p,self.ar)
            a=K.F.Family(native,reference,overlay,arc)
        finally:T.Coeff=bare
        self.r436=a
        ss=f.s;phy=f.phy;n=phy.n
        for hblock in np.split(f.c,2,axis=1):
            for j,c in enumerate((hblock[:,:n],np.column_stack((np.zeros(len(hblock)),hblock[:,n:])))):
                full=np.zeros((ss.nr,n));full[f.ix]=c
                path=temp/f'part-{len(self.parts)}.npz'
                np.savez(path,c=phy.pack(full),ks=ss.ks,spans=ss.spans,equator_multiplicity=3,eps=f.m.eps,roots=f.m.bs)
                self.parts.append(K.Local(path,self.ar))
        self.root=S.F.Bound();self.sub=[(Q(1,40),Q(1,40))]
    def prep(self,upper):
        ph=C.parts(self.root,self.sub,upper,False,Q(1,40)<S.d)
        pars=[p.params(self.sub,ph,upper,False) for p in self.parts]
        return ph,pars
    def row(self,upper,prep,idx,n):
        ph,pars=prep
        p=2*idx+1;den=6*n
        tb=table(p,den,self.r436.orig.ks);tc=table(p,den,self.r436.corr.ks)
        cor=self.r436.jet(self.sub,ph,upper,False,tb,tc)
        cs=trigbox(p,den,3,True)[None,:];sn=trigbox(p,den,3,False)[None,:]
        V,U,A,Mm,Dd=K.jets(ph,cor,cs,sn)
        r,rv,rvv,z,zv,zvv,B,Bv,Bvv,H,Hv,Hvv=ph
        e=ratio(S.eps)
        pos=[a+b for a,b in zip((r-3*e*B*cs,e*B*sn,z+e*H*cs),cor[0],strict=True)]
        base=(pos,V,U,A,Mm,Dd)
        ta=table(p,den,self.f.s.ks);to=table(p,den,self.f.s.ks,True)
        mods=[T.jets(pa,to if i%2 else ta) for i,pa in enumerate(pars)]
        aa=[[x+y for x,y in zip(a,b,strict=True)] for a,b in zip(mods[0],mods[1],strict=True)]
        bb=[[x+y for x,y in zip(a,b,strict=True)] for a,b in zip(mods[2],mods[3],strict=True)]
        return base,aa,bb,tb[0],tb[1]
    def check(self,upper,rows,phases,nh):
        base,a,b,cw,sw=rows
        mid=2*phases+1;den=12*nh
        ch=trigbox(mid,den,1,True)[:,None];sh=trigbox(mid,den,1,False)[:,None]
        tt=trigbox(mid,den,3,True)[:,None]
        y=warp(base,cw,sw,ch,sh,ratio(Q(self.f.base.k)))
        out=[[u+v+tt*t for u,v,t in zip(g,aa,bb,strict=True)] for g,aa,bb in zip(y,a,b,strict=True)]
        _,V,U,A,Mm,Dd=out
        N=tuple((1 if upper else -1)*v for v in S.cross(V,U))
        L,B,H=(S.dot(N,k) for k in (A,Mm,Dd))
        det=L*H-B.square()
        return L.h,H.h,det.l

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for a in ('native','reference','overlay','field','out'):p.add_argument(a,type=Path)
    p.add_argument('--arc',type=int,default=8192);p.add_argument('--body',type=int,default=768)
    p.add_argument('--time',type=int,default=24);p.add_argument('--depth',type=int,default=5)
    o=p.parse_args();f=M.load(o.native,o.reference,o.overlay,o.field)
    record=dict(field=f.physical,metric=f.metric_id,archive=M.S.sha(o.field),source=M.S.sha(__file__),
                arc=o.arc,body=o.body,time=o.time,history=[])
    with TemporaryDirectory() as td:
        e=Circle(f,o.native,o.reference,o.overlay,o.arc,Path(td))
        for upper in (False,True):
            setup=e.prep(upper);n=o.body;h=o.time
            pending={i:list(range(h)) for i in range(n)}
            paid=Q(0);bounds=[-math.inf,-math.inf,math.inf]
            for depth in range(o.depth+1):
                left={};fail=0
                # Group rows of equal time index pattern; initial and fine
                # rectangles share radial coefficients and the same phase box.
                groups={}
                for i,t in pending.items():groups.setdefault(tuple(t),[]).append(i)
                for ts,indices in groups.items():
                    for k in range(0,len(indices),96):
                        w=np.array(indices[k:k+96]);rows=e.row(upper,setup,w,n)
                        for m in range(0,len(ts),32):
                            t=np.array(ts[m:m+32]);l,z,d=e.check(upper,rows,t,h)
                            good=(l<0)&(z<0)&(d>0)
                            if good.any():
                                paid+=Q(int(good.sum()),n*h)
                                bounds=[max(bounds[0],float(l[good].max())),max(bounds[1],float(z[good].max())),
                                        min(bounds[2],float(d[good].min()))]
                            for it,iw in np.argwhere(~good):
                                fail+=1
                                for nx in (2*w[iw],2*w[iw]+1):left.setdefault(int(nx),[]).extend([2*t[it],2*t[it]+1])
                if paid+Q(fail,n*h)!=1:raise ArithmeticError('coverage accounting')
                rec=dict(chart=0 if upper else 5,depth=depth,unpaid=fail,paid=str(paid),
                         bounds=[v if np.isfinite(v) else None for v in bounds])
                print(json.dumps(rec),flush=True);record['history'].append(rec)
                o.out.write_text(json.dumps(record))
                if not fail:break
                pending=left;n*=2;h*=2
if __name__=='__main__':main()
