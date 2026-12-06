"""Recover the second positive-wall barrier from its previously accepted well and its own saddle continuation."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import fold_a90_M13_second_thickness_from_two_measured_roots_4f20805d as owner
import read_a90_M13_second_positive_wall_and_original_endpoint_sections_4f20805d as wall

signed, archive, require = wall.former, wall.archive, wall.require


def continuation(z,p,job):
    require(job['name']==p['case'] and job['script']==Path(p['producer_entry'][0]).name and
            p['producer_request'][1] in job['args'],'Different numerical continuation')
    request=signed.read_registered(p['producer_request'])
    original=signed.read_registered(request['readback_request'])['a90']
    first=signed.read_registered(original['producer_request'])
    earlier=signed.read_registered(first['measured_M13_pair'])
    previous=signed.read_registered(request['measured_wall'])
    parent_job=signed.read_registered(original['producer_job'])
    require(previous['producer']['archive_sha256']==original['archive_sha256'] and
            previous['original_pair']==first['measured_M13_pair'] and
            previous['target']['target_h_mm']==.0021146 and earlier['h_mm']==.00218 and
            previous['two_wall_comparison'] is None,'Different original wells or thicknesses')
    names=set(z.namelist())
    require(len(names)==len(z.infolist()),'Repeated numerical archive member')
    audit_name='resumed_thinner_saddle_source.json'
    if audit_name not in names:
        return dict(status='no_resumed_source_record',physical_stop={
            n:json.loads(z.read(n)) for n in ('incomplete.json','physical_stop.json') if n in names})
    audit=json.loads(z.read(audit_name))
    require(audit['original_archive']==original['archive_sha256'] and
            audit['contract']==previous['identity']['contract'] and
            audit['earlier_wall_report']==previous['registration_sha256'] and
            audit['earlier_root']==request['well'] and audit['earlier_middle']==request['middle'] and
            audit['current_target_h_mm']==.0021146 and audit['first_saddle_G5_before']==537 and
            audit['first_saddle_G5_total']==556,'Changed signed starting cursor or root')
    root=previous['branches']['minimum']['root']

    def finish(result,report,roots,reference):
        result['two_wall_comparison']=None
        carried=report.get('previously_accepted_minimum')
        if carried is None:
            require(not roots and report['measured_thickness_pair'] is None,'Missing original signed well')
            return
        obs=carried['measurement']
        require(carried['source_state']==request['well']==root['G5_state'] and
                carried['fixed_section']==5296 and carried['radial_sign']==1 and
                carried['from_same_M13_middle']==request['middle']==report['middle']['G5_state'] and
                obs['C_mm']==root['C_mm'] and carried['accuracy']==root['accuracy'],
                'Different previously accepted minimum')
        for tag in ('G3','G5'):
            src=obs['by_rule'][tag]
            row=root['by_rule'][tag]
            require(src['state_sha256']==row['state_sha256'] and src['x_sha256']==row['x_sha256'] and
                    src['C_mm']==row['C_mm'] and src['k_N_per_mm']==row['k_N_per_mm']>0 and
                    src['fixed_section_positive'] and all(src['source_observables'][k]==v
                      for k,v in row['source_observables'].items()),'Different well state or membrane and bending energies')
        result['branches']['minimum']=previous['branches']['minimum']
        result['retained_minimum_receipt']=request['measured_wall']
        if 'saddle' not in roots:
            require(report['measured_thickness_pair'] is None,'Reported thinner barrier without a measured saddle')
            return
        roots['minimum']=root
        pair=report['measured_thickness_pair']
        if pair is not None:
            wall.signed_wall(result,report,roots,reference)
            result['two_wall_source']='original_solver_pair'
            return
        # The accepted-root records can exist even when the outer status assignment did not run.
        # Independently evaluate the original two-wall formula on these measured, connected endpoints.
        source={'by_rule':{tag:{'M13_saddle_minus_well':reference['by_rule'][tag]['saddle_minus_well']}
                    for tag in ('G3','G5')}}
        both={role:dict(measurement=dict(by_rule=point['by_rule'])) for role,point in roots.items()}
        combined=owner.compare(reference['h_mm'],report['target']['target_h_mm'],source,both,
                               reference['whole_family_reference'])
        wall.signed_wall(result,dict(report,measured_thickness_pair=combined,
                         status='two_connected_M13_barriers_at_measured_positive_walls'),roots,reference)
        result['two_wall_source']='recovered_from_both_original_accepted_branches'

    # Older traces can stop after writing a completed signed root, before filling the outer status string.
    # Keep every numerical requirement in the original reader, including the bracket, sign and actual source parents.
    def status_checked(text):
        old="branch['status'] == 'measured_connected_root'"
        require(text.count(old)==1,'Changed root status interface')
        return text.replace(old,"branch.get('status') in (None, 'measured_connected_root')")
    src=inspect.getsource(wall.collect)
    anchor='original=inspect.getsource(former.collect)'
    require(src.count(anchor)==1,'Changed two-wall reader source')
    ns=dict(wall.collect.__globals__,signed_wall=finish,status_checked=status_checked)
    exec(compile(src.replace(anchor,'original=status_checked(inspect.getsource(former.collect))'),__file__+'::completed_saddle','exec'),ns)
    result=ns['collect'](z,original,parent_job,first,earlier)
    result['original_producer']=result.pop('producer')
    result['producer']={k:p[k] for k in ('run_id','job_id','archive_id','archive_bytes','archive_sha256')}
    result['source_recovery']=audit
    return result


def run(a,p):
    archive.original(signed.BASE/p['producer_entry'][0],p['producer_entry'][1])
    job=signed.read_registered(p['producer_job'])
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        path=Path(tmp)/'resumed_second_wall.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            result=continuation(z,p,job)
    records={}
    for key in ('source_cursors','latest_states'):
        for name,entry in result.pop(key,{}).items():
            records.setdefault(Path(name).parts[1],{}).setdefault(key,{})[name]=entry
    result['source_records']={}
    for node,value in records.items():
        dest=a.out/'source_records'/(node+'.json')
        dest.parent.mkdir(exist_ok=True)
        archive.save(dest,value)
        result['source_records'][node]=dict(member=dest.relative_to(a.out).as_posix(),bytes=dest.stat().st_size,
                                          sha256=hashlib.sha256(dest.read_bytes()).hexdigest())
    archive.save(a.out/'actual_M13_two_thicknesses_after_the_measured_saddle_source.json',result)
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--registration',required=True)
    parser.add_argument('--sha256',required=True)
    a=parser.parse_args()
    p=signed.read_registered([a.registration,a.sha256])
    run(a,p)


if __name__=='__main__':
    main()
