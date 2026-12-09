"""Read the ordered natural tangent of the ordinary M24-to-M28 constructor."""
import argparse
import os
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import accumulate_H060_plain_M28_natural_reference_from_the_original_shell_constructor_4f20805d as stage

HERE=Path(__file__).resolve()
io=stage.io
RESTORE='restore_H060_plain_M28_natural_reference.json'


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    q=io.doc(ref)
    entry=[str(HERE.relative_to(io.BASE)),io.digest(HERE)]
    io.require(q['schema']==stage.READ_SCHEMA and q['entry']==entry and q['reader_case']==os.environ['CASE'] and
               io.signed(q['physical_entry'])==stage.HERE and q['solver_step'] in ('success','failure'),
               'Different natural-tangent reader execution')
    p=stage.request(q['physical_plan'])
    arc=q['archive']
    io.require(q['physical_entry']==p['entry'] and q['expected_execution']==
               [arc['run_id'],arc['job_id'],arc['source_commit']],'Different real stage execution')
    phys=io.doc(stage.MOBILE_PLAN)
    io.FIXED={v['path']:v for v in phys['fixed_sources']}
    for row in p['input_locations']:
        io.FIXED[row['path']]=row
    io.CACHE=a.grid_dir/'registered_git'
    transport=io.module(phys['transport'])
    path,_,_=transport.backup_file(io.spec(arc),a.grid_dir/'downloads')
    result=dict(schema=stage.READ_SCHEMA,reader=entry,reader_request=ref,
                expected_execution=q['expected_execution'],physical_plan=q['physical_plan'],
                physical_job=q['physical_job'],archive=arc,solver_step=q['solver_step'],
                verified_archive_read=False,complete=False,current_field_material_integrations=0,new_equilibria=0)
    a.out.mkdir(parents=True,exist_ok=True)
    try:
        with ZipFile(path) as z:
            idx,iref=stage.archive_checkpoint(z,arc,q['physical_plan'],q['physical_job'])
            value=stage.checked_matrix(z,idx['accumulator'],'sum',idx['done'])
            old=p['continued']
            if old is None:
                io.require(idx['resumed_batches']==0,'Unregistered previous accumulation')
            else:
                previous=io.doc(old['readback'])
                io.require(previous['verified_archive_read'] is True and not previous['complete'] and
                           previous['archive']==old['archive'] and previous['physical_plan']==old['plan'] and
                           previous['physical_job']==old['job'] and previous['owner']==idx['owner'] and
                           previous['done']==idx['resumed_batches'],'Different resumed natural matrix source')
            owner=idx['owner']
            io.require(0<=idx['resumed_batches']<idx['done']<=idx['total']==owner['total'] and
                       owner['physical_registration']==stage.MOBILE_PLAN and owner['embedded_receipt']==phys['current'] and
                       owner['field_archive']==phys['archives']['field'] and owner['tangent_sha256']==stage.TANGENT and
                       owner['free_shell_sha256']==stage.FREE and owner['meridians_per_batch']==2 and
                       owner['thickness_mm']==.6 and owner['K']==24 and owner['M']==28 and
                       idx['untouched_545_completed_material_tiles']==4436,
                       'Different physical chart, natural summation or completed original material source')
            prior=io.doc(p['reference_574'])
            observed_grid=io.doc(p['plain_grid_554'])
            io.require(prior['verified_archive_read'] and prior['complete'] and prior['done']==84 and
                       owner['constructor']==stage.ORIGINAL_PRODUCER and owner['ritz_sha256']==stage.RITZ and
                       owner['field_identity_source']==owner['reference_574']==p['reference_574'] and
                       owner['field_x']==prior['owner']['field_x'] and owner['field_total']==prior['owner']['field_total'] and
                       owner['historical_numeric_input_hashes'] is None and
                       owner['compared_with_574']==stage.compare_inputs(owner['numeric_inputs'],prior['owner']['numeric_inputs']) and
                       owner['coefficient_comparison_574']=={k:owner[k]==prior['owner'][k] for k in ('Cm','Cb')} and
                       owner['plain_grid_554']==p['plain_grid_554'] and
                       owner['grid_compared_with_plain_554']=={
                           k:(owner['quadrature'][k]['raw']==v['raw'] and owner['quadrature'][k]['shape']==v['shape'])
                           for k,v in observed_grid['fresh_grid']['arrays'].items()},
                       'Different ordinary constructor source or retained input comparisons')
            compare=None
            final_raw=None
            if idx['complete']:
                final=stage.checked_matrix(z,idx['final_matrix'],'final',idx['done'])
                for first in range(0,len(final),stage.ROWS):
                    last=min(len(final),first+stage.ROWS)
                    expected=(value[first:last]+value[:,first:last].T)/2
                    io.require(stage.raw(expected)==stage.raw(final[first:last]),'Different original final symmetrization')
                registered=io.doc(phys['M28_summary'])
                compare=idx['original_H0_comparison']
                final_raw=stage.raw(final)
                blocks=[]
                for first in range(0,len(final),stage.ROWS):
                    part=final[first:first+stage.ROWS]
                    oldrow=registered['terminal_arrays']['files']['H0_rows_'+str(first)]
                    h=stage.raw(part)
                    blocks.append(dict(offset=first,shape=list(part.shape),original=oldrow['raw_sha256'],
                                       actual=h,matched=h==oldrow['raw_sha256']))
                original=registered['target_frame_identity']['H0_sha256']
                io.require(compare['blocks']==blocks and compare['raw']==final_raw and
                           compare['expected']==original and compare['matched']==(original==final_raw) and
                           compare['matching_blocks']==sum(row['matched'] for row in blocks),
                           'Different original whole and row comparison')
            else:
                io.require(idx['original_H0_comparison'] is None,'Partial matrix registered as a final comparison')
            earlier=prior['original_H0_comparison']
            reference_574=(dict(source=p['reference_574'],raw=earlier['raw'],matches=final_raw==earlier['raw'],
                matching_blocks=[a['actual']==b['actual'] for a,b in zip(compare['blocks'],earlier['blocks'])])
                if idx['complete'] else None)
            io.require(reference_574==idx['reference_574_comparison'],'Different 574 whole and block comparison')
            result.update(verified_archive_read=True,index=iref,owner=owner,producer=idx['producer'],
                          reference_574_comparison=reference_574,
                          done=idx['done'],total=idx['total'],resumed_batches=idx['resumed_batches'],
                          new_batches=idx['done']-idx['resumed_batches'],complete=idx['complete'],
                          accumulator_raw=idx['accumulator']['raw'],final_raw=final_raw,
                          original_H0_comparison=compare,untouched_545_completed_material_tiles=4436)
        io.save(a.out/stage.ACTUAL,result)
        location='results/runs/'+os.environ['GITHUB_RUN_ID']+'/extension-'+os.environ['GITHUB_RUN_ATTEMPT']+'-'+q['reader_case']+'/output/'+stage.ACTUAL
        io.save(a.out/RESTORE,dict(plan=q['physical_plan'],job=q['physical_job'],archive=arc,
            readback=[location,io.digest(a.out/stage.ACTUAL)],complete=result['complete'],
            done=result['done'],total=result['total'],accumulator_raw=result['accumulator_raw'],
            final_raw=result['final_raw']))
    except Exception as exc:
        result.update(verified_archive_read=False,error=type(exc).__name__+': '+str(exc))
        io.save(a.out/stage.ACTUAL,result)
        raise


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):
        cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
