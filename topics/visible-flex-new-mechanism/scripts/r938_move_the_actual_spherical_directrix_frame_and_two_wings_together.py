"""Advance the attained spherical directrix and its actual two sleeves in one physical least-squares step."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as world
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import N
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import write
from r938_fit_both_wings_around_a_whole_witness_cone import assess,accepted,score,summary,digest_error,DCAP
from r938_full_closed_spherical_directrix_and_two_actual_wings import Directrix,SL,SR
from r938_differentiate_the_moving_spherical_curve_and_both_attached_ends import VaryingCone,move
from r938_whole_ruling_caps_and_simultaneous_cone_and_wing_directions import plan,hard_sources
from r938_reflect_the_spherical_curvature_and_fit_both_complete_openings import models

ID='R938-moving-spherical-radius-profile-frame-and-both-real-wings-v1'
def h(x):
    return hashlib.sha256(np.asarray(x,dtype='<f8').tobytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    for key in ('request','base','patch','short','parent','output'):parser.add_argument(key,type=Path)
    args=parser.parse_args()
    cfg,base,patch,short,par=[json.loads(v.read_bytes()) for v in (args.request,args.base,args.patch,args.short,args.parent)]
    out=args.output;out.mkdir(parents=True,exist_ok=True)
    if (cfg['identity']!=ID or cfg['reach_ratio']!=.1 or digest_error(base,patch,short,cfg,h)
        or par['status']!='completed' or par['identity']!=cfg['cone_identity']
        or par['q_sha256']!=cfg['cone_q_sha256'] or h(par['q'])!=cfg['cone_q_sha256']
        or par['retained_short_layer_q_sha256']!=short['q_sha256']):
        raise ValueError('mismatched true shape state or parent controls')
    world.configure(base['chosen_registration'])
    q=np.asarray(par['q'],float);c=dict(par['chosen']);nm=cfg['harmonics']
    ac,bc=np.array(c['shape']).reshape(2,-1);padding=nm-len(ac)
    if padding<0 or q.shape!=(N,):raise ValueError('old actual controls do not fit the extended space')
    c['shape']=np.r_[np.pad(ac,(0,padding)),np.pad(bc,(0,padding))].tolist()
    oldq=[np.array(t,float) for t in (base['parent_q'],base['q'],patch['q'],short['q'])]
    prior_radii=[float(row['chosen']['s0']) for row in par['seed_measurements']]
    layers={SL,SR,c['s0'],*prior_radii}
    cost=dict(material=0,position_and_arclength=0,physical_rows_and_solve=0,complete_fields=0)
    counters=dict(whole_pairs=0,independent=0,work=0,whole=0,invalid_trials=0)
    steps=[];states=[];current=None;indrow=None;starts=[];screen=None
    def tm(k,f):
        start=time.perf_counter_ns()
        try:return f()
        finally:cost[k]+=time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=ID,status=status,counts=counters,parent_run=cfg['cone_run'],
             parent_q_sha256=cfg['cone_q_sha256'],wing_q=q.tolist(),wing_q_sha256=h(q),
             chosen=c,directrix_shape_sha256=h(c['shape']),states=states,history=steps,
             last=current,independent=indrow,reflected_screen=screen,starting_fields=starts,exclusive_ns=cost,total_exclusive_ns=sum(cost.values()),
             continuous_complete=False)
        write(out/'state.json',state);return state
    def make(spec):
        spec=dict(spec);spec['extra_rings']=sorted(layers|set(spec['extra_rings']))
        s=VaryingCone(**spec,parent=oldq[0],start=oldq[1])
        s.prepare(short,oldq[2],oldq[3]);s.setup(c,cfg['clock_panels'])
        return s
    try:
        candidates,screen=tm('position_and_arclength',lambda:models(par,cfg))
        layers.update(v['s0'] for v in candidates)
        train=tm('material',lambda:[make(spec) for spec in cfg['grids']])
        independent=tm('material',lambda:make(cfg['test_grid']))
        hard=tm('material',hard_sources)
        def pose(cs,grids):
            def build():
                curve=Directrix(cs['shape'],cfg['clock_panels'])
                for g in grids:g.apply(cs,curve)
                return curve
            return tm('position_and_arclength',build)
        def both(new,z):
            counters['whole_pairs']+=1
            return tm('complete_fields',lambda:[assess(g,z,new) for g in train])
        def test(new,z):
            counters['independent']+=1
            return tm('complete_fields',lambda:assess(independent,z,new))
        winner=None
        for candidate in candidates:
            try:
                pose(candidate,train);rows=both(candidate,q)
                scores=[score(row) for row in rows];measure=(max(scores),sum(scores))
                starts.append(dict(chosen=candidate,score=scores,summary=summary(rows)))
                if winner is None or measure<winner[0]:winner=(measure,candidate,rows)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                starts.append(dict(chosen=candidate,error=repr(err)))
        if winner is None:raise ArithmeticError('no complete regular initial spatial surface')
        _,c,current=winner
        pose(c,[*train,independent]);indrow=test(c,q)
        save('selected after fitting both true hard circles and measuring two full wings')
        for j,op in enumerate(cfg['joint_steps']):
            curve=pose(c,train)
            dx,dp,diag=tm('physical_rows_and_solve',lambda:plan(train,q,current,c,curve,op,cfg,hard))
            baseline=np.array([score(r) for r in current]);ind0=score(indrow)
            rec=dict(index=j,old_merit=baseline.tolist(),old_independent=ind0,linear=diag,trials=[])
            steps.append(rec)
            for a in cfg['line_search']:
                nc=move(c,a*dp);nq=q+a*dx;tr=dict(scale=a);rec['trials'].append(tr)
                try:
                    pose(nc,train);r=both(nc,nq)
                    val=np.array([score(v) for v in r]);tr.update(working=summary(r),merit=val.tolist())
                    if max(val)>=max(baseline)-1.e-6 or sum(val)>=sum(baseline):continue
                    pose(nc,[independent]);ind=test(nc,nq)
                    tr.update(independent=summary([ind]),independent_merit=score(ind))
                    if score(ind)>ind0*1.008:continue
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    counters['invalid_trials']+=1;tr['exception']=repr(ex);continue
                q=nq;c=nc;current=r;indrow=ind;counters['work']+=1
                qualified=accepted(r+[ind]) and max(v['diameter'] for v in r+[ind])<=DCAP
                counters['whole']+=int(qualified)
                states.append(dict(wing_q=q.tolist(),chosen=c,whole_finite=bool(qualified)))
                break
            save('remeasured joint central and wing candidate '+str(j))
        dr=save('completed')
        print('R938_MOVING_SPHERICAL_WINGS_FINAL',json.dumps({k:dr[k] for k in ('identity','status','counts',
            'parent_q_sha256','wing_q_sha256','directrix_shape_sha256','chosen','exclusive_ns','total_exclusive_ns')},sort_keys=True))
        print('R938_MOVING_SPHERICAL_WINGS_SHELL',json.dumps(summary(current+[indrow]),sort_keys=True))
    except Exception as ex:
        save('failed with the last measured common field');write(out/'failure.json',dict(exception=repr(ex)));raise
if __name__=='__main__':main()
