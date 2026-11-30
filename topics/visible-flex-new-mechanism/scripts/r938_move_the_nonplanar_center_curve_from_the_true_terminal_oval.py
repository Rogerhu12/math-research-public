"""Continue the true wings across a complete nonconical band, with both material ends and the actual sphere family."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as world
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import N
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import write
from r938_fit_both_wings_around_a_whole_witness_cone import accepted,summary,DCAP
from r938_full_closed_spherical_directrix_and_two_actual_wings import SL,SR
from r938_spatial_ruling_wings_with_a_movable_witness_and_both_end_turns import OvalGrid,refine,fit,plan,assess,hard_sources,search_merit as score
from r938_ranges_for_the_spatial_middle_curve_and_its_ruling_angles import safe
from r938_spatial_curve_rulings_with_both_actual_hard_end_tangents import metrics
TWOPI=2*np.pi

ID='R938-nonplanar-middle-and-both-end-turns-with-a-moving-exterior-source-v1'
def h(x):
    return hashlib.sha256(np.asarray(x,dtype='<f8').tobytes()).hexdigest()

def main():
    parser=argparse.ArgumentParser()
    for key in ('request','base','patch','short','parent','output'):parser.add_argument(key,type=Path)
    args=parser.parse_args()
    cfg,base,patch,short,update=[json.loads(v.read_bytes()) for v in (args.request,args.base,args.patch,args.short,args.parent)]
    out=args.output;out.mkdir(parents=True,exist_ok=True)
    if (cfg['identity']!=ID or cfg['reach_ratio']!=.1 or update['status']!='completed'
        or update['identity']!=cfg['oval_identity'] or update['parent_run']!=cfg['moving_run']
        or h(update['wing_q'])!=cfg['oval_q_sha256'] or update['wing_q_sha256']!=cfg['oval_q_sha256']
        or h(update['chosen']['oval_coeff'])!=cfg['oval_shape_sha256']
        or update['total_exclusive_ns']!=cfg['oval_parent_exclusive_ns']
        or base['identity']!=cfg['parent_identity'] or h(base['q'])!=cfg['parent_q_sha256']
        or h(patch['q'])!=cfg['patch_q_sha256'] or h(short['q'])!=cfg['closure_q_sha256']
        or short['identity']!=cfg['closure_identity'] or short['patch_q_sha256']!=h(patch['q'])
        or short['parent_q_sha256']!=h(base['q']) or short['status']!='completed'):
        raise ValueError('the actual nonradial terminal state or a required physical field differs')
    world.configure(base['chosen_registration'])
    q=np.asarray(update['wing_q'],float);c=None;donor=q.copy()
    if q.shape!=(N,):raise ValueError('wrong number of retained wing coefficients')
    oldq=[np.array(t,float) for t in (base['parent_q'],base['q'],patch['q'],short['q'])]
    layers={SL,SR,update['chosen']['s0'],*(SL+s for s in cfg['label_offsets'])}
    cfg['initial_finite_diameter']=max(float(row['diameter']) for row in [*update['last'],update['independent']])
    if cfg['initial_finite_diameter']!=update['reflected_screen']['terminal_true_384_ruling_end_labels']['D_used']:
        raise ValueError('received finite diameters do not describe the terminal nonradial surface')
    cost=dict(material=0,position_and_arclength=0,physical_rows_and_solve=0,complete_fields=0)
    counters=dict(whole_pairs=0,independent=0,work=0,whole=0,invalid_trials=0)
    steps=[];states=[];current=None;indrow=None;starts=[];screen=None
    def tm(k,f):
        start=time.perf_counter_ns()
        try:return f()
        finally:cost[k]+=time.perf_counter_ns()-start
    def save(status):
        state=dict(identity=ID,status=status,counts=counters,parent_run=cfg['oval_run'],
             parent_q_sha256=cfg['oval_q_sha256'],wing_q=q.tolist(),wing_q_sha256=h(q),
             chosen=c,spatial_coeff_sha256=h(c['oval_coeff']) if c else None,states=states,history=steps,
             last=current,independent=indrow,reflected_screen=screen,starting_fields=starts,exclusive_ns=cost,total_exclusive_ns=sum(cost.values()),
             continuous_complete=False)
        write(out/'state.json',state);return state
    def make(spec):
        spec=dict(spec);spec['extra_rings']=sorted(layers|set(spec['extra_rings']))
        s=OvalGrid(**spec,parent=oldq[0],start=oldq[1])
        s.prepare(short,oldq[2],oldq[3]);s.setup(cfg['transition'])
        return s
    try:
        candidates,screen=tm('position_and_arclength',lambda:fit(update['chosen'],cfg))
        layers.update(v['s0'] for v in candidates)
        train=tm('material',lambda:[make(spec) for spec in cfg['grids']])
        independent=tm('material',lambda:make(cfg['test_grid']))
        hard=tm('material',hard_sources)
        def pose(cs,grids):
            def build():
                for g in grids:g.apply(cs)
            return tm('position_and_arclength',build)
        def both(new,z):
            counters['whole_pairs']+=1
            return tm('complete_fields',lambda:[assess(g,z,new) for g in train])
        def test(new,z):
            counters['independent']+=1
            return tm('complete_fields',lambda:assess(independent,z,new))
        winner=None
        for candidate in candidates:
            try:pose(candidate,train)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                starts.append(dict(chosen=candidate,error=repr(err)));continue
            for fraction in cfg['wing_donor_weights']:
                seedq=fraction*donor
                try:
                    rows=both(candidate,seedq)
                    scores=[score(row) for row in rows];measure=(max(scores),sum(scores))
                    starts.append(dict(chosen=candidate,donor_weight=fraction,score=scores,summary=summary(rows)))
                    if winner is None or measure<winner[0]:winner=(measure,candidate,rows,seedq)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                    starts.append(dict(chosen=candidate,donor_weight=fraction,error=repr(err)))
        if winner is None:raise ArithmeticError('no complete regular initial spatial surface')
        _,c,current,q=winner
        pose(c,[*train,independent]);indrow=test(c,q)
        save('selected after changing the true 711 spatial middle and reading its two whole wings')
        for j,op in enumerate(cfg['joint_steps']):
            pose(c,train)
            dx,dp,diag=tm('physical_rows_and_solve',lambda:plan(train,q,current,c,op,cfg,hard))
            baseline=np.array([score(r) for r in current]);ind0=score(indrow)
            rec=dict(index=j,old_merit=baseline.tolist(),old_independent=ind0,linear=diag,trials=[])
            steps.append(rec)
            for a in cfg['line_search']:
                nc=refine(c,a*dp);nq=q+a*dx;tr=dict(scale=a);rec['trials'].append(tr)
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
        finite_diameters=[float(row['diameter']) for row in [*current,indrow]]
        D_used=max(finite_diameters)
        final_candidate={**c,'diameter_hint':D_used}
        final_rows=tm('complete_fields',lambda:metrics(final_candidate,np.arange(384)*TWOPI/384)[1])
        final_rows.update(D_used=D_used,phase_zero_mesh_diameters=finite_diameters,
                          diameter_scope='maximum over the three actual finite closed phase-zero meshes',
                          source_displacement_from_true_711=(np.asarray(c['source'])-update['chosen']['source']).tolist())
        screen['terminal_true_384_ruling_end_labels']=final_rows
        dr=save('completed')
        print('R938_SPACE_CURVE_TERMINAL_RULINGS',json.dumps(final_rows,sort_keys=True))
        print('R938_WHOLE_SPACE_CURVE_FINAL',json.dumps({k:dr[k] for k in ('identity','status','counts',
            'parent_q_sha256','wing_q_sha256','spatial_coeff_sha256','chosen','exclusive_ns','total_exclusive_ns')},sort_keys=True))
        print('R938_WHOLE_SPACE_CURVE_SIX',json.dumps(dict(angular_inverse=safe(c['oval_coeff']),full_band=[v['nonradial_full_band'] for v in [*current,indrow]]),sort_keys=True))
        print('R938_WHOLE_SPACE_CURVE_SHELL',json.dumps(summary(current+[indrow]),sort_keys=True))
    except Exception as ex:
        save('failed with the last measured common field');write(out/'failure.json',dict(exception=repr(ex)));raise
if __name__=='__main__':main()
