"""Refine only the 2686 remaining cells in the height band shared by the actual new initial surface."""
from pathlib import Path
from fractions import Fraction as Q
import json
import sys
import time
import numpy as np
import r940_contract_the_true_biquintic_inverse_at_the_jointly_enclosed_live_and_stopped_normal_of_the_residual_initial_spindle_rectangles as live

p=live.p
def continuation(cfg,src,out,test,n,unused):
    before=json.loads((src/'new-initial-identity-remaining.json').read_text())
    leftover=json.loads((src/'new-initial-possible-intersection-remaining.json').read_text())
    if leftover or sum(len(a['failed']) for a in before)!=2686:raise ArithmeticError('Incorrect changed-reference domain')
    original=Q(1490814283494943175,77371252455336267181195264)
    if live.tail.measure(before)!=original:raise ArithmeticError('Wrong incoming parameter measure')
    groups={}
    for row in before:
        l,r=map(Q,row['z']);n=int(row['sectors'])
        for i in row['failed']:
            # Large coalesced angular parents benefit from angular restriction. At fine angular width,
            # split both coordinates so that the true inverse contracts in the physical height as well.
            if n<2**15:
                groups.setdefault((l,r,4*n),[]).extend(range(4*i,4*i+4))
            else:
                m=(l+r)/2
                for a,b in [(l,m),(m,r)]:groups.setdefault((a,b,2*n),[]).extend([2*i,2*i+1])
    jobs=[]
    for (l,r,n),ids in groups.items():
        ids=sorted(ids)
        if len(ids)!=len(set(ids)):raise ArithmeticError('Repeated child')
        for j in range(0,len(ids),64):jobs.append((l,r,n,ids[j:j+64]))
    jobs.sort(key=lambda q:(q[1]-q[0])/q[2],reverse=True)
    if sum((r-l)*len(ix)/n for l,r,n,ix in jobs)!=original:raise ArithmeticError('Subdivision lost parameter measure')
    start=time.perf_counter();proved=Q();visited=Q();rest=[];hits=done=0;witness=[]
    def save(k):
        rows={}
        for l,r,n,ids in rest+jobs[k:]:rows.setdefault((l,r,n),[]).extend(ids)
        rows=[dict(z=[str(l),str(r)],sectors=n,failed=sorted(ids)) for (l,r,n),ids in rows.items()]
        if live.tail.measure(rows)+proved!=original:raise ArithmeticError('Residual rectangles do not partition the input')
        (out/'remaining-new-initial-cells-after-both-live-and-frozen-physical-inverses-on-refined-children.json').write_text(json.dumps(rows))
        info=dict(parent_area=str(original),passed_area=str(proved),remaining_area=str(original-proved),visited_area=str(visited),fraction=float(proved/original),
                  total_batches=len(jobs),batch=k,children_checked=done,passed=hits,unresolved=sum(len(r['failed']) for r in rows),witness=witness,
                  true_inverse_queries=live.rec.old_direction.last.calls,true_inverse_pairs=live.rec.old_direction.last.pairs,seconds=time.perf_counter()-start)
        (out/'summary.json').write_text(json.dumps(info));print('REGISTERED_CHANGED_INITIAL_EXACT_FOCAL_CHILDREN',json.dumps(info),flush=True)
    for i,(l,r,n,ids) in enumerate(jobs):
        vals=test(l,r,np.asarray(ids,int),n,False);ok=vals['low']>0.;d=(r-l)/n
        done+=len(ids);hits+=int(ok.sum());visited+=d*len(ids);proved+=d*int(ok.sum())
        bad=(np.asarray(ids)[~ok]).tolist()
        if bad:rest.append((l,r,n,bad))
        for k in np.flatnonzero(vals['excluded_at_required']):
            witness.append(dict(z=[str(l),str(r)],sectors=n,cell=int(ids[k]),signed_upper=float(vals['high'][k])))
        if len(live.rec.old_direction.last.memo)>650:live.rec.old_direction.last.memo.clear()
        if i%16==0 or i+1==len(jobs) or witness or time.perf_counter()-start>cfg['inverse_wall']:
            save(i+1)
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
