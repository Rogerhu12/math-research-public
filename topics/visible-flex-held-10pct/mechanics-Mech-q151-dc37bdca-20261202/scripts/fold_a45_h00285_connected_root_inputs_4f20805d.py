"""Recover the original 48-ring material frame and measured middle of the 45-degree force bracket."""
import hashlib
import json
from pathlib import Path

import numpy as np

import fold_a45_joint_h00285_adaptive_sections_4f20805d as section
from fold_a90_h00218_connected_root_inputs_4f20805d import direction

branch, fold, cp, radial, require = section.branch, section.fold, section.cp, section.radial, section.require
checked=section.inputs.checked

def recover(a,p,tmp):
    receipt=checked(a,p['bracket_receipt'])
    original=checked(a,p['source_request'])
    prior=checked(a,original['old_wall_problem'])
    config=checked(a,prior['physical_request'])
    a.K,a.angle,a.target_h_mm=65,45,.00285
    require(receipt['angle_deg']==config['angle_deg']==45 and receipt['native_grid']==[48,128]
            and receipt['h_mm']==original['target_h_mm']==a.target_h_mm
            and all(radial.sha(a.base/n)==v for n,v in original['operators'].items())
            and all(radial.sha(a.base/n)==v for stage in (prior,config) for n,v in stage['operators'].items()),
            'Changed 45-degree fixed-wall material or source')
    a.plan_sha=config['fold_plan_sha256']
    a.fold_plan=checked(a,[config['fold_plan'],a.plan_sha])
    require(a.fold_plan['original_grid']==[48,128,21,5] and a.fold_plan['seed_h_mm']==.034,
            'Different 45-degree reference or material ring')
    old=section.inputs.old
    originals=old.physical.inputs
    parent_fold=old.proxy(originals.fold,source_id=originals.branch.enhanced.source_id)
    prepare=old.bound(originals.prepare,parent=old.bound(originals.parent,fold=parent_fold))
    raw_setup,old_levels=prepare(a,config,tmp)
    model,off,A,L,D,_,raw,rules=raw_setup
    del old_levels,raw_setup
    setup=(model,off,A,L,D,raw,rules)
    reg=json.loads((a.out/'material_registration.json').read_bytes())
    require(D.shape==(3744,3736) and model.size==3744 and reg['natural_h_mm']==.034
            and reg['combined_reference_from_actual_unit_borders']
            and reg['complete_natural_whitening_inf']<1e-5,'Different finite 45-degree material frame')
    a.source_kernels=branch.enhanced.source_id(a,a.fold_plan)
    fold.wall(model,a.target_h_mm)
    producer=receipt['source']
    rid,attempt,case,_,_=producer.split('/')
    root=a.base/'results'/'runs'/rid/('extension-'+attempt+'-'+case)
    blob=(root/'run.json').read_bytes()
    git=hashlib.sha1(b'blob '+str(len(blob)).encode('ascii')+b'\0'+blob).hexdigest()
    m=json.loads(blob)
    require((len(blob),git)==(receipt['manifest']['bytes'],receipt['manifest']['git_blob_sha1']) and
            (str(m['run_id']),str(m['attempt']),m['case'],m['source_sha'],m['solver_step'])==
            (rid,attempt,case,receipt['source_sha'],'success') and original['operators']['scripts/fold_a45_joint_h00285_adaptive_sections_4f20805d.py']==m['script_sha256']
            and p['source_request'][1] in m['job']['args'], 'Changed measured brackets or producer')
    pointers={r['label']:r for r in receipt['sections']}
    original_table=checked(a,[str(root.relative_to(a.base)/'output'/'fixed_sections.json'),receipt['source_document_sha256']])
    identity=json.loads((root/'output/identity.json').read_bytes())
    require(m['outputs']['fixed_sections.json']['sha256']==receipt['source_document_sha256'] and
            identity['contract']==original_table['contract'] and identity['request_sha256']==p['source_request'][1] and
            [r['force_sign'] for r in receipt['sections']]==[1,-1,1],'Changed signed intervals or source control')
    mrow=pointers['middle']
    flank=pointers['adaptive' if p['role']=='saddle' else 'upper']
    row=mrow['by_rule']['G5']
    prefix=Path(row['progress']).parent
    index_name=str(prefix/'states/blocks/full_section/index.json')
    hindex=root/'output'/index_name
    header=json.loads(hindex.read_bytes())
    require(header['completed']==header['total']==556 and radial.sha(hindex)==row['full_section']['index_sha256']
            and header['contract_sha256']==row['full_section']['contract_sha256'],'Changed source tangent registration')
    names=[row['progress'],row['state'],index_name]
    names += [str(Path(index_name).parent/z['file']) for parts in header['members'].values() for z in parts]
    names=list(dict.fromkeys(names))
    folder,proof=originals.archive.spectrum.fetch_members(a,producer,names,tmp)
    require(proof['receipt_sha256']==radial.sha(root/'run.json') and
            all(m['outputs'][n]['sha256']==proof['members'][n] for n in names) and
            proof['members'][row['state']]==row['state_sha256'], 'Changed archived center or tangent')
    x,state,e=cp.load_state(folder/row['state'],row['state_sha256'],fold.SCHEMA,a.plan_sha)
    fold.trusted_parent(state)
    require(state['status']=='solved' and state['mode']=='section' and state['h_mm']==a.target_h_mm and
            state['C_mm']==mrow['C_mm'] and state['x_sha256']==row['field']==radial.digest(x) and
            state['source_sha256']==a.source_kernels and state['axes']==rules[5].meta and
            state['profile_contract']==identity['contract'] and np.max(abs(off+A@x-[mrow['C_mm'],0.]))<1e-8,
            'Different center chart or physical field')
    witness=branch.inputs.physical_witness(model,x,dict(m=state,e=e),model._reference@cp.reference_probes(model.size))
    seed=dict(x=x,m=state,sha=row['state_sha256'],member=producer+'/'+row['state'])
    seed['w'],audit=direction(folder/index_name,seed,setup)
    seed['summary']=original_table['measured']['middle']
    radial.save(a.out/'connected_seed.json',dict(source=producer,same_middle_field_for_both_branches=row['field'],
                prior_h_C=original_table['partial']['middle'],witness=witness,actual_G5_full_tangent=audit,
                old_fixed_frame_exact=state['fixed_section_D_sha256']==radial.digest(D),
                old_radial_lift_exact=state['one_mm_radial_lift_sha256']==radial.digest(L[:,0]),
                distant_flank_role=flank['label'],distant_flank_used_as_field_parent=False))
    return setup,reg,seed,flank['C_mm']
