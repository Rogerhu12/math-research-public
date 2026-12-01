"""Complete the exact remaining radial rows of a bound rotational tube, in angular tiles."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('tube',Path(__file__).with_name('3f95_strong_waist_rich_revolution_tube.py'))
U=importlib.util.module_from_spec(sp);sp.loader.exec_module(U)
F,C,T,S,I=U.F,U.C,U.T,U.S,U.I
minima={0,1,4,6,7}


def reduce(bounds,row):
    return [(min if i in minima else max)(x,y) for i,(x,y) in enumerate(zip(bounds,row,strict=True))]


def gates(a):
    return min(a[0],a[4])>0 and a[1]>.37000000001 and a[2]<2 and a[3]<3.4224999999 and a[6]>.37000000001 and a[7]>.86250000001


def tables(n,half,i,j,ks_list):
    u=np.arange(i,j,dtype=np.int64)
    cache={}
    def trig(k,cos):
        if (k,cos) not in cache:
            q=((2*u+1)*int(k)+(n if cos else 0))%(4*n)
            z=q%(2*n);z=np.minimum(z,2*n-z)
            y=S.D.small_trig(I(z)*S.D.PI/(2*n))*I(np.where(q<=2*n,1.,-1.))
            rad=(S.D.PI*int(k)/(2*n)).h
            cache[k,cos]=((y+I(-rad,rad))*((-1)**(int(k)*half)))[None,:]
        return cache[k,cos]
    def tab(ks,phase):
        def shifted(k):
            c,s=trig(k,True),trig(k,False)
            z=(phase*k)%6
            sn3=I(3).sqrt()/2
            a=[I(1),C.rat(Q(1,2)),C.rat(Q(-1,2)),I(-1),C.rat(Q(-1,2)),C.rat(Q(1,2))][z]
            b=[I(0),sn3,sn3,I(0),-sn3,-sn3][z]
            return c*a+s*b,s*a-c*b
        xy=[shifted(int(k)) for k in ks]
        blocks=[]
        for d in range(3):
            c0=[];s0=[]
            for k,(c,s) in zip(ks,xy,strict=True):
                a,b=((c,s),(-s,c),(-c,-s))[d]
                c0.append(a[0]*int(k)**d);s0.append(b[0]*int(k)**d)
            blocks.append(T.stack([I(np.full(j-i,int(d==0)))]+c0+s0))
        return (*shifted(1),blocks)
    return [trig(k,c) for k,c in ((3,True),(3,False),(1,True),(1,False))],[tab(ks,h) for h in (0,1) for ks in ks_list]


def main():
    p=argparse.ArgumentParser()
    for arg in ('native','reference','field','checkpoint','report'):p.add_argument(arg,type=Path)
    p.add_argument('--angles',type=int,nargs='+',default=[3072,4096,6144])
    p.add_argument('--tile',type=int,default=256)
    o=p.parse_args();data=json.loads(o.checkpoint.read_text());ids=data['identity']
    if [ids[k] for k in ('native','reference','archive','source')]!=[F.sha(x) for x in (o.native,o.reference,o.field,U.__file__)]:
        raise ValueError('foreign precursor forest')
    from functools import lru_cache
    T.Arc=lru_cache(maxsize=1)(T.Arc)
    f=F.Family(o.native,o.reference,o.field,ids['arc'])
    root=S.F.Bound();base=C.rat(S.R+S.a)+C.box(S.F.lo,S.F.hi)
    _,av=root.enclose(Q(1),Q(1));waist=base+3*C.rat(S.eps*S.c*S.p*S.fz)*C.box(*av)
    point=[I(0),I(0),I(0)]
    for tensor in (f.orig,f.corr):
        coeff=tensor.cell(I(.5))[0]
        for a in range(3):point[a]+=sum(coeff[k,a] for k in range(len(tensor.ks)+1))
    point[0]+=waist;point_r=S.norm2(point[:2]).sqrt();gap=float((point_r-C.rat(F.r0)).l)
    if gap<=0:raise ValueError('static witness')
    best=data['best'];hist=data['history'];paid=Q(data['paid'])
    rows=[(a,b,c,Q(l),Q(h)) for a,b,c,l,h in data['pending']]
    neutral=[np.inf,np.inf,0.,0.,np.inf,0.,np.inf,np.inf]
    for n in o.angles:
        if not rows:break
        if paid+sum((h-l for _,_,_,l,h in rows),Q(0))!=8:raise ValueError('radial coverage')
        if any(flat and l<f.v for _,flat,_,l,_ in rows):raise ValueError('exact revolution rows already required in precursor')
        stats=[neutral[:] for _ in rows]
        for half in (0,1):
            local=[(i,a,b,l,h) for i,(a,b,c,l,h) in enumerate(rows) if c==half]
            for i in range(0,n,o.tile):
                angular,tabs=tables(n,half,i,min(i+o.tile,n),[f.orig.ks,f.corr.ks])
                for idx,upper,flat,l,h in local:
                    sub=[(l,h)]
                    ph=C.parts(root,sub,upper,flat,h<=S.d)
                    true=f.jet(sub,ph,upper,flat,tabs[0],tabs[1])
                    opposite=f.jet(sub,ph,upper,flat,tabs[2],tabs[3])[0]
                    val=U.G.one(ph,-1 if upper else 1,angular,point,true,opposite)
                    stats[idx]=reduce(stats[idx],val)
        left=[]
        for row,val in zip(rows,stats,strict=True):
            up,flat,half,l,h=row
            if gates(val):paid+=h-l;best=reduce(best,val)
            else:left.append(row)
        hist.append(dict(angles=n,rows=len(rows),unpaid=len(left),paid=str(paid),bounds=best[:],tile=o.tile))
        print(json.dumps(hist[-1]),flush=True)
        rows=[(a,b,c,x,y) for a,b,c,l,h in left for x,y in ((l,(l+h)/2),((l+h)/2,h))]
    if paid+sum((h-l for _,_,_,l,h in rows),Q(0))!=8:raise ValueError('final rational coverage')
    result=dict(parent=F.sha(o.native),metric=f.ref.sha,field=f.corr.sha,archive=F.sha(o.field),
                base=f.amp,whole=not rows,static_gap=gap,history=hist,radius='.370',squared_diameter_limit='13.69',
                precursor=F.sha(o.checkpoint),tiling_source=F.sha(__file__),arc=ids['arc'],rad=ids['rad'])
    o.report.write_text(json.dumps(result));print(json.dumps(result),flush=True)


if __name__=='__main__':main()
