"""Read the measured affine saddle and pair it with its already accepted same-branch minimum."""
import argparse
import hashlib
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import read_a60_M11_affine_endpoints_from_measured_original_branches_4f20805d as earlier

signed,archive,require=earlier.common,earlier.archive,earlier.require


def include_measured_minimum(chord,well):
    body=inspect.getsource(earlier.collector)
    first='    for old,new,count in edits:'
    scope='chord=chord,original=SimpleNamespace'
    require(body.count(first)==body.count(scope)==1,'Changed affine readback expansion')
    body=body.replace(first,
        '''    edits.append(("    roots = {}", "    roots = {'minimum':registered_well}", 1))
'''+first).replace(scope,'chord=chord,registered_well=registered_well,original=SimpleNamespace')
    env=dict(earlier.collector.__globals__,registered_well=well)
    exec(compile(body,str(Path(earlier.__file__))+'::prior_accepted_affine_minimum','exec'),env)
    return env['collector'](chord)


def measure(a,p):
    check_job=signed.read_registered(p['producer_job'])
    archive.original(signed.BASE/p['producer_entry'][0],p['producer_entry'][1])
    reg=signed.read_registered(p['producer_request'])
    path_plan=signed.read_registered(reg['source_request'])
    former=signed.read_registered(path_plan['archive_registration'])
    oldjob=signed.read_registered(former['producer_job'])
    physical=signed.read_registered(former['producer_request'])
    work=signed.read_registered(physical['added_work'])
    old_request=signed.read_registered(physical['work_request'])
    pair=signed.read_registered(old_request['pair'])['a60_affine']
    accepted=signed.read_registered(path_plan['prior_minimum'])
    oldproof=signed.read_registered(path_plan['actual_readback'])
    previous_stop=signed.read_registered(reg['source_stop'])
    well=accepted['roots']['minimum']
    h,chord=former['h_mm'],accepted['current_space']['affine_chord']
    contract=oldproof['contract']
    require(check_job['name']==p['case'] and check_job['script']==Path(p['producer_entry'][0]).name and
        p['producer_request'][1] in check_job['args'] and reg['archive']==previous_stop['archive'] and
        previous_stop['physical_contract']==contract and previous_stop['original_well']==well['G5_state'] and
        well==oldproof['branches']['minimum']['root'] and
        well['G5_state']==path_plan['accepted_minimum'] and oldproof['interior'][-1]['G5_state']==path_plan['middle'] and
        oldproof['interior'][-1]['force_sign']==-1 and chord==pair['affine_chord_coordinate'] and
        (oldproof['degree'],oldproof['h_mm'],oldproof['physical'],oldproof['fixed_C_S'])==(60,h,4525,4516),
        'Different actual saddle, common section, affine displacement, or accepted well')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    current=dict(former,**{k:p[k] for k in ('run_id','job_id','source_commit','archive_id','archive_bytes','archive_sha256')})
    current.update({k:former[k] for k in ('case','producer_job','producer_entry','producer_request')})
    expected_execution=dict(physical_contract=contract,request_sha256=p['producer_request'][1],
        prior_minimum=path_plan['prior_minimum'],original_readback=path_plan['actual_readback'],
        source_archive=former['archive_sha256'])
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        path=Path(folder)/'actual_saddle.zip'
        archive.archive_download(p,path)
        with ZipFile(path) as z:
            names=set(z.namelist())
            require(len(names)==len(z.namelist()),'Duplicate numerical archive member')
            def doc(name):
                return json.loads(z.read(name))
            audit={n:doc(n) for n in ('execution.json','retained_source_sections.json','incomplete.json') if n in names}
            ret=audit.get('retained_source_sections.json')
            if ret is not None:
                require(ret['contract']==contract and ret['source']==reg['archive']['archive_sha256'] and
                    set(ret['source_nodes'])==set(path_plan['nodes']), 'Different restored affine sections')
            if 'execution.json' in audit:
                require(audit['execution.json']==expected_execution,'Different initial measured saddle execution')
            label='a60_actual_affine_connected_M11_pair.json'
            if label not in names:
                result=dict(status='original_report_absent',accepted_pair=None,branches={},interior=[],
                            source_cursors={},latest_states={})
                audit['stops']={n:doc(n) for n in names if Path(n).name.startswith('failure') and n.endswith('.json')}
                audit['retained_indices']={n:dict(sha256=hashlib.sha256(z.read(n)).hexdigest(),
                    completed=doc(n)['completed'],total=doc(n)['total']) for n in names
                    if n.startswith('points/') and n.endswith('states/blocks/full_section/index.json')}
            else:
                require(audit.get('execution.json')==expected_execution and ret is not None,'Missing actual source owner')
                observed=doc(label)
                previous=dict(source=path_plan['prior_minimum'],G5_state=well['G5_state'],
                    source_archive=former['archive_sha256'],C_mm=well['C_mm'],by_rule=well['by_rule'])
                if 'previously_accepted_minimum' in observed:
                    require(observed['previously_accepted_minimum']==previous and
                        observed['shared_middle']['G5_state']==path_plan['middle'],'Changed accepted well or middle')
                if observed['branches'] or observed['accepted_pair'] is not None:
                    require(observed['previously_accepted_minimum']==previous and set(observed['branches'])=={'saddle'},
                            'Different well ancestry or connected saddle trace')
                result=include_measured_minimum(chord,well)(z,current,oldjob,physical,work,pair)
    result.update(producer={k:p[k] for k in ('run_id','job_id','source_commit','archive_id','archive_bytes','archive_sha256')},
                  degree=60,h_mm=h,affine_chord_coordinate=chord,previously_accepted_minimum=path_plan['prior_minimum'],
                  actual_saddle_execution=audit,fixed_section=4516)
    groups={}
    for key in ('latest_states','source_cursors'):
        for name,record in result.pop(key,{}).items():
            groups.setdefault(Path(name).parts[1],{}).setdefault(key,{})[name]=record
    result['source_records']={}
    for node,record in groups.items():
        directory=a.out/'original_sections';directory.mkdir(exist_ok=True)
        file=directory/(node+'.json');archive.save(file,record)
        result['source_records'][node]=dict(member=file.relative_to(a.out).as_posix(),bytes=file.stat().st_size,
            sha256=hashlib.sha256(file.read_bytes()).hexdigest())
    archive.save(a.out/'actual_affine_saddle_completion_and_measured_M11_pair.json',result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for flag in ('grid-dir','out','request'):
        parser.add_argument('--'+flag,type=Path,required=True)
    parser.add_argument('--request-sha',required=True)
    args=parser.parse_args()
    measure(args,signed.read_registered([str(args.request),args.request_sha]))
