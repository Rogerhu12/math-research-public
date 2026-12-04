"""Recover the signed W1 field, its source-natural matrix, coordinates, and three complete gradients."""
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np

import amplitude_H010_W1_measured_meridian_grid_path_4f20805d as loader
import amplitude_multithickness_registered_sweeps_4f20805d as sweeps

W1,prior,radial,nested,require=loader.W1,loader.prior,loader.radial,loader.nested,loader.require


def input_manifest(a,producer,sha):
    run,attempt,case,_,_=producer.split('/')
    return prior.signed(a.base,'results/runs/'+run+'/extension-'+attempt+'-'+case+'/run.json',sha)


def original_matrix(a,p,tmp,rule,identity):
    receipt=prior.signed(a.base,*p['original_W1_metric'])
    src,ref=receipt['source'],receipt['reference']
    manifest=input_manifest(a,src['producer'],src['manifest_sha256'])
    require(manifest['source_sha']==src['source_commit'] and manifest['script_sha256']==src['script_sha256'] and
            manifest['solver_step']==src['solver_step']=='failure','Different original W1 natural-matrix producer')
    prefix='reference_matrices/'+ref['identity']+'/'
    names=[n for n in manifest['outputs'] if n.startswith(prefix)]
    files,proof=loader.archives.fetch_members(a,src['producer'],names+['identity.json'],tmp)
    require(proof['receipt_sha256']==src['manifest_sha256'] and len(names)==ref['shards']+1 and
            proof['members'][prefix+'index.json']==ref['index_sha256'] and
            proof['members']['identity.json']==p['original_metric_identity_sha256'],
            'Different full natural matrix or available W1 input')
    initial=json.loads((files/'identity.json').read_bytes())
    require(initial['contract']==ref['identity'] and initial['source']==identity['source'] and
            initial['source_rules']==identity['source_rules'] and initial['source_phase']==identity['source_phase'],
            'Wrong original field, material phase array or physical integration axes')
    for k in ('retained_dof','new_dof','positive_knots','signed_x_sha256','zero_embedded_x_sha256','retained_indices_sha256'):
        require(initial['actual_transfer'][k]==identity['actual_transfer'][k],'Changed W1 coordinate '+k)
    mats,audit=sweeps.take_metric(files,ref['identity'],2937)
    H=mats['direct']
    require(len(mats)==1 and radial.digest(H)==ref['sha256']==audit['physical_matrix_sha256'] and
            audit['source']==rule.meta and audit['blocks']==ref['G3_blocks']==654 and audit['maximum_HVP_relative']<=2e-8,
            'Original W1 source natural matrix failed its identity')
    return H,ref


def restore(a,p,tmp):
    cfg=prior.signed(a.base,*p['W1_locator_request'])
    require(all(radial.sha(a.base/n)==s for n,s in cfg['sources'].items()),'Different measured W1 material solver')
    class TableFactory:
        def __new__(cls,*args,**kwargs):
            proof=json.loads((a.out/'native_material_environment.json').read_bytes())
            return loader.native.signed_table_class(proof,a.out)(*args,**kwargs)
    with patch.object(loader.native.production,'MaterialTable',TableFactory):
        old,(even,half),items=loader.w1_fields(a,cfg,tmp)
    it=items['H150_h010_a5'];x=it['xs'][1]
    src=cfg['source']
    root,m=loader.manifest(a,src)
    def signed(name):
        return prior.signed(root,name,m[name]['sha256'])
    result=signed('local_result.json');identity=signed('identity.json')
    domain=prior.signed(a.base,*p['measured_distribution'])
    dist=domain['cases']['H150_h010_a5']
    require(dist['states']==it['source'] and result['corrected_field']['x_sha256']==radial.digest(x)==p['actual_x'] and
            result['source_stationary_all_rules'] and domain['actual_source_rules']==[even.meta,half.meta],
            'Wrong W1 equilibrium or measured redistribution')
    g3=radial.RadialRule(old._geom,3,256,16)
    if g3.meta!=identity['source_rules'][0]:
        state=result['actual_parent']
        seed=it['source'][0]
        require(seed==state,'Changed K57 chart')
        science=prior.signed(a.base,*cfg['W1_scientific_plan'])
        lp=prior.signed(a.base,science['locator_plan'],science['locator_plan_sha256'])
        kdoc=prior.signed(a.base,*p['previous_K57_result'])
        st=lp['signed_G5_progress'][1]
        seal=prior.signed(a.base,st['path'],st['sha256'])
        (g3,g5),_=W1.located.source_rules(old,seal,state,kdoc['contract'])
        require(g5.meta==even.meta,'Different K57 G5 axes on W1 restoration')
    require([g3.meta,even.meta,half.meta]==identity['source_rules'],'Changed W1 physical layout')
    H,ref=original_matrix(a,p,tmp,g3,identity)
    wh=signed('full_metric_whitening.json');ptr=signed('whitening_progress.json');replay=signed('restored_W1_reference.json')
    zname=ptr['file']
    names=['G3_gradient.npz',zname]+[k+'/states/g5_readback_partial.npz' for k in ('G5','G5_half')]
    files,proof=loader.archives.fetch_members(a,src['producer'],names,tmp)
    require(proof['receipt_sha256']==src['manifest_sha256'] and ptr['contract']==result['contract']==identity['contract'] and
            ptr['reference_sha256']==ref['sha256']==wh['retained_signed_source_natural_matrix']==replay['matrix_sha256']
            and ref['index_sha256']==replay['matrix_index_sha256'] and max(replay['source_action_relative'])<=2e-8 and
            ptr['state_sha256']==m[zname]['sha256'] and wh['complete_reference_gram_inf']<1e-5 and wh['whitened_gauge_maximum']<1e-8,
            'Invalid measured W1 whitening or HVP proof')
    with np.load(files/zname,allow_pickle=False) as f:Z=f['Z']
    require(Z.shape==(2937,2931) and radial.digest(Z)==wh['accepted_physical_whitener']==ptr['coordinate_sha256']
            and np.max(abs(old.gauge@Z))<1e-8,'Changed W1 coordinates or six physical gauges')
    old._reference=H;old.local_whitening=Z;old.local_whitening_error=wh['complete_reference_gram_inf'];old.local_metric_ready=True
    with np.load(files/names[0],allow_pickle=False) as f:
        require(str(f['contract'])==identity['contract'] and str(f['state'])==radial.digest(x),'Different W1 G3 gradient state')
        grad=f['gradient'].copy()
    require(grad.shape==(2937,) and radial.digest(grad)==m[names[0]]['npy_raw_payload_sha256']['gradient.npy'],'Changed signed W1 G3 gradient')
    signed_grad=[grad];obs=[]
    for lab,r,name in zip(('G5','G5_odd'),(even,half),names[2:],strict=True):
        token=nested.signature(dict(state=radial.digest(x),rule=r.meta,contract=result['contract'],chunk=32))
        val,g=W1.raw(files/name,token,2937)
        W1.checked_obs(result[lab],val)
        obs.append(val);signed_grad.append(g)
    W1.checked_obs(result['G5_combined512'],W1.union(*obs))
    return old,x,(g3,even,half),result,signed_grad,dist,dict(matrix=ref['sha256'],source_index=ref['index_sha256'],
        state_producer=src['producer'],field=result['corrected_field'],whitener=ptr['coordinate_sha256'],
        W1_verified_action_relative=replay['source_action_relative'],registered_rules=identity['source_rules'])
