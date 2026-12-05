"""Read the measured fixed-thickness M11 branch and its current source checkpoint."""
import argparse
import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a90_M11_original_material_work_and_connected_sections_4f20805d as previous

source, require = previous.archive_source, previous.require


def collect(z,p,physical,proof,pair):
    names=set(z.namelist())
    require(len(names)==len(z.namelist()),'Duplicate numerical source member')
    hashes={}
    def digest(name):
        if name not in hashes:
            h=hashlib.sha256()
            with z.open(name) as stream:
                while chunk:=stream.read(4*1024*1024):
                    h.update(chunk)
            hashes[name]=h.hexdigest()
        return hashes[name]
    def document(name):
        data=z.read(name)
        hashes[name]=source.digest(data)
        return json.loads(data)
    def source_index(name):
        record=document(name)
        require(record['schema']=='q151-source-fold-blocks-v1' and 0<=record['completed']<=record['total'],
                'Different source accumulator')
        for pieces in record['members'].values():
            end=0
            for part in pieces:
                require(part['file']==part['sha256']+'.npz' and part['start']==end<=part['stop'] and
                        digest(str(Path(name).parent/part['file']))==part['sha256'],'Different source shard')
                end=part['stop']
        return dict(member=name,sha256=digest(name),phase=record['phase'],contract=record['contract_sha256'],
                    done=record['completed'],total=record['total'])
    role=p['role']
    require(role in ('minimum','saddle'),'Different branch')
    ident=document('identity.json')
    contract=proof['physical_contract']
    require(ident['role']==role and ident['contract']==contract and ident['request_sha256']==p['producer_request'][1]
            and ident['original_request_sha256']==physical['producer_request'][1] and
            ident['original_entry']==physical['producer_entry'],'Different physical or execution identity')
    report=dict(run_id=p['run_id'],job_id=p['job_id'],source_commit=p['source_commit'],
                archive_id=p['archive_id'],archive_sha256=p['archive_sha256'],archive_bytes=p['archive_bytes'],
                role=role,h_mm=p['h_mm'],physical_dimension=4524,fixed_C_S_dimension=4516,
                contract=contract,measured_M11_root=None,M9_M11_root_comparison=None,
                side_qualification=None,critical_thickness=None,steps=[],source_cursors={},states={})
    for group in ('reference_matrices','coordinate_arrays'):
        if group=='reference_matrices':
            evidence=proof[group]
        else:
            evidence=[proof[group]['index'],proof[group]['data']]
        for item in evidence:
            require(digest(item['member'])==item['sha256'],'Different original M11 reference or chart')
    for name in sorted(names):
        if not name.startswith('points/'+role+'-M11-'):
            continue
        if name.endswith('/states/blocks/full_section/index.json'):
            report['source_cursors'][name]=source_index(name)
        if name.endswith('/progress.json'):
            v=document(name)
            rel=Path(v['checkpoint_file'])
            require(rel.parts==('states',v['checkpoint_sha256']+'.npz') and
                    digest(str(Path(name).parent/rel))==v['checkpoint_sha256'] and v['profile_contract']==contract,
                    'Different current branch checkpoint')
            report['states'][name]=dict(sha256=digest(name),state=str(Path(name).parent/rel),
                    **previous.compact(v,('checkpoint_sha256','x_sha256','C_mm','h_mm','order','status','parent')))
    if 'incomplete.json' in names:
        report['stopping_record']=document('incomplete.json')
    report_name='M11_connected_'+role+'.json'
    if report_name not in names:
        return dict(report,status='no_original_branch_table')
    record=document(report_name)
    mid=proof['shared_middle']
    require(record['contract']==contract and record['role']==role and record['original_pair']==proof['original_M9_pair'] and
            record['original_archive']==physical['archive_sha256'] and record['h_mm']==p['h_mm']==proof['h_mm'] and
            record['from_same_M11_middle']==mid['G5_state'] and record['critical_thickness'] is None,
            'Different finite-space branch, wall or original source')
    report.update(status=record['status'],branch_file_bytes=z.getinfo(report_name).file_size,branch_file_sha256=digest(report_name),
                  original_shared_middle=mid['G5_state'],original_M9_pair=proof['original_M9_pair'])
    branch=record['branch']
    actual=record.get('shared_middle')
    if actual is None:
        require(not branch['steps'] and not branch['accepted_root'],'Missing original common middle')
        return report
    require(actual['G5_state']==mid['G5_state'] and actual['parent_state']==mid['parent'] and
            all(actual['measurement']['by_rule'][tag]['state_sha256']==mid['by_rule'][tag]['state_sha256']
                for tag in ('G3','G5')),'Different accepted M11 middle')
    accepted={mid['G5_state']:mid['C_mm']}
    candidates={}
    for step in branch['steps']:
        if step.get('status')!='measured':
            report['steps'].append(previous.compact(step,('status','order','stage')))
            continue
        ob=step['measurement']
        parent=step['parent_state']
        require(parent in accepted,'The new M11 point is not connected to its measured middle')
        q=[]
        prior=parent
        for tag,order in (('G3',3),('G5',5)):
            row=ob['by_rule'][tag]
            meta=source.read_state(z,row,order,ob['C_mm'],p)
            index=str(Path(row['state']).parent/'blocks/full_section/index.json')
            block=report['source_cursors'][index]
            require(meta['status']=='solved' and meta['profile_contract']==contract and meta['M']==11 and
                    meta['parent']==step[tag+'_solver_parent'] and meta['parent']['state_sha256']==prior and
                    block['sha256']==meta['source_block_coverage']['full_section']['index_sha256'] and
                    block['done']==block['total']==p['source_blocks'][tag] and
                    meta['latest_observation']['energy_J']==row['source_observables']['energy_J'] and
                    meta['latest_observation']['k_N_per_mm']==row['k_N_per_mm'],'Different material tangent or parent')
            prior=row['state_sha256']
            q.append(dict(tag=tag,state=prior,x=row['x_sha256'],index=block['sha256']))
        require(prior==step['G5_state'],'Different fine-source field')
        valid=step.get('continuation_accepted')
        if valid:
            require(step['oriented_increment']>0 and step['correction_ratio']<=1 and
                    step['parent_C_mm']==accepted[parent] and step['actual_C_mm']==ob['C_mm'],
                    'Different actual material continuation')
            accepted[prior]=ob['C_mm']; candidates[prior]=ob
        report['steps'].append(dict(parent=parent,C_mm=ob['C_mm'],source_states=q,accepted=valid,
            force_interval_N=ob['measured_force_interval_N'],slope_interval_N_per_mm=ob['measured_slope_interval_N_per_mm'],
            **previous.compact(step,('oriented_increment','correction_ratio'))))
    root=branch.get('accepted_root')
    if not root:
        return report
    state=root['source_state']
    sign=1 if role=='minimum' else -1
    ob=root['measurement']
    require(record['status']=='measured_connected_root' and state in candidates and candidates[state]==ob and
            root['from_same_M11_middle']==mid['G5_state'] and root['fixed_section']==4516 and root['radial_sign']==sign and
            all(s['fixed_section_positive'] and sign*s['k_N_per_mm']>0 for s in ob['by_rule'].values()),
            'A qualified root is not present in the connected M11 source states')
    report['measured_M11_root']=dict(state=state,C_mm=ob['C_mm'],measurement=ob,accuracy=root['accuracy'],
                                     sign_bracket_mm=branch['observed_opposite_sign_interval_mm'])
    comparison={}
    old=pair['roots'][role]
    for tag,row in ob['by_rule'].items():
        oldrow=old['source_levels'][tag]
        values={k:(oldrow['observables'][k],row['source_observables'][k]) for k in
                ('energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs')}
        values.update(C_mm=(old['C_mm'],ob['C_mm']),k_N_per_mm=(oldrow['k_N_per_mm'],row['k_N_per_mm']))
        comparison[tag]={k:dict(M9=a,M11=b,absolute=abs(a-b),relative_to_M11=abs((a-b)/b) if b else None,
                                 passes_2pct=abs(a-b)<=.02*abs(b) if b else None) for k,(a,b) in values.items()}
    report['M9_M11_root_comparison']=comparison
    return report


def main():
    parser=argparse.ArgumentParser()
    for k in ('grid-dir','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=json.loads(previous.registered([a.registration,a.sha256]))
    req=json.loads(previous.registered(p['producer_request']))
    job=json.loads(previous.registered(p['producer_job']))
    for spec in (p['producer_entry'],p['archive_reader']):
        previous.registered(spec)
    require(job['name']==p['case'] and job['script']==Path(p['producer_entry'][0]).name and
            p['producer_request'][1] in job['args'] and req['role']==p['role'],'Different original computation')
    physical=json.loads(previous.registered(req['archive_registration']))
    proof=json.loads(previous.registered(req['observed_original']))
    pair=json.loads(previous.registered(proof['original_M9_pair']))
    require(p['degree']==90 and p['h_mm']==proof['h_mm']==.00218 and
            p['fixed_section_dimension']==proof['fixed_C_S_columns']==4516 and
            p['old_native_columns']+p['added_columns']==proof['physical_columns']==4524,'Different physical section')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'source.zip'
        source.archive_download(p,path)
        with ZipFile(path) as z:
            result=collect(z,p,physical,proof,pair)
    source.save(a.out/('actual_M11_'+p['role']+'_and_adjacent_M9_root.json'),result)
    print(json.dumps({k:result[k] for k in ('status','branch_file_sha256','measured_M11_root','M9_M11_root_comparison')
                      if k in result},separators=(',',':'),allow_nan=False),flush=True)


if __name__=='__main__':
    main()
