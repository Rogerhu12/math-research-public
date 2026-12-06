"""Compare verified point-box widths with exact source formulas on the retained stage-18 controls."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from flint import ctx
import r940_enclose_the_positive_time_spindle_points_through_the_ordered_energy_steps_and_all_moving_cap_protected_spatial_source_groups as hard


def native(X,T,A,N):
    g=T@T.transpose(0,2,1);ii=-np.einsum('nd,nijd->nij',N,A)
    l=np.linalg.inv(np.linalg.cholesky(g))
    return dict(X=X,T=T,frame=T,acc=A,N=N,G=g,I=g,II=ii,K=np.linalg.eigvalsh(l@ii@l.transpose(0,2,1)))


def centers(xs):
    return np.array([[float(z.mid()) for z in row] for row in xs])


def boxes(b):
    return [[float.fromhex(x) for x in b[k]] for k in ('lower','upper')]


def main(cfg,src,out):
    start=time.perf_counter();ctx.prec=176
    param=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=hard.pre.original.movie.Movie(param,src)
    before=json.loads((src/'actual-spindle-point-boxes-after-implicit-midpoint-flows-and-guarded-middle-frame-fields.json').read_text())
    after=json.loads((src/'actual-directed-spindle-positions-after-all-source-collar-groups.json').read_text())
    rows=[]
    for a,b in zip(before,after,strict=True):
        j=a['index'];t=M.ts[j];_,chain,_=hard.pre.original.map_nodes(M,j)
        stage=chain[18];pose=hard.flow.translated_pose(chain,t)
        z=np.load(src/f'actual-upstream-source-charts-and-physical-jets-of-excluded-point-sets-{j}.npz')
        nominal=z['level_18_X'];X=z['level_19_X']
        f=native(X,z['level_19_T'],z['level_19_acc'],z['level_19_N'])
        N=len(X)
        # Reuse the actual original field implementation; the surface itself is never evaluated.
        shared=sys.modules['r939_reseal_the_actual_initial_spindle_supports_and_native_shoulder_in_the_same_object_used_by_every_movie_time']
        actions=stage.additions(t);add=shared.physical.base.compose(f,actions) if actions else f
        joined=stage.physical_layers(t);pre=shared.physical.base.compose(add,joined) if joined else add
        applied=stage.applied(t)[0];close=pre['X'].copy()
        for field,c in applied:close=field.points(close,c)
        # Compare each analytic before-cover operation cumulatively on a zero-width input.
        ops=hard.before_cover(stage,pose,hard.ex(t))
        stats=dict(inactive_midpoint=0,genuine_midpoint_steps=0,directed_root_contractions=0,axis_operations=0,active_local_steps=0,active_closed_source=0,active_undecided_guard=0)
        dirs=[hard.flow.move(hard.vec(row),ops,pose,stats) for row in X]
        tab=hard.stage_groups(stage,hard.ex(t),pose)
        mapped=[hard.after_cover(row,tab,stats) for row in dirs]
        # The additional check isolates the cap-protected formula from any earlier source.
        cfrom=[hard.after_cover(hard.vec(row),tab,stats) for row in pre['X']]
        coords=[np.array([boxes(x['boxes'][-1]) for x in data['points_by_original_material_seed']]) for data in (a,b)]
        measured=[X,nominal]
        sizes=[];offset=[]
        for v,P in zip(coords,measured,strict=True):
            sizes.append(float(np.linalg.norm(v[:,1]-v[:,0],axis=1).max()))
            offset.append(float(np.linalg.norm(v.mean(axis=1)-P,axis=1).max()))
        norm=lambda u,v:float(np.linalg.norm(u-v,axis=1).max())
        record=dict(index=j,count=N,coordinate_box_diameters=sizes,coordinate_midpoint_errors=offset,
            actual_aggregate_from_exact_recorded_stage19_to_stage18=norm(close,nominal),
            interval_formula_before_closed_from_point_vs_actual=norm(centers(dirs),pre['X']),
            closed_interval_formula_from_actual_input_vs_actual_output=norm(centers(cfrom),close),
            aggregate_interval_formula_from_point_vs_actual=norm(centers(mapped),nominal),
            aggregate_interval_formula_diameters_from_point=max(float(sum((q.rad()*2)**2 for q in x).sqrt().upper()) for x in mapped),
            coordinate_input_exists=[k for k in z.files if k.startswith('level_18_input') or k.startswith('level_19_input')],
            inherited=[cls.__module__+'.'+cls.__name__ for cls in type(stage).__mro__],actual_counts=[len(actions),len(joined),len(applied)])
        np.savez_compressed(out/f'actual-ordered-source-pointwise-diagnostic-{j}.npz',original19=X,original18=nominal,native_after8=add['X'],native_after15=pre['X'],
            native_after105=close,interval_before105=centers(dirs),interval_after105=centers(mapped),interval_from_native_before105=centers(cfrom),
            previous_boxes=coords[0],terminal_boxes=coords[1])
        rows.append(record);print('REGISTERED_PHYSICAL_GROUP_COORDINATE_DIAGNOSTIC',json.dumps(record,allow_nan=False),flush=True)
    (out/'summary.json').write_text(json.dumps(dict(seconds=time.perf_counter()-start,groups=rows),allow_nan=False))


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
