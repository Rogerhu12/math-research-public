"""Recover the measured 60-degree fields and the material coordinates of their next Fourier space."""
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import fold_a60_M11_endpoint_work_with_measured_affine_frame_replay_4f20805d as previous
import fold_a90_M13_original_endpoint_and_middle_sources_4f20805d as storage

frame, inputs, radial, require = previous.frame, previous.inputs, previous.radial, previous.require
branch, extract = previous.branch, previous.extract
download = inputs.oldop.prior.receiver.archive_source.archive_download
checked = frame.own.inputs.checked


def work_and_frame(a, p, tmp):
    work = checked(a, p['work_request'])
    formal = checked(a, p['added_work'])
    pair = checked(a, work['pair'])['a60_affine']
    specs = formal['inputs']['sources']
    coords = formal['coordinate_contract']
    identity = branch.nested.signature([p['work_request'][1], radial.sha(Path(previous.original.__file__)), work['pair']])
    require(all(radial.sha(a.base/name)==sha for name,sha in work['operators'].items()) and
            identity == coords['identity'] and pair['h_mm']==formal['h_mm'] and
            pair['common_middle_G5']==formal['common_M9_middle'] and pair['affine_chord_coordinate']==formal['affine_chord_coordinate']
            and formal['physical']==4525 and formal['fixed_CS']==4516 and formal['native_h_mm']==.028,
            'Different 60-degree material source and branch')
    archive = tmp/'measured-endpoints.zip'
    download(formal['inputs']['producer'], archive)
    saved = {}
    with ZipFile(archive) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate material member')
        report = json.loads(extract(z,tmp/'work',Path(specs['report']['path']).name,specs['report']['sha256']).read_bytes())
        native = specs['natural']['path'].split('/output/')[1]
        storage.restore_native(z,a.out,dict(member=native,sha256=specs['natural']['sha256'],dimension=4525,
                                            matrix_sha256=coords['natural_sha256']))
        index = Path(specs['coordinates']['path'].split('/output/')[1])
        registration = json.loads(extract(z,a.out,index,specs['coordinates']['sha256']).read_bytes())
        require(registration['contract']==identity and registration['sha256']==coords['coordinate_npz'] and
                registration['natural_sha256']==coords['natural_sha256'],'Different measured coordinate registration')
        extract(z,a.out,index.with_suffix('.npz'),registration['sha256'])
        for role in ('well','saddle'):
            for tag in ('G3','G5'):
                measured=report['measurements'][tag][role]
                selected=report['responses'][tag][role]
                accepted=formal['by_rule'][tag]['endpoints'][role]
                require(accepted['M9_state']==measured['source']['old_state'] and
                        accepted['M9_x']==measured['source']['old_x'] and accepted['force_npz']==measured['force_array_sha256']
                        and selected==accepted['selected_response'],'Different measured work at the M9 endpoint')
                force=extract(z,tmp/'work',f'M11_{role}_{tag}_force.npz',accepted['force_npz'])
                direction=extract(z,tmp/'work',f'M11_{role}_{tag}_local_direction.npz',selected['direction_data_sha256'])
                saved[role,int(tag[1:])] = (accepted,force,direction,report['selected'][role]['chosen_direction_sha256'])
    archive.unlink()
    setup=previous.changed(frame.setup,[('    require(np.array_equal(D[keep,:3736],D0)',
            '    oldsetup,D0=keep_frame(a,oldsetup,enlarged,keep)\n    require(np.array_equal(D[keep,:3736],D0)')],
            keep_frame=previous.keep_frame)
    old,new,keep,add,proof,info=setup(a,work,tmp,identity,pair)
    require(proof['fixed_basis_sha256']==coords['fixed_basis_sha256'] and proof['lift_sha256']==coords['lift_sha256']
            and proof['retained_indices_sha256']==report['native']['retained_indices_sha256'] and
            proof['natural_reference']['new_sha256']==coords['natural_sha256'] and not np.any(new[4][-1])
            and not np.any(new[3][-1]),'Different recovered M11 affine frame')
    a.reference_whitening_error=proof['whitening_infinity']
    a.chord_coordinate=pair['affine_chord_coordinate']
    return work,pair,old,new,keep,add,proof,saved


def source_member(spec, state):
    prefix='q151-extension-'+str(spec['run_id'])+'-1-'
    require(spec['archive_name'].startswith(prefix),'Different original root archive')
    return '/'.join((str(spec['run_id']),'1',spec['archive_name'][len(prefix):],str(spec['archive_id']),
                     spec['archive_sha256'],state))


def endpoint_fields(a,work,pair,old,new,keep,saved,tmp):
    original=inputs.fields
    import inspect
    source=inspect.getsource(original)
    first=source.index("                require(m['profile_contract']")
    last=source.index("                if order==5:", first)
    read=previous.changed(original,[(source[first:last],
        "                physical_rows(a,m,e,oldsetup,x,ob,pair,order,role,record)\n"),
        ("for name in ('H','force'):","for name in head['members']:"),
        ("dict(y=y,old_x=x,old_force=g,index=index,signed=retained,",
         "dict(y=y,old_x=x,old_force=g,index=index,signed=retained,m=m,member=source_member(reg,ob['state']),")],
        physical_rows=previous.physical_rows,source_member=source_member)
    original_fields=read(a,work,tmp,pair,old,new,keep)
    rows={}
    for key,field in original_fields.items():
        accepted,force,direction,choice=saved[key]
        require(field['evidence']['old_state']==accepted['M9_state'] and
                radial.digest(field['y'])==accepted['M11_embedded_x'],'Different measured M11 embedding')
        with np.load(force,allow_pickle=False) as z:
            g=z['physical_g']
            require(np.array_equal(z['x'],field['y']) and g.shape==(4525,) and np.array_equal(g[keep],field['old_force'])
                    and z['fixed_g'].shape==(4516,) and np.max(abs(new[4].T@g-z['fixed_g']))<1e-10,
                    'Different full measured endpoint gradient')
        with np.load(direction,allow_pickle=False) as z:
            d,action,relaxed=z['raw'],z['source_HVP'],z['relaxed']
            response=accepted['selected_response']
            require(d.shape==action.shape==relaxed.shape==(4525,) and d[-1]==relaxed[-1]==0. and
                    radial.digest(d)==choice and radial.digest(relaxed)==response['relaxed_direction_sha256'],
                    'Different measured action or affine predictor')
        rows[key]=dict(x=field['y'],m=field['m'],sha=accepted['M9_state'],member=field['member'],index=field['index'],
                       known=dict(g=g,trial=d,action=action,relaxed=relaxed,response=response,force_sha256=accepted['force_npz']))
    return rows


def common_fields(a,p,pair,old,new,keep,tmp):
    receipt=checked(a,p['middle_receipt'])
    common=receipt['sections']['same_amplitude']
    spec=p['middle_archive']
    require(common['response']['checkpoint']==pair['common_middle_G5'] and common['h_mm']==pair['h_mm']
            and common['force_interval_N'][1]<0 and receipt['coordinates']['preserved_chord_coordinate']==a.chord_coordinate,
            'Different original negative common section')
    archive=tmp/'common.zip'
    download(spec,archive)
    oldmodel,_,_,_,_,_,rules=old
    high,off,A,_,_,_,_=new
    expected_parent=common['parent']
    parent={}
    with ZipFile(archive) as z:
        body=z.read('wall_and_sections.json')
        require(inputs.oldop.prior.receiver.archive_source.digest(body)==receipt['producer_document_sha256'],
                'Different original physical wall report')
        source_record=json.loads(body)
        for order,count in ((3,328),(5,556)):
            tag='G'+str(order)
            row=common['field_and_force'][tag]
            where=tmp/'common'
            src=extract(z,where,row['state'],row['state_sha256'])
            x,m,e=frame.own.center.cp.load_state(src,row['state_sha256'],inputs.oldop.fold.SCHEMA,a.plan_sha)
            inputs.oldop.fold.trusted_parent(m)
            # The signed negative section and its literal predecessor identify the original source.
            require(m['parent']['state_sha256']==expected_parent and
                    all(m['source_block_coverage']['full_section'][k]==row['source_index'][k] for k in ('index_sha256','completed_blocks','contract_sha256')) and
                    m['axes']==rules[order].meta,'Different preceding common section or material source')
            previous.physical_rows(a,m,e,old,x,dict(C_mm=common['C_mm'],x_sha256=row['x_sha256']),
                                   pair,order,'middle',source_record)
            if order==5:
                require(np.array_equal(parent['middle',3]['x'][keep],x),'Different G5 common field')
            y,_=frame.natural.angular.embed(oldmodel,high,x,60.)
            require(y[-1]==a.chord_coordinate and np.array_equal(y[keep],x) and
                    np.max(abs(off+A@y-[m['C_mm'],0.]))<1e-8 and np.max(abs(high.gauge@y))<1e-8,
                    'Changed common field in the new affine space')
            frame.own.center.branch.inputs.physical_witness(oldmodel,x,dict(m=m,e=e),
                oldmodel._reference@frame.own.center.cp.reference_probes(oldmodel.size))
            name=Path(row['state']).parent/'blocks/full_section/index.json'
            idx=extract(z,where,name,row['source_index']['index_sha256'])
            head=json.loads(idx.read_bytes())
            require(head['completed']==head['total']==count and head['contract_sha256']==row['source_index']['contract_sha256'],
                    'Incomplete original material tangent')
            for parts in head['members'].values():
                for part in parts:
                    require(part['file']==part['sha256']+'.npz','Changed physical shard name')
                    extract(z,where,name.parent/part['file'],part['sha256'])
            parent['middle',order]=dict(x=y,m=m,sha=row['state_sha256'],member=source_member(spec,row['state']),
                                        index=idx,known=None)
            expected_parent=row['state_sha256']
    archive.unlink()
    return parent
