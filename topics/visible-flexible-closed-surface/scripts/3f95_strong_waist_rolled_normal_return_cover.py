"""Directed six-jet cover for both physical curved returns of the normal-marked 93a waist."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import numpy as np
import importlib.util

def mod(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

G=mod('3f95_short_waist_rolled_geometry_frontier')
D=mod('3f95_strong_waist_rolled_material_inverse_bounds')
B,U,I,S,E,T,rat=G.G,G.U,G.I,G.S,G.E,G.T,G.rat
D.E=E;D.I=I;D.rat=rat
RATES=(Q(1,5),Q(1,2),Q(2))
W=[np.prod([(-1-h)/(k-h) for h in RATES if h!=k]) for k in RATES]
assert [sum(w*k**j for k,w in zip(RATES,W)) for j in range(3)]==[1,-1,1]
def add(a,b):return [U.add(x,y) for x,y in zip(a,b)]
def dif(a,b):return [[x-y for x,y in zip(v,w)] for v,w in zip(a,b)]
def scaled(c,jets):return [U.scales(c,row) for row in jets]
def compose(J,d,dd):
    p,v,w,a,b,c=J
    return [p,U.scales(d,v),w,U.add(U.scales(d.square(),a),U.scales(dd,v)),U.scales(d,b),c]
def tube_test(z):
    return ((z[:,0]>0)&(z[:,1]>.370000000002)&(z[:,2]<1)&(z[:,3]>.370000000002)&(z[:,4]<3.42249999)&(z[:,5]>.370000000002)&(z[:,6]>0))

class Cover:
    def __init__(self,seed,child,n,grid,arc):
        assert B.sha(seed)==E.expected and B.sha(child)=='9f09643cfa49631c23047149661c6581c37d0348bf437d43de031588aeb78d64'
        with np.load(child,allow_pickle=False) as f:
            s=int(f['spans']);ks=f['ks'];c=f['c']
        assert __import__('hashlib').sha256(c.tobytes()).hexdigest()=='93a22f7f141d9c1fcb7696cab2dc2bae150d9bdcdaeccb07a290525c56974d45'
        self.band=B.Band(c.reshape(2,s+1,1+2*len(ks),3)[1],s,ks,B.NativeArc(False,arc))
        self.develop=D.Developed(grid)
        self.edge,_,self.ct,self.st=E.read_edges(seed,n)
        self.A=B.angles(n,ks)
        _,_,_,delta,*_=E.analytic(n)
        j=np.arange(n)
        self.theta=I((2*E.PI*I(j)/n).l,(2*E.PI*I(j+1)/n).h)-delta
        self.root=S.F.Bound()
    def edge_jets(self,r,ids):
        d=(r-rat(U.r0))*rat(1/(U.inside-U.r0))
        h=U.hermite(d,U.inside-U.r0)
        return [[sum((h[i][m]*self.edge[m][j][k][ids] for m in range(3)),I(0)) for k in range(3)] for i,j in U.ords]
    def rows(self,a,b,ids):
        v,nat=U.radial_root([(a,b)],'inner',self.root,b<=S.d)
        R,rv,rr=nat[:3];zero=I(0)
        phi=(self.A[0][ids],self.A[1][ids],[q[:,ids] for q in self.A[2]])
        coeff=U.B.coeff('inner',v,nat,(False,False))
        bare=U.B.physical(coeff,self.ct[ids],self.st[ids])
        old=add(bare,compose(self.edge_jets(R,ids),rv,rr))
        out=[]
        def field(params,upper):
            z=T.jets(params,phi)
            return z if upper else [(x,y,-h) for x,y,h in z]
        for upper in (True,False):
            x=add(old,field(self.band.factors('inner',upper,(a,b),nat,False),upper))
            out.append((x,x))
        for k,w in zip(RATES,W):
            rf=1+rat(k)*(1-R);r0=rat(U.r0)
            if rf.l.item()>r0.h:continue
            r=I(max(rf.l.item(),1),min(rf.h.item(),r0.h))
            assert r.l<=r.h
            developed=self.develop.jets(r,self.theta[ids])
            dif0=dif(developed,self.edge_jets(r,ids))
            q=(r0-r)/self.band.arc.length
            for j,up in enumerate((True,False)):
                qp=I(-1)/self.band.arc.length
                if not up:qj=1-q;dq=-qp
                else:qj=q;dq=qp
                ca,ds,ss=self.band.cell(qj)
                flat=field((ca[None,:,:],ds[None,:,:]*dq,ss[None,:,:]*dq.square()),up)
                correction=dif(dif0,flat)
                if rf.h.item()>r0.l:
                    correction=[[I(np.minimum(z.l,0),np.maximum(z.h,0)) for z in row] for row in correction]
                x,base=out[j]
                out[j]=(add(x,scaled(rat(w),compose(correction,-rat(k)*rv,-rat(k)*rr))),base)
        bounds=None;gm=None
        ge=nat[1].square()+nat[4].square();gg=nat[0].square()
        norm=lambda z:I(np.maximum(abs(z.l),abs(z.h)))
        for x,base in out:
            cur=G.values(x,base,-1);bounds=cur if bounds is None else G.combine(bounds,cur)
            V,Qx=x[1:3];e=S.norm2(V)/ge-1;g=S.norm2(Qx)/gg-1;f=S.dot(V,Qx)/(ge*gg).sqrt()
            eps=((norm(e+g)+((e-g).square()+4*f.square()).sqrt())/2).h.ravel()
            gm=eps if gm is None else np.maximum(gm,eps)
        return bounds,gm

def run(o):
    parent=json.loads(o.prior.read_text()) if o.prior else None
    physics=dict(seed=B.sha(o.seed),field=B.sha(o.field),rates=list(map(str,RATES)),source=B.sha(__file__),inverse=B.sha(D.__file__))
    n=o.angles;assert n%6==0 and o.grid%6==0
    if parent:
        assert parent['physics']==physics and n%parent['n']==0
        k=n//parent['n']
        rows=[(l,h,[(i*k,j*k) for i,j in ix]) for a,b,ix in parent['pending'] for l,h in [(Q(a),(Q(a)+Q(b))/2),((Q(a)+Q(b))/2,Q(b))]]
    else:
        cut=sorted({Q(i,10*o.radial) for i in range(o.radial+1)}|{S.d})
        rows=[(a,b,[(0,n)]) for a,b in zip(cut,cut[1:])]
    out=Cover(o.seed,o.field,n,o.grid,o.arc);bad=[];count=0;total=Q(0);unpaid=Q(0)
    paid=np.array(parent['bounds'] if parent else [1e10,1e10,0.,1e10,0.,1e10,1e10]);peak=parent['upper'] if parent else 0.
    worst=None;all_upper=0.
    for a,b,ix in rows:
        assert 0<=a<b<=Q(1,10)
        ids=np.concatenate([np.arange(i,j) for i,j in ix])
        z,m=out.rows(a,b,ids);got=np.min(z*G.signs,axis=0)*G.signs
        worst=got if worst is None else G.combine(worst,got);all_upper=max(all_upper,m.max())
        ok=tube_test(z)&(m<.00508)
        if ok.any():paid=G.combine(paid,np.min(z[ok]*G.signs,axis=0)*G.signs);peak=max(peak,float(m[ok].max()))
        missing=G.ranges(~ok,ids);total+=(b-a)*len(ids)/n;count+=len(ids)
        if missing:
            unpaid+=(b-a)*sum(j-i for i,j in missing)/n
            bad.append([str(a),str(b),missing])
    oldpaid=Q(parent['paid_width']) if parent else Q(0)
    assert total+oldpaid==Q(1,10)
    receipt=dict(physics=physics,previous=B.sha(o.prior) if parent else '',n=n,grid=o.grid,arc=o.arc,rows=len(rows),cells=count,
        bounds=paid.tolist(),upper=peak,paid_width=str(Q(1,10)-unpaid),pending=bad,complete=not bad)
    o.out.write_text(json.dumps(receipt)+'\n')
    print(json.dumps({**receipt,'pending':len(bad),'unpaid':str(unpaid),'attempt_geometry':worst.tolist(),'attempt_gram':all_upper}),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('seed','field','out'):p.add_argument(key,type=Path)
    for key,value in [('radial',80),('angles',384),('grid',6144),('arc',65536)]:p.add_argument('--'+key,type=int,default=value)
    p.add_argument('--prior',type=Path)
    run(p.parse_args())
