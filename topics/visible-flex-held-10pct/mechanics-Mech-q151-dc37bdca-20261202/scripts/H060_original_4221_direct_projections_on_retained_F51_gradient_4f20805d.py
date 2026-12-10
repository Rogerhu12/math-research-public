"""Read a saved physical TOTAL and measure its residual on the original M28+108 scale."""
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
RESULT='actual_H060_4221_original_residual_on_a_saved_field.json'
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


def directions(binding,temp,store,raw):
    saved=io.doc(binding['report'])
    request=io.doc(saved['plan'])
    angular=io.doc(request['angular'])
    target=angular['stages'][-1]['target']
    need(saved['complete'] and saved['source']==binding['archive']['source_commit']
         and str(saved['run'])==str(binding['archive']['run_id']) and saved['last_success']==8
         and saved['W']==target['W']=='d90a3a57986e8e3f41cb9fb598c3fcbc465db3bacb07a302bb701ac30f41d42b'
         and len(target['blocks'])==len(saved['basis'])==33,'Different original K24 M28 basis')
    W=np.empty((4119,4113),dtype=np.float64)
    at=0
    with ZipFile(store.archive_to(binding,temp/'basis')) as z:
        need(len(z.namelist())==len(set(z.namelist())),'Repeated archive member')
        for rec,(start,digest,_) in zip(saved['basis'],target['blocks']):
            x=io.array(z,rec)
            need(x.shape==(rec[4],4113) and rec[3]==at==start and
                 raw(x)==digest==rec[5],'Different 128-row basis block')
            W[at:at+len(x)]=x
            at+=len(x)
    need(at==4119 and np.isfinite(W).all() and raw(W)==target['W'],'Changed W')
    return W


def projection(W,known,total):
    F=np.zeros((4227,4221))
    F[:4119,:4113]=W
    F[:,4113:]=known
    g=F.T@total
    # A second reduction in wider precision, only for a numerical comparison.
    fine=np.empty(4221,dtype=np.longdouble)
    v=total.astype(np.longdouble)
    for i in range(0,4221,96):
        fine[i:i+96]=F[:,i:i+96].astype(np.longdouble).T@v
    need(np.isfinite(g).all() and np.isfinite(fine).all(),'Nonfinite physical projection')
    return g,fine


def groups(g,fine):
    edges=[0,621,825,1029,1233,1809,2385,2961,3537,4113,4185,4197,4221]
    labels=['K12','K16','K20','K24','M12','M16','M20','M24','M28','pressure','twelve','twenty_four']
    def one(l,r):
        j=l+int(np.argmax(abs(g[l:r])))
        return dict(first=l,end_excluded=r,index=j,signed=float(g[j]),peak=float(abs(g[j])),
            fine_peak=float(max(abs(fine[l:r]))),max_abs_change=float(max(abs(g[l:r]-fine[l:r]))))
    return dict(all_columns=one(0,4221),first_4113=one(0,4113),first_4197=one(0,4197),
                retained_108=one(4113,4221),
                additions={k:one(l,r) for k,l,r in zip(labels,edges,edges[1:])})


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
    W=directions(p['directions'],a.grid_dir,store,reader.raw)
    need(proof['summary']['target_frame_identity']['W_sha256']==reader.raw(W),
         'Different native parent direction record')
    v,fine=projection(W,known,total)
    measure=groups(v,fine)
    obs=cur['actual']
    registered=np.asarray(obs['original_scale']['details']['known_actual_projection'])
    difference=float(np.max(abs(v[4113:]-registered)))
    need(registered.shape==(108,) and np.isfinite(difference) and difference<1.e-9,
         'Different signed 108-column projection')
    base=measure['first_4113']
    main=measure['all_columns']
    threshold=p['threshold']
    passed=bool(max(main['peak'],main['fine_peak'])<=threshold and obs['proper_pose'] and
                obs['constraint_residual']<1.e-7)
    result=dict(request=ref,entry=p['entry'],run=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],
        field=p['field'],directions=p['directions'],index=cur['accepted_new_steps'],state=cur['source'],
        physical_total=obs['physical_total'],known_108_max_abs_difference=difference,
        original_W=reader.raw(W),known108=reader.raw(known),physical_projection=reader.raw(v),
        zero_based_indices=True,extended_precision_bits=int(np.finfo(np.longdouble).nmant)+1,
        measured=measure,threshold=threshold,passes_this_source=passed,
        actual_control_error=obs['constraint_residual'],proper_pose=obs['proper_pose'],
        new_material_integrals=0,new_contact_calls=0,new_trial_decisions=0,accepted_steps_added=0,
        scope='Original 4113 + 72 + 12 + 24 directions on one signed physical gradient. No inference about other fields, source rules or spatial differences.')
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
        io.save(args.out/'H060_saved_4221_stop.json',dict(error=str(error),trace=traceback.format_exc()[-3200:]))
        raise
