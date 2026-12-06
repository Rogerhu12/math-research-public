"""Recover accepted M11 fold sections and the actual last source cursor at one angle."""
import hashlib
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive
import read_a90_original_M13_connected_pair_and_source_cursors_4f20805d as signed

require = archive.require
RULES = {'G3':328, 'G5':556}


def collect(z, physical, registration, job):
    names = set(z.namelist())
    require(len(names) == len(z.infolist()), 'Duplicate archive member')
    original = registration['producer_request'][1]
    entry = registration['producer_entry'][1]
    degree, K, old_n, old_d, n, d, reference = physical['physical_frame']
    require((degree, K, old_n, old_d, n, d, reference) in (
        (30,81,4656,4648,5628,5620,.05), (60,65,3745,3736,4525,4516,.028)) and
        job['name'] == registration['case'] and job['script'] == Path(registration['producer_entry'][0]).name and
        original in job['args'], 'Different angular or radial fold operator')
    contract = hashlib.sha256(json.dumps([original,entry,physical['old_centers']],sort_keys=True).encode()).hexdigest()
    digests = {}

    def digest(name):
        if name not in digests:
            with z.open(name) as stream:
                sha = hashlib.sha256()
                while chunk := stream.read(2**20):
                    sha.update(chunk)
            digests[name] = sha.hexdigest()
        return digests[name]

    def document(name):
        raw=z.read(name)
        digests[name]=hashlib.sha256(raw).hexdigest()
        return json.loads(raw)

    ident = document('identity.json') if 'identity.json' in names else None
    if ident:
        require(ident == dict(contract=contract,request_sha256=original),'Different fold execution identity')
    outcome = dict(degree=degree,K=K,M=11,reference_h_mm=reference,physical=n,fixed_C_S=d,
                   old_fold_h_mm=physical['old_h_mm'],old_fold_C_mm=physical['old_C_mm'],
                   affine_chord=physical.get('original_affine_chord'),contract=contract,identity=ident,
                   producer={k:registration[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256')},
                   initial_sections={},trials=[],measured_centers={},source_cursors={},stops={})
    for name in ('incomplete.json','physical_stop.json'):
        if name in names:
            outcome['stops'][name] = document(name)
    m9 = physical['old_centers']
    for name in sorted(names):
        path=Path(name)
        parts=path.parts
        if len(parts)<4 or parts[0]!='points' or parts[2] not in RULES:
            continue
        tag=parts[2]
        if parts[1] not in ('original_interior','embedded_M9_fold_in_M11') and not parts[1].startswith('center-G'):
            continue
        node='/'.join(parts[:3])
        group=outcome['source_cursors'].setdefault(node,{})
        if tuple(parts[3:])==('progress.json',):
            m=document(name)
            require(m['profile_contract']==contract and m['M']==11 and m['K']==K and
                    m['angle_deg']==degree and m['order']==int(tag[1]) and
                    m['reference_seed_h_mm']==reference,'Different original solve in progress')
            xs=m['checkpoint_sha256']
            state=(path.parent/'states'/(xs+'.npz')).as_posix()
            require(m['checkpoint_file']=='states/'+xs+'.npz' and digest(state)==xs,'Different original state archive')
            with np.load(io.BytesIO(z.read(state)),allow_pickle=False) as saved:
                x=np.ascontiguousarray(saved['x'],dtype='<f8')
                meta=json.loads(str(saved['metadata']))
            require(x.shape==(n,) and hashlib.sha256(x.tobytes()).hexdigest()==m['x_sha256']==meta['x_sha256'] and
                    meta['parent']==m['parent'] and meta['profile_contract']==contract and
                    (degree!=60 or x[-1]==physical['original_affine_chord']),'Changed original fixed-section field')
            group['state']=dict(member=state,progress_sha256=digest(name),**{k:m[k] for k in (
                'checkpoint_sha256','x_sha256','parent','h_mm','C_mm','status','fixed_section_D_sha256',
                'one_mm_radial_lift_sha256','source_block_coverage') if k in m})
        if (len(parts)==7 and parts[3:5]==('states','blocks') and parts[5] in
              ('full_section','directional_derivatives') and parts[6]=='index.json'):
            phase=parts[5]
            hdr=document(name)
            require(hdr['schema']=='q151-source-fold-blocks-v1' and hdr['phase']==phase and
                    0<=hdr['completed']<=hdr['total']==RULES[tag],'Different original source index')
            for group_parts in hdr['members'].values():
                end=0
                for part in group_parts:
                    filename=part['sha256']+'.npz'
                    require(part['start']==end<=part['stop'] and filename==part['file'] and
                            digest((path.parent/filename).as_posix())==part['sha256'],'Different original source part')
                    end=part['stop']
            group[phase]=dict(member=name,sha256=digest(name),completed=hdr['completed'],total=hdr['total'],
                              contract_sha256=hdr['contract_sha256'])
        if parts[3:]==('physical_stop.json',):
            group['physical_stop']=document(name)
    initial_name='original_M9_and_initial_M11_sections.json'
    if initial_name not in names:
        return outcome
    initial=document(initial_name)
    require(initial['degree']==degree and initial['natural_h_mm']==reference and
            (initial['old_physical'],initial['old_fixed'],initial['physical'],initial['fixed'])==(old_n,old_d,n,d) and
            initial['original_affine_chord']==physical.get('original_affine_chord') and
            initial['common_control']==dict(h_mm=physical['old_h_mm'],C_mm=physical['old_C_mm']),
            'Different original center preparation')
    parent=m9['G3']['state']
    for tag in RULES:
        original_root=m9[tag]
        replay=initial['old_source_replay'][tag]
        require((replay['state'],replay['old_x'],replay['index'])==(
            original_root['state'],original_root['x'],original_root['index']) and replay['rule_blocks']==RULES[tag],
            'Different retained M9 predecessor')
        step=initial['initial_M11_sections'].get(tag)
        if not step or 'state' not in step:
            if step:
                outcome['initial_sections'][tag]=step
            continue
        group=outcome['source_cursors']['points/embedded_M9_fold_in_M11/'+tag]
        current,section=group['state'],group['full_section']
        require(step['original_trial']==original_root['state'] and step['parent']==parent==current['parent']['state_sha256'] and
                step['state']==current['checkpoint_sha256'] and step['x']==current['x_sha256'] and
                current['h_mm']==physical['old_h_mm'] and current['C_mm']==physical['old_C_mm'] and
                section['completed']==RULES[tag] and step['source']['index_sha256']==section['sha256'],
                'Different first connected M11 section')
        outcome['initial_sections'][tag]=step
        parent=step['state']
    if 'connected_fold.json' not in names:
        return outcome
    result=document('connected_fold.json')
    require(result['contract']==contract and result['original_fold']==m9 and
            result['original_fold_h_mm']==physical['old_h_mm'],'Different original M11 center')
    outcome['report_sha256']=digest('connected_fold.json')
    outcome['status']=result.get('status')
    for row in result['trials']:
        name=Path(row['state'])
        tag='G'+str(row['order'])
        group=outcome['source_cursors'][name.parent.parent.as_posix()]
        current,full,deriv=group['state'],group['full_section'],group['directional_derivatives']
        require(row['source_parent']==parent==current['parent']['state_sha256'] and
                row['npz_sha256']==current['checkpoint_sha256'] and row['x_sha256']==current['x_sha256'] and
                (current['h_mm'],current['C_mm'])==(row['h_mm'],row['C_mm']) and
                full['completed']==deriv['completed']==RULES[tag] and
                current['source_block_coverage']['full_section']['index_sha256']==full['sha256'] and
                row['directional_blocks']['directional_derivatives']['index_sha256']==deriv['sha256'],
                'Different predecessor, field or derivative source in fold continuation')
        outcome['trials'].append({k:row[k] for k in ('state','npz_sha256','x_sha256','source_parent','order','h_mm','C_mm',
            'r_N','relaxed_r_N','k_N_per_mm','physical_rank','full_tangent','physical_observables')})
        parent=row['npz_sha256']
    for tag,center in result['measured_centers'].items():
        matching=[trial for trial in result['trials'] if trial['npz_sha256']==center['npz_sha256'] and
                  trial['order']==int(tag[1])]
        require(len(matching)==1 and all(matching[0][key]==value for key,value in center.items()) and
                center['physical_rank']['fold_rank_resolved'],'Different measured local center')
        outcome['measured_centers'][tag]=center
    if result.get('status')=='two_source_local_fold_candidates':
        require(set(result['measured_centers'])==set(RULES) and result['local_fold_h_mm']==result['measured_centers']['G5']['h_mm'],
                'Incomplete two-source local fold')
        outcome.update({k:result[k] for k in ('local_fold_h_mm','local_source_linear_h_envelope_mm',
            'source_G3_G5_at_same_h_C','source_h_relative_difference','source_C_relative_difference','source_h_pass_2pct',
            'adjacent_M9_M11')})
    return outcome


def run(a, registration):
    archive.original(signed.BASE/registration['producer_entry'][0],registration['producer_entry'][1])
    physical=signed.read_registered(registration['producer_request'])
    job=signed.read_registered(registration['producer_job'])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as work:
        source=Path(work)/'actual_fold.zip'
        archive.archive_download(registration,source)
        with ZipFile(source) as z:
            result=collect(z,physical,registration,job)
    for name in ('source_cursors','initial_sections','trials','measured_centers'):
        folder=a.out/name
        field=result.pop(name)
        if isinstance(field,list):
            field={str(i+1).zfill(2):v for i,v in enumerate(field)}
        index={}
        for label,doc in field.items():
            ident=label.replace('/','_')
            folder.mkdir(exist_ok=True)
            member=folder/(ident+'.json')
            archive.save(member,doc)
            index[label]=dict(member=member.relative_to(a.out).as_posix(),bytes=member.stat().st_size,
                              sha256=hashlib.sha256(member.read_bytes()).hexdigest())
        result[name]=index
    archive.save(a.out/'actual_M11_fold_and_retained_material_sections.json',result)
    return result
