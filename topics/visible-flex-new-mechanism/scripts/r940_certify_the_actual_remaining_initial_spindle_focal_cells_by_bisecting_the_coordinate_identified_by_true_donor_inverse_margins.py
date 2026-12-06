"""Certify complete residual cells by the physical height or the normal angle that actually widens their focal interval."""
from fractions import Fraction as Q
from pathlib import Path
import heapq
import json
import sys
import time
import numpy as np
import r940_contract_the_true_biquintic_inverse_at_the_jointly_enclosed_live_and_stopped_normal_of_the_residual_initial_spindle_rectangles as live
p=live.p


def continuation(cfg,src,out,test,n,unused):
    start=time.perf_counter()
    old=json.loads((src/'remaining-new-initial-cells-after-both-live-and-frozen-physical-inverses-on-refined-children.json').read_text())
    rows=json.loads((src/'remaining-cells-after-directionally-resolved-initial-height-and-angle-diagnostics.json').read_text())
    report=json.loads((src/'identified-height-angle-diagnosis.json').read_text())
    original=Q(2008098734656962325,154742504910672534362390528)
    if live.tail.measure(rows)!=original or report['unresolved_point_margins']!=0:raise ArithmeticError('Wrong outgoing directional cells')
    old.sort(key=lambda o:(Q(o['z'][1])-Q(o['z'][0]))*len(o['failed'])/o['sectors'],reverse=True)
    hints={}
    for h in report['groups']:
        o=old[h['group']];key=(*map(Q,o['z']),o['sectors'])
        hints[key]=h['whole_height_dominates']>h['whole_angle_dominates']
    queue=[];serial=0;unresolved=[];proved=Q();tested=closed=0;bydepth={};witness=[]
    def place(l,r,n,ids,depth,last):
        nonlocal serial
        for j in range(0,len(ids),60):
            chunk=tuple(map(int,ids[j:j+60]));serial+=1
            heapq.heappush(queue,(-(r-l)*len(chunk)/n,serial,l,r,n,chunk,depth,last))
    for o in rows:place(*map(Q,o['z']),o['sectors'],sorted(o['failed']),0,None)
    def checkpoint():
        parts={}
        for l,r,n,ix in unresolved+[(l,r,n,ix) for _,_,l,r,n,ix,_,_ in queue]:
            parts.setdefault((l,r,n),[]).extend(ix)
        remain=[dict(z=[str(l),str(r)],sectors=n,failed=sorted(ix)) for (l,r,n),ix in parts.items() if len(ix)]
        if any(len(v['failed'])!=len(set(v['failed'])) for v in remain) or live.tail.measure(remain)!=original-proved:
            raise ArithmeticError('The exact parameter partition was lost')
        (out/'remaining-changed-initial-spindle-after-adaptive-coordinate-bisection.json').write_text(json.dumps(remain))
        info=dict(input_area=str(original),proved_area=str(proved),remaining_area=str(original-proved),proved_fraction=float(proved/original),
            checked_children=tested,proved_children=closed,remaining_cells=sum(len(r['failed']) for r in remain),batches_by_depth=bydepth,
            exclusions_at_radius_3558=witness,actual_inverse_queries=live.rec.old_direction.last.calls,
            actual_inverse_pairs=live.rec.old_direction.last.pairs,seconds=time.perf_counter()-start)
        (out/'summary.json').write_text(json.dumps(info));print('REGISTERED_ADAPTIVE_INITIAL_COORDINATE_PROOF',json.dumps(info),flush=True)
    batches=0
    while queue:
        _,_,l,r,n,ids,depth,last=heapq.heappop(queue)
        ids=np.asarray(ids,int);mid=(l+r)/2
        if depth:
            do_height=not last
        elif (l,r,n) in hints:
            do_height=hints[l,r,n]
        else:
            sample=ids[np.unique(np.linspace(0,len(ids)-1,min(4,len(ids)),dtype=int))]
            fixed_angle=test(l,r,sample,n,True)['low'];fixed_height=test(mid,mid,sample,n,False)['low']
            do_height=np.median(fixed_angle-fixed_height)<=0
        pieces=[(l,mid,n,ids),(mid,r,n,ids)] if do_height else [(l,r,2*n,np.sort(np.r_[2*ids,2*ids+1]))]
        for a,b,k,ix in pieces:
            res=test(a,b,ix,k,False);ok=res['low']>0;bad=ix[~ok]
            tested+=len(ix);closed+=int(ok.sum());proved+=(b-a)*int(ok.sum())/k
            for i in np.flatnonzero(res['excluded_at_required']):
                witness.append(dict(z=[str(a),str(b)],sector=int(ix[i]),sectors=k,upper=float(res['high'][i]),test_radius='.3558'))
            if len(bad):
                if depth+1>=cfg['coordinate_depth']:unresolved.append((a,b,k,bad.tolist()))
                else:place(a,b,k,bad,depth+1,do_height)
        batches+=1;bydepth[depth]=bydepth.get(depth,0)+1
        if len(live.rec.old_direction.last.memo)>1100:live.rec.old_direction.last.memo.clear()
        if not queue or witness or batches%12==0 or time.perf_counter()-start>cfg['inverse_wall']:
            checkpoint()
            if witness or time.perf_counter()-start>cfg['inverse_wall']:break


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);meta=json.loads((src/cfg['support_belt']['metadata']).read_text())
    widths=[p.q(meta['normalized_d']),*[p.q(v[0]) for v in meta['released_options']['clocks']]]
    live.station_heights[:]=[p.q(meta['domain_lo'])+Q(3,2)*w for w in widths]
    probe=live.probe;probe.Tensor=live.tail.ContractedTensor;probe.LiveNative=live.rec.Direct;probe.TwoEndedSigned=live.DirectStation
    probe.centered.TightFrozen=live.frozen_material.PointFrozen;live.previous.joint.native_quadratic=live.rec.point_quadratic;probe.angular=live.sparse_angles
    with np.load(src/'five-stopped-physical-support-intervals-at-every-true-twice-refined-station-knot.npz') as f:
        live.tail.station_archive={k:f[k] for k in f.files}
    probe.main(cfg,src,out,continuation)
