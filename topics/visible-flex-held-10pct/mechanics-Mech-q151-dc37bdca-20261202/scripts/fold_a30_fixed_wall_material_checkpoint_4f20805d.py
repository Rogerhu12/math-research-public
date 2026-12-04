"""Restore the signed 30-degree field and its incomplete physical G3 tangent at a fixed positive thickness."""
from copy import copy
import errno
import hashlib
import json
import os
import shutil
from pathlib import Path

import numpy as np

import fold_center_a30_original48_K81_24_materials_4f20805d as physical
import fold_source_blocks_4f20805d as blocks
import fold_source_derivatives_4f20805d as derivative
from fold_theta256_saved_arrays_4f20805d import unpack

branch,radial,fold,require=physical.branch,physical.radial,physical.fold,physical.require
cp=physical.inputs.cp
bound=physical.border.bound


def restore_source(a,p,tmp):
    e=p['actual']
    name,sha=p['physical_request']
    require(radial.sha(a.base/name)==sha and radial.sha(Path(physical.__file__))==e['entry_sha256'],
            'Changed original K81/M9 material entry or request')
    spec=json.loads((a.base/name).read_bytes())
    require(spec['angle_deg']==30 and all(radial.sha(a.base/n)==v for n,v in spec['operators'].items()),
            'Changed original source operators')
    a.angle,a.K,a.plan_sha=30,81,spec['fold_plan_sha256']
    require(radial.sha(a.base/spec['fold_plan'])==a.plan_sha,'Changed original 48-point-ring plan')
    a.fold_plan=json.loads((a.base/spec['fold_plan']).read_bytes())
    setup,_=physical.inputs.prepare(a,spec,tmp)
    model,off,A,L,D,_,raw,rules=setup
    manifest,digest=physical.inputs.source.header(a,e)
    outputs=manifest['outputs']
    prefix='G3/states/blocks/full_section/'
    signed=['continuation_identity.json','G3/progress.json','G3/source_phase_times.json','G3/source_block_receipts.json',
            'G3/'+e['checkpoint'],prefix+'index.json','incomplete.json']
    index=outputs[signed[-2]]
    require(index['sha256']==e['full_section_index_sha256'],'Different incomplete full-section pointer')
    # Only the current immutable generation is needed.
    run,attempt,case,*_=e['producer'].split('/')
    current=a.base/'results'/'runs'/run/f'extension-{attempt}-{case}'/'output'/prefix/'index.json'
    require(radial.sha(current)==index['sha256'],'Unregistered public full-section index')
    record=json.loads(current.read_bytes())
    shards=sorted({prefix+part['file'] for series in record['members'].values() for part in series})
    root,proof=physical.inputs.archive.spectrum.fetch_members(a,e['producer'],signed+shards,tmp)
    require(proof['receipt_sha256']==digest and all(proof['members'][n]==outputs[n]['sha256'] for n in signed+shards),
            'Recovered a different point, or a source shard is missing')
    def doc(n):
        return json.loads((root/n).read_bytes())
    origin=doc('continuation_identity.json')
    point=doc('G3/progress.json')
    x,m,witness=cp.load_state(root/('G3/'+e['checkpoint']),e['checkpoint_sha256'],fold.SCHEMA,a.plan_sha)
    require(doc('incomplete.json')['status']=='time_budget' and not any(k.startswith('G5/') for k in outputs) and
            origin['request_sha256']==sha and origin['contract']==m['angular_extension_contract']==e['physical_contract'] and
            point['status']==m['status']=='assembling_source_section' and point['latest_observation'] is None and
            point['checkpoint_file']==e['checkpoint'] and point['checkpoint_sha256']==outputs[signed[4]]['sha256']==e['checkpoint_sha256'] and
            point['x_sha256']==m['x_sha256']==radial.digest(x)==e['x_sha256'] and
            (m['h_mm'],m['C_mm'],m['K'],m['M'],m['angle_deg'],m['order'],m['mode'])==
              (e['h_mm'],e['C_mm'],81,9,30,3,'fold') and rules[3].meta==m['axes'] and
            model.size==len(x)==4656 and D.shape==(4656,4648), 'Different physical point or section')
    actual_witness=physical.recorded.evidence(model,x,off,A,witness,m,raw,a.fold_plan)
    bank=doc('G3/source_block_receipts.json')['indexes']['full_section']
    timing=next(v for v in reversed(doc('G3/source_phase_times.json')['completed']) if v['phase']=='full_section')
    require(bank['path']=='states/blocks/full_section/index.json' and bank['sha256']==index['sha256'] and
            record['completed']==bank['completed']==timing['restored_blocks']+timing['new_completed_blocks']==88 and
            record['total']==bank['total']==328 and bank['contract_sha256']==record['contract_sha256']==timing['contract_sha256'] and
            timing['field_sha256']==m['x_sha256'] and timing['status']=='time_budget', 'Different physical prefix')
    pre=m['source_gradient_pre_relaxations'][-1]
    require(pre['final_x_sha256']==e['x_sha256'] and pre['final_projected_inf']<=a.inner_target,
            'The actual pre-relaxation gradient did not reach its section tolerance')
    external={'full_section':(root/prefix/'index.json',index['sha256'])}
    original_contract=dict(contract=m['angular_extension_contract'],native=m['native_grid'],K=81,M=9,
            D=m['fixed_section_D_sha256'],lift=m['one_mm_radial_lift_sha256'],old_deformed_index=m['parent']['source']['full_H_index'])
    check_id=dict(source=original_contract,material=m['axes'],h_mm=m['h_mm'],x_sha256=e['x_sha256'],
                  directions=[original_contract['D'],original_contract['lift']],phase='full_section',blocks=328)
    require(hashlib.sha256(json.dumps(check_id,sort_keys=True).encode()).hexdigest()==record['contract_sha256'],
            'Prior tangent does not belong to the registered physical trial and section')
    contract=dict(original_contract,native=raw,D=radial.digest(D),lift=radial.digest(L[:,0]))
    radial.save(a.out/'actual_parent.json',dict(original_g3_stage=e,physical_witness=actual_witness,
        prior_pre_relaxation_g_inf=pre['final_projected_inf'],prior_pre_relaxation_energy_J=pre['final_energy_J'],
        original_prefix_index_sha256=index['sha256'],original_completed=88,source_rule=m['axes'],
        original_and_current_frame_byte_identical=original_contract==contract,prior_radial_curvature_at_this_field=None))
    return setup,dict(x=x,m=m,external=external,source_contract=contract,pre_relax=pre,tmp=tmp)


def prepare_prefix(q,x,D,lift,guard,actual):
    """Preserve the stored physical block sum while validating new probes if its coordinate frame rotated."""
    rec_sha=actual['external']['full_section'][1]
    original=actual['external']['full_section'][0]
    source=json.loads(original.read_bytes())
    new_id=dict(source=q.fold_source_contract,material=q.rule.meta,h_mm=q.shell.h,x_sha256=radial.digest(x),
                directions=[radial.digest(D),radial.digest(lift)],phase='full_section',blocks=328)
    requested=hashlib.sha256(json.dumps(new_id,sort_keys=True).encode()).hexdigest()
    own=q.fold_output/'states/blocks/full_section/index.json'
    if own.is_file():
        prior=json.loads(own.read_bytes())
        if prior['contract_sha256']==requested and prior['completed']>=88:
            return
    if requested==source['contract_sha256']:
        q.fold_external['full_section']=(original,rec_sha)
        return
    data=unpack(original,len(x))
    j=np.arange(1,D.shape[1]+1)
    v=np.column_stack((np.sin(.713*j),np.cos(.439*j)))
    tests=D@(v/np.linalg.norm(v,axis=0))
    def audit(acc,b,j0,sign,number):
        both,g=b.energy_gradient(x)
        bend=copy(b)
        bend.Cm=0.
        eb,gb=bend.energy_gradient(x)
        acc['en']+=np.array([both,eb])
        acc['g']+=g
        acc['gb']+=gb
        for i,z in enumerate(tests.T):
            acc['action'][:,i]+=b.hessian_action(x)(z)
            t=1e-4
            acc['fd'][:,i]+=(b.energy_gradient(x+t*z)[1]-b.energy_gradient(x-t*z)[1])/(2*t)
    limit=source['completed']
    phase='existing_G3_prefix_physical_replay'
    record,done=bound(blocks.tiles,spans=lambda rule:blocks.spans(rule)[:limit])(
        q,phase,x,(tests,),dict(en=np.zeros(2),g=np.zeros_like(x),gb=np.zeros_like(x),
                               action=np.zeros_like(tests),fd=np.zeros_like(tests)),guard,audit)
    def relative(u,v):
        return float(np.linalg.norm(u-v)/max(np.linalg.norm(v),1e-12))
    checks=dict(energy=relative(record['en'],data['totals'][:2]),gradient=relative(record['g'],data['force']),
                bending_gradient=relative(record['gb'],data['force_bend']),
                HVP=[relative((data['H']@tests)[:,i],record['action'][:,i]) for i in range(2)])
    require(done==limit and max(checks[k] for k in ('energy','gradient','bending_gradient'))<=2e-8 and
            max(checks['HVP'])<=2e-8,'Signed partial physical tangent disagrees on the recovered source frame')
    pdir=q.fold_output/'states/blocks'/phase
    pi=json.loads((pdir/'index.json').read_bytes())
    out=actual['tmp']/'reframed_same_physical_prefix'
    out.mkdir(exist_ok=True)
    members=dict(source['members'],probe_fd=pi['members']['fd'])
    for key,rows in members.items():
        for row in rows:
            path=(pdir if key=='probe_fd' else original.parent)/row['file']
            dest=out/row['file']
            if not dest.exists():
                try:
                    os.link(path,dest)
                except OSError as exc:
                    if exc.errno!=errno.EXDEV:
                        raise
                    shutil.copyfile(path,dest)
            require(radial.sha(dest)==row['sha256'],'Reframed prefix shard does not match its field')
    point=out/'index.json'
    radial.save(point,dict(schema=source['schema'],phase='full_section',total=328,completed=limit,contract_sha256=requested,
                          members=members,previous_members={}))
    radial.save(q.fold_output/'reframed_prefix.json',dict(parent_index=rec_sha,original_contract=source['contract_sha256'],
        physical_array_cross_checks=checks,existing_blocks=limit,FD_on_new_frame_source_index=radial.sha(pdir/'index.json'),
        new_index=radial.sha(point),native_physical_tangent_reassembled=False))
    q.fold_external['full_section']=(point,radial.sha(point))


def source_section(q,x,D,lift,guard,actual):
    if q.rule.meta==actual['m']['axes'] and q.shell.h==actual['m']['h_mm'] and radial.digest(x)==actual['m']['x_sha256']:
        prepare_prefix(q,x,D,lift,guard,actual)
    return derivative.full_section(q,x,D,lift,guard)
