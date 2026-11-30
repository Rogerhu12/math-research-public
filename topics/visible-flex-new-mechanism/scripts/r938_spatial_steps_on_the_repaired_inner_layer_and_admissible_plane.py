"""Continue the measured third-witness spatial state on two new layers and a changed physical tangent plane."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as world
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import write
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Builder,Observed,N
from r938_place_the_constant_slope_material_sector_on_a_hard_ball_location import rotating_rows
from r938_repair_the_turning_sleeve_around_a_hard_ball_anchor import assess,whole_merits,accepted,summary
from r938_match_the_enneper_circumference_and_the_flat_band_tangent_plane import (
    CollarGrid,pose_options,top_rows,DCAP)
ID='R938-circumference-matched-short-range-and-outer-edge-admissible-tangent-planes-v1'

def score(row):
    value=whole_merits([row])[0]
    drift=abs(row['geodesic']['radial_gram_derivative']['signed'])
    return value+.30*row['strain']+.008*drift+32.*max(0.,row['diameter']-DCAP)

def main():
    ap=argparse.ArgumentParser()
    for k in ('request','base','patch','outside','output'):ap.add_argument(k,type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());base=json.loads(a.base.read_bytes())
    old=json.loads(a.patch.read_bytes());region=json.loads(a.outside.read_bytes())
    cfg_id=cfg['identity']
    a.output.mkdir(parents=True,exist_ok=True)
    digest=lambda q:hashlib.sha256(np.asarray(q,dtype='<f8').tobytes()).hexdigest()
    p69=np.asarray(base['parent_q'],float);p702=np.asarray(base['q'],float);last=np.asarray(old['q'],float)
    if (cfg_id!=ID or cfg['reach_ratio']!=.1 or base['identity']!=cfg['parent_identity']
        or old['identity']!=cfg['patch_identity'] or old['status']!='completed'
        or old['parent_q_sha256']!=digest(p702) or digest(p702)!=cfg['parent_q_sha256']
        or digest(last)!=cfg['patch_q_sha256'] or digest(p69)!=old['retained69_sha256']
        or region['leaves_sha256']!=cfg['hard_leaves_sha256'] or region['identity']!=cfg['hard_identity']):
        raise ValueError('incorrect original spatial or exterior hard inputs')
    world.configure(base['chosen_registration'])
    cost={k:0 for k in ('grid','physical_replacement','hard_normals','whole','rows','solve')}
    def timed(k,fn):
        st=time.perf_counter_ns()
        try:return fn()
        finally:cost[k]+=time.perf_counter_ns()-st
    make=lambda c:CollarGrid(**c,parent=p69,start=p702)
    grids=timed('grid',lambda:[make(c) for c in cfg['grids']]);ind=timed('grid',lambda:make(cfg['independent_grid']))
    q=np.zeros(N);path=[];history=[];seeds=[];current=None;indrow=None;candidate=None
    count=dict(grid_pairs=0,independent=0,working_updates=0,whole_finite=0)
    def snap(stage):
        js=dict(identity=ID,status=stage,chosen=candidate,q=q.tolist(),q_sha256=digest(q),
                parent_q_sha256=digest(p702),patch_q_sha256=digest(last),retained69_sha256=digest(p69),
                states=path,steps=history,seeds=seeds,counts=count,last=current,independent=indrow,
                exclusive_ns=cost,total_exclusive_ns=sum(cost.values()),continuous_complete=False)
        write(a.output/'state.json',js);return js
    def reset(o):
        timed('physical_replacement',lambda:[g.reset(o,last,o['collar_inner'],o['collar_outer']) for g in [*grids,ind]])
    def evalpair(x):
        count['grid_pairs']+=1
        return timed('whole',lambda:[assess(g,x,candidate) for g in grids])
    def evalind(x):
        count['independent']+=1
        return timed('whole',lambda:assess(ind,x,candidate))
    try:
        choices=timed('hard_normals',lambda:pose_options(old['chosen_patch'],old['seed_trials'],region,grids[0],cfg))
        best=None
        for c in choices:
            for inner,outer in cfg['collars']:
                candidate={**c,**cfg['patch_window'],'collar_inner':inner,'collar_outer':outer}
                reset(candidate)
                try:r=evalpair(q)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    seeds.append(dict(candidate=candidate,failed=repr(ex)));continue
                merits=[score(x) for x in r];seeds.append(dict(candidate=candidate,score=merits,measured=summary(r)))
                if best is None or (max(merits),sum(merits))<best[0]:best=((max(merits),sum(merits)),candidate,r)
            snap('compared full fields with a new plane')
        if best is None:raise ArithmeticError('all newly replaced physical fields failed')
        _,candidate,current=best;reset(candidate);indrow=evalind(q);snap('selected new physical state')
        for it,par in enumerate(cfg['steps']):
            oldsc=np.array([score(r) for r in current]);iscore=score(indrow)
            def rows():
                b=Builder()
                # The two working meshes train the update. The third mesh remains an independent test.
                for g,r in zip(grids,current,strict=True):
                    ob=Observed(g,q,r);ob.continuum_rows(b,par['acceleration'],par['thin_plate'])
                    ob.pair_rows(b);rotating_rows(ob,b);ob.moment_rows(b);top_rows(ob,b,cfg['active_rows'])
                return b
            b=timed('rows',rows)
            step,desc=timed('solve',lambda:b.solve(par['regularizer'],par['trust']))
            rec=dict(index=it,linear=desc,before=oldsc.tolist(),independent_before=iscore,trials=[])
            history.append(rec)
            for t in (1.,.5,.25,.125,.0625,.03125):
                qq=q+t*step
                try:r=evalpair(qq)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    rec['trials'].append(dict(phase=t,error=repr(ex)));continue
                vals=np.array([score(v) for v in r]);trial=dict(scale=t,score=vals.tolist(),measured=summary(r))
                rec['trials'].append(trial)
                if max(vals)>=max(oldsc)-1.e-6 or sum(vals)>=sum(oldsc):continue
                try:z=evalind(qq)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    trial['independent_error']=repr(ex);continue
                v=score(z);trial['independent_score']=v
                if v>1.008*iscore:continue
                q=qq;current=r;indrow=z;path.append(q.tolist());count['working_updates']+=1
                count['whole_finite']+=int(accepted(r+[z]) and max(u['diameter'] for u in r+[z])<=DCAP);break
            snap('measured spatial block '+str(it))
        end=snap('completed')
        print('R938_REPAIRED_WITNESS_FINAL',json.dumps({k:end[k] for k in
             ('identity','chosen','counts','q_sha256','exclusive_ns','total_exclusive_ns')},sort_keys=True))
        print('R938_REPAIRED_WITNESS_THREE_GRIDS',json.dumps(summary(current+[indrow]),sort_keys=True))
    except Exception as ex:
        snap('failed at last retained state');write(a.output/'failure.json',dict(exception=repr(ex)));raise
if __name__=='__main__':main()
