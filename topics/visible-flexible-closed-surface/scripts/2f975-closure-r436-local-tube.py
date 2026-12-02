"""Pay every altered B-spline support for the R436 axial repair using directed tube jets."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import numpy as np

p=Path(__file__).with_name('3f95_strong_waist_rich_revolution_tube.py')
spec=importlib.util.spec_from_file_location('tube',p);U=importlib.util.module_from_spec(spec);spec.loader.exec_module(U)
F,T,C,S,I=U.F,U.T,U.C,U.S,U.I
EXPECTED=['b4b01e5c84908174bdda341ad933756cb94ef089fbb832b723990fb7d492d1a8',
          'cae68c85847882f0be17c6d05a5a8a34d24d0a2d2c1cc94d51c85eccb17d7cc7']


def changed(path1,path2):
    if [F.sha(path1),F.sha(path2)]!=EXPECTED:raise ValueError('wrong R436 overlay archives')
    with np.load(path1,allow_pickle=False) as a,np.load(path2,allow_pickle=False) as b:
        for k in a.files:
            if k!='c' and not np.array_equal(a[k],b[k]):raise ValueError(('different representation',k))
        n=int(a['spans']);mu=int(a['equator_multiplicity']);size=2*len(a['ks'])+1
        old=a['c'].reshape(-1,size,3);new=b['c'].reshape(old.shape)
        delta=new-old
        if np.any(delta[:,1:,:]) or np.any(delta[:,0,:2]):raise ValueError('not purely axial')
        ii=np.flatnonzero(np.any(delta!=0,axis=(1,2)))+3
        knots=sorted([Q(0)]*5+[Q(i,n) for i in range(n+1)]+[Q(1)]*5+[Q(1,2)]*(mu-1))
        ranges=[]
        for i in ii:
            l,h=knots[i],knots[i+6]
            if ranges and ranges[-1][1]>=l:ranges[-1]=(ranges[-1][0],max(h,ranges[-1][1]))
            else:ranges.append((l,h))
        return ranges


def active(f,upper,flat,l,h,support):
    if flat and h<=f.v:return False
    w=C.rat(F.width);cap=C.rat(f.cap-F.r0)
    arc=C.box(l,h)*w if flat else f.corr.arc.at(l,h)+w
    q=(arc-cap)/(f.corr.arc.L-2*cap)
    if upper:q=1-q
    # Every changed row includes its closed support. A clipped q at 0 or
    # 1 contributes zero through order two because the padded rows vanish.
    return any(q.l<float(b)+1e-15 and q.h>float(a)-1e-15 for a,b in support)


def run(o):
    T.Arc=lru_cache(maxsize=1)(T.Arc)
    R=Q(o.radius);S.ceiling=1/R;S.tube=R
    support=changed(o.original,o.field)
    f=F.Family(o.native,o.reference,o.field,o.arc)
    edge=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,f.v,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    rows=[];identical=Q(0)
    for upper in (True,False):
        for flat in (True,False):
            for half in (0,1):
                for l,h in zip(edge,edge[1:]):
                    if active(f,upper,flat,l,h,support):rows.append((upper,flat,half,l,h))
                    else:identical+=h-l
    print(json.dumps(dict(stage='localized',support=[[str(x),str(y)] for x,y in support],identical=str(identical),rows=len(rows))),flush=True)
    best=[np.inf,np.inf,0.,np.inf,np.inf];paid=Q(0);root=S.F.Bound()
    ids=dict(native=F.sha(o.native),reference=F.sha(o.reference),original=F.sha(o.original),archive=F.sha(o.field),source=F.sha(__file__),rad=o.rad,arc=o.arc,radius=str(R),angles=o.angles)
    hist=[]
    if o.out.exists():
        rec=json.loads(o.out.read_text())
        if rec['identity']!=ids:raise ValueError('foreign checkpoint')
        hist=rec['history'];paid=Q(rec['changed_paid']);best=rec['best'];rows=[(a,b,c,Q(l),Q(h)) for a,b,c,l,h in rec['pending']]
    def save():
        if identical+paid+sum((h-l for _,_,_,l,h in rows),Q(0))!=8:raise ValueError('incomplete parameter partition')
        record=dict(identity=ids,unchanged=str(identical),changed_paid=str(paid),best=best,history=hist,whole=not rows,pending=[[a,b,c,str(l),str(h)] for a,b,c,l,h in rows])
        tmp=o.out.with_suffix('.tmp');tmp.write_text(json.dumps(record));tmp.replace(o.out)
    for n in o.angles[len(hist):]:
        if not rows:break
        new=[];start=len(rows)
        for half in (0,1):
            angular=[S.D.trig_table(n,k,cs)*((-1)**(half*k)) for k,cs in ((3,True),(3,False),(1,True),(1,False))]
            tabs=[T.angle_table(n,z.ks,half,0) for z in (f.orig,f.corr)]
            for upper,flat,hh,l,h in rows:
                if hh!=half:continue
                sub=[(l,h)];ph=C.parts(root,sub,upper,flat,h<=S.d)
                y=f.jet(sub,ph,upper,flat,*tabs)
                val=U.G.one(ph,-1 if upper else 1,angular,[I(0)]*3,y,y[0])
                v=[val[0],val[1],val[2],val[6],val[7]]
                if min(v[0],v[1]-float(R)-1e-10,2-v[2],v[3]-float(R)-1e-10,v[4]-.8625000001)>0:
                    best=[(max if i==2 else min)(a,b) for i,(a,b) in enumerate(zip(best,v))];paid+=h-l
                else:new.extend([(upper,flat,half,l,(l+h)/2),(upper,flat,half,(l+h)/2,h)])
        rows=new;hist.append(dict(angles=n,input_rows=start,left=len(rows),changed_paid=str(paid),best=best));save()
        print(json.dumps(hist[-1]),flush=True)
    save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('native','reference','original','field','out'):p.add_argument(k,type=Path)
    p.add_argument('--radius',default='.36945');p.add_argument('--rad',type=int,default=128);p.add_argument('--arc',type=int,default=4096)
    p.add_argument('--angles',nargs='+',type=int,default=[96,192,384,768,1536,3072]);run(p.parse_args())
