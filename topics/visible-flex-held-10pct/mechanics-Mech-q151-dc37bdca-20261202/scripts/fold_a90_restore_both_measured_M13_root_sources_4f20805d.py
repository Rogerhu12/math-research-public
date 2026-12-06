"""Restore the accepted M13 endpoint fields and their own physical source matrices."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import fold_a90_M13_connected_pair_from_measured_added_work_4f20805d as parent
import read_a90_M11_actual_thinner_neighbor_wall_and_conditional_flanks_4f20805d as records


radial,branch,require=parent.radial,parent.branch,parent.require


def field(z,a,where,setup,tag,node,measurement,role,report,metadata,reference_actions):
    model,off,A,L,D,_,rules=setup
    order=int(tag[1:])
    signed=measurement['by_rule'][tag]
    member=Path(signed['state'])
    pointer=member.parent.parent/'progress.json'
    index_member=member.parent/'blocks/full_section/index.json'
    binding=node['latest_states'][pointer.as_posix()]
    index_record=node['source_cursors'][index_member.as_posix()]
    require(binding['member']==member.as_posix() and member.name==signed['state_sha256']+'.npz' and
            binding['checkpoint_sha256']==signed['state_sha256'] and index_record['sha256']==signed['index'] and
            index_record['completed']==index_record['total']=={3:328,5:556}[order],'Wrong endpoint source or cursor')
    extract=parent.prior.extract
    path=extract(z,where,member,binding['checkpoint_sha256'])
    progress=json.loads(extract(z,where,pointer,binding['progress_sha256']).read_bytes())
    index=extract(z,where,index_member,signed['index'])
    head=json.loads(index.read_bytes())
    x,m,e=parent.center.cp.load_state(path,binding['checkpoint_sha256'],parent.prior.fold.SCHEMA,a.plan_sha)
    parent.prior.fold.trusted_parent(m)
    full=m['source_block_coverage']['full_section']
    require(head['completed']==head['total']==index_record['completed']==full['completed_blocks'] and
            head['phase']=='full_section' and full['index_sha256']==signed['index'] and
            head['contract_sha256']==index_record['contract']==full['contract_sha256'] and
            progress['checkpoint_sha256']==signed['state_sha256'] and binding['parent']==progress['parent']==m['parent'] and
            m['profile_contract']==report['contract'] and m['axes']==rules[order].meta and m['source_sha256']==a.source_kernels and
            (m['K'],m['M'],m['angle_deg'],m['order'],m['mode'],m['status'])==(65,13,90,order,'section','solved') and
            m['h_mm']==binding['h_mm']==report['h_mm']==.00218 and m['C_mm']==measurement['C_mm']==binding['C_mm'] and
            m['x_sha256']==binding['x_sha256']==signed['x_sha256']==radial.digest(x) and x.shape==(5304,) and
            m['fixed_section_D_sha256']==radial.digest(D) and m['one_mm_radial_lift_sha256']==radial.digest(L[:,0]),
            'Changed original M13 state, reference, thickness, or fixed control')
    ob=m['latest_observation']
    require(ob['fixed_section_minimum_resolved'] and ob['k_N_per_mm']==signed['k_N_per_mm'] and
            all(ob[k]==v for k,v in signed['source_observables'].items()),'Changed original physical observation')
    for group in head['members'].values():
        for part in group:
            require(part['file']==part['sha256']+'.npz' and Path(part['file']).name==part['file'],'Changed source shard')
            target=index.parent/part['file']
            if not target.exists():
                extract(z,where,index_member.parent/part['file'],part['sha256'])
            else:
                require(radial.sha(target)==part['sha256'],'Different overlapping source shard')
    witness=branch.inputs.physical_witness(model,x,dict(m=m,e=e),reference_actions)
    return dict(x=x,m=m,sha=signed['state_sha256'],index=index,role=role,witness=witness,
                member='/'.join((str(metadata['run_id']),metadata['archive_name'],member.as_posix())))


def restore(a,p,tmp,orders=(5,),include_middle=True):
    read=lambda spec:parent.center.physical.verified(a,spec)
    receipt=read(p['measured_M13_pair'])
    sources=read(p['pair_registration'])['sources']
    accepted=records.original_record(sources['pair'])
    reader=read(p['role_archives'])
    original=read(p['original_physics'])
    require(receipt['degree']==90 and (receipt['physical_coefficients'],receipt['fixed_C_S_dimensions'])==(5304,5296)
            and receipt['h_mm']==accepted['h_mm']==.00218 and not accepted['errors'] and
            receipt['common_middle_G5']==accepted['accepted_pair']['common_negative_M13_middle'] and
            all(radial.sha(a.base/k)==v for k,v in original['operators'].items()),'Changed measured M13 material space or pair')
    # This frame restoration reopens the 166 stored natural blocks and the full D,L arrays.
    frame=parent.data.inputs(a,original,tmp)
    setup=frame[5]
    del frame
    model=setup[0]
    require(setup[4].shape==(5304,5296) and model.h==receipt['h_mm'],'Different M13 natural frame')
    actions=model._reference@parent.center.cp.reference_probes(model.size)
    fields={}
    for role,old in (('minimum','well'),('saddle','saddle')):
        details=records.original_record(sources[role+'/role_source'])
        meta=reader['roles'][role]['archive']
        require(details['archive']==meta and details['interior'][-1]['force_sign']==-1 and
                details['interior'][-1]['G5_state']==receipt['common_middle_G5']==details['branches'][role]['common_middle'] and
                details['branches'][role]['status']=='measured_connected_root' and
                details['branches'][role]['root']['by_rule']==receipt['roots'][old]['by_rule'],
                'Different role, measured root or negative interior')
        endpoints=[(role,details['branches'][role]['root'])]
        if role=='minimum' and include_middle:
            endpoints.append(('middle',details['interior'][-1]))
        with TemporaryDirectory(dir=tmp) as work:
            path=Path(work)/'endpoint.zip'
            records.wall.archived.archive_download(meta,path)
            with ZipFile(path) as z:
                require(len(z.namelist())==len(set(z.namelist())),'Duplicate original material member')
                for key,measurement in endpoints:
                    point=Path(measurement['by_rule']['G5']['state']).parts[1]
                    node=records.original_record(sources[role+'/'+point])
                    for order in orders:
                        tag='G'+str(order)
                        state=field(z,a,tmp/'M13_parent_sources'/key,setup,tag,node,measurement,key,details,meta,actions)
                        if order==5:
                            require(state['m']['parent']['state_sha256']==measurement['by_rule']['G3']['state_sha256'],
                                    'Changed G3 to G5 predecessor')
                        fields[key,order]=state
    return setup,fields,receipt,accepted['accepted_pair']
