"""Restore two measured meridian spaces for material-point differencing, without a natural matrix."""
from copy import copy
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import amplitude_H010_W1_archived_native_table_4f20805d as native
import amplitude_H010_actual_K57_free_local_meridian_4f20805d as W1
import amplitude_measured_outer_L3_wide_inputs_4f20805d as wide
import amplitude_measured_outer_anchors_meridian_4f20805d as prior
import amplitude_nested_spectrum_4f20805d as archives

radial,nested,require=prior.radial,prior.nested,prior.require


def manifest(a,source):
    target=prior.run_folder(a,source['producer'])
    raw=(target/'run.json').read_bytes()
    if 'manifest_sha256' in source:
        require(hashlib.sha256(raw).hexdigest()==source['manifest_sha256'],'Wrong numerical producer')
    else:
        blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        require(blob==source['manifest_git_blob_sha1'] and len(raw)==source['manifest_bytes'],'Wrong Git manifest')
    mf=json.loads(raw)
    parts=source['producer'].split('/')
    require(mf['solver_step']=='success' and mf['source_sha']==source['source_sha'] and
            mf['script_sha256']==source['entry_sha256'] and str(mf['run_id'])==parts[0] and mf['case']==parts[2],
            'Wrong physical calculation')
    return target/'output',mf['outputs']


def w1_fields(a,p,tmp):
    src=p['source']
    root,members=manifest(a,src)
    def doc(name):
        return prior.signed(root,name,members[name]['sha256'])
    history=prior.signed(a.base,*p['original_W1_request'])
    require(history['grid_sha256']==p['grid_sha256'],'Changed material registration')
    local=doc('local_result.json')
    state=doc('correction/progress.json')
    actual=local['corrected_field']
    witness=state['sample_witness']
    require(local['complete'] and local['source_stationary_all_rules'] and state['G3_valid'] and
            state['contract']==local['contract'] and state['field']==actual and
            actual['x_sha256']==witness['x_sha256']==members[actual['member']]['npy_raw_payload_sha256']['x.npy']
            and actual['npz_sha256']==members[actual['member']]['sha256'] and witness['sha256']==members[witness['file']]['sha256'],
            'Wrong corrected W1 field or six-jet witness')
    installer=dict(history,producer=src['producer'],producer_source=src['source_sha'],manifest_sha256=src['manifest_sha256'],
            capture_sha256=members['W1_native_material_capture/capture.json']['sha256'])
    a.grid_dir=a.grid_dir/'measured_W1_'+p['grid_sha256'][:16]
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    native.previous.install(a,installer,tmp)
    env=json.loads((a.out/'native_material_environment.json').read_bytes())
    require(env['matched'] and env['cache_sha256']==p['grid_sha256'],'Missing four original native material samples')
    cfg=prior.signed(a.base,*p['W1_scientific_plan'])
    loc=prior.signed(a.base,cfg['locator_plan'],cfg['locator_plan_sha256'])
    old,(_,x),(_,oldobs),even,common=W1.located.restore_fields(a,loc,tmp)
    require(common['K57_x_sha256']==local['actual_parent']==radial.digest(x) and
            common['actual_phase_chart']==doc('identity.json')['source_phase'],'Different actual phase transformation')
    model,y,transfer=W1.enriched.build(old,x,even,np.asarray(cfg['source_knot_target_q']))
    ref=local['representation']
    require(transfer['retained_indices_sha256']==ref['retained_indices_sha256'] and
            transfer['zero_embedded_x_sha256']==ref['zero_embedded_x_sha256'] and
            transfer['positive_knots']==ref['positive_knots'] and model.size==2937,'W1 embedding changed')
    folder,proof=archives.fetch_members(a,src['producer'],[actual['member'],witness['file']],tmp)
    require(proof['receipt_sha256']==src['manifest_sha256'],'Different W1 source archive')
    z=nested.checked_x(folder/actual['member'],actual['x_sha256'],state['contract'])
    W1.corrector.verify_witness(SimpleNamespace(out=folder),state,model,local['control'],z)
    half=copy(even)
    half.u=even.u+np.pi/256
    half.meta=dict(even.meta,u_sha256=radial.digest(half.u),angular_offset_radian=float(np.pi/256))
    rules=doc('identity.json')['source_rules']
    require([even.meta,half.meta]==rules[1:] and local['material_ring_old_nq_nt']==[48,128],
            'Different measured W1 source axes')
    v=dict(xs=(y,z),h=.1,row=local['control'],levels=('K57','W1'),source=[local['actual_parent'],actual['x_sha256']],
           embedded=radial.digest(y),even=(oldobs,local['G5']),combined=(local['actual_K57_combined512'],local['G5_combined512']))
    return model,(even,half),{'H150_h010_a5':v}


def broad_fields(a,p,tmp):
    src=p['source']
    folder,members=manifest(a,src)
    def doc(n):
        return prior.signed(folder,n,members[n]['sha256'])
    wide_source=doc('source.json')
    current=doc('summary.json')
    cfg=prior.signed(a.base,*p['broad_scientific_plan'])
    location=prior.signed(a.base,*cfg['distributions'])
    stage=prior.signed(a.base,*cfg['distribution_plan'])
    registered=prior.signed(a.base,*stage['angular_request'])
    previous,oldmembers=prior.authenticate(a,registered['producer'],registered['manifest_sha256'])
    def old_doc(name):
        return prior.signed(previous,name,oldmembers[name]['sha256'])
    base_source=old_doc('source.json')
    oldmetric=old_doc('physical_metric.json')
    orig=old_doc('anchor_results.json')
    require(current['all_requested_returned'] and current['contract']==wide_source['contract']
            and orig['contract']==base_source['contract']==wide_source['old_contract'],'Changed actual anchor roster')
    l3,rules,_=wide.orbits.geometry(a,registered,base_source,oldmetric)
    model,structure=wide.bands.build(l3,cfg['target_positive_band_knots'],cfg['maximum_knot_offset'])
    require(structure['physical_parent_index_sha256']==wide_source['space']['physical_parent_index_sha256']
            and model.size==3711 and l3.size==3447,'Changed measured broad meridian directions')
    gather={}
    for name in p['labels']:
        item=current['final'][name]
        new=doc(item['result']); st=doc('points/'+name+'/progress.json')
        src0=orig['source_assessments'][name]
        oldstate=old_doc('points/'+name+'/progress.json')
        old=old_doc(src0['path'])
        f=oldstate['field'];g=st['field']
        require(new['case']==name and new['actual_field']==g==item['field'] and
                src0['sha256']==new['parent_point_sha256']==location['cases'][name]['point_sha256'][1]
                and old['field']==f==new['parent']==wide_source['parents'][name]['original'] and
                g['x_sha256']==st['sample_witness']['x_sha256'] and f['x_sha256']==oldstate['sample_witness']['x_sha256']
                and g['npz_sha256']==members[g['member']]['sha256'] and f['npz_sha256']==oldmembers[f['member']]['sha256'] and
                st['contract']==new['contract'] and oldstate['contract']==old['contract'] and
                new['control']==old['row'] and new['h_mm']==old['h_mm']==p['thickness_mm'][name] and
                old['source_stationary_both'] and item['source_stationarity'] and
                all(new['complete_and_retained_stationarity'].values()),'Incorrect pair or unqualified field '+name)
        gather[name]=(oldstate,st,old,new)
    def files(i):
        return sorted({k for v in gather.values() for k in (v[i]['field']['member'],v[i]['sample_witness']['file'])})
    od,op=archives.fetch_members(a,registered['producer'],files(0),tmp)
    target,tp=archives.fetch_members(a,src['producer'],files(1),tmp)
    require(op['receipt_sha256']==registered['manifest_sha256'] and all(tp['members'][k]==members[k]['sha256'] for k in files(1)),'Wrong L3 or broad binary archive')
    records={}
    for name,(os,ts,old,new) in gather.items():
        xs=[]
        for directory,d,state,shape in ((od,old,os,l3),(target,new,ts,model)):
            f=state['field']
            x=nested.checked_x(directory/f['member'],f['x_sha256'],state['contract'])
            prior.paths.corrector.verify_witness(SimpleNamespace(out=directory),state,shape,new['control'],x)
            xs.append(x)
        first,t=prior.original.local.mer.embed(model,xs[0],new['control']['degree'])
        require(radial.digest(first)==wide_source['parents'][name]['x'],'Wrong zero embedding')
        records[name]=dict(xs=(first,xs[1]),h=new['h_mm'],row=new['control'],levels=('L3','wide_shoulders'),
            source=[os['field']['x_sha256'],ts['field']['x_sha256']],embedded=radial.digest(first),
            even=(old['L3_G5'],new['source_G5_128']),combined=(new['original_L3_G5_256'],new['source_G5_256']))
    even=rules[1]; half=wide.orbits.angles.half.half_rule(even)
    require([r.meta for r in (*rules,half)]==wide_source['radial_rules'] or
            [r.meta for r in rules]==wide_source['radial_rules'],'Original broad source rules differ')
    return model,(even,half),records
