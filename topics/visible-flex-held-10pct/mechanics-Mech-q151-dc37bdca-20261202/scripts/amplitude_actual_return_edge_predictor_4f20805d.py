"""Predict a new positive return control using its own chronological parent and measured outgoing edge."""
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_material_increment_predictor_4f20805d as ordinary


radial, require = ordinary.radial, ordinary.require


def norm(H, vector):
    return float(np.sqrt(max(0., float(vector @ (H @ vector)))))


def eligible(a, b):
    # The boundary events and the zero platform keep their original KKT treatment.
    return 0. < b < a < 45. or 135. < b < a < 180.


def donor(history, args, model, contract, item):
    path = args.out / history.safe(item['document'])
    doc = json.loads(path.read_bytes())
    imported_first = item['index'] == 1 and item['document'] == 'initial/point_result.json'
    require(radial.sha(path) == item['document_sha256'] and doc['degree'] == item['degree']
            and item['leg'] == 'out' and doc['node_contract'] == item['node_contract']
            and doc['field'] == item['field'] and item['source_stationarity_both']
            and doc['source_stationarity_both'] and doc['h_mm'] == model.h
            and doc['material_ring_q'] == model.grid.q[model.rings].tolist()
            and doc['n_coeff'] == model.size and doc['C0_mm'] == model.natural_C
            and (doc['contract'] == contract or imported_first), 'Different outgoing physical field')
    data = args.out / history.safe(doc['field']['member'])
    require(radial.sha(data) == doc['field']['npz_sha256'], 'Different outgoing field archive')
    x = history.nested.checked_x(data, doc['field']['x_sha256'], doc['node_contract'])
    require(x.shape == (model.size,) and np.isfinite(x).all(), 'Invalid outgoing coordinates')
    return x, {k:item[k] for k in ('index','degree','node_contract','document','document_sha256','field')}


def adapted_work(history, driver, spec):
    """Install at the initial-guess callback of the original per-wall work loop."""
    work, execution = ordinary.adapted_work(history, driver, spec)
    env = work.__globals__
    original_start, original_row = env['_material_increment_start'], env['table_row']
    outgoing = {}
    by_field = {}
    pending = {}
    stage_context = {}
    original_fields = env['fields']
    adapter = radial.sha(Path(__file__))

    def collect(index, degree, nout, doc, document, digest):
        item = original_row(index, degree, nout, doc, document, digest)
        if item['source_stationarity_both']:
            by_field[item['field']['x_sha256']] = item
        if item['leg'] == 'out' and item['source_stationarity_both']:
            outgoing[index] = item
        if index in pending and item['source_stationarity_both']:
            folder, choice, chosen = pending.pop(index)
            radial.save(folder/'return_edge_result.json',
                dict(selection=choice, projected_start_sha256=chosen,
                     actual_previous_parent=doc['actual_previous_parent'],
                     actual_result_document=document, actual_document_sha256=digest,
                     actual_field=doc['field'], node_contract=doc['node_contract'],
                     G3_status=doc['G3_status'], both_sources=doc['source_stationarity_both'],
                     source_quadrature=doc['source_quadrature']))
        return item

    def staged(a, root, model, rule, contract, jobs, prepared=None):
        # The ordinary G5 bank already contains every signed final x. Some G3
        # final gradients were archived by the corrector outside its source bank.
        context=stage_context.get('key')
        if context != (id(a),id(model),id(rule),contract) or rule.meta['order'] != 3:
            return original_fields.physical(a,root,model,rule,contract,jobs,prepared)
        result, missing = {}, {}
        for key,job in jobs.items():
            x = job['x']
            sig = radial.digest(x)
            item = by_field.get(sig)
            if item is None or job['h'] != model.h:
                missing[key]=job
                continue
            document = a.out / history.safe(item['document'])
            require(radial.sha(document)==item['document_sha256'],'Changed original identical-field source')
            doc = json.loads(document.read_bytes())
            field = doc['field']
            force = doc.get('G3_force',{})
            force_path = a.out / history.safe(force['member']) if force.get('member') else None
            if force_path is None or not force_path.is_file():
                missing[key]=job
                continue
            require(doc['contract']==contract or item['document']=='initial/point_result.json',
                    'Different history material source')
            require(doc['source_stationarity_both'] and doc['h_mm']==model.h and doc['n_coeff']==model.size
                    and doc['material_ring_q']==model.grid.q[model.rings].tolist()
                    and field==item['field'] and sig==field['x_sha256']==force['x_sha256']
                    and doc['node_contract']==force['contract']==item['node_contract']
                    and radial.sha(force_path)==force['npz_sha256'],'Different original G3 force or source')
            with np.load(force_path,allow_pickle=False) as z:
                g=z['g'].copy()
            require(g.shape==x.shape and radial.digest(g)==force['g_payload_sha256'],'Changed original G3 gradient')
            names=('total_J','membrane_J','bending_J','quadrature_mid_abs','quadrature_exterior_abs',
                   'quadrature_interior_abs','min_area_ratio')
            raw={n:doc['G3'][n] for n in names}
            result[key]=dict(identity=sig,gradient=g,observables=raw,blocks=328,resumed_blocks=328,
                accumulator=None,source_document_sha256=item['document_sha256'],source_force_sha256=force['npz_sha256'])
        if missing:
            result.update(original_fields.physical(a,root,model,rule,contract,missing,prepared))
        return result

    def choose(a, model, solver, row, index, step, degree, parent_x, parent,
               folder, node, contract, seed, rule):
        passed = (a,model,solver,row,index,step,degree,parent_x,parent,folder,node,contract,seed,rule)
        stage_context.clear()
        def fallback():
            stage_context.clear()
            return original_start(*passed)
        prior = parent['degree']
        ia,ib = round(prior/step),round(degree/step)
        if (index <= round(180./step) or not eligible(prior,degree)
                or ia not in outgoing or ib not in outgoing):
            return fallback()
        require(outgoing[ia]['degree']==prior and outgoing[ib]['degree']==degree
                and parent['index']==index-1 and parent['field']['x_sha256']==radial.digest(parent_x)
                and row['target_mm'] is None, 'Wrong actual return history or control')
        record = folder/'return_edge_choice.json'
        begin = folder/'return_edge_pending.json'
        pack = folder/'return_edge_fields.npz'
        owner = dict(adapter_sha256=adapter, physical_contract=contract, node_contract=node,
            plan_sha256=a.plan_sha, h_mm=model.h, scale=model.scale, degree=degree,
            index=index, previous_return=parent, outgoing_start=outgoing[ia]['document_sha256'],
            outgoing_target=outgoing[ib]['document_sha256'])
        def restore_arrays():
            reg=json.loads(begin.read_bytes())
            require(reg['owner']==owner and pack.name==reg['file'] and radial.sha(pack)==reg['sha256'],
                    'Saved return-edge prediction changed')
            with np.load(pack,allow_pickle=False) as z:
                values={k:z[k].copy() for k in ('predictor','candidate','baseline')}
            require(all(v.shape==(model.size,) and np.isfinite(v).all() and
                        radial.digest(v)==reg['arrays'][k] for k,v in values.items()),
                    'Changed saved return-edge payload')
            return reg,values
        if record.exists():
            choice=json.loads(record.read_bytes())
            require(choice['owner']==owner,'Different return-edge owner')
            if not choice['selected']:
                return fallback()
            reg, values=restore_arrays()
            require(choice['proposal_sha256']==radial.sha(begin),'Different measured edge proposal')
            stage_context['key']=(id(a),id(model),id(rule),contract)
            pending[index]=(folder,radial.sha(record),reg['arrays']['candidate'])
            return values['predictor'], values['candidate']
        if not begin.exists():
            if any((folder/n).exists() for n in ('progress.json','material_increment_predictor.json',
                        'material_increment_preserved_source.json','point_result.json')):
                return fallback()
            base=seed(model,solver,row,parent_x)
            layout=history.nested.signature(dict(contract=contract,rule=rule.meta,
                                                  geometry=history.sweeps.bank.layout(model)))
            sig=history.nested.signature(dict(layout=layout,x=radial.digest(base),h=model.h))
            if (a.out/'source_fields'/'G3'/sig/'cursor.json').exists():
                return fallback()
            xa,da=donor(history,a,model,contract,outgoing[ia])
            xb,db=donor(history,a,model,contract,outgoing[ib])
            oa,ra=model.projected_equator(np.deg2rad(prior))
            ob,rb=model.projected_equator(np.deg2rad(degree))
            source_controls=[(oa+ra@v).tolist() for v in (xa,parent_x)]+[(ob+rb@xb).tolist()]
            edge=xb-xa
            predicted=parent_x+edge
            trial=seed(model,solver,row,predicted)
            cb,ct=ob+rb@base,ob+rb@trial
            H=model._reference
            step_norm=norm(H,edge)
            mismatch=norm(H,parent_x-xa)
            change=norm(H,trial-base)
            measures=dict(outgoing_edge_H0_norm=step_norm,return_minus_outgoing_parent_H0_norm=mismatch,
                projected_trial_minus_projected_return_parent_H0_norm=change,
                projected_trial_minus_actual_return_parent_H0_norm=norm(H,trial-parent_x),
                projected_trial_minus_outgoing_target_H0_norm=norm(H,trial-xb))
            poses=[float(np.max(abs(model.gauge@v))) for v in (base,trial)]
            local=(step_norm>0 and mismatch<=step_norm and change<=step_norm*(1+1e-12)
                and all(c>0 and abs(ss)<1e-8 for c,ss in source_controls)
                and min(cb[0],ct[0])>0 and max(abs(cb[1]),abs(ct[1]),*poses)<1e-8)
            if not local:
                radial.save(record,dict(owner=owner,selected=False,reason='Use original predictor on this edge',
                    actual_outgoing=[da,db],natural_distances=measures,source_C_S_mm=source_controls,
                    projected_C_S_mm=[cb.tolist(),ct.tolist()],gauge_inf=poses))
                return fallback()
            values=dict(predictor=predicted, candidate=trial, baseline=base)
            np.savez_compressed(pack,**values)
            reg=dict(owner=owner,file=pack.name,sha256=radial.sha(pack),
                arrays={k:radial.digest(v) for k,v in values.items()},actual_outgoing=[da,db],
                source_C_S_mm=source_controls,projected_C_S_mm=[cb.tolist(),ct.tolist()],
                gauge_inf=poses,natural_distances=measures)
            radial.save(begin,reg)
        else:
            reg,values=restore_arrays()
        # Both actual fields share geometry and one registered G3 traversal. A
        # saved prefix for either is resumed by its original x/h/rule contract.
        stage_context['key']=(id(a),id(model),id(rule),contract)
        pair=env['fields'].physical(a,a.out/'source_fields'/'G3',model,rule,contract,
                    {k:dict(x=values[k],h=model.h) for k in ('baseline','candidate')})
        energy={}
        for k,physical in pair.items():
            require(physical['identity']==reg['arrays'][k] and physical['blocks']==328,
                    'Different return-edge physical source')
            energy[k]=float(physical['observables']['total_J']*1000.)
        g=pair['baseline']['gradient']
        slope=float(g@(values['candidate']-values['baseline']))
        trial=energy['candidate']
        base=energy['baseline']
        # Ambiguous roundoff leaves the original initial guess and corrector in charge.
        margin=32*np.finfo(float).eps*max(abs(base),abs(trial),np.finfo(float).tiny)
        take=bool(np.isfinite([slope,base,trial]).all() and
                  pair['candidate']['observables']['min_area_ratio']>0 and slope<0 and
                  trial<base-margin and trial<=base+1e-4*slope-margin)
        radial.save(record,dict(owner=owner,proposal_sha256=radial.sha(begin),selected=take,
            baseline='actual_return_parent_projected_to_current_target',energy_Nmm=energy,
            slope_Nmm=slope,armijo_coefficient=1e-4,roundoff_margin_Nmm=margin,
            source={k:dict(accumulator=v['accumulator'],field=v['identity'],
                gradient_sha256=radial.digest(v['gradient']),blocks=v['blocks'],
                resumed_blocks=v['resumed_blocks'],source_document_sha256=v.get('source_document_sha256'),
                source_force_sha256=v.get('source_force_sha256')) for k,v in pair.items()}))
        if take:
            pending[index]=(folder,radial.sha(record),reg['arrays']['candidate'])
            return values['predictor'],values['candidate']
        return fallback()

    env['fields']=SimpleNamespace(**{**vars(original_fields),'physical':staged})
    env['table_row']=collect
    env['_material_increment_start']=choose
    return work,dict(execution,return_edge_adapter_sha256=adapter,
        return_edge_scope='new strictly positive return controls within the same physical history')
