"""Recover the three actual original-ring L2 parents per size/thickness before any L3 correction."""
import json
from pathlib import Path
import numpy as np
import amplitude_multithickness_fixed_paths_4f20805d as paths
import amplitude_actual_L2_zero_well_to_L3_4f20805d as local
import fold_K65_angular_saved_inputs_4f20805d as axes_replay
from fold_source_checkpoint_4f20805d import sampled_jets, max_relative

geom,radial,spectra,nested,require=paths.geom,paths.radial,paths.spectrum,paths.nested,paths.require

def prepare(a,p,tmp):
    path_plan=geom.load_signed(a.base,*p['matrix_request'])
    original=geom.load_signed(a.base,path_plan['original_anchor_plan'],path_plan['original_anchor_plan_sha256'])
    broad=geom.load_signed(a.base,*p['broad_support_request'])
    _,_,old,basis=geom.hierarchy(a,original)
    model,structure=local.broad.build(old,np.asarray(broad['target_source_q']))
    audit=local.broad.audit_new_jets(model)
    require(model.size==3447 and old.size==2985 and model.parent is old,'Wrong L2 or L3 dimension')
    hset=sorted(c['h_mm'] for c in original['cases'])
    if p['size']=='H150':require(hset==[.1,.2,.4,.8] and old.scale==1.,'Wrong H150 group')
    else:require(p['size']=='D150' and hset==[.6] and 0<old.scale<1,'Wrong D150 group')
    raws={}
    documents={}
    for group in p['producers']:
        run,attempt,case,_,_=group['producer'].split('/')
        origin=geom.load_signed(a.base,f'results/runs/{run}/extension-{attempt}-{case}/run.json',group['manifest_sha256'])
        require(origin['source_sha']==group['source_sha'] and origin['solver_step']=='success' and
                origin['script_sha256']==group['script_sha256'],'Wrong state-producing program')
        names=[]
        for label,s in group['states'].items():
            names.extend([s['document'],s['field']['member'],'points/'+label+'/progress.json'])
        folder,proof=spectra.fetch_members(a,group['producer'],names,tmp)
        require(proof['receipt_sha256']==group['manifest_sha256'],'Wrong producer manifest on fetch')
        proofs={}
        for label,s in group['states'].items():
            point=geom.load_signed(folder,s['document'],s['document_sha256'])
            field=s['field']; role=s['role']
            require(point['label']==label and point['n_coeff']==2985 and point['size']==p['size'] and
                point['scale']==old.scale and point['h_mm'] in hset and point['material_ring_q']==old.grid.q[old.rings].tolist()
                and point['G3_status']=='G3_assessed' and point['source_stationarity_both'] and
                point['node_contract']==s['node_contract'] and point['field']==field and
                proof['members'][field['member']]==field['npz_sha256'] and
                origin['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy']==field['x_sha256'],
                'Wrong source, signed field, physical scale or accepted L2 section')
            row=point['control']
            expected={'zero90':(90,0.),'well30':(30,None),'full90':(90,point['C0_mm'])}[role]
            require((row['degree'],row['target_mm'])==expected and abs(old.natural_C-point['C0_mm'])<1e-10,
                    'Mid-amplitude section, boundary type or material C0 changed')
            if role=='full90':require(point['index']==0 and point['chain_source_qualified'],'Wrong full endpoint history')
            x=nested.checked_x(folder/field['member'],field['x_sha256'],s['node_contract'])
            state=json.loads((folder/('points/'+label+'/progress.json')).read_bytes())
            w=state['sample_witness']
            require(state['field']==field and state['contract']==s['node_contract'] and w['x_sha256']==field['x_sha256'],
                    'Wrong physical witness sequence')
            proofs[label]=w
            y,transfer=local.mer.embed(model,x,row['degree'])
            docs=dict(producer=group['producer'],document=s['document'],document_sha256=s['document_sha256'],
                      previous_field=field,parent_node_contract=s['node_contract'],role=role)
            raws[label]=dict(name=label,h=point['h_mm'],row=row,x=y,source=docs,transfer=transfer)
            documents[label]=point
        spectra.fetch_members(a,group['producer'],[w['file'] for w in proofs.values()],tmp)
        for name,w in proofs.items():
            require(radial.sha(folder/w['file'])==w['sha256'],'Different saved physical witness')
            oldx=raws[name]['x'][model.parent_indices]
            row=raws[name]['row']
            cs=old.projected_equator(np.deg2rad(row['degree']))
            with np.load(folder/w['file'],allow_pickle=False) as z:
                errs=[max_relative(v,u) for v,u in zip(sampled_jets(old,oldx),z['jets'],strict=True)]
                require(max(errs)<=1e-9 and np.max(abs(cs[0]+cs[1]@oldx-z['cs']))<1e-9 and
                        np.max(abs(old.gauge@oldx-z['pose']))<1e-8,'Signed L2 field does not replay')
            raws[name]['transfer']['archived_physical_witness_relative']=errs
    require(len(raws)==3*len(hset) and all({v['source']['role'] for v in raws.values() if v['h']==h}==
            {'full90','zero90','well30'} for h in hset), 'Missing physical parent')
    rules=[radial.RadialRule(model._geom,*v) for v in radial.RULES]
    receipt=geom.load_signed(a.base,*p['old_low_receipt'])
    rules[0],gauss=axes_replay.polynomial(rules[0],model._geom,receipt['natural_metric']['source_rule'])
    return old,model,basis,dict(structure=structure,independent_new_jets=audit,old_source_axis=gauss),raws,documents,rules,hset,path_plan
