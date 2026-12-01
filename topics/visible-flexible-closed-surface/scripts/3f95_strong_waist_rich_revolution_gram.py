"""Correlated whole material Gram proof for a remapped compatible-shoulder position."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def load(name):
    sp=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    return m

X=load('3f95_strong_waist_rich_revolution_extrema')
D=X.C
# Bind all operations to the same interval class.
sp=importlib.util.spec_from_file_location('correlated',Path(__file__).with_name('3f95_short_waist_correlated_radial.py'))
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
T=C.T;S=C.S;I=C.I
D.T=T;D.S=S;D.I=I
X.horner=D.value
D.value=X.mean_value
sha=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()
r0=Q(51,50);width=Q(1,10)
def expand(v):return I(v.l[...,None],v.h[...,None])
def clip(x):
    return I(np.clip(x.l,0.,1.),np.clip(x.h,0.,1.))
def vdot_sum(x):
    hi=np.maximum(abs(x.l),abs(x.h))
    err=S.D.up(4*x.l.size*2.**-52*float(np.sum(hi))+1e-300)
    return I(S.D.down(float(np.sum(x.l))-err),S.D.up(float(np.sum(x.h))+err))

def radial_trace(ref,native,upper,v):
    e,g,p,cur=D.flat(ref,upper)
    x=C.rat(v);g0=D.value(g,x);gv=D.value(D.diff(g),x);gvv=D.value(D.diff(D.diff(g)),x)
    f=g0.sqrt();f1=gv/(2*f);f2=gvv/(2*f)-gv.square()/(4*S.powi(f,3))
    P=D.value(p,x);P1=D.value(D.diff(p),x)
    radical=(P/g0).sqrt()
    sign=1 if upper else -1
    z1=sign*x.square()*radical
    z2=sign*(2*x*radical+x.square()*(P1-P*gv/g0)/(2*g0*radical))
    count=8192
    edges=[v*i/count for i in range(count+1)]
    vs=S.rows([C.box(a,b) for a,b in zip(edges,edges[1:])])
    PP=D.value(p,vs);GG=D.value(g,vs)
    if PP.l.min()<=0:raise ValueError('no whole positive radical on the actual shoulder')
    z=sign*vdot_sum(vs.square()*(PP/GG).sqrt())*C.rat(v/count)
    ph=C.parts(None,[(v,v)],upper,True,False)
    a=native.params([(v,v)],ph,upper,True)
    m=len(native.ks);scale=C.rat(width)
    unit=np.zeros((2*m+1,3));unit[1,0]=unit[m+1,1]=1
    axis=np.zeros_like(unit);axis[0,2]=1
    harmonic=np.zeros_like(unit);harmonic[3,2]=1
    coeff=[]
    for i,(radius,height) in enumerate(zip((f-ph[0][0,0],f1-scale,f2),(z,z1,z2))):
        coeff.append((radius*I(unit)+height*I(axis)-C.rat(S.eps)*ph[9+i][0,0]*I(harmonic)-a[i][0])/
                     S.powi(scale,i))
    return coeff

def patch_weights(t,order,span):
    polys=([1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)])
    for j,poly in enumerate(polys):
        pp=[C.rat(Q(v)) for v in poly]
        for _ in range(order):pp=D.diff(pp)
        ratio=S.powi(span,j)/S.powi(span,order)
        yield D.value(pp,t)*ratio

class Family:
    def __init__(self,orig,ref,path,arc):
        self.orig=T.Coeff(orig,arc);self.ref=T.Coeff(ref,arc)
        self.corr=T.Coeff(path,arc) if path else None
        self.amp=None
        self.cap=Q(1.069);end=Q(1.17)
        if path:
            with np.load(path,allow_pickle=False) as z:
                obj=json.loads(str(z['identity']))
                if (obj['parent'],obj['reference'],obj['native_archive'],obj['reference_archive'],obj['height_signs'])!=(
                        self.orig.sha,self.ref.sha,sha(orig),sha(ref),[1,-1]):raise ValueError('physical parent mismatch')
                if str(z['remap'])!='(L*q-(cap-1.02))/(L-2*(cap-1.02))':raise ValueError('foreign support')
                self.cap=Q(float.fromhex(obj['cap_hex']));end=Q(float.fromhex(obj['outside_hex']))
                self.amp=str(z['physical'])
                if hashlib.sha256(json.dumps(obj,sort_keys=True).encode()).hexdigest()!=self.amp:raise ValueError('wrong parent digest')
        self.v=(self.cap-r0)/width;self.width=C.rat(end-self.cap)
        if not 0<self.v<1 or end<=S.R:raise ValueError('join in wrong chart')
        for x in (self.orig,self.ref,self.corr):
            if x:C.exact_at(x.arc)
        self.traces={upper:radial_trace(self.ref,self.orig,upper,self.v) for upper in (True,False)}
        with np.load(ref,allow_pickle=False) as z:
            m=len(self.ref.ks);a=z['c'].reshape(self.ref.n+self.ref.mult-2,2*m+1,3)
            if np.any(a[:,:m+1,1]!=0) or np.any(a[:,m+1:][:,:,[0,2]]!=0):raise ValueError('target parity')

    def correction(self,sub,ph,upper,flat):
        c=self.corr
        vs=S.rows([C.box(l,h) for l,h in sub]);dw=C.rat(width);from_rim=C.rat(self.cap-r0)
        if flat:
            arc=vs*dw;speed=dw;speedp=I(0)
        else:
            arc=expand(T.stack([c.arc.at(l,h) for l,h in sub]))+dw
            speed=(ph[1].square()+ph[4].square()).sqrt()
            speedp=(ph[1]*ph[2]+ph[4]*ph[5])/speed
        period=c.arc.L-2*from_rim
        q=(arc-from_rim)/period
        if upper:q=1-q
        q=clip(q)
        ds=(1-2*int(upper))*speed/period;dds=(1-2*int(upper))*speedp/period
        co=[c.cell(I(l,h)) for l,h in zip(q.l.ravel(),q.h.ravel())]
        q0,q1,q2=[T.stack(x) for x in zip(*co)]
        if ds.l.ndim:ds=expand(ds)
        if dds.l.ndim:dds=expand(dds)
        return [q0,q1*ds,q2*ds.square()+q1*dds]

    def jet(self,sub,ph,upper,flat,base_table,corr_table):
        co=self.orig.params(sub,ph,upper,flat)
        t=clip((ph[0]-C.rat(self.cap))/self.width)
        trace=self.traces[upper]
        v=[]
        for d in range(3):
            v.append(sum(expand(a)*b for a,b in zip(patch_weights(t,d,self.width),trace)))
        r1=expand(ph[1]);r2=expand(ph[2])
        params=[co[0]+v[0],co[1]+v[1]*r1,co[2]+v[2]*r1.square()+v[1]*r2]
        ans=T.jets(params,base_table)
        if self.corr:
            overlay=T.jets(self.correction(sub,ph,upper,flat),corr_table)
            ans=[[p+q for p,q in zip(a,b)] for a,b in zip(ans,overlay)]
        return ans

def main():
    p=argparse.ArgumentParser()
    for n in ('parent','reference','out'):p.add_argument(n,type=Path)
    p.add_argument('--field',type=Path)
    p.add_argument('--goal',type=float,default=.0004);p.add_argument('--rad',type=int,default=256)
    p.add_argument('--angles',type=int,nargs='+',default=[512,768,1024,1536,2048])
    p.add_argument('--arc',type=int,default=32768)
    o=p.parse_args();f=Family(o.parent,o.reference,o.field,o.arc)
    ed=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,f.v,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    pending=[(a,b,l,h) for a in (True,False) for b in (True,False) for l,h in zip(ed,ed[1:]) if not b or l>=f.v]
    paid=2*f.v
    peak=lower=0.;hist=[];root=S.F.Bound()
    deg=2*max(4,len(f.orig.ks),len(f.ref.ks),len(f.corr.ks) if f.corr else 0)
    for lev,n in enumerate(o.angles):
        factor=1-(S.D.PI*deg/n).square()/2
        if factor.l<=0:raise ValueError('invalid angular norming')
        tb=C.table(n,f.orig.ks);tc=C.table(n,f.corr.ks) if f.corr else None;tr=C.table(n,f.ref.ks)
        cn,sn=C.trig(n,3,True),C.trig(n,3,False)
        missed=[];greatest=0.;total=len(pending)
        for upper in (True,False):
            for flat in (True,False):
                for early in (True,False):
                    rows=[(l,h) for a,b,l,h in pending if (a,b)==(upper,flat) and ((h<=S.d)==early)]
                    for i in range(0,len(rows),6):
                        sub=rows[i:i+6];mid=[((a+b)/2,(a+b)/2) for a,b in sub];vals=[]
                        for deriv,seq in enumerate((mid,sub)):
                            ph=C.parts(root,seq,upper,flat,early);jets=f.jet(seq,ph,upper,flat,tb,tc)
                            ref=T.jets(f.ref.params(seq,ph,upper,flat),tr)
                            vals.append(C.sheet(ph,cn,sn,jets,ref,der=deriv==1))
                        (cen,e0,g0),(diff,e,g)=vals
                        lower=max(lower,C.raylow(cen[0]/e0,cen[1]/(e0*g0).sqrt(),cen[2]/g0))
                        width=S.rows([C.rat((b-a)/2) for a,b in sub]);dx=I(-width.h,width.h)
                        a,b,c=[x+dx*y for x,y in zip(cen,diff)]
                        a=a/e;b=b/(e*g).sqrt();c=c/g
                        norm=((a+c).square().sqrt()+((a-c).square()+4*b.square()).sqrt())/(2*factor)
                        for ub,(l,h) in zip(np.max(norm.h,axis=1),sub):
                            if not np.isfinite(ub):raise ArithmeticError('nonfinite enclosure')
                            greatest=max(greatest,float(ub))
                            if ub<=o.goal:paid+=h-l;peak=max(peak,float(ub))
                            else:missed.append((upper,flat,l,h))
        if paid+sum((h-l for _,_,l,h in missed),Q(0))!=4:raise ArithmeticError('coverage gap')
        hist.append(dict(angles=n,rows=total,unpaid=len(missed),upper=max(peak,greatest),lower=lower,paid=str(paid)))
        print(json.dumps(hist[-1]),flush=True)
        pending=[(a,b,x,y) for a,b,l,h in missed for x,y in ((l,(l+h)/2),((l+h)/2,h))]
        if not missed or lower>o.goal:break
    result=dict(parent=sha(o.parent),metric=f.ref.sha,reference_archive=sha(o.reference),
        corrected_archive=sha(o.field) if o.field else None,physical=f.amp,whole=not pending,history=hist,
        upper=hist[-1]['upper'],lower=lower)
    o.out.write_text(json.dumps(result));print(json.dumps(result),flush=True)

if __name__=='__main__':main()
