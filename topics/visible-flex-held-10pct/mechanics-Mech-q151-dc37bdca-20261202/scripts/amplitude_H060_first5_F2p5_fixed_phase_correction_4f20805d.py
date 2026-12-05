"""Relax the measured first 5-degree phase point in the actual 3045-coordinate material space."""
import json
from pathlib import Path
import time

import numpy as np

import amplitude_H060_first5_F2p5_measured_coordinates_4f20805d as coordinates
import amplitude_actual_source_short_krylov_search_4f20805d as krylov
import amplitude_private_mapped_samples_4f20805d as transport

survey=coordinates.survey
radial,require=coordinates.radial,coordinates.require
METRICS=('C_mm','membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs',
         'quadrature_interior_abs','maximum_surface_abs','torque_Nm')


def assess(model,off,A,D,W,x,g):
    C,S=off+A@x
    pose=float(np.max(abs(model.gauge@x)))
    p=D.T@g
    ws=A[1]@W
    phase_force=float(ws@(W.T@g)/(ws@ws))
    return dict(C_mm=float(C),S_mm=float(S),torque_Nm=float(2*C*phase_force/1000.),
        projected_inf=float(np.max(abs(p))),projected_l2=float(np.linalg.norm(p)),
        retained_F5_projected_inf=float(np.max(abs(p[:-36]))),new_36_projected_inf=float(np.max(abs(p[-36:]))),
        pose_inf=pose,positive_amplitude=bool(C>1e-7),constraint_pose_pass=bool(max(abs(S),pose)<=1e-8))


def differences(old,new):
    values={}
    for k in METRICS:
        a=old.get(k,max(old['quadrature_exterior_abs'],old['quadrature_interior_abs']))
        b=new[k]
        absolute=abs(a-b)
        relative=absolute/abs(b) if b else (0. if absolute==0 else None)
        values[k]=dict(previous=float(a),current=float(b),absolute=float(absolute),relative=relative,
                       passes_2pct=bool(relative is not None and relative<=.02))
    return values


def witness(model,x):
    native=model.jets(x)
    checks=np.zeros(6)
    uidx=np.unique(np.linspace(0,len(model.grid.u)-1,9,dtype=int))
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            rows=np.flatnonzero((model.grid.side==side)&((model.grid.dq<0)==(chart=='shoulder')))
            ix=rows[np.linspace(0,len(rows)-1,4,dtype=int)]
            view=model.uncached_sample(chart,model.grid.q[ix],model.grid.u[uidx],side)
            target=native[:,ix][:,:,uidx]
            err=np.max(abs(view.jets(x)-target),axis=(1,2,3))/np.maximum(1.,np.max(abs(target),axis=(1,2,3)))
            checks=np.maximum(checks,err)
    require(np.max(checks)<=survey.angles.material.SAMPLER_GATE,'Corrected source field changed its actual six jets')
    return dict(native_sampled_six_jet_relative=checks.tolist(),physical_x_sha256=radial.digest(x),
                material_ring_q=model.grid.q[model.rings].tolist())


def restore(a,contract,tmp):
    if not a.resume:return
    path,m=survey.history.manifest_for(a,a.resume)
    require(m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args'],
            'Different 5-degree material correction')
    names=[n for n in m['outputs'] if n.startswith(('correction/','sources/')) or n=='correction_identity.json']
    root,proof=survey.archived.archive.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256']==radial.sha(path) and
            json.loads((root/'correction_identity.json').read_bytes())['contract']==contract,'Different corrected material chart')
    for name in names:
        if name!='correction_identity.json':
            survey.history.copy_member(root,a,name,proof['members'][name])


def checkpoint(a,rec,x,g,E,iteration):
    folder=a.out/'correction'
    folder.mkdir(exist_ok=True)
    digest=radial.digest(x)
    file=folder/(digest+'.npz')
    survey.checkpoint(file,contract=rec['contract'],iteration=iteration,x=x,g=g,energy_N_mm=np.asarray(E))
    old=rec.get('field')
    rec['field']=dict(member=str(file.relative_to(a.out)),x_sha256=digest,g_sha256=radial.digest(g),
                      sha256=radial.sha(file),iteration=iteration)
    radial.save(folder/'progress.json',rec)
    if old and old['member']!=rec['field']['member']:
        (a.out/survey.history.safe(old['member'])).unlink(missing_ok=True)


def resume_state(a,rec):
    z=rec['field']
    f=a.out/survey.history.safe(z['member'])
    require(radial.sha(f)==z['sha256'],'Different accepted nonlinear state')
    with np.load(f,allow_pickle=False) as data:
        x,g=data['x'].copy(),data['g'].copy()
        E=float(data['energy_N_mm'])
        require(str(data['contract'])==rec['contract'] and int(data['iteration'])==z['iteration'] and
                x.shape==g.shape==(3045,) and radial.digest(x)==z['x_sha256'] and
                radial.digest(g)==z['g_sha256'],'Different accepted source iterate')
    return x,g,E,z['iteration']


def work(a,p,tmp):
    require(all(radial.sha(a.base/n)==h for n,h in p['operators'].items()),'Changed measured physical operator')
    model,off,A,D,W,inv,start,grad,original,rules=coordinates.recover(a,p,tmp)
    contract=survey.history.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),
        screen=p['source'],original_field=radial.digest(start[:-36]),new_frame=p['members'],
        source_rules=[r.meta for r in rules],fixed_phase_deg=5.0,h_mm=model.h))
    restore(a,contract,tmp)
    radial.save(a.out/'correction_identity.json',dict(contract=contract,source=p['source'],
        original_field=radial.digest(start[:-36]),request_sha256=a.plan_sha,self_entry_sha256=radial.sha(Path(__file__))))
    cache=None
    try:
        try:
            cache=transport.MappedSampleCache(model,dict(contract=contract,coordinate_count=model.size),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample
            model.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        qs={('G'+str(r.meta['order'])):coordinates.column.Source(model,r,a,contract) for r in rules}
        progress=a.out/'correction'/'progress.json'
        if progress.exists():
            rec=json.loads(progress.read_bytes())
            require(rec['contract']==contract,'Different nonlinear checkpoint')
            x,g,E,first=resume_state(a,rec)
        else:
            x=start
            g=grad['G3']
            E=1000.*original['G3']['total_J']
            first=0
            rec=dict(contract=contract,history=[],original_material_field=radial.digest(start[:-36]),
                source_preconditioner=p['old_G3_tangent'],accepted_old_equilibrium_recomputed=False,
                old_source_natural_entries_reassembled=0,new_spectra=0)
            checkpoint(a,rec,x,g,E,first)
        for i in range(first,first+81):
            state=assess(model,off,A,D,W,x,g)
            require(state['constraint_pose_pass'] and state['positive_amplitude'] and
                    model.strains(x)['registration_min_eigen_mm2']>0,'Point left the interior registered phase section')
            if not rec['history'] or rec['history'][-1]['iteration']!=i:
                rec['history'].append(dict(iteration=i,energy_J=E/1000.,x_sha256=radial.digest(x),**state))
                radial.save(progress,rec)
            if state['projected_inf']<=radial.GATE:
                final={}
                for k,rule in qs.items():
                    obs,force,_=rule.evaluate(x)
                    sample=assess(model,off,A,D,W,x,force)
                    final[k]=dict(obs,**sample,source=rule.latest,
                        qualified=bool(sample['projected_inf']<=radial.GATE and sample['constraint_pose_pass'] and
                                       sample['positive_amplitude'] and obs['min_area_ratio']>0))
                compared={k:differences(original[k],v) for k,v in final.items()}
                between=differences(final['G3'],final['G5'])
                source_ok=all(v['qualified'] for v in final.values())
                passed=source_ok and all(v['passes_2pct'] for v in between.values()) and all(
                    v['passes_2pct'] for row in compared.values() for v in row.values())
                radial.save(a.out/'first5_corrected_material_response.json',dict(contract=contract,field=rec['field'],
                    degree=5.,h_mm=model.h,physical_coordinates=model.size,fixed_S_allowed=D.shape[1],
                    achieved_source_stationarity=source_ok,G3=final['G3'],G5=final['G5'],old_to_new=compared,
                    source_pair=between,qualified_adjacent_responses=passed,
                    source_measures_at_changed_field=bool(radial.digest(x)!=radial.digest(start)),
                    field_witness=witness(model,x),complete_deformed_stability_classified=False))
                return
            if i==first+80 or time.monotonic()>=a.deadline:
                raise TimeoutError('Saved the last accepted positive phase state and its G3 gradient')
            pforce=D.T@g
            proposal,actions,reason=krylov.krylov(qs['G3'],x,D,pforce,inv,a.deadline)
            directions=[]
            if proposal is not None:directions.append(('current_G3_short_PCG',proposal))
            directions.append(('old_G3_and_natural_preconditioner',-(inv@pforce)))
            accepted=False
            for method,dz in directions:
                dx=D@dz
                slope=float(pforce@dz)
                if not np.isfinite(slope) or slope>=0:continue
                dc=float(A[0]@dx)
                cap=min(1.,state['C_mm']/-dc) if dc<0 else 1.
                for t in cap*.5**np.arange(18):
                    trial=x+t*dx
                    if off[0]+A[0]@trial<=1e-7:continue
                    obs,newg,_=qs['G3'].evaluate(trial)
                    val=1000.*obs['total_J']
                    if not np.isfinite(val) or obs['min_area_ratio']<=0:continue
                    next_state=assess(model,off,A,D,W,trial,newg)
                    decrease=val<E and val<=E+1e-4*t*slope
                    roundoff=abs(val-E)<=5e-12*max(1.,abs(E)) and next_state['projected_inf']<state['projected_inf']
                    if next_state['constraint_pose_pass'] and (decrease or roundoff):
                        rec['history'][-1].update(method=method,step=float(t),source_slope_Nmm=slope,
                            pcg_actions=actions,pcg_stop=reason,trial_source=qs['G3'].latest)
                        x,g,E=trial,newg,val
                        checkpoint(a,rec,x,g,E,i+1)
                        accepted=True
                        break
                if accepted:break
            if not accepted:
                rec['stop']='source line search exhausted'
                radial.save(progress,rec)
                return
    finally:
        if cache is not None:cache.close()


if __name__=='__main__':
    import py_compile
    for name in (__file__,coordinates.__file__):py_compile.compile(name,doraise=True)
    survey.archived.bind(survey.cli.main,work=work)()
