"""Read a saved physical TOTAL and estimate its residual on the original M28+108 scale."""
from argparse import ArgumentParser
import json
import os
from pathlib import Path
from zipfile import ZipFile
for key in ('OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
RESULT='actual_H060_original_m28_metric_bounds_on_a_saved_F51_field.json'
need=io.require


def saved(spec,temp,read,storage):
    old=io.doc(spec['readback'])
    need(old['archive_read_complete'] is True and old['original_archive']==spec['archive']
         and old['physical']==spec['plan'] and old['physical_job']==spec['job'],
         'Wrong physical field readback')
    plan=io.doc(spec['plan'])
    cur=old['current']; ob=cur['actual']; raw=read.raw
    with ZipFile(storage.archive_to(spec,temp/'field')) as z:
        b=read.Archive(z)
        ptr=b.doc('search/current.json')
        field=cur['source']
        need(field[0]=='search/states/'+ptr['sha256']+'.npz' and
             cur['accepted_new_steps']==ptr['index'],'Different current state')
        v=b.npz(field[0])
        m=json.loads(v['metadata'].item())
        total=v['physical']
        need(b.read[field[0]]==field and ptr['index']==m['index'] and
             raw(v['x'])==ob['x_sha256']==cur['x'] and raw(v['d'])==cur['d'] and not v['d'].any()
             and raw(v['gc'])==ob['contact_gradient'] and raw(v['gs'])==ob['shell_gradient']
             and total.shape==(4227,) and np.isfinite(total).all() and
             raw(v['gs']+v['gc'])==raw(total)==ob['physical_total']==m['observed']['physical_total'],
             'Different accepted field or stored physical TOTAL')
        chart=b.doc('coordinates/coordinate_registration.json')
        known,meta=read.matrix(b,'original_allowed_108')
        need(b.read['coordinates/coordinate_registration.json']==old['coordinate_registration']['source']
             and chart['operator']==ob['operator_identity'] and known.shape==(4227,108) and
             raw(known)==chart['known108']==meta['raw']==ob['original_scale']['diagnostics']['current_full_column_sha256']
             =='bd768342101a32e80ef310f1837a8c6fe1a2674c15621c57512ae6d36418c9e5',
             'Different original allowed columns')
    io.CACHE=temp/'reference_documents'
    io.CACHE.mkdir(parents=True,exist_ok=True)
    io.FIXED={row['path']:row for row in (plan['M28_summary_registration'],plan['M28_mapping_registration'])}
    summary=io.doc(plan['M28_summary'])
    proof=dict(summary=summary,source_ref=plan['M28_summary_registration'],map_ref=plan['M28_mapping_registration'])
    io.signed(plan['M28_mapping'])
    return cur,known,total,proof


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    need(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and
         p['case']==os.environ['CASE'] and p['threshold']==2e-5 and
         p['mode']=='saved-total-only','Different input')
    metric=io.module(p['metric_reader'])
    reader=io.module(p['field_reader'])
    store=io.module(metric.STORAGE)
    a.out.mkdir(parents=True,exist_ok=True)
    cur,known,total,proof=saved(p['field'],a.grid_dir,reader,store)
    inputs=metric.original_inputs(p['reference'],a.grid_dir)
    oracle=metric.independent_estimate(inputs,known,proof)
    value=oracle.evaluate(total)
    obs=cur['actual']
    difference=float(np.max(np.abs(np.asarray(value['details']['known_actual_projection'])-
                             np.asarray(obs['original_scale']['details']['known_actual_projection']))))
    need(np.isfinite(difference) and difference<1.e-9,'Different direct projection on the known 108 columns')
    passed=bool(value['supported'] and value['original_scale_bound'] is not None and
                value['original_scale_bound']<=p['threshold'] and obs['proper_pose'] and
                obs['constraint_residual']<1.e-7)
    result=dict(request=ref,entry=p['entry'],run=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],
        field=p['field'],reference=p['reference'],index=cur['accepted_new_steps'],state=cur['source'],
        physical_total=obs['physical_total'],known_108_max_abs_difference=difference,
        original_scale_numerical_estimate=value,threshold=p['threshold'],sufficient_check_passed=passed,
        actual_control_error=obs['constraint_residual'],proper_pose=obs['proper_pose'],
        new_material_integrals=0,new_contact_calls=0,new_trial_decisions=0,accepted_steps_added=0,
        scope='A finite-precision bound for the missing 4113 columns plus direct 72+12+24 checks. A high upper estimate alone cannot prove nonstationarity.')
    io.save(a.out/RESULT,result)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        import traceback
        io.save(args.out/'H060_saved_TOTAL_scale_stop.json',dict(error=str(error),trace=traceback.format_exc()[-3200:]))
        raise
