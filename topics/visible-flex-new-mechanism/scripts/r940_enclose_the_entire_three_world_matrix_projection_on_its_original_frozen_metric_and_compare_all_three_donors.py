"""Compare four exact physical tori on the same conformal target and enclose the selected matrix projection."""
from pathlib import Path
from fractions import Fraction as F
import hashlib
import json
import numpy as np
from flint import ctx
import actual_three_world_matrix_projection as parent
import true_physical_scale_enclosure as checker
from independent_registered_window import ray

RUN=49003355192
ZIP='fb10451756b4c288f0beddc2ca9f65ce7a1da95016ffae28eaf472dea5e2a6a3'
OUT='full_material_and_time_window_of_the_closed_three_world_matrix_projection.json'
RAMP=np.array([429,430,432,433])
def main():
    ctx.prec=210
    p=Path('previous')
    out=Path('world')
    out.mkdir(exist_ok=True)
    hist=json.loads((p/parent.OUT).read_text())
    core=json.loads((p/parent.CORE_REPORT).read_text())
    shift=json.loads((p/parent.NEW_REPORT).read_text())
    if not hist['finished'] or not hist['beats_all_three_on_this_grid'] or hist['selected']!=3 or (hist['core_run'],hist['core_zip'],hist['shift_run'],hist['shift_zip'])!=(parent.CORE_RUN,parent.CORE_ZIP,parent.NEW_RUN,parent.NEW_ZIP):
        raise ValueError('unexpected selected physical projection')
    if not core['finished'] or not shift['finished'] or shift['selected']!=2:
        raise ValueError('different recovered physical donors')
    ds={}
    for mode in ('matrix','harmonic','shift'):
        file=parent.NEW_PARAMS if mode=='shift' else mode+'-'+parent.CORE_PARAMS
        net,den,meta=parent.extract(p/file)
        ds[mode]=(net,den)
        if mode=='shift':
            body=shift['trials'][2]
            if body['tube']['remaining_box_counts']!=[0,0] or set(body['tube']['certified_slabs'])!=set(range(435)) or not body['endpoint']['valid']:
                raise ValueError('missing shift donor geometry')
        else:
            body=core['cases'][mode]
            if not body['all_435_slabs_complete'] or not body['endpoints']['valid'] or hashlib.sha256(net.tobytes()).hexdigest()!=body['base_control_sha256']:
                raise ValueError('missing late-core geometry')
        if mode=='matrix':
            original=meta
        elif any(not np.array_equal(meta[k],original[k]) for k in original):
            raise ValueError('different static tensor for the three donors')
    arr=hist['candidates'][3]
    if not arr['endpoint']['valid'] or set(arr['all_435_rolling_intervals'])!=set(range(435)):
        raise ValueError('missing geometric proof for selected new world')
    gains=dict(matrix=F(4097,4096),harmonic=F(1025,1024),shift=F(1))
    reg=parent.Worlds(ds,gains)
    with np.load(p/parent.PAR,allow_pickle=False) as z:
        Y=z['controls'];d=int(z['spatial_denominator'])
        sha=hashlib.sha256(Y.tobytes()).hexdigest()
        if int(z['choice'])!=3 or sha!=str(z['world_sha256'].item()) or not np.array_equal(z['coefficients'],arr['coefficients']) or not np.array_equal(z['nodes'],hist['nodes']) or int(z['unit'])!=hist['unit'] or d!=reg.den or not np.array_equal(Y,reg.arrays(z['nodes'],z['coefficients'])):
            raise ValueError('new integer world does not reproduce the matrix projection')
        if any(not np.array_equal(z[k],original[k]) for k in original) or not np.array_equal(z['scale_ramp'],RAMP) or F(int(z['gain_numerator']),int(z['gain_denominator']))!=gains['harmonic']:
            raise ValueError('new target, clock or positive late scale changed')
    changed={k for k in range(436) if not np.array_equal(reg.raw[k],Y[k])}
    needed={k for k in range(435) if k in changed or k+1 in changed}
    if needed!={0,1,2,3,4,283,284,392,393,434} or set(arr['unchanged_intervals'])|needed!=set(range(435)) or set(arr['unchanged_intervals'])&needed:
        raise ValueError('geometric inheritance requires unchanged controls on both ends')
    new=set()
    for r in arr['new_tests']:
        these=set(r['requested'])
        if r['remaining']!=[0,0] or set(r['certified'])!=these or new&these:
            raise ValueError('unresolved new focal or normal chord')
        new.update(these)
    if new!=needed:
        raise ValueError('incomplete geometry on changed edges')
    ref=original['reference_controls'];rd=int(original['reference_spatial_denominator']);f=original['log_metric'];fd=int(original['log_metric_denominator']);pr=original['initial_product']
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    parent.shifts.law.parent.certified.DEN=d
    all_sites=[]
    for r in list(hist['donor_prices'].values())+[arr['spectrum']]:
        all_sites.extend((float(t),q,side) for side,(t,q) in enumerate(r['arg']))
    for q in parent.shifts.EARLY:
        all_sites += [(0.9998779296875,q,0),(0.9998779296875,q,1)]
    worlds=dict(ds);worlds['new']=(Y,d)
    gains['new']=gains['harmonic']
    rays={}
    for mode,(net,den) in worlds.items():
        points=[]
        for t,q,side in all_sites:
            k=min(int(t),434);u=t-k;value=ray(net,den,ref,rd,w,c,f,fd,k,u,np.asarray(q),side,parent.gain(F(float(t)),gains[mode]))
            points.append(value)
        rays[mode]=points
    floors={mode:max(F(r[0]) for r in points) for mode,points in rays.items()}
    # Try an error below every donor's directed floor, below the proved anchored bound, and a wider backup.
    best=min(v for mode,v in floors.items() if mode!='new')
    exact_below=F((best.numerator*8192-1)//best.denominator,8192)
    eps=sorted(set([exact_below,F(2687,8192),F(2742,8192)]))
    if len(eps)!=3 or not 0<eps[0]<eps[1]<eps[2]<1:
        raise ValueError('unusable three-level error window')
    hist=dict(finished=False,source=RUN,archive=ZIP,choice=3,control_sha=sha,geometry=arr['endpoint'],rays=rays,lower={m:str(v) for m,v in floors.items()},thresholds=[str(v) for v in eps],late_gain=str(gains['new']))
    def save():
        (out/OUT).write_text(json.dumps(hist))
    save()
    print('actual three-matrix projection and its three original directed lower bounds',hist['lower'],eps,flush=True)
    result=checker.coverage(out,Y,d,ref,rd,w,c,f,fd,np.full(436,checker.UNIT,dtype=np.int64),F(1),gains['new'],eps)
    hist.update(finished=True,full=result)
    hist['strict_vs_all_donors']=any(r['proven'] and F(*r['epsilon'])<best for r in result['tests'])
    save()
    print('actual continuous frozen strain of the closed matrix projection',result,hist['strict_vs_all_donors'],flush=True)
if __name__=='__main__':
    main()
