"""Continue the exact saved time/angle cells of both normalized parallel surfaces."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import json
import sys

import numpy as np
from flint import arb,ctx
import r940_cover_every_physical_time_and_all_spherical_angles_of_the_four_fold_repair_sphere_by_parallel_matrix_tests as prior


def ranges(ids):
    if not len(ids):
        return []
    splits=np.r_[0,np.flatnonzero(np.diff(ids)>1)+1,len(ids)]
    return [(int(ids[a]),int(b-a)) for a,b in zip(splits,splits[1:])]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=Path(sys.argv[2]),Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True)
    ctx.prec=160
    old=np.load(next(root.rglob('actual-degree-ten-spacetime-parallel-matrix-unresolved-ranges.npz')))
    moments=json.loads(next(root.rglob('complete-time-Chebyshev-enclosures-of-the-two-physical-Steiner-invariants.json')).read_text())
    fields=np.load(next(root.rglob('degree-five-Bernstein-time-controls-of-the-returned-physical-sphere.npz')))['fields']
    ep=json.loads(next(root.rglob('actual-directed-final-sphere-and-material-labels-after-four-contact-repairs.json')).read_text())
    ref,base=prior.read_box(moments['reference']),prior.read_box(moments['base'])
    R=arb(cfg['radius'])
    assert all(ep['mark_passes']) and R>prior.dy(ep['initial'][1])/10
    history=old['history']
    assert history[0,0]==0 and history[-1,1]==1 and np.array_equal(history[:-1,1],history[1:,0])
    grouped=defaultdict(list)
    for a,b,n,first,num in old['ranges']:
        grouped[a,b,int(n)].append((int(first),int(num)))
    for a,b,n,count in history:
        assert sum(num for _,num in grouped.get((a,b,int(n)),[]))==int(count)
    assert sum(len0 for rows in grouped.values() for _,len0 in rows)==cfg['retained_count']
    outrows=[];summary=[];tested=0;live=0;last=-1
    for pos,((a,b,n),rows) in enumerate(sorted(grouped.items())):
        block=int(8*a)
        if block!=last:
            model=prior.Sphere(fields[block],cfg['base_angular'],cfg['cache_mb']*1024**2)
            last=block
        rec=next(x for x in moments['ranges'] if x['left']<=a and b<=x['right'])
        ids=np.concatenate([np.arange(first,first+num,dtype=np.int64) for first,num in rows])
        assert np.all(np.diff(ids)>0)
        def visit(l,h,grid,points,step):
            nonlocal tested,live
            tested+=len(points)
            bad=prior.check(model,l,h,points,grid,rec,block,ref,base,R)
            if not len(bad):
                return
            if step==len(cfg['splits']):
                live+=len(bad)
                outrows.extend((l,h,grid,first,num) for first,num in ranges(bad))
                return
            split=cfg['splits'][step]
            if 'a' in split:
                bad=prior.children(bad,grid)
                grid*=2
            if 't' in split:
                mid=(l+h)/2
                visit(l,mid,grid,bad,step+1)
                visit(mid,h,grid,bad,step+1)
            else:
                visit(l,h,grid,bad,step+1)
        before=live
        mid=(a+b)/2
        visit(a,mid,n,ids,0)
        visit(mid,b,n,ids,0)
        summary.append((a,b,n,len(ids),live-before))
        if pos%16==0 or pos+1==len(grouped):
            np.savez_compressed(out/'remaining-retained-four-step-sphere-spacetime-parallel-ranges.npz',history=summary,ranges=outrows)
            print('RETAINED FOUR-STEP TIME-ANGLE COVER',pos+1,len(grouped),tested,live,flush=True)
    result=dict(parent_retained=cfg['retained_count'],tested=tested,remaining=live,radius=str(R),initial=ep['initial'],
                completed=True,unit_material_sphere=True,signed_marks=ep['signs_lower'])
    (out/'continuous-four-step-normal-tube-after-retained-cell-refinement.json').write_text(json.dumps(result))
    print('COMPLETE RETAINED FOUR-STEP SPHERE',result,flush=True)


if __name__=='__main__':
    main()
