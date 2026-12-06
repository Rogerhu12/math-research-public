"""Distinguish the two inverse-chart widths at the remaining changed-initial focal cells and refine only the measured limiting coordinate."""
from pathlib import Path
from fractions import Fraction as Q
import json
import sys
import time
import numpy as np
import r940_contract_the_true_biquintic_inverse_at_the_jointly_enclosed_live_and_stopped_normal_of_the_residual_initial_spindle_rectangles as live

p=live.p


def continuation(cfg,src,out,test,n,unused):
    rows=json.loads((src/'remaining-new-initial-cells-after-both-live-and-frozen-physical-inverses-on-refined-children.json').read_text())
    exact=Q(510227195605237175,38685626227668133590597632)
    if live.tail.measure(rows)!=exact or sum(len(o['failed']) for o in rows)!=5153:raise ArithmeticError('The incoming domain is not the registered residual')
    tic=time.perf_counter()
    rows.sort(key=lambda o:((Q(o['z'][1])-Q(o['z'][0]))*len(o['failed'])/o['sectors']),reverse=True)
    byarea=np.cumsum([float((Q(o['z'][1])-Q(o['z'][0]))*len(o['failed'])/o['sectors']) for o in rows])
    chosen=np.unique(np.r_[np.arange(min(len(rows),12)),np.searchsorted(byarea,np.linspace(0,byarea[-1],40))])
    stats=[];witness=[];certified=Q();ledger={};processed=0
    def add(l,r,n,ids):
        if len(ids):ledger.setdefault((l,r,n),set()).update(map(int,ids))
    for o in rows:add(*map(Q,o['z']),o['sectors'],o['failed'])
    for k in chosen:
        o=rows[k];l,r=map(Q,o['z']);n=o['sectors'];c=(l+r)/2
        old=np.asarray(sorted(o['failed']),int);ii=old[np.unique(np.linspace(0,len(old)-1,min(13,len(old)),dtype=int))]
        center=test(c,c,ii,n,True);strip_z=test(l,r,ii,n,True);strip_a=test(c,c,ii,n,False)
        for name,data in [('point',center),('full_height',strip_z),('full_angle',strip_a)]:
            keep={name:val for name,val in data.items() if isinstance(val,np.ndarray) and val.dtype!=object}
            np.savez_compressed(out/f'initial-directional-focal-diagnostic-{k}-{name}.npz',sector=ii,z=[str(l),str(r)],n=n,**keep)
        for m,idx in enumerate(ii):
            if center['excluded_at_required'][m]:witness.append(dict(z=str(c),sector=int(idx),n=n,upper=float(center['high'][m])))
        unresolved_point=(center['low']<=0)
        # Only halve when a full coordinate is demonstrably responsible for a loss in the lower margin.
        choose_z=strip_z['low']<strip_a['low'];decided=np.zeros(len(ii),bool)
        for direction,mask in [('z',choose_z),('angle',~choose_z)]:
            selected=ii[mask]
            if not len(selected):continue
            if direction=='z':pieces=[(l,c,n,selected),(c,r,n,selected)]
            else:pieces=[(l,r,2*n,np.sort(np.r_[2*selected,2*selected+1]))]
            for idx in selected:ledger[l,r,n].remove(int(idx))
            for a,b,m,ids in pieces:
                cell=test(a,b,ids,m,False);good=cell['low']>0
                add(a,b,m,ids[~good]);certified+=(b-a)*int(good.sum())/m
                for i in np.flatnonzero(cell['excluded_at_required']):witness.append(dict(z=[str(a),str(b)],sector=int(ids[i]),n=m,upper=float(cell['high'][i])))
            decided[mask]=True
        if not np.all(decided):raise ArithmeticError('A sampled cell lost a refinement assignment')
        processed+=len(ii)
        stats.append(dict(group=int(k),n=n,points=len(ii),center_undecided=int(unresolved_point.sum()),
            minimum_point_lower=float(np.min(center['low'])),maximum_point_upper=float(np.max(center['high'])),
            whole_height_dominates=int(choose_z.sum()),whole_angle_dominates=int((~choose_z).sum())))
        remain=[dict(z=[str(a),str(b)],sectors=m,failed=sorted(ids)) for (a,b,m),ids in ledger.items() if ids]
        if certified+live.tail.measure(remain)!=exact:raise ArithmeticError('Partial refinement changed the total parameter measure')
        report=dict(original_area=str(exact),newly_certified_area=str(certified),remaining_area=str(exact-certified),representatives=processed,
                    unresolved_point_margins=sum(h['center_undecided'] for h in stats),necessary_obstructions=witness,
                    true_donor_inverse_queries=live.rec.old_direction.last.calls,elapsed=time.perf_counter()-tic)
        (out/'remaining-cells-after-directionally-resolved-initial-height-and-angle-diagnostics.json').write_text(json.dumps(remain))
        (out/'summary.json').write_text(json.dumps(dict(**report,groups=stats)))
        print('REGISTERED_DIRECTIONAL_INITIAL_FOCAL_RESPONSE',json.dumps(report),flush=True)
        if len(live.rec.old_direction.last.memo)>600:live.rec.old_direction.last.memo.clear()
        if witness or time.perf_counter()-tic>cfg['inverse_wall']:break


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4]);meta=json.loads((src/cfg['support_belt']['metadata']).read_text())
    widths=[p.q(meta['normalized_d']),*[p.q(v[0]) for v in meta['released_options']['clocks']]]
    live.station_heights[:]=[p.q(meta['domain_lo'])+Q(3,2)*w for w in widths]
    probe=live.probe;probe.Tensor=live.tail.ContractedTensor;probe.LiveNative=live.rec.Direct;probe.TwoEndedSigned=live.DirectStation
    probe.centered.TightFrozen=live.frozen_material.PointFrozen;live.previous.joint.native_quadratic=live.rec.point_quadratic;probe.angular=live.sparse_angles
    with np.load(src/'five-stopped-physical-support-intervals-at-every-true-twice-refined-station-knot.npz') as f:
        live.tail.station_archive={k:f[k] for k in f.files}
    probe.main(cfg,src,out,continuation)
