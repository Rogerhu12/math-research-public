"""Recover a resumed 30 degree saddle or a second-wall 90 degree saddle from its own numerical archive."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import read_measured_a60_M11_fold_and_a30_K81_M11_saddle_with_its_well_4f20805d as a30
import read_a90_M13_second_positive_wall_and_original_endpoint_sections_4f20805d as a90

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
            if 'execution.json' in z.namelist():
                require(audit.get('actual_saddle_552_recovery.json')==expected,
                        'Different signed four-section resume or physical predecessor')
    with patch.object(archive,'archive_download',receive_archive):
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
    archive.save(a.out/'actual_K81_M11_30_degree_saddle_after_552_G5_blocks.json',result)
    return result


def read90(a,p):
    physical=actual_registration(p)
    reg=signed.read_registered(physical['readback_request'])['a90']
    first=signed.read_registered(physical['measured_wall'])
    old_request=signed.read_registered(reg['producer_request'])
    old_job=signed.read_registered(reg['producer_job'])
    earlier=signed.read_registered(old_request['measured_M13_pair'])
    well=first['branches']['minimum']['root']
    contract=first['identity']['contract']
    require(first['producer']['archive_sha256']==reg['archive_sha256'] and first['two_wall_comparison'] is None and
            well['G5_state']==physical['well'] and first['interior'][-1]['G5_state']==physical['middle'] and
            first['interior'][-1]['force_sign']==-1,'Different signed second-thickness minimum or negative interior')
    source=dict(reg,**{k:p[k] for k in ARCHIVE_KEYS})
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'second_wall_saddle.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            audit=raw_documents(z,('resumed_thinner_saddle_source.json','incomplete.json'))
            retained=audit.get('resumed_thinner_saddle_source.json')
            name='M13_two_thicknesses_connected_barrier.json'
            if name in z.namelist():
                raw=json.loads(z.read(name))
                require(retained is not None and retained['contract']==contract and
                        retained['original_archive']==reg['archive_sha256'] and
                        retained['earlier_wall_report']==first['registration_sha256'] and
                        retained['earlier_root']==well['G5_state'] and retained['earlier_middle']==physical['middle'] and
                        retained['current_target_h_mm']==raw['target']['target_h_mm']==.0021146 and
                        retained['first_saddle_G5_before']==537 and retained['first_saddle_G5_total']==556,
                        'Changed restored 537-block source or second wall')
                if raw['branches'] or raw['measured_thickness_pair'] is not None:
                    root=raw['previously_accepted_minimum']
                    require(set(raw['branches'])=={'saddle'} and root['fixed_section']==5296 and root['radial_sign']==1
                            and root['source_state']==well['G5_state'] and root['from_same_M13_middle']==physical['middle']
                            and root['accuracy']==well['accuracy'] and root['measurement']['C_mm']==well['C_mm'],
                            'Different accepted second-wall minimum or independent saddle continuation')
                    for tag in ('G3','G5'):
                        current=root['measurement']['by_rule'][tag]
                        real=well['by_rule'][tag]
                        require(current['state_sha256']==real['state_sha256'] and current['x_sha256']==real['x_sha256']
                                and current['k_N_per_mm']==real['k_N_per_mm'] and
                                all(current['source_observables'][k]==v for k,v in real['source_observables'].items()),
                                'Different signed second-wall energy, strain or stiffness')
            def compare(result,report,roots,previous):
                if roots:
                    require(report['shared_middle']['G5_state']==physical['middle'],'Different actual saddle branch')
                a90.signed_wall(result,report,dict(roots,minimum=well),previous)
            collector=FunctionType(a90.collect.__code__,dict(a90.collect.__globals__,signed_wall=compare),'collect')
            result=collector(z,source,old_job,old_request,earlier)
    result.update(resumed_archive={k:p[k] for k in ARCHIVE_KEYS},prior_read=physical['measured_wall'],
                  prior_minimum=first['branches']['minimum'],resume_audit=audit)
    groups={}
    for field in ('latest_states','source_cursors'):
        for name,record in result.pop(field,{}).items():
            groups.setdefault(Path(name).parts[1],{}).setdefault(field,{})[name]=record
    result['source_records']={}
    folder=a.out/'original_M13_thinner_sections'
    folder.mkdir(exist_ok=True)
    for group,rows in groups.items():
        f=folder/(group+'.json');archive.save(f,rows)
        result['source_records'][group]=dict(member=f.relative_to(a.out).as_posix(),bytes=f.stat().st_size,
                                            sha256=a90.hashlib.sha256(f.read_bytes()).hexdigest())
    archive.save(a.out/'actual_M13_second_wall_connected_saddle_and_barrier.json',result)
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    a=parser.parse_args()
    p=signed.read_registered([str(a.request),a.request_sha])
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    for name,sha in p['operators'].items():archive.original(signed.BASE/name,sha)
    {'a30':read30,'a90':read90}[p['case_family']](a,p)


if __name__=='__main__':
    main()
