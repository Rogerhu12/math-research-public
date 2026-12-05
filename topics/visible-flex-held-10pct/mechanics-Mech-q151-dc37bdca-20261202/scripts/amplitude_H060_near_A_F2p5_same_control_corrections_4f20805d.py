"""Check the material-spacing axis at the three measured near-A controls on the H060 outgoing path."""
from copy import copy
import json
from pathlib import Path
import time

import numpy as np

import amplitude_H060_F2p5_measured_near_A_fields_4f20805d as material
import amplitude_H060_first5_F2p5_fixed_phase_correction_4f20805d as first

survey,radial,require=first.survey,first.radial,first.require


class Source(first.coordinates.column.Source):
    def __init__(self,model,rule,a,contract,item):
        super().__init__(model,rule,a,contract)
        self.label='G'+str(rule.meta['order'])
        self.item=item

    def evaluate(self,x,probes=()):
        if not np.array_equal(x,self.item['x']):
            return super().evaluate(x,probes)
        require(not probes,'Unexpected physical response at the embedded field')
        label=self.label
        q=self.item['point'][label]
        obs={n:q[n] for n in ('membrane_J','bending_J','total_J','quadrature_mid_abs',
            'quadrature_exterior_abs','quadrature_interior_abs','min_area_ratio')}
        obs['maximum_surface_abs']=max(obs['quadrature_exterior_abs'],obs['quadrature_interior_abs'])
        self.latest=dict(embedded_field_read=True,original=self.item['point'][label+'_force'],
                         added=self.item[label+'_proof'])
        return obs,self.item[label+'_full'],[]


def read_pair(model,off,A,D,W,qs,x,item):
    final={}
    for label,q in qs.items():
        obs,g,_=q.evaluate(x)
        state=first.assess(model,off,A,D,W,x,g)
        ok=state['projected_inf']<=radial.GATE and state['constraint_pose_pass'] and state['positive_amplitude'] and obs['min_area_ratio']>0
        final[label]=dict(obs,**state,source=q.latest,qualified=bool(ok))
    compare={k:first.differences(item['point'][k],v) for k,v in final.items()}
    between=first.differences(final['G3'],final['G5'])
    passed=all(v['qualified'] for v in final.values()) and all(z['passes_2pct'] for tab in [*compare.values(),between] for z in tab.values())
    return final,compare,between,passed


def correct(a,contract,degree,model,solver,D5,W,old_inverse,rules,item):
    off,A,D,inverse,frame=material.fixed_phase(model,solver,D5,W,old_inverse,degree)
    qs={'G'+str(r.meta['order']):Source(model,r,a,contract,item) for r in rules}
    progress=a.out/'correction'/'progress.json'
    if progress.exists():
        rec=json.loads(progress.read_bytes())
        require(rec['contract']==contract and rec['original_F5_field']==item['point']['field']['x_sha256'],'Different saved phase control')
        x,g,E,i0=first.resume_state(a,rec)
    else:
        x=item['x'];g=item['G3_full'];E=1000.*item['point']['G3']['total_J'];i0=0
        rec=dict(contract=contract,degree=degree,original_F5_field=item['point']['field']['x_sha256'],
                 original_F5_parent=item['point']['actual_previous_parent'],history=[],active_source='G3',
                 natural_complement=frame,search_reference='Positive tangent from the measured five-degree G3 field, projected as a preconditioner.',
                 initial_G3=first.assess(model,off,A,D,W,x,g),
                 initial_G5=first.assess(model,off,A,D,W,x,item['G5_full']))
        first.checkpoint(a,rec,x,g,E,0)
    for i in range(i0,i0+81):
        lab=rec['active_source'];q=qs[lab]
        state=first.assess(model,off,A,D,W,x,g)
        require(state['constraint_pose_pass'] and state['positive_amplitude'] and model.strains(x)['registration_min_eigen_mm2']>0,
                'Current source field left its fixed phase or positive-amplitude interior')
        if not rec['history'] or (rec['history'][-1]['iteration'],rec['history'][-1]['source'])!=(i,lab):
            rec['history'].append(dict(iteration=i,source=lab,energy_J=E/1000.,x_sha256=radial.digest(x),**state))
            radial.save(progress,rec)
        if state['projected_inf']<=radial.GATE:
            final,changes,pair,pass_all=read_pair(model,off,A,D,W,qs,x,item)
            if lab=='G3' and not final['G5']['qualified']:
                obs,g,_=qs['G5'].evaluate(x)
                E=1000.*obs['total_J'];rec['active_source']='G5'
                first.checkpoint(a,rec,x,g,E,i+1)
                continue
            result=dict(contract=contract,degree=degree,wall_mm=model.h,original_F5_field=rec['original_F5_field'],
                corrected_field=rec['field'],G3=final['G3'],G5=final['G5'],old_to_new=changes,
                source_pair=pair,qualified_adjacent_responses=pass_all,initial_G3=rec['initial_G3'],initial_G5=rec['initial_G5'],
                source_stationarity_both=all(v['qualified'] for v in final.values()),physical_coordinates=model.size,
                fixed_S_allowed=D.shape[1],field_witness=first.witness(model,x),
                current_field_full_stability_computed=False,tests_same_control_from_original_measured_field=True)
            radial.save(a.out/'response.json',result)
            return
        if i>=i0+80 or time.monotonic()>=a.deadline:
            raise TimeoutError('Saved the current source field for this fixed phase')
        pforce=D.T@g
        direction,actions,reason=first.krylov.krylov(q,x,D,pforce,inverse,a.deadline)
        choices=[] if direction is None else [('current_source_short_PCG',direction)]
        choices.append(('transported_positive_search',-(inverse@pforce)))
        accepted=False
        for method,dz in choices:
            dx=D@dz;slope=float(pforce@dz)
            if not np.isfinite(slope) or slope>=0:continue
            dc=float(A[0]@dx)
            cap=min(1.,state['C_mm']/-dc) if dc<0 else 1.
            for t in cap*.5**np.arange(18):
                trial=x+t*dx
                if off[0]+A[0]@trial<=1e-7:continue
                obs,newg,_=q.evaluate(trial)
                val=1000.*obs['total_J']
                if not np.isfinite(val) or obs['min_area_ratio']<=0:continue
                nxt=first.assess(model,off,A,D,W,trial,newg)
                decrease=val<E and val<=E+1e-4*t*slope
                roundoff=abs(val-E)<=5e-12*max(1.,abs(E)) and nxt['projected_inf']<state['projected_inf']
                if nxt['constraint_pose_pass'] and (decrease or roundoff):
                    rec['history'][-1].update(method=method,step=float(t),slope_Nmm=slope,HVPs=actions,
                                              search_stop=reason,trial_source=q.latest)
                    x,g,E=trial,newg,val
                    first.checkpoint(a,rec,x,g,E,i+1)
                    accepted=True
                    break
            if accepted:break
        if not accepted:
            rec['stop']='source line search exhausted'
            radial.save(progress,rec)
            return


def restore(a,contract,tmp):
    if not a.resume:return
    path,m=survey.history.manifest_for(a,a.resume)
    require(m['script_sha256']==radial.sha(Path(__file__)) and a.plan_sha in m['job']['args'],'Different grouped phase request')
    names=[n for n in m['outputs'] if n=='phase_fields_identity.json' or n.startswith(('initial_work/','phases/'))]
    require('phase_fields_identity.json' in names,'No registered grouped history')
    saved,proof=survey.archived.archive.fetch_members(a,a.resume,names,tmp)
    require(proof['receipt_sha256']==radial.sha(path) and
            json.loads((saved/'phase_fields_identity.json').read_bytes())['contract']==contract,'Different grouped material source')
    for n in names:
        if n!='phase_fields_identity.json':survey.history.copy_member(saved,a,n,proof['members'][n])


def work(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Changed material field reader or corrector')
    contract=survey.history.nested.signature([a.plan_sha,radial.sha(Path(__file__)),p['history_producer'],p['points']])
    restore(a,contract,tmp)
    radial.save(a.out/'phase_fields_identity.json',dict(contract=contract,entry_sha256=radial.sha(Path(__file__)),request_sha256=a.plan_sha))
    model,solver,D5,W,inverse,rules=material.recover_frame(a,p,tmp)
    points=material.fields(a,p,tmp)
    cache=None
    try:
        try:
            cache=first.transport.MappedSampleCache(model,dict(contract=contract,physical_coordinates=3045),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample
            model.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        proofs={}
        for rule in rules:
            proof=material.measure_new_work(a,model,rule,points,contract)
            proofs['G'+str(rule.meta['order'])]=proof
        report=dict(contract=contract,initial_source_work=proofs,controls={},source_natural_entries_reassembled=0,
                    original_F5_equilibria_recomputed=False,independent_comparisons_at_measured_history_controls=True)
        for i,(degree,item) in enumerate(points.items()):
            local=copy(a)
            local.out=a.out/'phases'/str(degree)
            local.out.mkdir(parents=True,exist_ok=True)
            local.deadline=time.monotonic()+max(0.,a.deadline-time.monotonic())/(len(points)-i)
            node=survey.history.nested.signature([contract,degree,item['point']['field'],item['point']['node_contract']])
            file=local.out/'response.json'
            if not file.exists():
                try:correct(local,node,degree,model,solver,D5,W,inverse,rules,item)
                except TimeoutError as exc:report['controls'][degree]=dict(status='time_budget',detail=str(exc))
            if file.exists():
                value=json.loads(file.read_bytes())
                require(value['contract']==node and value['original_F5_field']==item['point']['field']['x_sha256'],
                        'Different completed angular control')
                report['controls'][degree]=dict(status='measured',response_sha256=radial.sha(file),
                    source_stationarity_both=value['source_stationarity_both'],
                    qualified_adjacent_responses=value['qualified_adjacent_responses'])
            elif degree not in report['controls']:
                report['controls'][degree]=dict(status='stored_source_line_search_stop')
            radial.save(a.out/'material_near_A_summary.json',report)
    finally:
        model.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    import py_compile
    for n in (__file__,material.__file__,first.__file__):py_compile.compile(n,doraise=True)
    survey.archived.bind(survey.cli.main,work=work)()
