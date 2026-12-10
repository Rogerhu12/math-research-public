"""Read the actual direct 310-degree execution and its original fine-Gram proposal journal."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import traceback
from zipfile import ZipFile

import contact_H080_return310_continue_in_the_original_3599_frame_from_preserved_blocks_4f20805d as producer
import read_H080_fixed_sync_return310_with_preserved_M20_frame_native_cycle_and_phase_4f20805d as inherited

HERE=Path(__file__).resolve()
BASE=producer.BASE
WORKER=["scripts/contact_H080_return310_continue_in_the_original_3599_frame_from_preserved_blocks_4f20805d.py","03f66533044e8692758ea2a167359476a83010eaed27f0f01fefaa7b7c129c7f"]
SCHEMA='q151-H080-return310-original-3599-direct-readback-v1'
old=inherited.old
check=producer.check


def entry():
    return [HERE.relative_to(BASE).as_posix(),producer.digest(HERE.read_bytes())]


def frame_proof(b,ref,p,prior):
    frame,frame_source=b.doc(producer.FRAME)
    w=producer.signed(producer.PRIOR12)['natural_frame']
    gram=prior['fine_direction_model']
    final={k:gram[k] for k in ('A','W','H0')}
    parent=producer.signed(gram['origin']['gram_source'])['source']
    check(frame['request']==ref and frame['provider']==p['reference_provider'] and
          frame['binding']==p['reference_binding'] and frame['source_archives']==producer.MATERIAL_REQUEST and
          frame['material_search']==producer.LEGACY and frame['original_archives']==list(producer.IDS) and
          frame['pressure_frame']=={k:w['original_'+k] for k in final} and
          frame['twelve_frame']=={k:parent['previous_'+k] for k in final} and
          frame['final_frame']==final and frame['loaded_operator']==prior['material_frame']['operator'] and
          frame['window_counts']==[36,12,3] and frame['source_map']==gram['source_map']['raw'] and
          frame['fine_gram']==gram['g5t2048_gram']['raw'] and 0<=frame['normalized_AW']<1e-7 and
          re.fullmatch('[0-9a-f]{64}',frame['reference_receipt_sha256']),'Different measured physical frame')
    restored,source=b.doc(producer.INHERITED)
    pages=[dict(x=row['x'],d=row['d'],source=row['uniform']['source'],done=row['uniform']['done'],
                total=row['uniform']['total']) for row in prior['search']['current_or_pending_material']
           if row['role']=='trial' and row['uniform']['remaining']]
    check(restored['archive']==prior['archive'] and restored['current']==prior['current_x_d'] and
          restored['state']==prior['accepted_field']['state']['source'] and
          restored['accepted_steps']==len(prior['accepted_field']['history']) and
          restored['operator']==frame['loaded_operator'] and restored['pending']==pages,
          'Different restored state or material journal')
    return dict(frame_source=frame_source,inherited_source=source,frame=final,operator=frame['loaded_operator'],
                reference_receipt_sha256=frame['reference_receipt_sha256'],starting_pending=pages)


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    r=producer.signed(ref)
    check(r['schema']==SCHEMA and r['entry']==entry() and r['producer']==WORKER and
          r['inner_reader']==inherited.INNER_READER and r['physical_reader']==inherited.PHYSICAL and
          r['compact_reader']==inherited.COMPACT,'Different direct return-310 reader')
    for source,mod in ((WORKER,producer),(inherited.INNER_READER,old),(inherited.PHYSICAL,old.physical),
                       (inherited.COMPACT,old.compact),(producer.LEGACY,old.producer)):
        check(producer.fixed(source)==Path(mod.__file__).resolve(),'Different original field reader')
    p,q,prior=producer.settings(r['physical_request'])
    reg,job=producer.actual_job(r['physical_request']);arc=r['archive']
    check(reg==r['physical_job'] and r['previous_receipt']==p['received'],'Different actual numerical job')
    match=re.fullmatch('q151-extension-'+str(arc['run_id'])+r'-([1-9][0-9]*)-'+re.escape(job['name']),arc['archive_name'])
    check(match,'Different actual archive or execution case')
    attempt=int(match.group(1))
    checked,_=inherited.transformed(old.checked_job,[
        ("job['script']==Path(producer.__file__).name","job['script']==Path(outer.__file__).name"),
        ("((producer,r['producer']),","((outer,r['producer']),(producer,inner_ref),"),
        ("'q151-extension-%d-1-%s'%(arc['run_id'],job['name'])",
         "'q151-extension-%d-%d-%s'%(arc['run_id'],outer_attempt,job['name'])")],
        dict(outer=producer,inner_ref=producer.LEGACY,outer_attempt=attempt))
    receive,_=inherited.transformed(old.receive,
        [("worker=r['producer'][1]","worker=inner_ref[1]")],dict(inner_ref=producer.LEGACY))
    checked(r,q,arc)
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    result=dict(case='H080_sync310',archive=arc,archive_read_complete=False,restored=False,new_integrations=0,new_equilibria=0)
    audit=dict(entry=WORKER,reader=entry(),physical_request=r['physical_request'],physical_job=reg,
               reference_binding=p['reference_binding'],verified=False)
    try:
        with TemporaryDirectory(dir=a.grid_dir) as temp:
            target=Path(temp)/'actual_return310.zip'
            old.prior.archive_download(arc,target)
            check(target.stat().st_size==arc['archive_bytes'] and sha256(target.read_bytes()).hexdigest()==arc['archive_sha256'],
                  'Different direct execution ZIP')
            with ZipFile(target) as z:
                check(len(z.namelist())==len(set(z.namelist())),'Duplicate direct execution ZIP members')
                b=old.prior.Members(z)
                if producer.STOP in b.names:
                    stop,source=b.doc(producer.STOP);audit['stop']=dict(source=source,record=stop)
                mark,source=b.doc(producer.ORIGIN)
                check(mark==producer.origin(r['physical_request'],p,q,arc['run_id'],arc['source_commit'],attempt,job['name']),
                      'Different original direct-execution marker')
                audit['origin_source']=source
                result=receive(b,r,q,arc)
                if result['restored']:
                    audit.update(frame_proof(b,r['physical_request'],p,prior))
                    check(result['accepted_field']['history'][:len(prior['accepted_field']['history'])]==prior['accepted_field']['history'] and
                          result['origin']==producer.marker(q) and result['frame_A_W']==prior['frame_A_W'] and
                          result['material_frame']==prior['material_frame'],'Different accepted history or control space')
                    audit['verified']=True
    except Exception as exc:
        result['archive_read_complete']=False
        audit['error']=dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:])
        raise
    finally:
        result['direct_3599']=audit
        data=old.compact.encoded(result)
        check(len(data)<100000,'Oversize measured return-310 receipt')
        (a.out/old.OUT).write_bytes(data)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
