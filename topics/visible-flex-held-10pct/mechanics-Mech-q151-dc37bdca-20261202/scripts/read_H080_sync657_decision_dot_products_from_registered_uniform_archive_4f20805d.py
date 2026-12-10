"""Read selected original H080 fields and the exact dot-product crosschecks, without a shell evaluation."""
from pathlib import Path
from hashlib import sha256
import argparse, json, os
from zipfile import ZipFile
import receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d as transport

BASE=Path(__file__).resolve().parents[1]
HERE=Path(__file__).resolve()
ACTUAL='actual_H080_sync657_saved_basis_positive32_epoch.json'
RESTORE='restore_H080_sync657_saved_basis_positive32_epoch.json'
check=transport.check


def fetch(p,grid):
    e=p['original_execution']
    s=p['archive']
    check(e['job_id']==149225690565 and e['run_id']==48567328795 and e['attempt']==1 and
          s['archive_name']=='q151-extension-48567328795-1-'+e['case'] and
          all(e[k]==s[k] for k in ('run_id','job_id','source_commit')) and
          p['original_step_conclusions']=={'7':'success','10':'success','11':'success','12':'failure'},
          'Different completed readback identity')
    grid.mkdir(parents=True,exist_ok=True)
    arc=grid/'measured_H080_uniform_readback.zip'
    job=transport.original_download(p,arc)
    check(job['name']==e['case'] and arc.stat().st_size==s['archive_bytes'] and
          sha256(arc.read_bytes()).hexdigest()==s['archive_sha256'],'Different original readback')
    return arc


def member(bank,ref):
    name,n,h=ref
    check(Path(name).name==name and name.endswith('.json') and bank.getinfo(name).file_size==n<100000,
          'Different registered small JSON member')
    data=bank.read(name)
    check(sha256(data).hexdigest()==h,'Different small JSON body')
    return data


def run(a):
    data=a.plan.read_bytes()
    check(sha256(data).hexdigest()==a.plan_sha256,'Changed selection')
    p=json.loads(data)
    check(p['entry']==[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()] and
          os.environ['CASE']==p['case'] and transport.signed(p['transport'])[0].resolve()==Path(transport.__file__).resolve(),
          'Unexpected readback or transport')
    arc=fetch(p,a.grid_dir)
    with ZipFile(arc) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate JSON file')
        saved=json.loads(z.read(RESTORE));result=json.loads(member(z,saved['readback']))
        check(saved['readback'][0]==ACTUAL and result['read_complete'] and
              result['entry']==p['reader'] and result['request']==p['request'] and
              result['archive']==saved['archive']==p['physical'] and
              result['inventory_pages']==saved['inventory_pages'] and
              result['current_point']==saved['current_point'] and
              result['accepted_count']==saved['accepted_count']>=52 and
              result['new_material_integrations']==result['new_equilibria']==0,
              'Different measured search result')
        for ref in saved['inventory_pages']:
            member(z,ref)
        for ref in result['recomputed_reductions']['pages']:
            transport.write_exact(a.out/ref[0],member(z,ref))
        for name in (ACTUAL,RESTORE):
            check(z.getinfo(name).file_size<100000,'Different archive member')
            transport.write_exact(a.out/name,z.read(name))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
