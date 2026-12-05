"""Recover the actual middle section and archived tangent at the measured positive wall."""
import hashlib
import json
from pathlib import Path

import numpy as np

import fold_a90_joint_h00218_adaptive_sections_4f20805d as section
from fold_theta256_saved_arrays_4f20805d import unpack


branch, fold, cp, radial, require = section.branch, section.fold, section.cp, section.radial, section.require
physical = section.inputs.physical


def direction(index,state,setup):
    model, _, A, L, D, _, _ = setup
    record = json.loads(index.read_bytes())
    m = state['m']
    coverage = m['source_block_coverage']['full_section']
    require(record['phase']=='full_section' and record['completed']==record['total']==coverage['completed_blocks']
            and m['order']==5 and record['total']==556 and record['contract_sha256']==coverage['contract_sha256']
            and radial.sha(index)==coverage['index_sha256'] and m['latest_observation']['x_sha256']==radial.digest(state['x']),
            'Different actual full source tangent')
    data = unpack(index,model.size)
    w, _, audit = branch.inputs.sensitivities(dict(state,arrays=data),D,L[:,0])
    require(np.max(abs(A@w-[1.,0.]))<1e-8 and np.max(abs(model.gauge@w))<1e-8,
            'Amplitude tangent leaves the measured controls')
    return w, audit


def recover(a,p,tmp):
    receipt = physical.verified(a,p['bracket_receipt'])
    original = physical.verified(a,p['source_request'])
    a.K, a.angle, a.target_h_mm = 65,90,.00218
    require(receipt['h_mm']==original['target_h_mm']==a.target_h_mm and
            all(radial.sha(a.base/n)==v for n,v in original['operators'].items()),'Changed bracket problem')
    old = physical.verified(a,original['wall_space'])
    require(all(radial.sha(a.base/n)==v for n,v in old['operators'].items()),'Changed physical material operator')
    constructed = physical.source(a,old,tmp)
    setup, reg = constructed[:7],constructed[-1]
    del constructed
    model,off,A,L,D,raw,rules = setup
    require(model.size==3744 and D.shape==(3744,3736) and reg['complete_natural_whitening_inf']<1e-5,
            'Different finite material space')
    fold.wall(model,a.target_h_mm)
    producer=receipt['source']
    rid,attempt,case,_,_=producer.split('/')
    root=a.base/'results'/'runs'/rid/('extension-'+attempt+'-'+case)
    blob=(root/'run.json').read_bytes()
    git=hashlib.sha1(b'blob '+str(len(blob)).encode('ascii')+b'\0'+blob).hexdigest()
    m=json.loads(blob)
    require((len(blob),git)==(receipt['manifest']['bytes'],receipt['manifest']['git_blob_sha1']) and
            (str(m['run_id']),str(m['attempt']),m['case'],m['source_sha'],m['solver_step'])==
            (rid,attempt,case,receipt['source_sha'],'success') and original['operators']['scripts/fold_a90_joint_h00218_adaptive_sections_4f20805d.py']==m['script_sha256']
            and p['source_request'][1] in m['job']['args'], 'Changed measured brackets or producer')
    pointers={r['label']:r for r in receipt['sections']}
    original_table=physical.verified(a,[str(root.relative_to(a.base)/'output'/'fixed_sections.json'),receipt['source_document_sha256']])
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
    folder,proof=physical.signed.fetch(a,producer,names,tmp)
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
