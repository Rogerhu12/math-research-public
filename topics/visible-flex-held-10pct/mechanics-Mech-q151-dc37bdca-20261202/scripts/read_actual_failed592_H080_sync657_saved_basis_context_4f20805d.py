"""Read selected complete JSON bytes from the actual failed592 saved-basis657 archive."""
import argparse
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path,PurePosixPath
from stat import S_ISLNK
from zipfile import ZipFile

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-H080-657-failed592-literal-context-v1'
TRANSPORT=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
 '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
LOG=['scripts/read_actual_completed_job_failure_context_4f20805d.py',
 'b3f57e2e7e3a797064ef3fc61943e9395f9103aa43428f87237c03ed163e2d80']
STOP='H080_657_saved_basis_positive32_stop.json'
MEMBERS=[STOP,'H080_657_saved_basis_positive32_origin.json',
 'H080_657_original_740_members_preserved.json',
 'saved_basis_positive32_epoch/initial_model_radius.json',
 'saved_basis_positive32_epoch/progress.json',
 'H080_657_saved_basis_positive32_current.json']


def check(ok,message):
    if not ok:raise ValueError(message)


def digest(path):
    h=sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1048576),b''):h.update(block)
    return h.hexdigest()


def module(ref):
    path=BASE/ref[0];data=path.read_bytes()
    check(path.resolve().is_relative_to(BASE) and len(data)<100000 and
          sha256(data).hexdigest()==ref[1],'Different signed input helper')
    spec=importlib.util.spec_from_file_location('_q151_literal592_'+ref[1][:12],path)
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result)
    return result


def write(path,body):
    path.parent.mkdir(parents=True,exist_ok=True)
    if path.exists():
        check(path.is_file() and not path.is_symlink() and path.read_bytes()==body,'Changed literal output')
        return
    temporary=path.with_name(path.name+'.tmp')
    temporary.write_bytes(body);temporary.replace(path)


def run(a):
    body=a.plan.read_bytes()
    check(len(body)<100000 and sha256(body).hexdigest()==a.plan_sha256,'Different literal context request')
    p=json.loads(body);actual=[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]
    check(p['schema']==SCHEMA and p['entry']==actual and p['case']==os.environ['CASE'] and
          p['transport']==TRANSPORT and p['log_reader']==LOG and p['members']==MEMBERS,
          'Different selected original context')
    e=p['original_execution'];arc=p['archive']
    check((e['run_id'],e['job_id'],e['source_commit'],e['attempt'],e['case'])==
          (48433006823,148764429152,'2256d727a6ed5704e82411f81e87c380e545bb79',1,
           'H080-sync657-saved-W48-positive32-paired-coupled-continuation') and
          all(arc[k]==e[k] for k in ('run_id','job_id','source_commit')) and
          arc['archive_id']==16347904219 and arc['archive_bytes']==13655483 and
          arc['archive_sha256']=='3aa4bed6f5d724889da02f01c4dcadf6b92d1f00f7e5956ece3ea0193de22d04' and
          arc['archive_name']=='q151-extension-'+str(e['run_id'])+'-1-'+e['case'],
          'Different actual592 completed archive')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    archive=a.grid_dir/'actual_592_failed_saved_basis657.zip'
    executed=module(TRANSPORT).original_download(p,archive)
    check(executed['name']==e['case'] and archive.stat().st_size==arc['archive_bytes'] and
          digest(archive)==arc['archive_sha256'],'Different official job or full ZIP bytes')
    found=[];missing=[];total=0
    with ZipFile(archive) as z:
        names=z.namelist()
        check(len(names)==len(set(names)),'Repeated original ZIP names')
        for name in names:
            member=PurePosixPath(name);info=z.getinfo(name)
            check(not member.is_absolute() and '..' not in member.parts and '\\' not in name and
                  member.as_posix()==name.rstrip('/') and not S_ISLNK(info.external_attr>>16) and
                  not(info.flag_bits&1),'Unsafe original member')
        for name in MEMBERS:
            if name not in names:
                missing.append(name);continue
            info=z.getinfo(name)
            check(not info.is_dir() and 0<info.file_size<100000,'Original context is not a whole small JSON')
            data=z.read(name);value=json.loads(data.decode('utf-8'))
            check(len(data)==info.file_size,'Different complete original member length')
            if name==STOP:
                check(value['entry']==p['physical_entry'] and
                      value['execution']=={k:e[k] for k in ('run_id','attempt','source_commit','case')},
                      'Different original physical STOP source')
            published='original_592/'+name
            write(a.out/published,data);total+=len(data)
            found.append(dict(member=name,bytes=len(data),sha256=sha256(data).hexdigest(),published=published))
    context=None
    if STOP in missing:
        token=os.environ.get('HELD10_GH_TOKEN','');check(bool(token),'Missing original diagnostic token')
        context=module(LOG).read_log(e['job_id'],token)
    receipt=dict(schema=SCHEMA,entry=actual,request=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256],
        execution=dict(run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                       source_commit=os.environ['GITHUB_SHA'],case=p['case']),
        original_execution=executed,archive=arc,original_request=p['original_request'],
        members=found,absent_selected_members=missing,literal_bytes_preserved=True,
        native_log_context_if_no_STOP=context,new_integrations=0,new_equilibria=0,
        original_physical_worker_executions=0,scientific_progress_not_inferred=True)
    output=(json.dumps(receipt,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    check(len(output)<95000 and total+len(output)<=300000,'Original context exceeds small delivery budget')
    write(a.out/'H080_657_actual_failed592_context_delivery.json',output)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
