"""Correct the five open L3 meridian comparisons from their signed H150 or D150 physical fields."""
from copy import copy
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
import json

import amplitude_H010_distal_shoulder_relaxation_4f20805d as archive
import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
import amplitude_remaining_five_wide_source_inputs_4f20805d as inputs

wide=inputs.wide
signed,write,require,radial,nested=wide.signed,wide.write,wide.require,wide.radial,wide.nested
paths,angles=wide.paths,wide.angles


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==s for k,s in p['sources'].items()),'Different physical code')
    model,rules,basis,items,parent,source,exact=inputs.inputs(a,p,tmp)
    fields={k:dict(point=v['prior']['state_receipt_sha256'],parent=v['state']['field'],embedded=radial.digest(v['x'])) for k,v in items.items()}
    ident=nested.signature(dict(request=a.plan_sha,entry=radial.sha(Path(__file__)),parents=fields,
                                 parent_indices=basis['physical_parent_index_sha256'],bands=[v['actual_q'] for v in basis['bands']]))
    old_restore=FunctionType(archive.restore.__code__,dict(archive.restore.__globals__,__file__=__file__))
    old_restore(a,ident,tmp)
    write(a.out/'source.json',dict(contract=ident,old_contract=source['contract'],space=basis,parents=fields,
        radial_rules=[r.meta for r in rules],size=p['size'],fixed_phase_dictionary='original F15',
        material_rings=source['material_ring_q'],original_peak_locations=p['distribution']))
    hs=sorted({v['h'] for v in items.values()})
    bank=radial.SplitQuadrature(model,rules[0],not a.stream)
    metric_id=nested.signature(dict(contract=ident,source_rule=rules[0].meta,geometry=paths.sweeps.bank.layout(model),
                                    old={k:radial.digest(v) for k,v in parent.items()}))
    if p['size']=='D150' and not exact and not (a.out/'reference_matrices'/metric_id/'index.json').is_file():
        wide.orbits.portable_metric(a,model.parent,rules[0],parent,hs,ident)
    components,proof=inputs.metrics(a,p,bank,model,basis,parent,hs,metric_id,tmp)
    del parent
    write(a.out/'physical_metric.json',dict(reference=metric_id,extended=proof,natural_reference_only=True,size=p['size']))
    a.current_G3_layout=nested.signature(dict(rule=rules[0].meta,reference=metric_id))
    initial=angles.fields.physical(a,a.out/'embedded_G3',model,rules[0],ident,items,prepared=bank)
    corrector,execution=numeric.adapted_corrector(dict(execution_entry_sha256=radial.sha(Path(__file__)),execution_parameter_sha256=a.plan_sha),
        dict(adapter_sha256=p['sources']['scripts/'+Path(numeric.__file__).name],original_corrector_sha256=numeric.ORIGINAL_SHA256,
             only_actual_same_state_resume=True,reserve_free_GiB=1))
    write(a.out/'corrector_execution.json',execution)
    stages,points={},{}
    for h in hs:
        cm=components['direct'] if 'direct' in components else components['membrane']
        body,solver,lower=paths.shared.make_solvers(model,h,cm,components.get('bending'))
        coarse=paths.sweeps.MaterialRule(bank,body)
        native=None
        ready={}
        for k,item in items.items():
            if item['h']!=h:
                continue
            directory=a.out/'points'/k
            directory.mkdir(exist_ok=True,parents=True)
            measured,passed=wide.measured(body,solver,lower,item,item['x'],initial[k])
            prior=item['document']['L3_G3']
            for name in ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs'):
                require(abs(measured[name]-prior[name])<=1e-13+1e-7*abs(prior[name]),'Changed same L3 field '+k+' '+name)
            require(max(abs(measured[v]-prior[v]) for v in ('C_mm','S_mm'))<1e-8,'Changed material control')
            write(directory/'initial.json',dict(observables=measured,new_space_stationary=passed,transfer=item['transfer']))
            node=nested.signature(dict(request=ident,state=item['prior']['state_receipt_sha256']))
            meta=dict(contract=node,original=item['document']['contract'],actual_previous_parent=item['state']['field'],history=[])
            pending=json.loads((directory/'progress.json').read_bytes()) if (directory/'progress.json').is_file() else {}
            sealed=pending.get('status') in ('G3_assessed','G3_line_search_stalled','G3_physical_check_failed')
            if native is None and not sealed and (not passed or pending):
                target=nested.signature(dict(request=ident,h_mm=h,source_reference=metric_id))
                cache=copy(a)
                cache.out=a.out/'reference_cache'/'native_preconditioner'/target
                native=archive.native_preconditioner(cache,body,target)
            x,meta=corrector.correct(a,directory,meta,item['x'],item['row'],solver,lower,coarse,native,initial[k])
            stages[k]=dict(status=meta['status'],field=meta['field'],source_G3_qualified=meta['G3_valid'])
            if meta['G3_valid']:
                if 'B_registered_rms_mm' not in meta['G3']:
                    if radial.digest(x)==initial[k]['identity']:
                        registered=initial[k]['observables']
                    elif coarse.good_registration and coarse.good_registration[0]==radial.digest(x):
                        registered=coarse.good_registration[1]
                    else:
                        registered={}
                    meta['G3'].update({key:z for key,z in registered.items() if key.startswith('B_')})
                ready[k]=dict(x=x,h=h,rec=meta)
        del native
        evaluated=[]
        for label,rule in (('G5_even',rules[1]),('G5_odd',angles.half.half_rule(rules[1]))):
            calculated=angles.fields.physical(a,a.out/label,model,rule,ident,ready)
            evaluated.append({k:(angles.read_raw(a.out,Path(label)/z['accumulator'],z['accumulator'],body.size)[0],
                                 str(Path(label)/z['accumulator'])) for k,z in calculated.items()})
        for k,v in ready.items():
            lo,even=evaluated[0][k];hi,odd=evaluated[1][k]
            points[k]=wide.report(a,k,items[k],body,solver,lower,dict(even=even,odd=odd),v['x'],v['rec'],lo,hi)
        write(a.out/'summary.json',dict(contract=ident,source_count=len(items),G3_states=stages,
            final=points,all_requested_returned=len(points)==len(items),space_axis='L3 (3447) to measured broad shoulders (3711)',
            new_deformed_stability_assessments=0,source_size=p['size']))
        del body,solver,lower,coarse


if __name__=='__main__':
    with patch.object(wide,'run',run):
        wide.main()
