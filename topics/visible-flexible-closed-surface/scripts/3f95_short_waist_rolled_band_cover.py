"""Whole-domain geometry of literal Cartesian splines coupled to the certified rolled shoulder."""
import argparse
import bisect
import hashlib
import importlib.util
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj

U=module('3f95_strong_waist_rolled_transition_tube')
T=module('3f95_short_waist_child_tensor_bounds')
E=U.E;S=U.S;I=U.I;rat=U.rat
T.S=S;T.I=I;T.rat=rat;T.box=S.box
sha=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()


class NativeArc:
    def __init__(self,outer,n):
        self.nodes=sorted(set(Q(i,n) for i in range(n+1))|{S.d})
        ls=[];hs=[]
        for j in range(0,len(self.nodes)-1,1024):
            spans=list(zip(self.nodes[j:j+1024],self.nodes[j+1:j+1025]))
            for early in (True,False):
                selected=[(l,h) for l,h in spans if (h<=S.d)==early]
                if not selected:continue
                v=S.rows([S.box(l,h) for l,h in selected])
                p=S.physical(v,I(0),I(0),outer,early)
                step=S.rows([rat(h-l) for l,h in selected])
                z=step*(p[1].square()+p[4].square()).sqrt()
                ls.extend(z.l.ravel());hs.extend(z.h.ravel())
        assert len(ls)+1==len(self.nodes) and min(ls)>0
        err=rat(Q(2*len(ls),2**52))
        self.lo=S.D.down(np.r_[0,np.cumsum(ls)]*(1-err.h))
        self.hi=S.D.up(np.r_[0,np.cumsum(hs)]*(1+err.h))
        self.gap=rat(Q(28,25)-U.rb if outer else U.r0-1)
        self.length=2*(I(self.lo[-1],self.hi[-1])+self.gap)

    def primitive(self,l,h):
        i=bisect.bisect_right(self.nodes,l)-1;j=bisect.bisect_left(self.nodes,h)
        return I(self.lo[i],self.hi[j])


class Band(T.Coeff):
    def __init__(self,data,n,ks,arc):
        self.n=n;self.ks=ks;self.arc=arc;self.mult=3
        from math import comb
        nodes=[Q(j,5) for j in range(6)]
        inverse=T.inv_q([[comb(5,i)*v**i*(1-v)**(5-i) for i in range(6)] for v in nodes])
        self.bez=[];net=np.pad(data,((3,3),(0,0),(0,0)))
        for j in range(n):
            W=T.six_weights(j,inverse,n,3);base=j+(2 if 2*j>=n else 0)
            c=T.stack([sum(rat(w)*I(z) for w,z in zip(row,net[base:base+6],strict=True)) for row in W])
            c1=(c[1:]-c[:-1])*(5*n);c2=(c1[1:]-c1[:-1])*(4*n);c3=(c2[1:]-c2[:-1])*(3*n)
            self.bez.append(([c,c1,c2],[T.floorv(c1),T.floorv(c2),T.floorv(c3)]))

    def factors(self,kind,upper,sub,raw,outer):
        l,h=sub;v=S.box(l,h)
        if kind=='flat':
            r=1+rat(Q(3,25))*v
            if outer: q=(r-rat(U.rb))/self.arc.length;d=rat(Q(3,25))/self.arc.length
            else:q=(rat(U.r0)-r)/self.arc.length;d=-rat(Q(3,25))/self.arc.length
            dd=I(0)
        else:
            vel=(raw[1].square()+raw[4].square()).sqrt()
            q=(self.arc.gap+self.arc.primitive(l,h))/self.arc.length
            d=vel/self.arc.length;dd=(raw[1]*raw[2]+raw[4]*raw[5])/(vel*self.arc.length)
        if (outer and upper) or (not outer and not upper):q=1-q;d=-d;dd=-dd
        c,ds,ss=self.cell(I(float(q.l.item()),float(q.h.item())))
        return c[None,:,:],ds[None,:,:]*d,ss[None,:,:]*d.square()+ds[None,:,:]*dd


def angles(n,ks):
    _,_,_,delta,cu,su=E.analytic(n)
    j=np.arange(n);phase=[]
    for k in ks:
        half=k*(E.PI/n+I(E.sup(delta)))
        phase.append([E.unit(E.wide(E.trig(n,j,int(k),co,False),half)) for co in (True,False)])
    mats=[]
    for order in (0,1,2):
        cs=[];ss=[]
        for k,(c,s) in zip(ks,phase):
            c,s=((c,s),(-s,c),(-c,-s))[order]
            cs.append(c*int(k)**order);ss.append(s*int(k)**order)
        mats.append(T.stack([I(np.full(n,int(order==0)))]+cs+ss))
    return cu,su,mats


def main():
    p=argparse.ArgumentParser();p.add_argument('seed',type=Path);p.add_argument('field',type=Path)
    p.add_argument('--rad',type=int,default=512);p.add_argument('--angles',type=int,default=768)
    p.add_argument('--arc',type=int,default=65536);p.add_argument('--prior',type=Path);p.add_argument('--out',type=Path,required=True)
    o=p.parse_args()
    with np.load(o.field,allow_pickle=False) as f:
        c=f['c'];ks=f['ks'];n=int(f['spans'])
        assert str(f['physics'])==E.expected and str(f['target'])=='R395-original-angular-mean-and-original-inner-marks'
        assert str(f['radial'])=='clamped-two-bands' and int(f['equator_multiplicity'])==3
    assert np.array_equal(ks,np.arange(1,len(ks)+1)) and c.dtype==np.float64 and np.isfinite(c).all() and n%2==0
    data=c.reshape(2,n+1,1+2*len(ks),3)
    bands=[Band(z,n,ks,NativeArc(outer,o.arc)) for z,outer in zip(data,(True,False))]
    src=[sha(x.__file__) for x in (T,U,U.E,U.B,S)]+[sha(__file__)]
    identity=dict(seed=sha(o.seed),archive=sha(o.field),coeff=hashlib.sha256(c.tobytes()).hexdigest(),arc=o.arc,sources=src)
    prev=json.loads(o.prior.read_text()) if o.prior else None
    if prev:assert prev['identity']==identity and o.angles>=prev['ang']
    A=angles(o.angles,ks);current={}
    raw=U.radial_root;features=U.features;paid=np.array(prev['paid'] if prev else [1e20,1e20,0.,1e20,0.,1e20,1e20])
    got=np.array([1e20,1e20,0.,1e20,0.,1e20,1e20]);directions=np.array([1,1,-1,1,-1,1,1])
    def merge(old,val):return np.minimum(old*directions,val*directions)*directions
    def hooked(cells,kind,root,early):
        v,native=raw(cells,kind,root,early)
        assert len(cells)==1
        l,h=cells[0];current['skip']=kind=='flat' and l>=U.cut and h<=(U.rb-1)*Q(25,3)
        if current['skip']:return v,native
        outer=kind=='outer' or (kind=='flat' and l>=(U.rb-1)*Q(25,3))
        band=bands[int(not outer)]
        current['corr']=[]
        for upper in (True,False):
            f=band.factors(kind,upper,(l,h),native,outer)
            jets=T.jets(f,A)
            if not upper:
                jets=[(x,y,-z) for x,y,z in jets]
            current['corr'].append(jets)
        return v,native
    def probe(base,orientation):
        nonlocal paid,got
        vals=[]
        for corr in current['corr']:
            x=[U.add(a,b) for a,b in zip(base,corr)]
            feat=features(x,orientation);norm=float(np.max(S.norm2(x[0]).h))
            hxy=[I(np.minimum(a.l,b.l),np.maximum(a.h,b.h)) for a,b in zip(base[0],x[0])]
            rho=S.norm2(hxy[:2]).sqrt()
            avoid=(rho-rat(S.axis)).square()+hxy[2].square()
            val=np.array(feat+[norm,float(np.min(rho.l)),float(np.min(avoid.l))]);vals.append(val)
        v=merge(vals[0],vals[1]);got=merge(got,v)
        # The original kernel requires positive first margin, support>.370000000001, offset<2 and rho>.370000000001.
        # Additional constraints pay the diameter and degree-one homotopy to the original image.
        a=min(v[0],3.42249999-v[4],v[5]-.37,v[6])
        if a>0 and v[1]>.370000000001 and v[2]<1 and v[3]>.370000000001:paid=merge(paid,v)
        else:a=min(a,0.)
        return [a,v[1],v[2],v[3]]
    U.radial_root=hooked;U.features=probe
    row=U.run(o.seed,o.rad,o.angles,o.prior)
    # U.run divides each unpaid interval at its true rational midpoint on continuation.
    covered=Q(3)-(U.rb-U.r0)*Q(25,3)
    tested=(sum((Q(b)-Q(a) for _,a,b in prev['unresolved']),Q(0)) if prev else covered)
    unpaid=sum((Q(b)-Q(a) for _,a,b in row['unresolved']),Q(0))
    old_width=Q(prev['paid_width']) if prev else Q(0)
    assert old_width+tested==covered and 0<=unpaid<=tested
    seen=old_width+tested-unpaid
    row.update(identity=identity,paid=paid.tolist(),paid_width=str(seen),total_width=str(covered),
               all_rows_bounds=merge(paid,got).tolist(),complete=not row['unresolved'])
    o.out.write_text(json.dumps(row))
    print(json.dumps(dict(evaluated=row['radial_rows'],unresolved=len(row['unresolved']),paid_width=str(seen),all=row['all_rows_bounds'])),flush=True)


if __name__=='__main__':main()
