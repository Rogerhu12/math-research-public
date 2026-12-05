"""Use each G5/4096 tile for the actual fixed-finger trial fields at 80 degrees."""
import json
from time import perf_counter

import numpy as np
from contact_F15_30deg_fine_4f20805d import check,digest,raw
from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import packed,unpack,shells

def stationary_field(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis=None):
    import contact_pressure_joint_gradient_descent_4f20805d as descent
    from contact_pressure_phase_stationary_4f20805d import stationary_field as solve
    from contact_phase_fine_trust_4f20805d import direction
    from contact_loaded_tangent_4f20805d import assemble_loaded
    check(ctrl.W.shape==(4203,4197) and not ctrl.soft and ctrl.p.end=='free' and
          ctrl.shell.h==.6 and ctrl.shell.K==24 and ctrl.shell.M==28 and ctrl.p.penalty==256. and not np.any(seed[1]) and
          high.name=='g5t4096' and list(source_axes)==[(3,4096,16),(5,8192,32)],
          'Different physical shell, constraints or independent source rules')
    original=descent.correct

    def search(control,rule,x,d,state,keep,event,limit):
        coarse=build(5,512,32,0.)
        shell_matrix=None;age=0;radius=2.
        def proposal(x,d,g):
            C,*_=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,
                                 spring_stiffness=ctrl.stiffness,guard=limit)
            C[:4197,:4197]+=shell_matrix
            v,_=direction(C,g,radius)
            return v
        try:
            for it in range(120):
                limit()
                if ctrl.allowed(state[2]):break
                if it==0:
                    ptr=json.loads((folder/'progress.json').read_bytes());old=ptr['observed']
                    check(raw(x)==ptr['x_sha256'] and raw(d)==ptr['d_sha256'] and old['operator_identity']==ctrl.operator_identity and
                          abs(old['total_potential_J']-state[2]['total_potential_J'])<2e-10 and
                          abs(old['projected_inf']-state[2]['projected_inf'])<2e-8 and
                          abs(old['projected_l2']-state[2]['projected_l2'])<2e-8 and
                          np.allclose(old['finger_N'],state[2]['finger_N'],rtol=2e-7,atol=2e-8),
                          'Different actual restart energy, residual or contact forces')
                check(control is ctrl and rule is high and state[1].shape==(4197,) and
                      raw(x)==state[2]['x_sha256'] and raw(d)==state[2]['d_sha256'] and
                      ctrl.operator_identity==state[2]['operator_identity'],'Different actual search root')
                key=dict(helper=digest(__file__),progress_parent=raw(x),d=raw(d),operator=ctrl.operator_identity,
                         g=raw(state[1]),energy_Nmm=float(state[0]),W=raw(ctrl.W),source=high.name,search=coarse.name)
                group=folder/('joint_trials_'+key['progress_parent'])
                group.mkdir(exist_ok=True)
                bank=group/'candidates.npz'
                if bank.exists():
                    data,meta=unpack(bank,key);vectors=data['vectors'];parents=data['parents']
                else:
                    if shell_matrix is None or age>=6:
                        at=perf_counter()
                        try:shell_matrix,cal=coarse.stream.tangent(x,ctrl.W)
                        except (np.linalg.LinAlgError,ValueError) as err:
                            event(dict(kind='search_curvature_unavailable',rule=coarse.name,detail=str(err)))
                            break
                        age=0
                        check(shell_matrix.shape==(4197,4197) and np.isfinite(shell_matrix).all(),'Invalid search shell matrix')
                        event(dict(kind='search_curvature',field=raw(x),rule=coarse.name,seconds=perf_counter()-at,
                                   calibration=cal))
                    try:v=proposal(x,d,state[1])
                    except np.linalg.LinAlgError as err:
                        event(dict(kind='search_solve_unavailable',detail=str(err)))
                        break
                    if not np.isfinite(v).all() or float(v@state[1])>=0:break
                    vectors=[v,.5*v,.25*v]
                    parents=[-1,-1,-1]
                    xx,dd=ctrl.trial(x,d,v)
                    valid,low_info=shells(coarse,[x,xx],key,None,limit)
                    if all(valid):
                        _,g0,_=ctrl.read(coarse,x,d)
                        _,g1,_=ctrl.read(coarse,xx,dd)
                        estimate=state[1]+(g1-g0)
                        try:w=proposal(xx,dd,estimate)
                        except np.linalg.LinAlgError:w=np.full_like(estimate,np.nan)
                        if np.isfinite(w).all() and w@estimate<0:
                            vectors.extend([w,.5*w]);parents.extend([0,0])
                    vectors=np.asarray(vectors);parents=np.asarray(parents,dtype=int)
                    packed(bank,key,dict(vectors=vectors,parents=parents),low_trial_source=low_info)
                check(vectors.ndim==2 and vectors.shape[1]==4197 and np.isfinite(vectors).all() and
                      parents.tolist() in ([-1,-1,-1],[-1,-1,-1,0,0]) and len(vectors)==len(parents),
                      'Invalid current-group path or step vectors')
                points=[]
                for v,parent in zip(vectors,parents):
                    a,b=(x,d) if parent<0 else points[parent]
                    points.append(ctrl.trial(a,b,v))
                started=perf_counter()
                valid,info=shells(high,[a for a,b in points],key,group/'actual_tiles.npz',limit)
                event(dict(kind='joint_true_source',source=high.name,elapsed_s=perf_counter()-started,**info))
                values=[ctrl.read(high,a,b) if ok else None for (a,b),ok in zip(points,valid)]
                selected=-1;advanced=0
                for j,(v,parent,candidate) in enumerate(zip(vectors,parents,values)):
                    if parent!=selected or candidate is None:continue
                    energy,g,ob=candidate
                    slope=float(state[1]@v)
                    accepted=bool(slope<0 and ob['proper_pose'] and ob['constraint_residual']<1e-7 and
                                  np.isfinite(g).all() and energy<=state[0]+1e-4*slope)
                    event(dict(kind='joint_true_Armijo',from_x=raw(x),from_d=raw(d),to_x=raw(points[j][0]),
                               to_d=raw(points[j][1]),candidate=j,parent=int(parent),slope_Nmm=slope,
                               actual_energy_J=float(energy/1000),projected_inf=ob['projected_inf'],accepted=accepted))
                    if accepted:
                        x,d=points[j];state=candidate;keep(x,d,ob);selected=j;advanced+=1;age+=1
                        if ctrl.allowed(ob):break
                if not advanced:break
                if selected in (1,2,4):
                    radius=max(1e-8,.5*radius);shell_matrix=None
        finally:coarse.stream.close()
        return x,d,state
    descent.correct=search
    try:return solve(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis)
    finally:descent.correct=original
