"""Correct the two actual 0.1-mm shoulder fields in the 4239-coordinate fixed-material space."""
import argparse
from pathlib import Path
import json
import shutil
import tempfile
import time
import numpy as np

import amplitude_H010_distal_shoulder_fields_4f20805d as inputs
import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
from amplitude_actual_canonical_F5_first_point_4f20805d import native_preconditioner
import amplitude_H010_distal_shoulder_subspace_4f20805d as border

orbits,paths,original,radial,nested = inputs.orbits,inputs.paths,inputs.wide.original,inputs.radial,inputs.nested
angles,anchors,require,signed = orbits.angles,orbits.anchors,inputs.require,inputs.signed
write = anchors.write
PEAK_FIELDS = {'middle':('mid','quadrature_mid_abs'),'exterior':('exterior','quadrature_exterior_abs'),
               'interior':('interior','quadrature_interior_abs'),'both_faces':('surface','maximum_surface_abs')}


def restore(a, contract, tmp):
    if not a.resume:
        return
    run,attempt,name,_,_=a.resume.split('/')
    mf=json.loads((a.base/'results'/'runs'/run/f'extension-{attempt}-{name}'/'run.json').read_bytes())
    require(mf['script_sha256']==radial.sha(Path(__file__)),'Wrong signed continuation program')
    members=mf['outputs']
    keep={n for n in members if n in ('source.json','physical_metric.json','summary.json') or
          n.startswith(('reference_matrices/','reference_cache/native_preconditioner/')) or
          n.endswith(('/progress.json','/cursor.json','/first_block_validation.json','/result.json',
                      '/corrector_resume_cache.json','/corrector_resume_cache.npz'))}
    root,proof=original.spectra.fetch_members(a,a.resume,sorted(keep),tmp)
    require(json.loads((root/'source.json').read_bytes())['contract']==contract,'Changed source or materials on resume')
    more=set()
    for n in keep:
        if n.endswith('/progress.json'):
            rec=json.loads((root/n).read_bytes())
            more.update([rec['field']['member'],rec['sample_witness']['file']])
        if n.endswith('/cursor.json'):
            rec=json.loads((root/n).read_bytes())
            more.add(str(Path(n).parent/rec['file']))
    if more:
        original.spectra.fetch_members(a,a.resume,sorted(more),tmp)
    for n in keep|more:
        dst=a.out/n
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root/n,dst)


def measured(model,solver,lower,item,x,raw):
    result,ok=paths.shared.row_status(model,lower,solver,item,x,raw)
    result['retained_3975_projected_inf']=result.pop('old_L1_reference_projected_inf')
    result['retained_3975_affine_lift_reactions_N']=result.pop('old_L1_affine_lift_reactions_N')
    result['maximum_surface_abs']=max(result['quadrature_exterior_abs'],result['quadrature_interior_abs'])
    return result,ok


def add_traces(obs, trace):
    out=obs.copy()
    for _,(kind,metric) in PEAK_FIELDS.items():
        out[metric]=max(obs[metric],trace[kind]['value'])
    return out



def report(a, key, item, model, solver, lower, phase, field, rec, old128, new_odd):
    lo,ok128=measured(model,solver,lower,item,field,dict(gradient=old128['gradient'],observables=angles.observed(old128)))
    joined,ok256=measured(model,solver,lower,item,field,angles.joined(old128,new_odd))
    g3=rec['G3'].copy()
    g3['retained_3975_projected_inf']=g3.pop('old_L1_reference_projected_inf')
    g3['retained_3975_affine_lift_reactions_N']=g3.pop('old_L1_affine_lift_reactions_N')
    g3['maximum_surface_abs']=max(g3['quadrature_exterior_abs'],g3['quadrature_interior_abs'])
    parent=item['document']
    prior_obs=parent['source_G5_256']
    prior_peaks=parent['G5_256_peaks_including_material_traces']
    x_same=radial.digest(field)==radial.digest(item['x'])
    if x_same:
        fine_trace={**joined,**prior_peaks}
        trace_origin='same six-jet field on the retained wide basis'
    else:
        fine_trace=add_traces(joined,original.local.trace_peaks(model,field,256))
        trace_origin='new G5/256 extrema including both exact equator traces and both control rings'
    source_peaks={m:fine_trace[m] for _,m in PEAK_FIELDS.values()}
    out=dict(contract=rec['contract'],case=key,h_mm=item['h'],control=item['row'],parent=parent['actual_field'],
        parent_point_sha256=item['point'],actual_field=rec['field'],same_physical_parent=x_same,
        trace_origin=trace_origin,G5_256_peaks_including_material_traces=source_peaks,
        source_G3=g3,source_G5_128=lo,source_G5_256=joined,original_3975_G5_256=prior_obs,
        G3_vs_G5_same_128=anchors.compare(g3,lo),G5_128_vs_256=anchors.compare(lo,joined),
        space_3975_to_4239_same_G5_256=anchors.compare({**prior_obs,**prior_peaks},fine_trace),
        complete_and_retained_stationarity=dict(G3=rec['G3_valid'],G5_128=ok128,G5_256=ok256),
        independent_material_phase_or_M_qualification=False,deformed_stability_assessed=False,
        original_active_constraints_preserved=True,source_accumulators=phase,
        corrector_history_schema={'retained_L1_inf':'retained 3975-coordinate shoulder model'})
    path=a.out/'points'/key/'result.json'
    write(path,out)
    return dict(result=str(path.relative_to(a.out)),sha256=radial.sha(path),
                source_stationarity=bool(rec['G3_valid'] and ok128 and ok256),field=rec['field'])


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['sources'].items()),'Changed physical implementation')
    prototype,rules,basis,items,parent_matrices,source,exact=inputs.prepare(a,p,tmp)
    fields={k:{'original':v['document']['actual_field'],'x':radial.digest(v['x']),
               'point':v['point']} for k,v in items.items()}
    sig=nested.signature(dict(request=a.plan_sha,entry=radial.sha(Path(__file__)),parents=fields,
                              indices=basis['physical_parent_index_sha256'],knots=[b['actual_q'] for b in basis['bands']]))
    restore(a,sig,tmp)
    write(a.out/'source.json',dict(contract=sig,old_contract=source['contract'],space=basis,parents=fields,
        radial_rules=[rule.meta for rule in rules],meridional_axis='3975 to 4239 using two overlapping material bands selected by the two actual 0.1-mm fields',
        fixed_phase_dictionary='original F15',size='H150',material_rings=source['material_rings']))
    bank=radial.SplitQuadrature(prototype,rules[0],not a.stream)
    ident=nested.signature(dict(contract=sig,source_rule=rules[0].meta,
        geometry=paths.sweeps.bank.layout(prototype),old={k:radial.digest(v) for k,v in parent_matrices.items()}))
    if not exact and not (a.out/'reference_matrices'/ident/'index.json').is_file():
        orbits.portable_metric(a,prototype.parent,rules[0],parent_matrices,sorted({v['h'] for v in items.values()}),sig)
    components,metric=border.enlarged(a,bank,prototype,parent_matrices['direct'],None,ident)
    del parent_matrices
    write(a.out/'physical_metric.json',dict(reference=ident,extended=metric,natural_reference_only=True,h_mm=.1,
        coefficients_from_actual_3975_components=True))
    a.current_G3_layout=nested.signature(dict(rule=rules[0].meta,reference=ident))
    init=angles.fields.physical(a,a.out/'embedded_G3',prototype,rules[0],sig,items,prepared=bank)
    corrector,execution=numeric.adapted_corrector(
        dict(execution_entry_sha256=radial.sha(Path(__file__)),execution_parameter_sha256=a.plan_sha),
        dict(adapter_sha256=p['sources']['scripts/'+Path(numeric.__file__).name],
             original_corrector_sha256=numeric.ORIGINAL_SHA256,only_actual_same_state_resume=True,reserve_free_GiB=1))
    write(a.out/'corrector_execution.json',execution)
    statuses={}
    complete={}
    for h in sorted({v['h'] for v in items.values()}):
        model,solver,lower=paths.shared.make_solvers(prototype,h,components['direct'],None)
        coarse=paths.sweeps.MaterialRule(bank,model)
        native=None
        good={}
        for k,v in items.items():
            if v['h']!=h:
                continue
            folder=a.out/'points'/k
            folder.mkdir(exist_ok=True,parents=True)
            embedded,ok=measured(model,solver,lower,v,v['x'],init[k])
            old=v['document']['source_G3']
            for name in ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'):
                require(abs(embedded[name]-old[name])<=1e-13+1e-7*abs(old[name]),'Changed physical wide parent field '+k+' '+name)
            require(max(abs(embedded[n]-old[n]) for n in ('C_mm','S_mm'))<1e-8,'Different material controls')
            write(folder/'initial.json',dict(observables=embedded,qualifies_new_space=ok,sixjet=v['transfer']))
            parent=v['document']['actual_field']
            node=nested.signature(dict(request=sig,state=v['point']))
            rec=dict(contract=node,original=v['document']['contract'],actual_previous_parent=parent,history=[])
            pending=json.loads((folder/'progress.json').read_bytes()) if (folder/'progress.json').is_file() else {}
            sealed=pending.get('status') in ('G3_assessed','G3_line_search_stalled','G3_physical_check_failed')
            if native is None and not sealed and (not ok or pending):
                native=native_preconditioner(a,model,nested.signature(dict(source=sig,reference=ident,h_mm=h)))
            x,rec=corrector.correct(a,folder,rec,v['x'],v['row'],solver,lower,coarse,native,init[k])
            statuses[k]=dict(status=rec['status'],field=rec['field'],source_G3_qualified=rec['G3_valid'])
            if rec['G3_valid']:
                if 'B_registered_rms_mm' not in rec['G3']:
                    if radial.digest(x)==init[k]['identity']:
                        reg=init[k]['observables']
                    elif coarse.good_registration and coarse.good_registration[0]==radial.digest(x):
                        reg=coarse.good_registration[1]
                    else:
                        reg={}
                    rec['G3'].update({t:value for t,value in reg.items() if t.startswith('B_')})
                good[k]=dict(x=x,h=h,rec=rec)
        del native
        odd=angles.half.half_rule(rules[1])
        stages=[]
        for label,rule in (('G5_even',rules[1]),('G5_odd',odd)):
            raw=angles.fields.physical(a,a.out/label,prototype,rule,sig,good)
            stages.append({k:(angles.read_raw(a.out,Path(label)/v['accumulator'],v['accumulator'],model.size)[0],
                              str(Path(label)/v['accumulator'])) for k,v in raw.items()})
        for k,v in good.items():
            lo,ff=stages[0][k]
            hi,gg=stages[1][k]
            complete[k]=report(a,k,items[k],model,solver,lower,dict(even=ff,odd=gg),v['x'],v['rec'],lo,hi)
        write(a.out/'summary.json',dict(contract=sig,original_source_count=len(items),G3_states=statuses,
                                       final=complete,all_requested_returned=len(complete)==len(items)))
        del model,solver,lower,coarse


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('out','cache','grid-dir','plan'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--minutes',type=float,default=265)
    p.add_argument('--max-steps',type=int,default=75)
    p.add_argument('--stream',action='store_true')
    p.add_argument('--resume')
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    require(0<a.minutes<float('inf') and a.max_steps>0,'Invalid time or iteration budget')
    plan=signed(a.base,str(a.plan),a.plan_sha)
    a.deadline=time.monotonic()+60*a.minutes
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,plan,Path(tmp))
    except TimeoutError as e:
        write(a.out/'incomplete.json',dict(status='time_budget',reason=str(e)))
    except Exception as e:
        write(a.out/'incomplete.json',dict(status='failure',reason=str(e),exception=type(e).__name__))
        raise


if __name__=='__main__':
    main()
