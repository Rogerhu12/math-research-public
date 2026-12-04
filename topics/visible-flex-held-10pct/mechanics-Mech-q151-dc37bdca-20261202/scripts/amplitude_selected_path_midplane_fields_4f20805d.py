"""Restore the true positive-amplitude fields whose measured membrane peak still depends on material angle sampling."""
import csv
import json
from types import SimpleNamespace

import amplitude_fixed_path_angular_source_4f20805d as previous
from amplitude_measured_fixed_path_membrane_peaks_512_4f20805d import signed

radial, path, require = previous.radial, previous.path, previous.require


def selected(a,p,model,family,targets,tmp):
    original=family['parent'];run,att,case,_,_=original['producer'].split('/')
    manifest=signed(a.base,f'results/runs/{run}/extension-{att}-{case}/run.json',original['manifest_sha256'])
    require(manifest['source_sha']==original['revision'] and manifest['script_sha256']==original['entry_sha256']
            and manifest['solver_step']=='success','Different original positive path receipt')
    take=lambda ns:previous.fetch(a,original['producer'],sorted(set(ns)),tmp)[0]
    root=take(['source.json','path_summary.json'])
    inventory=signed(root,'path_summary.json',original['summary_sha256'])
    meta=signed(root,'source.json',original['source_sha256'])
    require(meta['contract']==inventory['contract'] and meta['parameter_sha256']==family['physical_plan_sha256'],
            'Different source shape history')
    result_names=[inventory['states'][n]['result'] for n in targets]
    take(result_names+['points/'+n+'/progress.json' for n in targets])
    data={}
    fields=[]
    for name,row in targets.items():
        tag=inventory['states'][name]
        d=signed(root,tag['result'],tag['result_sha256'])
        progress=json.loads((root/'points'/name/'progress.json').read_bytes())
        x=d['field']
        require(d['label']==name and d['scale']==model.scale and d['h_mm']==float(row['h_mm']) and d['degree']==float(row['alpha_deg'])
                and d['index']==int(row['index']) and d['source_stationarity_both'] and d['chain_source_qualified'] and
                d['material_ring_q']==model.grid.q[model.rings].tolist() and tag['result_sha256']==row['original_point_sha256']
                and progress['field']==tag['field']==x and x['x_sha256']==row['x_sha256']==p['measured_failing_fields'][name] and
                progress['contract']==d['node_contract'] and manifest['outputs'][x['member']]['sha256']==x['npz_sha256'] and
                manifest['outputs'][x['member']]['npy_raw_payload_sha256']['x.npy']==x['x_sha256'],'Changed physical field or material control')
        data[name]=dict(field=x,doc=d,progress=progress,coarse=float(row['quadrature_mid_abs_256']),
            source_stationarity_256=True,observed_128_256_relative=float(row['quadrature_mid_abs_relative_to_256']))
        fields.extend((x['member'],progress['sample_witness']['file']))
    take(fields)
    for v in data.values():
        f=v['field'];d=v['doc'];pr=v['progress']
        v['x']=path.nested.checked_x(root/f['member'],f['x_sha256'],d['node_contract'])
        path.corrector.verify_witness(SimpleNamespace(out=root),pr,model,d['control'],v['x'])
    return data


def fields(a,p,tmp):
    pool=signed(a.base,p['angular_plan'],p['angular_plan_sha256'])
    first=signed(a.base,pool['physical_plan'],pool['physical_plan_sha256'])
    anchor=signed(a.base,first['original_anchor_plan'],first['original_anchor_plan_sha256'])
    _,_,model,_=path.geom.hierarchy(a,anchor)
    doc=signed(a.base,p['angular_path']+'/output/angular_path_summary.json',p['angular_summary_sha256'])
    source=signed(a.base,p['angular_path']+'/output/angular_source.json',p['angular_source_sha256'])
    table=a.base/p['angular_path']/'output/angular_path_fields.csv'
    require(doc['contract']==source['contract'] and source['request_sha256']==p['angular_plan_sha256'] and
            source['parent']==pool['parent'] and doc['fields_csv_sha256']==radial.sha(table),
            'Different signed material angle measurement')
    with table.open(newline='') as f:
        records=list(csv.DictReader(f))
    targets={r['point']:r for r in records if r['combined_stationary']=='True' and
             float(r['quadrature_mid_abs_relative_to_256'])>.02}
    require(targets and {k:r['x_sha256'] for k,r in targets.items()}==p['measured_failing_fields'],
            'Different actual unresolved membrane peaks')
    states={}
    for family in pool['families']:
        primary=signed(a.base,family['physical_plan'],family['physical_plan_sha256'])
        require(primary['original_anchor_plan']==first['original_anchor_plan'] and
                primary['original_anchor_plan_sha256']==first['original_anchor_plan_sha256'],
                'Source groups use a different body or trial space')
        group={k:r for k,r in targets.items() if k in family['point_receipts']}
        if not group:
            continue
        require(set(group).isdisjoint(states) and all(family['point_receipts'][k]==r['original_point_sha256']
            for k,r in group.items()),'Wrong parent history for a selected physical field')
        states.update(selected(a,p,model,family,group,tmp))
    require(set(states)==set(targets),'Missing unresolved physical field')
    r=radial.RadialRule(model._geom,5,128,32)
    r,_=previous.polynomial(r,model._geom,source['even_rule'])
    require(r.meta==source['even_rule'] and previous.half.half_rule(r).meta==source['odd_rule'],
            'Different signed source material orbit')
    return model,r,states,source['contract']
