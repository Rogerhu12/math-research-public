"""Continue only from the accepted physical seventh frame, keeping cumulative area and rolling checks."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
import r940_fit_a_real_penultimate_spindle_map_by_local_positive_tensor_cones_for_all_nine_frames_and_signed_focal_constraints as core

fit,rep,tm,read,reference=core.fit,core.rep,core.tm,core.read,core.reference


def main(cfg,src,out):
    tic=time.perf_counter();events=[];counts=0
    def emit(event,**kw):
        o=dict(event=event,seconds=time.perf_counter()-tic,**kw);events.append(o)
        (out/'summary.json').write_text(json.dumps(events,allow_nan=False));print('REGISTERED_ACCUMULATED_COMMON_TENSOR_AND_FOCAL_MOVES',json.dumps(o,allow_nan=False),flush=True)
    geoms=[read(src/f'accepted-free-nine-metric-physical-surface-{i}.npz') for i in range(6)]
    shared=[read(src/f'accepted-common-nine-metric-spatial-field-{i}.npz') for i in (0,1)]
    refs=[read(src/f'accepted-joint-reference-{i}.npz') for i in (2,3)]
    H=read(src/'actual-positive-pair-hard-clearance-7.npz');roller=tm.combined.measured.rolling.RollingPairs()
    def area(arr):
        return np.array([fit.area(dict(d,weights=r['weights']),r).ravel()[0] for d,r in zip(arr[2:],refs+refs,strict=True)])
    def roll(arr):
        ss,near,*ds=arr;P,N=rep.world_cloud(ds,near,ss,H);v=roller.read(P,N,fit.RAD)
        return np.array([[r['maximum_inverse_radius'],r['maximum_penetration']] for r in v['signs']])
    area0=area(geoms)-np.asarray(cfg['accepted_area_changes']);bounds=[];initial_balls=roll(geoms)
    emit('start',actual_area=area(geoms).tolist(),pre_group_area=area0.tolist(),previous_complete_groups=1)
    for it in range(cfg['max_new_groups']):
        layouts=list(zip(geoms[2:4],shared,strict=True));arr=[(dict(d,weights=r['weights']),r) for d,r in zip(geoms[2:],refs+refs,strict=True)]
        fs,catalog,info=core.prepare(layouts,geoms,H);rows=core.select(layouts,fs)
        base=[float(q['actual_error'].max()) for q in shared];basek=max(float(np.max(abs(K))) for d,K,V in catalog)
        balls=roll(geoms);offset=area(geoms)-area0;accepted=False
        for attempt,(dk,de,w) in enumerate(((.024,.012,.065),(.038,.004,.21))):
            co,model,arrays=core.model(rows,layouts,catalog,fs,arr,area_offsets=offset,peak_drop=dk,target_drop=de,bend_weight=w)
            A,rhs,obj,z=arrays;stem=f'group-{it}-model-{attempt}'
            sparse.save_npz(out/(stem+'-matrix.npz'),A);np.savez_compressed(out/(stem+'-direction.npz'),b=rhs,objective=obj,primal=z,**fit.field_data(fs,co))
            emit('new_model',iteration=it,attempt=attempt,**info,model=model)
            if not np.isfinite(co).all():continue
            for alpha in (1.,.70,.43,.23,.11,.055):
                keep=np.abs(co*alpha)>1e-10;fields=[f for f,k in zip(fs,keep,strict=True) if k];c=co[keep]*alpha
                bound=sum(abs(a)*f.lip for f,a in zip(fields,c,strict=True))
                if not fields or bound>=.49:continue
                trial=[fit.moved(d,fields,c) for d in geoms]
                k=max(float(abs(d['K']).max()) for d in trial);b=roll(trial);areas=area(trial);new=[];metrics=[]
                for i,old in enumerate(shared):
                    A=old['all_material_tensors'].copy();A[:,7]=trial[2+i]['G']
                    v=reference.common_metric(A,cfg['mu']);new.append(dict(x=old['x'],u=old['u'],all_material_tensors=A,**v))
                    metrics.append(float(v['actual_error'].max()))
                failed=[]
                dm=max(metrics)-max(base);dc=k-basek
                if not ((dm<-.00012 and dc<=.00012) or (dc<-.0020 and dm<=.000015)):failed.append('joint_descent')
                if np.max(areas-area0)>.000008 or np.min(areas-area0)<-.000008:failed.append('four_cumulative_areas')
                if np.any(b>initial_balls+[.00035,7e-7]) or np.any(b>balls+[.00035,7e-7]):failed.append('both_rolling_clouds')
                emit('actual',iteration=it,attempt=attempt,alpha=alpha,common=metrics,curve=k,actual_area=areas.tolist(),area_changes=(areas-area0).tolist(),
                     rolling=b.tolist(),derivative_bound=float(bound),failed=failed)
                if failed:continue
                geoms=trial;shared=new;accepted=True;counts+=1;bounds.append(float(bound))
                np.savez_compressed(out/f'accepted-seventh-time-nine-center-spatial-group-{it}.npz',**fit.field_data(fields,c))
                # These complete fields always belong to the last actually accepted geometry.
                for j,d in enumerate(geoms):np.savez_compressed(out/f'latest-seventh-time-complete-spatial-surface-{j}.npz',**d)
                for j,d in enumerate(shared):np.savez_compressed(out/f'latest-seventh-time-common-metric-{j}.npz',**d)
                emit('accepted',iteration=it,groups=counts,alpha=alpha,retained=len(c));break
            if accepted:break
        if not accepted:break
    emit('complete',new_groups=counts,all_bounds=bounds,final_common=[float(d['actual_error'].max()) for d in shared],
         final_curvature=[float(abs(d['K']).max()) for d in geoms],final_area=area(geoms).tolist(),final_rolling=roll(geoms).tolist())


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
