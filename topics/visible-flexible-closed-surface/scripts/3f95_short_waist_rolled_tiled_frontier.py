"""Certify disjoint angular batches of the real remaining e7df curvature forest.

The only inherited global bounds are the input receipt's paid leaves. A local
subcall runs the original row evaluator on exactly the named disjoint subset.
Its artificial accounting origin is discarded. Exact local mass and child
count are reconstructed from the actual ranges before committing a batch.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import argparse
import gc
import hashlib
import importlib.util
import json
import tempfile
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


F=module('3f95_short_waist_rolled_tile_primitives')
P=F.P
G=P.G
ORIGINAL='43744ee022ca20f1c46c84e117ffc08c8966371c42fa3c6826dd43d70f31ae94'
assert G.sha(P.__file__)==ORIGINAL


def mass(rows,n):
    return sum(((Q(b)-Q(a))*sum(j-i for i,j in ranges)/n for _,a,b,ranges in rows),Q(0))


def child_cells(rows,ratio):
    return 2*ratio*sum(j-i for _,a,b,ranges in rows for i,j in ranges)


def part(rows,a,b):
    result=[]
    for kind,x,y,ranges in rows:
        kept=[[max(i,a),min(j,b)] for i,j in ranges if max(i,a)<min(j,b)]
        if kept:result.append([kind,x,y,kept])
    return result


def source_as(h,s):
    h['consumer']=h['signed_phase_source']=h['budget']['source']=h['identity']['sources'][1]=s


def atomwrite(path,obj):
    temp=path.with_suffix('.partial')
    temp.write_text(json.dumps(obj,separators=(',',':'))+'\n')
    temp.replace(path)


def inside(remaining,parents,ratio):
    allowed={}
    for kind,l,r,rr in parents:
        l,r=Q(l),Q(r)
        mid=(l+r)/2
        for a,b in ((l,mid),(mid,r)):
            key=(kind,a,b)
            assert key not in allowed
            allowed[key]=[(i*ratio,j*ratio) for i,j in rr]
    seen=set()
    for kind,a,b,rr in remaining:
        key=(kind,Q(a),Q(b))
        assert key in allowed and key not in seen
        seen.add(key)
        assert all(i<j and any(h<=i and j<=k for h,k in allowed[key]) for i,j in rr)
        assert all(rr[i][1]<=rr[i+1][0] for i in range(len(rr)-1))


def process(o):
    if o.block<1:raise ValueError('positive angular batch size required')
    own=G.sha(__file__)
    assert G.sha(o.prior)==o.expected
    old=json.loads(o.prior.read_text());oldang=int(old['ang'])
    oldsource=old['consumer']
    assert oldsource in (ORIGINAL,own)
    assert oldsource==old['identity']['sources'][1]==old['signed_phase_source']==old['budget']['source']
    if oldsource==own:assert old['tile_primitives']==G.sha(F.__file__)
    assert old['identity']['seed']==G.sha(o.seed)==P.E.expected
    assert old['identity']['archive']==G.sha(o.field)
    assert old['budget']['size_receipt']==G.sha(o.size) and old['budget']['reach']=='369/1000'
    assert old['identity']['arc']==o.arc and old['total_width']=='13/5' and not old['complete']
    with np.load(o.field,allow_pickle=False) as f:
        assert old['identity']['coeff']==hashlib.sha256(f['c'].tobytes()).hexdigest()
    rows=old['angular_frontier']
    assert Q(old['paid_width'])+mass(rows,oldang)==Q(13,5)
    ratio,rem=divmod(o.angles,oldang);assert ratio>=1 and rem==0 and o.angles%6==0
    used=np.zeros(oldang,dtype=bool)
    for _,_,_,rr in rows:
        for lo,hi in rr:
            assert 0<=lo<hi<=oldang
            used[lo:hi]=True
    ids=np.flatnonzero(used)
    size=max(1,o.block//ratio)
    chunks=[(int(ids[i]),int(ids[min(i+size,len(ids))-1])+1) for i in range(0,len(ids),size)]
    directory=o.out.with_name(o.out.name+'.parts')
    directory.mkdir(exist_ok=True)
    paid=np.array(old['paid'])
    accumulated=Q(0);unpaid=Q(0);cells=0
    collected=defaultdict(list)
    prefix=None
    for num,(lo,hi) in enumerate(chunks):
        fragment=part(rows,lo,hi)
        width=mass(fragment,oldang)
        expected=child_cells(fragment,ratio)
        stamp=dict(algorithm=own,primitives=G.sha(F.__file__),prior=o.expected,size=G.sha(o.size),
                   seed=old['identity']['seed'],field=old['identity']['archive'],angles=o.angles,
                   arc=o.arc,domain=[lo,hi],width=str(width),expected_cells=expected)
        receipt=directory/f'{lo}-{hi}.json'
        if receipt.exists():
            sub=json.loads(receipt.read_text())
        else:
            if prefix is None:prefix=F.Prefix(o.angles)
            p=module('3f95_short_waist_rolled_sparse_phase_cells')
            local_ids=np.concatenate([np.arange(ratio*i,ratio*(i+1)) for i in ids if lo<=i<hi])
            lookup=np.full(o.angles,-1,dtype=int);lookup[local_ids]=np.arange(len(local_ids))
            local=prefix.selected(local_ids)
            class Local(p.Indexed):
                def __init__(self,x):
                    super().__init__(x,lookup)
                    self.l,self.h=x.l,x.h
            def wrap(x):
                if isinstance(x,(list,tuple)):return [wrap(v) for v in x]
                local_interval=p.I(x.l,x.h)
                return Local(local_interval) if np.ndim(x.l) else local_interval
            angular=wrap(local)
            def tile(n):
                assert n==o.angles
                return angular
            p.E.analytic=tile
            with tempfile.TemporaryDirectory() as td:
                before=Path(td)/'subset.json';after=Path(td)/'returned.json'
                hist=json.loads(o.prior.read_text())
                source_as(hist,ORIGINAL)
                hist['angular_frontier']=fragment
                hist['paid_width']=str(Q(13,5)-width)
                atomwrite(before,hist)
                run=SimpleNamespace(seed=o.seed,field=o.field,size=o.size,prior=before,out=after,
                                    expected=G.sha(before),angles=o.angles,arc=o.arc)
                p.run(run)
                res=json.loads(after.read_text())
            rr=res['angular_frontier']
            assert Q(res['paid_width'])+mass(rr,o.angles)==Q(13,5)
            sub=dict(stamp=stamp,paid=res['paid'],remaining=rr,actual_cells=res['actual_cells'])
            inside(rr,fragment,ratio)
            assert sub['actual_cells']==expected
            atomwrite(receipt,sub)
            del p,angular,local
            gc.collect()
        assert sub['stamp']==stamp and sub['actual_cells']==expected
        rr=sub['remaining'];inside(rr,fragment,ratio)
        later=mass(rr,o.angles);assert 0<=later<=width
        cells+=expected;accumulated+=width;unpaid+=later
        bnd=np.asarray(sub['paid'])
        assert bnd.shape==(7,) and np.isfinite(bnd).all()
        paid=pcombine(paid,bnd)
        for k,a,b,rr1 in rr:collected[k,a,b].extend(rr1)
        print('angular batch',num+1,len(chunks),'actual cells',expected,'unpaid width',str(later),flush=True)
    assert cells==child_cells(rows,ratio) and accumulated==mass(rows,oldang)
    remaining=[]
    for (k,a,b),rr in sorted(collected.items()):
        rr.sort();joined=[]
        for i,j in rr:
            if joined and joined[-1][1]==i:joined[-1][1]=j
            else:
                assert not joined or joined[-1][1]<i
                joined.append([i,j])
        remaining.append([k,a,b,joined])
    assert mass(remaining,o.angles)==unpaid
    out=dict(old)
    out.update(parent_receipt=o.expected,parent_evaluator=oldsource,angular_frontier=remaining,
               paid=paid.tolist(),total_width='13/5',paid_width=str(Q(13,5)-unpaid),ang=o.angles,
               complete=not remaining,actual_cells=cells,angle_count=int(len(ids)*ratio),
               tile_primitives=G.sha(F.__file__),angular_batches=len(chunks))
    source_as(out,own)
    atomwrite(o.out,out)
    print('complete',out['complete'],'remaining rows',len(remaining),'mass',unpaid,'bounds',paid.tolist(),flush=True)


def pcombine(a,b):
    return P.V.combine(a,b)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('seed','field','size','prior','out'):p.add_argument(name,type=Path)
    p.add_argument('--expected',required=True);p.add_argument('--angles',required=True,type=int)
    p.add_argument('--arc',type=int,default=32768);p.add_argument('--block',type=int,default=768)
    args=p.parse_args();F.check();process(args)
