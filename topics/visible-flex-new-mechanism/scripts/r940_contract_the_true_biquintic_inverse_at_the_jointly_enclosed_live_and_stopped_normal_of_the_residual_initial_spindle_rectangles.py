"""Use the genuine donor inverse inside new residual cells, including the stopped-minus-frozen terms."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
import r940_certify_only_new_children_of_the_remaining_initial_spindle_cells_with_saved_native_stations_and_restricted_bernstein_blossoms as tail

import r940_evaluate_the_shared_frozen_angular_polynomials_and_true_stopped_donor_curves_at_the_same_directed_normal_in_the_last_initial_focal_witnesses as frozen_material

previous=tail.previous
rec=previous.rec
probe,I,p=tail.probe,tail.I,tail.p
station_heights=[]


class DirectStation(tail.SavedStation):
    def __init__(self,raw,i,frozen,source):
        super().__init__(raw,i,frozen,source)
        self.station=p.bound(station_heights[i]);self.frozen=frozen
        self.donor=rec.old_direction.last
        if not isinstance(self.donor,rec.Direct):raise ArithmeticError('The stationary donor has the wrong source')
        axes=self.donor.direction(self.station,I(np.array([1.,0.])),I(np.array([0.,1.])))[0]
        for k in (0,1):
            entry=self.donor.signed[i]['axes']
            entry[k]=previous.joint.intersection(entry[k],axes[k]-frozen.axes[k])

    def read(self,x,y):
        old=super().read(x,y)
        real=self.donor.direction(self.station,x,y)
        target=self.frozen.read(x,y)
        return [previous.joint.intersection(a,real[k]-b) for a,k,b in zip(old,(0,3,5),target)]


def sparse_angles(ids,n,point):
    # Sparse exact trigonometric caches avoid allocating full arrays at the finest levels.
    key=(n,point);memory=angle_cache.setdefault(key,{})
    missing=np.array(sorted(set(map(int,ids)).difference(memory)),int)
    if len(missing):
        grids=previous.original_angles(missing,n,point)
        for k,idx in enumerate(missing):
            memory[int(idx)]=[{m:tuple(I(a.l[k],a.h[k]) for a in pair) for m,pair in table.items()} for table in grids[:2]]
        half_cache[key]=grids[2]
    def group(k):
        return {m:tuple(I(np.array([memory[int(i)][k][m][j].l for i in ids]),np.array([memory[int(i)][k][m][j].h for i in ids])) for j in range(2)) for m in (0,1,2,4,6,8,10,12)}
    return group(0),group(1),half_cache[key]


def dyadic_groups(ids,n):
    """Merge only pairs having the same actual angular parent."""
    live=set(map(int,ids));out=[]
    while live:
        if n%2:
            out.extend((n,k) for k in live);break
        parents={k//2 for k in live if k%2==0 and k+1 in live}
        out.extend((n,k) for k in live if k//2 not in parents)
        live=parents;n//=2
    return out


def measure(cells):
    return sum(((b-a)/n for a,b,n,k in cells),Q())


def test_remaining(cfg,src,out,test,n,unused):
    rows=tail.combine(json.loads((src/'remaining-initial-spindle-after-adaptive-directional-sectors.json').read_text()))
    A=Q(34417492481419715025,1237940039285380274899124224)
    if len(rows)==0 or tail.measure(rows)!=A or sum(len(r['failed']) for r in rows)!=155933:raise ArithmeticError('Incorrect incoming residual domain')
    grouped={}
    for row in rows:
        l,r=map(Q,row['z'])
        for n,k in dyadic_groups(row['failed'],row['sectors']):
            grouped.setdefault((l,r,n),[]).append(k)
    # Sort once to cover the largest unresolved parameter measure per expensive inverse.
    batches=[]
    for (l,r,n),ids in grouped.items():
        ids=sorted(ids)
        for i in range(0,len(ids),48):
            selected=ids[i:i+48]
            if len(selected):batches.append((l,r,n,selected))
    batches.sort(key=lambda v:(v[1]-v[0])/v[2],reverse=True)
    if sum(((r-l)*len(ids)/n for l,r,n,ids in batches),Q())!=A:raise ArithmeticError('Coalescing changed the residual area')
    start=time.perf_counter();proved=Q(0);coverage=Q(0);passed=0;tested=0;rest=[];witness=[];inspected=[];subcalls=0
    def save(i):
        grouped={}
        for l,r,n,ii in rest+batches[i:]:grouped.setdefault((l,r,n),[]).extend(ii)
        rows=[dict(z=[str(l),str(r)],sectors=n,failed=sorted(ids)) for (l,r,n),ids in grouped.items() if ids]
        if tail.measure(rows)+proved!=A:raise ArithmeticError('A physical interval is missing')
        table=rec.old_direction.last
        info=dict(batches=len(batches),processed=i,parent_area=str(A),remaining_area=str(A-proved),closed_fraction=float(proved/A),visited_area=str(coverage),
                  complete_cells=tested,passed=passed,subcells=subcalls,necessary_exclusions=witness,representatives=inspected[:24],
                  actual_inverse_queries=table.calls,actual_inverse_pairs=table.pairs,memo_hits=table.hits,seconds=time.perf_counter()-start)
        (out/'remaining-initial-cells-after-live-and-frozen-normal-inversion.json').write_text(json.dumps(rows))
        (out/'summary.json').write_text(json.dumps(info,allow_nan=False))
        return {k:v for k,v in info.items() if k not in ('representatives','necessary_exclusions')}
    for i,(l,r,n,ii) in enumerate(batches):
        ids=np.array(ii,int);v=test(l,r,ids,n,False);tested+=len(ids);subcalls+=len(ids)
        good=v['low']>0;cell=(r-l)/n;coverage+=len(ids)*cell;proved+=int(good.sum())*cell;passed+=int(good.sum())
        for k,l0,h0,bad in zip(ids,v['low'],v['high'],v['excluded_at_required'],strict=True):
            item=dict(z=[str(l),str(r)],sectors=n,sector=int(k),lower=float(l0),upper=float(h0))
            if bad:witness.append(item)
        fail=ids[~good]
        if len(fail) and len(inspected)<24:
            sample=fail[:min(2,len(fail))]
            vals=test((l+r)/2,(l+r)/2,sample,n,True)
            for k,lo,hi in zip(sample,vals['low'],vals['high'],strict=True):
                inspected.append(dict(z=str((l+r)/2),sectors=n,sector=int(k),lower=float(lo),upper=float(hi)))
        if len(fail):rest.append((l,r,n,fail.tolist()))
        if len(rec.old_direction.last.memo)>500:rec.old_direction.last.memo.clear()
        if i%10==0 or witness or i+1==len(batches) or time.perf_counter()-start>cfg['inverse_wall']:
            info=save(i+1)
            print('REGISTERED_DIRECT_LIVE_RESIDUAL',json.dumps(info),flush=True)
            if witness or time.perf_counter()-start>cfg['inverse_wall']:return


angle_cache={};half_cache={}
if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4])
    meta=json.loads((src/cfg['support_belt']['metadata']).read_text())
    widths=[p.q(meta['normalized_d']),*[p.q(v[0]) for v in meta['released_options']['clocks']]]
    station_heights[:]=[p.q(meta['domain_lo'])+Q(3,2)*w for w in widths]
    probe.Tensor=tail.ContractedTensor
    probe.LiveNative=rec.Direct
    probe.TwoEndedSigned=DirectStation
    probe.centered.TightFrozen=frozen_material.PointFrozen
    previous.joint.native_quadratic=rec.point_quadratic
    probe.angular=sparse_angles
    with np.load(src/'five-stopped-physical-support-intervals-at-every-true-twice-refined-station-knot.npz') as f:
        tail.station_archive={k:f[k] for k in f.files}
    probe.main(cfg,src,out,test_remaining)
