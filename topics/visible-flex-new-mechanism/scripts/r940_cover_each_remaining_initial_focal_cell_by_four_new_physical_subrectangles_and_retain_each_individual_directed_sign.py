"""Maintain an exact partition of the remaining spindle focal rectangles and preserve each child interval sign."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys,time
import numpy as np
import r940_distinguish_true_pointwise_focal_obstructions_from_height_and_angle_enclosure_error_on_the_remaining_spindle_cells as previous


def cover(cfg,src,out,test,n,original):
    start=time.perf_counter();op=cfg['child_cover']
    parent=json.loads((src/op['parents']).read_text());samples=json.loads((src/op['sampled']).read_text())
    if len(parent)!=len(original) or any(p['z']!=a['z'] or not set(p['failed']).issubset(a['failed']) for p,a in zip(parent,original)):
        raise ArithmeticError("The directed refinement history is not a nested cell partition")
    target=sum(len(p['failed']) for p in parent)
    if target!=op['expected']:raise ArithmeticError("Changed number of residual physical rectangles")
    # Already tested but not completely closed parents did not retain their individual
    # child intervals in the old artifact. Avoid evaluating even these children again.
    exempt={(d['row'],d['sector']) for d in samples if d['all_four_lower']<=0 and d['full'][0]<=0}
    seen=set();untouched=[];records=[];evaluated=0;positive=0;wrong=0;upper_fails=0;area=Q(0);area_left=Q(0);low=np.inf;high=-np.inf
    for row,p in enumerate(parent):
        z0,z1=map(Q,p['z']);mid=(z0+z1)/2
        ids=np.asarray(p['failed'],dtype=int)
        if np.any((ids<0)|(ids>=n)) or len(np.unique(ids))!=len(ids):raise ValueError("Invalid sparse angular parent indices")
        skip=[int(k) for k in ids if (row,int(k)) in exempt]
        if skip:
            seen.update((row,k) for k in skip)
            untouched.append(dict(z=p['z'],failed=skip,sectors=n))
        ids=np.asarray([k for k in ids if (row,int(k)) not in exempt],int)
        area+=(z1-z0)*len(p['failed'])/n
        area_left+=(z1-z0)*len(skip)/n
        if not len(ids):continue
        fine=(2*ids[:,None]+np.array([0,1])).ravel()
        for l,u in ((z0,mid),(mid,z1)):
            leftover=[];excluded=[]
            for block in np.array_split(fine,max(1,(len(fine)+op['max_batch']-1)//op['max_batch'])):
                value=test(l,u,block,2*n,False)
                L,H=value['low'],value['high']
                if np.any(L>H) or not (np.all(np.isfinite(L)) and np.all(np.isfinite(H))):raise ArithmeticError("Invalid new focal interval")
                keep=block[L<=0]
                leftover.extend(map(int,keep))
                excluded.extend(map(int,block[value['excluded_at_required']]))
                evaluated+=len(block);positive+=int(np.count_nonzero(L>0));upper_fails+=int(np.count_nonzero(H<0))
                low=min(low,float(L.min()));high=max(high,float(H.max()))
            area_left+=(u-l)*len(leftover)/(2*n);wrong+=len(excluded)
            if leftover:records.append(dict(z=[str(l),str(u)],failed=leftover,sectors=2*n,negative_at_necessary=excluded))
        if row%125==0:print('REGISTERED_NEW_RECTANGLE_PROGRESS',row,evaluated,positive,wrong,flush=True)
    if seen!=exempt or evaluated!=4*(target-len(exempt)) or positive+sum(len(p['failed']) for p in records)!=evaluated:
        raise ArithmeticError("The mixed-resolution sparse cover lost a rectangle")
    (out/'remaining-initial-focal-physical-subrectangles.json').write_text(json.dumps(dict(previous_sector_count=n,untested_from_previous=untouched,residual_new_children=records)))
    summary=dict(seconds_after_setup=time.perf_counter()-start,original_parents=target,previous_parents_held=len(exempt),new_full_children=evaluated,
            new_strict_rectangles=positive,new_unresolved_children=evaluated-positive,sufficient_radius_negative_upper=upper_fails,necessary_radius_negative_upper=wrong,
            adverse_lower=low,largest_upper=high,original_parameter_area=str(area),unresolved_parameter_area=str(area_left),fraction_of_previous_measure_proved=float((area-area_left)/area))
    (out/'summary.json').write_text(json.dumps(summary,allow_nan=False));print('REGISTERED_COMPLETE_FOCAL_CHILD_PARTITION',json.dumps(summary),flush=True)


if __name__=='__main__':previous.main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]),cover)
