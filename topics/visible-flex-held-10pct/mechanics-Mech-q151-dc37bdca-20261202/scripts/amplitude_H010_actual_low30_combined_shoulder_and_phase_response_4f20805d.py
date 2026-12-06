"""Re-equilibrate the signed 30-degree H010 interior field with 264 radial and 36 material directions."""
from copy import copy
import json
from pathlib import Path
import time
from types import SimpleNamespace

import numpy as np

import amplitude_H010_low30_original_field_added_work_and_natural_blocks_4f20805d as sweep

src=sweep.source
retained,owner,phase,radial,require=src.retained,src.owner,src.phase,src.radial,src.require
correct=phase.correction
TAGS=('G3','G5_even','G5_odd')
ENERGIES=('membrane_J','bending_J','total_J')
PEAKS=('quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs')


def restore(a,identity,tmp):
    if not a.resume:return
    meta,m=phase.history.manifest_for(a,a.resume)
    require(m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args'],
            'Different H010 joint correction producer')
    names=[n for n in m['outputs'] if n=='combined_identity.json' or n.startswith(('joined_source/','correction/','actual_sources/'))]
    root,doc=phase.survey.archived.archive.fetch_members(a,a.resume,names,tmp)
    require(doc['receipt_sha256']==radial.sha(meta) and json.loads((root/'combined_identity.json').read_bytes())==identity,
            'Different surveyed fields or physical coordinates')
    for n in names:phase.history.copy_member(root,a,n,doc['members'][n])


def allowed(model,oldsolver,oldmap,rr,aa):
    H=model._reference
    order=np.r_[oldmap,rr,aa]
    perm=SimpleNamespace(size=len(order),gauge=model.gauge[:,order])
    receipt=owner.geometry.natural.extend(perm,H[np.ix_(order,order)],oldsolver)
    W=np.empty_like(perm.whitening);W[order]=perm.whitening
    model.whitening=W;model.whitening_min=perm.whitening_min;model.last_whitened_min=perm.last_whitened_min
    solver=radial.PathSolver(model,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    off,A,_,_,_,_,D,_=solver.control(30,False)
    require(W.shape==(4035,4029) and D.shape==(4035,4028) and
            max(np.max(np.abs(model.gauge@W)),np.max(np.abs(model.gauge@D)),np.max(np.abs(A[1]@D)))<=1e-8,
            'The enlarged positive-amplitude field does not have the original seven equilibrium restrictions')
    return solver,off,A,D,W,receipt


def assessed(model,off,A,D,W,x,g,obs):
    C,S=off+A@x
    pose=float(np.max(np.abs(model.gauge@x)))
    proj=D.T@g
    row=A[1]@W
    sf=float(row@(W.T@g)/(row@row))
    valid=bool(C>1e-7 and max(abs(S),pose)<1e-8 and obs['min_area_ratio']>0)
    return dict(obs,C_mm=float(C),S_mm=float(S),S_constraint_reaction_N=sf,torque_Nm=float(2*C*sf/1000.),
                pose_inf=pose,constraint_pose_pass=valid,projected_inf=float(np.max(np.abs(proj))),
                projected_l2=float(np.linalg.norm(proj)),qualified=valid and np.max(np.abs(proj)).item()<=radial.GATE)


def relax(a,model,rule,other,initial,initial_gradient,initial_obs,off,A,D,W,x0,tag,contract):
    location=copy(a);location.out=a.out/'correction'/tag;location.out.mkdir(parents=True,exist_ok=True)
    ptr=location.out/'correction/progress.json'
    if ptr.is_file():
        rec=json.loads(ptr.read_bytes())
        require(rec['contract']==contract and rec['parent_x']==radial.digest(x0),'Different source-stage parent')
        resume=phase.translated(correct.resume_state,[('(3045,)','(4035,)')])
        x,g,E,index=resume(location,rec)
    else:
        x=x0
        if np.array_equal(x,initial):
            g=initial_gradient;E=1000.*initial_obs['total_J']
        else:
            ob,g,_=rule.evaluate(x);E=1000.*ob['total_J']
        index=0;rec=dict(contract=contract,parent_x=radial.digest(x0),history=[])
        correct.checkpoint(location,rec,x,g,E,index)
    for i in range(index,index+a.max_steps+1):
        state=assessed(model,off,A,D,W,x,g,dict(min_area_ratio=1.))
        require(state['constraint_pose_pass'] and model.strains(x)['registration_min_eigen_mm2']>0,
                'Left the registered positive-amplitude branch')
        if state['qualified']:return x,rec
        if i==index+a.max_steps or time.monotonic()>=a.deadline:
            raise TimeoutError('Saved actual '+tag+' field and its current gradient')
        v=D.T@g
        dz,actions,why=correct.krylov.krylov(rule,x,D,v,phase.NaturalInverse(),a.deadline)
        directions=[] if dz is None else [('current_source_PCG',dz)]
        directions.append(('natural_gradient',-v))
        accepted=False
        for method,step in directions:
            change=D@step;slope=float(v@step);dc=float(A[0]@change)
            if not np.isfinite(slope) or slope>=0:continue
            cap=min(1.,float(state['C_mm'])/-dc) if dc<0 else 1.
            for scale in cap*.5**np.arange(18):
                trial=x+scale*change
                if off[0]+A[0]@trial<=1e-7:continue
                ob,fg,_=rule.evaluate(trial)
                st=assessed(model,off,A,D,W,trial,fg,ob)
                val=float(1000.*ob['total_J'])
                armijo=val<E and val<=E+1.e-4*scale*slope
                rounded=abs(val-E)<=5.e-12*max(1.,abs(E)) and st['projected_inf']<state['projected_inf']
                if not (np.isfinite(val) and st['constraint_pose_pass'] and (armijo or rounded)):continue
                rec['history'].append(dict(iteration=i,method=method,parent=radial.digest(x),
                    current=radial.digest(trial),energy_J=ob['total_J'],maximum_projected_force=st['projected_inf'],
                    step=float(scale),slope_Nmm=slope,source=rule.latest,pcg_stop=why,pcg_actions=actions))
                x,g,E=trial,fg,val
                correct.checkpoint(location,rec,x,g,E,i+1)
                accepted=True
                break
            if accepted:break
        if not accepted:
            rec['stop']='source line search exhausted';radial.save(ptr,rec)
            return x,rec


def work(a,p,tmp):
    require(radial.sha(a.plan)==a.plan_sha and all(radial.sha(a.base/n)==h for n,h in p['operators'].items()),
            'Different physical implementation or source registration')
    a.tmp=tmp
    model,old,solver,rules,res,z,g,oldmap,rr,aa,geom=src.prepare(a,p,tmp)
    cache=None
    try:
        try:
            cache=correct.transport.MappedSampleCache(model,dict(plan=a.plan_sha,physical=4035),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample;model.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'mapped_samples_unavailable.json',dict(reason=str(exc)))
        final(a,p,tmp,model,old,solver,rules,res,z,g,oldmap,rr,aa,geom)
    finally:
        model.sample_cache=None
        if cache is not None:cache.close()


def final(a,p,tmp,model,old,solver,rules,res,z,g,oldmap,rr,aa,geom):
    odd=owner.geometry.wide.angles.half.half_rule(rules[1])
    rules=dict(zip(TAGS,(*rules,odd),strict=True))
    identity=dict(request=a.plan_sha,entry=radial.sha(Path(__file__)),parent=res['field'],source=res['contract'],
                  wide_parent_index=geom['physical_parent_index_sha256'],retained_indices=radial.digest(oldmap),
                  shoulder_matrix=p['shoulder_index'],midpoint_plan=p['midpoint_plan'],
                  h_mm=.1,degree=30,control=res['control'],added_radial=264,added_material=36,
                  old_physical=3735,new_physical=4035)
    contract=owner.geometry.signature(identity)
    restore(a,identity,tmp);radial.save(a.out/'combined_identity.json',identity)
    initial={};records={}
    def embedded(tag):
        if tag not in initial:
            initial[tag],records[tag]=sweep.measure(a,model,rules[tag],tag,contract,z,g[tag],
                oldmap,rr,aa,res['measured'][tag],tag=='G3')
        return initial[tag]
    embedded('G3')
    full,off,A,D,W,chart=allowed(model,solver,oldmap,rr,aa)
    embedded('G5_even')
    report=dict(contract=contract,original_field=res['field'],source_axes={k:r.meta for k,r in rules.items()},
        geometry=geom,dimensions=[3735,4035],fixed_S_allowed=[3728,4028],natural=chart,embedded_sources=records,
        initial={k:assessed(model,off,A,D,W,z,f,res['measured'][k]) for k,f in initial.items()})
    dest=a.out/'H010_low30_combined_shoulder_and_material_response.json';radial.save(dest,report)
    qs={}
    for tag,q in rules.items():
        child=copy(a);child.out=a.out/'actual_sources'/tag;child.out.mkdir(parents=True,exist_ok=True)
        qs[tag]=owner.column.Source(model,q,child,owner.geometry.signature([contract,tag]))
    def real(tag,x):
        if np.array_equal(x,z):
            obs={k:res['measured'][tag][k] for k in (*ENERGIES,*PEAKS,'min_area_ratio')}
            return obs,embedded(tag)
        obs,force,_=qs[tag].evaluate(x)
        return obs,force
    current=z
    stages=[]
    for tag in ('G3','G5_even'):
        obs,force=real(tag,current)
        if not assessed(model,off,A,D,W,current,force,obs)['qualified']:
            current,rec=relax(a,model,qs[tag],qs,z,initial[tag],res['measured'][tag],off,A,D,W,
                              current,tag,owner.geometry.signature([contract,tag]))
            stages.append(dict(tag=tag,last=rec['field'],stop=rec.get('stop')))
            obs,force=real(tag,current)
            if not assessed(model,off,A,D,W,current,force,obs)['qualified']:
                report.update(stage='current source unresolved',stages=stages,last_field=radial.digest(current))
                radial.save(dest,report);return
    vals={tag:real(tag,current) for tag in TAGS}
    combo={k:.5*(vals['G5_even'][0][k]+vals['G5_odd'][0][k]) for k in ENERGIES}
    combo.update({k:max(vals['G5_even'][0][k],vals['G5_odd'][0][k]) for k in PEAKS})
    combo['min_area_ratio']=min(vals['G5_even'][0]['min_area_ratio'],vals['G5_odd'][0]['min_area_ratio'])
    vals['G5_256']=(combo,.5*(vals['G5_even'][1]+vals['G5_odd'][1]))
    final={k:assessed(model,off,A,D,W,current,f,o) for k,(o,f) in vals.items()}
    trace=owner.geometry.wide.original.local.trace_peaks(model,current,256)
    previous=owner.geometry.wide.add_traces(res['measured']['G5_256'],res['physical_trace'])
    next_=owner.geometry.wide.add_traces(final['G5_256'],trace)
    qualified=all(final[t]['qualified'] for t in ('G3','G5_even','G5_256'))
    saved=a.out/'actual_joint_field.npz'
    shared=src.shared
    shared.mid.checkpoint(saved,contract=contract,x=current,g3=vals['G3'][1],g5_even=vals['G5_even'][1],
                          g5_odd=vals['G5_odd'][1])
    report.update(stage='actual adjacent joint field measured',actual_field=dict(member=saved.name,sha256=radial.sha(saved),
        x_sha256=radial.digest(current)),source_stationarity=qualified,source_observations=final,stages=stages,
        G3_to_G5_even=owner.compare(final['G3'],final['G5_even']),G5_even_to_G5_256=owner.compare(final['G5_even'],final['G5_256']),
        old_to_new_G5_even_same_rule=owner.compare(res['measured']['G5_even'],final['G5_even']),
        old_to_new_G5_256_with_equator_and_ring_traces=owner.compare(previous,next_),current_trace=trace,
        six_jet_witness=correct.witness(model,current),new_stability_spectrum=None,
        scope='The two sets of virtual work are recorded separately. The actual response comparison enlarges both physical direction sets together.')
    radial.save(dest,report)


if __name__=='__main__':
    retained.low.native.bind(retained.event.main,work=work,__file__=__file__)()
