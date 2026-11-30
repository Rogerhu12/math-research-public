"""Fit the whole rotating sphere around a true positive-area plane sector at one hard-region location."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_normalized_middle_curve_and_two_independent_meridian_bending_planes as world
from r938_joint_macro_ball_and_registered_middle_curve_steps import far_pair,nearest,scores as old_scores,status
from r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers import write,PHASES,dist_triangle
from r938_step_all_local_cartesian_two_jets_and_ordered_shell_moments import assess as parent_assess,merits,summary
from r938_geodesic_acceleration_and_sparse_physical_meridian_columns import Builder,Observed,N
from r938_place_the_constant_slope_material_sector_on_a_hard_ball_location import PatchGrid,offers,rotating_mixed,rotating_rows
ID='R938-a-hard-ball-anchor-positive-area-material-sector-and-702-free-exterior-columns-v1'

def assess(g,q,offer):
    r=parent_assess(g,q);ss=[g.state(q,b) for b in PHASES]
    D=r['diameter'];k=int(np.argmin(abs(np.asarray(PHASES)-offer['phase_radians'])))
    if abs(PHASES[k]-offer['phase_radians'])>1e-9:raise ValueError('invalid selected physical phase')
    pool=[]
    for j,t in ((k,0),(0,k)):
        src=g.anchor+int(round(PHASES[j]*g.na/(2*np.pi)));P=ss[j][0];Q,n=ss[t][:2]
        D0,pair=(D,r['diameter_pair']) if t==0 else far_pair(Q)
        d,f=dist_triangle(P[src],Q[g.tri]);row=nearest(P,src,Q,n,D,D0,pair)
        row.update(source_phase=j,target_phase=t,source=src,target_triangle=int(f),
                   source_label=g.label(src),target_triangle_distance_ratio=float(d/D),
                   actual_ratio=float(min(d/D,row['upper'])),actual_anchor=P[src].tolist())
        pool.append(row)
    r['joint_macro_pool_best']=r['joint_macro'];r['joint_macro_candidates'].extend(pool)
    r['joint_macro']=max(pool,key=lambda a:a['actual_ratio']);r['both_patch_orders']=pool
    r['rotating_mixed']=rotating_mixed(g,q,D)
    r['hold']=max([r['hold']]+[a['target_triangle_distance_ratio'] for a in pool])
    s=np.flatnonzero(abs(g.s-world.MID)<offer['inner_radial'])
    p=np.flatnonzero(abs((g.phi+np.pi)%(2*np.pi)-np.pi)<offer['inner_angle'])
    ys=g.jets(q)[np.ix_(s,p)];d=g.d[s,None]
    T=ys[...,1,:];V=ys[...,2,:]/d[...,None];n=np.cross(T,V)
    r['planar_core']=dict(material_grid_points=int(len(s)*len(p)),
       max_abs_E_minus_1=float(np.max(abs(np.sum(T*T,axis=-1)-1))),
       max_abs_F=float(np.max(abs(np.sum(T*V,axis=-1)))),
       max_abs_G_minus_1=float(np.max(abs(np.sum(V*V,axis=-1)-1))),
       max_normal_difference=float(np.max(np.linalg.norm(n-np.asarray(offer['source_normal']),axis=-1))))
    return r

def whole_merits(rr):
    return [v+1.3*max(0.,max(b['violation'] for b in r['rotating_mixed'])) for v,r in zip(merits(rr),rr)]
def accepted(rr):return status(rr) and all(min(b['raw_signed_margin'] for b in r['rotating_mixed'])>=0 for r in rr)

def main():
    ap=argparse.ArgumentParser()
    for k in ('request','donor','hard_result','out'):ap.add_argument(k,type=Path)
    a=ap.parse_args();cfg=json.loads(a.request.read_bytes());parent=json.loads(a.donor.read_bytes())
    region=json.loads(a.hard_result.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    prior=np.ascontiguousarray(parent['parent_q'],dtype='<f8');start=np.ascontiguousarray(parent['q'],dtype='<f8')
    sha=lambda z:hashlib.sha256(z.tobytes()).hexdigest()
    if (cfg['identity']!=ID or cfg['reach_ratio']!=.1 or start.shape!=(N,) or prior.shape!=(69,)
        or sha(start)!=cfg['parent_q_sha256'] or sha(start)!=parent['q_sha256'] or
        sha(prior)!=parent['parent_q_sha256'] or parent['identity']!=cfg['parent_identity'] or
        cfg['hard_identity']!=region['identity'] or cfg['hard_leaves_sha256']!=region['leaves_sha256']):
        raise ValueError('different completed space or hard-ball region')
    world.configure(parent['chosen_registration'])
    cost=dict(grid=0,hard_and_normal_search=0,whole=0,mixed_sparse_jacobian=0,sparse_solve=0,patch_construction=0)
    def timed(key,f):
        t=time.perf_counter_ns()
        try:return f()
        finally:cost[key]+=time.perf_counter_ns()-t
    make=lambda x:PatchGrid(**x,parent=prior,start=start)
    grids=timed('grid',lambda:[make(c) for c in cfg['grids']]);other=timed('grid',lambda:make(cfg['independent_grid']))
    q=np.zeros(N);active=None;cur=third=None;initial=None;work=whole=0;history=[];trials=[];path=[]
    counts=dict(working_proposals=0,whole_grid_pairs=0,independent_meshes=0,physical_seed_options=0)
    def save(stage):
        result=dict(status=stage,identity=ID,chosen_patch=active,initial=initial,last=cur,independent=third,
             q=q.tolist(),q_sha256=sha(q),parent_q_sha256=sha(start),retained69_sha256=sha(prior),
             chosen_registration=parent['chosen_registration'],seed_trials=trials,steps=history,states=path,
             work_accepts=work,all_three_finite_gates=whole,counts=counts,exclusive_ns=cost,
             total_exclusive_ns=sum(cost.values()),continuous_complete=False)
        write(out/'state.json',result);return result
    def setfields(p):timed('patch_construction',lambda:[g.set_patch(p) for g in grids+[other]])
    def full(z):
        counts['whole_grid_pairs']+=1;return timed('whole',lambda:[assess(g,z,active) for g in grids])
    def witness(z):
        counts['independent_meshes']+=1;return timed('whole',lambda:assess(other,z,active))
    try:
        candidates=timed('hard_and_normal_search',lambda:offers(region,grids[0],cfg))
        if not candidates:
            save('no space location strictly passed the selected directed hard inequalities')
            print('R938_PLANE_SECTOR_NO_STRICT_ANCHOR',region['whole_layout_excluded']);return
        best=None
        for c in candidates:
            for w in cfg['windows']:
                active={**c,**w};counts['physical_seed_options']+=1;setfields(active)
                try:r=full(q)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    trials.append(dict(anchor=active,exception=str(exc)));continue
                val=whole_merits(r);trials.append(dict(anchor=active,merit=val,whole=summary(r),
                       anchor_rows=[x['both_patch_orders'] for x in r],core=[x['planar_core'] for x in r]))
                if best is None or (max(val),sum(val))<best[0]:best=((max(val),sum(val)),active,r)
            save('tested a new physical anchor')
        if best is None:
            active=None;save('no regular full-mesh seed among evaluated anchors');return
        _,active,cur=best;setfields(active);initial=cur;third=witness(q);save('selected actual patch with whole assessment')
        for it,pars in enumerate(cfg['steps']):
            before=whole_merits(cur);old=old_scores(cur);extra=whole_merits([third])[0]
            def assemble():
                b=Builder();mom=[]
                for g,r in zip(grids,cur):
                    ob=Observed(g,q,r);ob.continuum_rows(b,pars['acceleration'],pars['thin_plate']);ob.pair_rows(b);rotating_rows(ob,b)
                    mom.append(ob.moment_rows(b))
                return b,mom
            b,m=timed('mixed_sparse_jacobian',assemble)
            v,diag=timed('sparse_solve',lambda:b.solve(pars['regularizer'],pars['trust']))
            counts['working_proposals']+=1;step=dict(iteration=it,before=before,linear=diag,
                    hard_anchor=active['target_point'],sampled_moment_advantages=m,trials=[]);history.append(step)
            for h in (1.,.5,.25,.125,.0625,.03125):
                z=q+h*v
                try:r=full(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    step['trials'].append(dict(scale=h,exception=str(exc)));continue
                sc=whole_merits(r);test=dict(scale=h,merit=sc,measured=summary(r),anchor=[x['both_patch_orders'] for x in r])
                step['trials'].append(test)
                if max(sc)>=max(before)-1.e-7 or sum(sc)>=sum(before) or max(old_scores(r))>max(old)*1.015:continue
                try:watch=witness(z)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                    test['independent_exception']=str(exc);continue
                trust=whole_merits([watch])[0];test['independent']=summary([watch])[0]
                if trust>extra*1.015:continue
                q=z;cur=r;third=watch;work+=1;whole+=int(accepted(r+[watch]));path.append(q.tolist());break
            save('completed true exterior window spatial block '+str(it))
        res=save('completed')
        print('R938_PLANE_SECTOR_FINAL',json.dumps({k:res[k] for k in ('identity','chosen_patch','q_sha256','counts','work_accepts','all_three_finite_gates','exclusive_ns','total_exclusive_ns')},sort_keys=True))
        print('R938_PLANE_SECTOR_THREE_GRIDS',json.dumps(summary(cur+[third]),sort_keys=True))
    except Exception as exc:
        save('failed at saved actual state');write(out/'failure.json',dict(exception=repr(exc)));raise
if __name__=='__main__':main()
