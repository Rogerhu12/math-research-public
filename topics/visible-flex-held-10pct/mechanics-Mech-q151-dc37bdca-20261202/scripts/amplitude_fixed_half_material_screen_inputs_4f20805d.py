"""Read physical parent states, prior source vectors and two registered material dictionaries."""
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np

import amplitude_archived_canonical_material_frame_4f20805d as archived
import amplitude_canonical_D150_homothety_4f20805d as scale
import amplitude_fixed_path_angular_source_4f20805d as angular
import amplitude_half_material_reconstructed_cross_4f20805d as common

history, path, require = archived.history, angular.path, angular.require
radial, signature = angular.radial, angular.signature


def read_file(base, name, checksum):
    file = base/name
    require(radial.sha(file)==checksum,'Changed registered member '+str(name))
    return json.loads(file.read_bytes())


def bank_path(document, source, rule, stage):
    layout=signature(dict(contract=source['contract'],rule=rule.meta,geometry=source['source_layout']))
    ident=signature(dict(layout=layout,x=document['field']['x_sha256'],h=document['h_mm']))
    return Path(stage)/ident


def load_group(a, group, model, rules, structure, tmp):
    run, attempt, case, _, _ = group['producer'].split('/')
    folder=a.base/'results'/'runs'/run/('extension-'+attempt+'-'+case)
    raw=(folder/'run.json').read_bytes()
    blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    require(len(raw)==group['manifest_bytes'] and blob==group['manifest_git_blob_sha1'],
            'Changed original positive history manifest')
    mf=json.loads(raw)
    require(mf['case']==case and str(mf['run_id'])==run and mf['solver_step']=='success',
            'Positive history did not complete')
    records=mf['outputs']
    src=read_file(folder/'output','source.json',group['source_sha256'])
    summary=read_file(folder/'output','path_summary.json',group['summary_sha256'])
    require(src['parameter_sha256']==group['physical_plan_sha256'] and summary['contract']==src['contract'] and
            src['native_grid']==[48,128] and summary['complete'],'Different positive source or incomplete inventory')
    current=path.sweeps.bank.layout(model)
    previous=src['source_layout']
    exact_rules=[signature(dict(layout=previous,physical_rule=rule.meta,structure=structure))==old
        for rule,old in zip(rules,src['source_grid_numeric_axes'],strict=True)]
    require(all(exact_rules),'Original signed G3 or G5 material nodes and weights differ')
    same_columns=all(current[k]==previous[k] for k in current if k not in ('gauge','two_control_rows','two_offsets'))
    points={}; needs=set()
    for label,r in group['points'].items():
        state=summary['states'][label]
        d=read_file(folder/'output',state['result'],r['result_sha256'])
        field=d['field']
        parent=d['actual_previous_parent']
        require(d['label']==label and state['field']==field and state['result_sha256']==r['result_sha256']==
                records[state['result']]['sha256'] and d['node_contract']==r['node'] and field['x_sha256']==r['field'] and
                parent['field']['x_sha256']==r['incoming'] and parent['own_case']==label[:-2]+'11' and
                d['index']==12 and d['h_mm']==group['h'] and d['size']==group['size'] and d['scale']==model.scale and
                d['n_coeff']==model.size==2985 and d['chain_source_qualified'] and d['source_stationarity_both'] and
                d['degree']==d['control']['degree'] and d['control']['target_mm']==r['target'] and
                abs(r['target']-model.natural_C/2)<1e-9 and
                np.max(abs(np.asarray(d['material_ring_q'])-model.grid.q[model.rings]))<1e-12,
                'Incorrect half-amplitude control, displacement or incoming parent '+label)
        pr='points/'+label+'/progress.json'
        witness='points/'+label+'/states/'+field['x_sha256']+'-witness.npz'
        needs.update([pr,witness,field['member']])
        banks={}
        for lab,rule,stage in zip(('G3','G5'),rules,('G3_predictors','G5_corrected'),strict=True):
            part=bank_path(d,src,rule,stage)
            cur=str(part/'cursor.json')
            if cur in records:
                count=328 if lab=='G3' else 556
                data=str(part/f'source_block_{count}.npz')
                require(data in records,'Incomplete signed path field accumulator')
                needs.update((cur,data))
                banks[lab]=part
        require('G5' in banks and records[field['member']]['sha256']==field['npz_sha256'],
                'The original G5 layout or field member changed')
        points[label]=(d,pr,witness,banks)
    root, proof=archived.archive.fetch_members(a,group['producer'],sorted(needs),tmp)
    out={}
    for label,(d,pr,witness,banks) in points.items():
        item=d['field']
        rec=json.loads((root/pr).read_bytes())
        require(rec['field']==item and rec['contract']==d['node_contract'] and rec['sample_witness']['file']==witness and
                rec['sample_witness']['sha256']==proof['members'][witness],'Wrong actual half-field witness')
        x=path.nested.checked_x(root/item['member'],item['x_sha256'],d['node_contract'])
        path.corrector.verify_witness(SimpleNamespace(out=root),rec,model,d['control'],x)
        saved={}
        for label_rule,part in banks.items():
            count=328 if label_rule=='G3' else 556
            cur=json.loads((root/part/'cursor.json').read_bytes())
            require(cur['contract']==part.name and cur['blocks']==count and
                    cur['file']==f'source_block_{count}.npz' and proof['members'][str(part/cur['file'])]==cur['sha256'],
                    'Wrong source vector identity or extent')
            with np.load(root/part/cur['file'],allow_pickle=False) as z:
                g=z['gradient'].copy()
                require(g.shape==x.shape and np.isfinite(g).all() and
                        np.max(abs(z['energy']-[d[label_rule]['membrane_J'],d[label_rule]['bending_J']]))<2e-10,
                        'Old gradient or physical energy components differ')
            saved[label_rule]=dict(g=g,archive_sha256=cur['sha256'],current_columns=(same_columns and exact_rules[0 if label_rule=='G3' else 1]))
        out[label]=dict(x=x,d=d,row=d['control'],h=d['h_mm'],previous=saved,
            witness=rec['resume_six_jet_relative'],original_source_rule_exact=exact_rules,producer=group['producer'],point_sha256=group['points'][label]['result_sha256'])
    return out


def geometry(a,p,tmp):
    archived.install(a,p['archived_native_frame'],tmp,p['first_point'])
    prior,docs,_,_,_ = history.incoming(a,p,tmp)
    canonical_H,_,_,rules,chart,_,_ = archived.prepare(a,prior,docs,tmp,.6)
    can_m,can_b=scale.accepted_H_units(a,docs,tmp)
    starter=read_file(a.base,*p['legacy_path_plan'])
    anchor=read_file(a.base,starter['original_anchor_plan'],starter['original_anchor_plan_sha256'])
    _,_,old,basis=path.geom.hierarchy(a,anchor)
    hs=sorted(c['h_mm'] for c in anchor['cases'])
    if p['size']=='D150':
        require(hs==[.6] and old.scale<1.,'Wrong independent D150 specimen')
        can,mapping=scale.scaled_geometry(canonical_H,old.scale,.6)
        can_b/=old.scale**2
    else:
        require(hs==[.1,.2,.4,.8] and old.scale==1.,'Incorrect H150 wall registration')
        can,mapping=canonical_H,None
    new,record=common.build(a,old,can)
    require(new.size==3009 and len(new.canonical_indices)==24 and old.size==2985 and np.array_equal(old.rings,can.rings),
            'Changed physical coordinates or common material ring')
    original_rules=read_file(a.base,*p['signed_joint_source_rules'])['inputs']['source_rules']
    rules[0],rule3=angular.polynomial(rules[0],old._geom,original_rules[0])
    g5=read_file(a.base,*p['signed_G5_coordinates'])
    require(original_rules[1]==g5['axes'],'Different G5 path and common reference layouts')
    rules[1],rule5=angular.polynomial(rules[1],old._geom,g5['axes'])
    # Each producer's original field lookup below uses the full exact G5 rule identity.
    native_rules=[radial.RadialRule(old._geom,*z) for z in radial.RULES]
    numeric,outline=path.previous.axes(old,basis,native_rules)
    bank=radial.SplitQuadrature(old,rules[0],False)
    old_m,old_b,metric=path.inputs.saved_metric(a,starter,starter['original_anchor_plan_sha256'],
        old,bank,numeric,outline,hs,tmp)
    structure={k:basis[k] for k in ('original_globally_free_radial_K','retained_meridian_columns','new_meridian_columns',
        'retained_local_splines','inserted_shoulder_knot_indices','appended_complement_indices')}
    structure['parent_coefficient_indices']=old.parent_indices.tolist()
    return new, rules, (old_m,old_b), (can_m,can_b), structure, dict(chart=chart['chart_sha256'],registration=record,
        canonical_unit_tensor_sha256=docs['canonical_natural_components.json']['component_sha256'],
        canonical_D_mapping=mapping,legacy_reference=metric,G3_grid=rule3,G5_grid=rule5)
