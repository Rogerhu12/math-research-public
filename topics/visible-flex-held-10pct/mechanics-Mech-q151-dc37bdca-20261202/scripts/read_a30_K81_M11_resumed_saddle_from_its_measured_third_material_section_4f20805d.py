"""Recover a resumed 30 degree saddle or a second-wall 90 degree saddle from its own numerical archive."""
import argparse
import json
from pathlib import Path
import inspect
from unittest.mock import patch
from zipfile import ZipFile

import read_measured_a60_M11_fold_and_a30_K81_M11_saddle_with_its_well_4f20805d as a30


archive,require,signed=a30.archive,a30.require,a30.signed
ARCHIVE_KEYS=('run_id','job_id','source_commit','archive_id','archive_name','archive_bytes','archive_sha256')


def actual_registration(p):
    archive.original(signed.BASE/p['producer_entry'][0],p['producer_entry'][1])
    physical=signed.read_registered(p['producer_request'])
    job=signed.read_registered(p['producer_job'])
    require(job['name']==p['case'] and job['script']==Path(p['producer_entry'][0]).name
            and p['producer_request'][0] in job['args'] and p['producer_request'][1] in job['args'],
            'Different actual saddle continuation')
    return physical


def raw_documents(z,names):
    return {n:json.loads(z.read(n)) for n in names if n in z.namelist()}


original_collector_factory = a30.roots.collector


def measured_branch(branch):
    """Recognize the original accepted_root saved inside trace before its caller writes the status string."""
    if branch.get('status') == 'measured_connected_root':
        return True
    if 'status' in branch:
        return False
    root = branch['accepted_root']
    rows = [r for r in branch['steps'] if r.get('continuation_accepted') and r.get('G5_state') == root['source_state']]
    if len(rows) != 1:
        return False
    row = rows[0]
    m = row['measurement']
    lo, hi = branch['observed_opposite_sign_interval_mm']
    acc = root['accuracy']
    return (root['measurement'] == m and acc == row['local_position_and_energy_resolution'] and
            root['fixed_section'] == 5620 and root['radial_sign'] == -1 and
            root['from_same_M11_middle'] == branch['common_M11_middle'] and
            root['source_state'] == m['by_rule']['G5']['state_sha256'] and
            lo-acc['linearized_distance_mm'] <= m['C_mm'] <= hi+acc['linearized_distance_mm'] and
            acc['maximum_linearized_force_N'] <= 1.e-7 and
            all(max(abs(v['force_N']),abs(v['relaxed_force_N']))<=1.e-7 for v in m['by_rule'].values()))


def read_recorded_root():
    old = a30.roots
    original = inspect.getsource(old.previous.collect)
    test = "branch['status'] == 'measured_connected_root' and"
    require(original.count(test)==1,'Changed original recorded-root consumption')
    original = original.replace(test, 'measured_branch(branch) and')
    builder = inspect.getsource(original_collector_factory)
    start, scope = "inspect.getsource(previous.collect)", "scope=dict(previous.collect.__globals__)"
    require(builder.count(start)==builder.count(scope)==1,'Different K81 physical archive reader')
    builder = builder.replace(start,'original_template').replace(scope,
        'scope=dict(previous.collect.__globals__,measured_branch=measured_branch)')
    env = dict(original_collector_factory.__globals__,original_template=original,measured_branch=measured_branch)
    exec(compile(builder,old.__file__+'::K81_source_before_final_status','exec'),env)
    return env['collector']()


def read30(a,p):
    physical=actual_registration(p)
    original=signed.read_registered(physical['two_original_archives'])['a30']
    proof=signed.read_registered(physical['measured'])
    role=signed.read_registered(original['producer_request'])
    well=signed.read_registered(original['registered_minimum'])
    cut=proof['branches']['saddle']
    require(proof['archive_sha256']==original['archive_sha256'] and proof['role_execution']['request_sha256']==original['producer_request'][1]
            and well['contract']==proof['contract'] and cut['common_middle']==role['middle']==proof['interior'][-1]['G5_state']
            and len(cut['steps'])==2 and cut['root'] is None and proof['interior'][-1]['force_sign']==-1,
            'Different previous K81 saddle or registered well')
    expected=dict(request_sha256=p['producer_request'][1],original_request=original['producer_request'],
        physical_contract=proof['contract'],actual_archive=original,measured=physical['measured'],
        incoming=cut['steps'][-1],restored_sources=physical['nodes'],minimum=original['registered_minimum'])
    # The 552-block producer deliberately dispatches the same earlier saddle request, retaining its contract.
    origin=dict(original,**{k:p[k] for k in ARCHIVE_KEYS})
    original_transport=archive.archive_download
    audit={}
    def receive_archive(reg,destination):
        require(reg['archive_sha256']==p['archive_sha256'],'Different selected 30 degree artifact')
        original_transport(p,destination)
        with ZipFile(destination) as z:
            audit.update(raw_documents(z,('actual_saddle_552_recovery.json',
                'actual_a30_M11_two_connected_roots_and_measured_barrier.json','incomplete.json')))
            stop={}
            for name in z.namelist():
                base=Path(name).name
                if (base.startswith('failure') or base in ('physical_stop.json','incomplete.json','error.json')) and name.endswith('.json') and z.getinfo(name).file_size < 96000:
                    data=z.read(name)
                    stop[name]=dict(bytes=len(data),sha256=a30.hashlib.sha256(data).hexdigest(),actual=json.loads(data))
            trace_doc='a30_K81_connected_M11_pair.json'
            if trace_doc in z.namelist():
                data=z.read(trace_doc);report=json.loads(data)
                side=report.get('branches',{}).get('saddle',{})
                candidate=side.get('accepted_root') or {}
                audit['recorded_report']=dict(bytes=len(data),sha256=a30.hashlib.sha256(data).hexdigest(),
                    status=report.get('status'),branch_status=side.get('status'),branch_keys=sorted(side),
                    accepted_root_state=candidate.get('source_state'),observed_bracket=side.get('observed_opposite_sign_interval_mm'),
                    root_accuracy=candidate.get('accuracy'),original_source_progress={
                        n:json.loads(z.read(n)) for n in z.namelist() if n.endswith('/physical_stop.json')})
            audit['stops']=stop
            archive.save(a.out/'actual_saddle_execution_and_stop.json',audit)
            if 'execution.json' in z.namelist():
                require(audit.get('actual_saddle_552_recovery.json')==expected,
                        'Different signed four-section resume or physical predecessor')
    a.out.mkdir(parents=True,exist_ok=True)
    # The branch itself stores accepted_root and calls save() before returning the status to its caller.
    with patch.object(archive,'archive_download',receive_archive),patch.object(a30.roots,'collector',read_recorded_root):
        result=a30.read_saddle(a,origin)
    result['resumed_archive']={k:p[k] for k in ARCHIVE_KEYS}
    result['earlier_archive']=physical['measured']
    result['resume_audit']=audit.get('actual_saddle_552_recovery.json')
    measured=result.get('two_measured_endpoints')
    published=audit.get('actual_a30_M11_two_connected_roots_and_measured_barrier.json')
    if published is not None:
        require(measured is not None and all(published[k]==v for k,v in measured.items()) and
                published['contract']==proof['contract'] and published['registered_minimum']==original['registered_minimum']
                and published['original_stop']==physical['measured'],'Different reported measured endpoint comparison')
    result['producer_comparison_available']=published is not None
    result['actual_execution_stop']=audit.get('stops',{})
    result['original_report_and_branch_status']=audit.get('recorded_report')
    archive.save(a.out/'actual_K81_M11_30_degree_saddle_after_552_G5_blocks.json',result)
    duplicate=a.out/'actual_a30_K81_M11_pair_and_source_cursors.json'
    if duplicate.is_file():
        duplicate.unlink()
    return result


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    a=parser.parse_args()
    p=signed.read_registered([str(a.request),a.request_sha])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    for name,sha in p['operators'].items():
        archive.original(signed.BASE/name,sha)
    read30(a,p)
