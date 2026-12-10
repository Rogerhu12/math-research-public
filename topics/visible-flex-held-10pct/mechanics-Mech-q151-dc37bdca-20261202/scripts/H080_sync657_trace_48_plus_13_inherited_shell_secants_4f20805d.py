"""Track the shell model through the signed 48 plus 13 secants. No shell, contact, pose solve or trial evaluation."""
import argparse

from hashlib import sha256

import json
import os
from pathlib import Path
import traceback
from zipfile import ZipFile

import numpy as np
from io import BytesIO

import read_H080_sync657_saved_positive32_with_verified_reduction_replay_4f20805d as reader

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
OUT='H080_657_signed_shell_secants.json'
producer = reader.producer
check, raw, signed = producer.check, reader.raw, producer.signed


def steps(bank,core,doc,restore):
    root=core.FOLDER
    handle=doc['seed']
    meta,donor=reader.named_arrays(bank.relative(root,handle['matrix']))
    pm,pair=reader.named_arrays(bank.relative(root,handle['donor_pairs']))
    check(pm['owner']==meta['owner'] and meta['owner']['secants_used_once']==48 and
          meta['owner']['old_total_pairs_used']==0 and not meta['owner']['current_exact_hessian'],
          'Different shell seed')
    xr,ar=reader.list_arrays(bank.get(root+'/accepted_material_field.npz'),('x','d','secant_s','secant_y'))
    x,d,newS,newY=ar
    seed=handle['original_base']['arrays']['H']
    with np.load(BytesIO(bank.get(seed[0],seed)),allow_pickle=False) as archive:
        inputs=[archive[key].copy() for key in archive.files if key!='metadata']
    H,=[v for v in inputs if v.shape==(650,650) and raw(v)==seed[3]]
    S,Y=pair['old_shell_s'],pair['old_shell_y']
    check(H.dtype==np.float64 and S.shape==Y.shape==(48,650) and newS.shape==newY.shape==(13,650)
          and [raw(x),raw(d)]==doc['current_point'] and len(xr['history'])==61 and
          xr['plan']==doc['physical_plan'][1],'Different original 48 or current 13 pairs')
    rows=[]
    start=raw(H)
    for j,(s,y) in enumerate(zip(np.vstack((S,newS)),np.vstack((Y,newY)),strict=True)):
        h=H@s
        q=float(s@h)
        c=float(s@y)
        sn=float(np.linalg.norm(s));yn=float(np.linalg.norm(y))
        allowed=bool(q>0 and c>1.e-9*sn*yn)
        before=float(np.max(np.diag(H)))
        if allowed:H=H+np.outer(y,y)/c-np.outer(h,h)/q
        idx=int(np.argmax(abs(y)))
        denom=float(abs(s)@abs(y))
        rows.append(dict(step=j+1,inherited=j<48,s_norm=sn,y_norm=yn,sTy=c,model_before=q,
                         y_peak_index=idx,y_peak=float(y[idx]),y_added_norm=float(np.linalg.norm(y[632:])),
                         y_over_s=yn/sn if sn else None,cosine=c/(sn*yn) if sn*yn else None,
                         cancellation=denom/abs(c) if c else None,applied=allowed,prior_peak=before,
                         column649=float(H[649,649]),largest_diagonal=float(np.max(np.diag(H))),
                         secant_eigenvalue_floor=yn**2/c if allowed else None))
        if j==47:
            delta=H-donor['H']
            checkpoint=dict(recorded=raw(donor['H']),replayed=raw(H),same=raw(H)==raw(donor['H']),
              max_abs=float(np.max(abs(delta))),relative_frobenius=float(np.linalg.norm(delta)/np.linalg.norm(donor['H'])))
            H=donor['H'].copy()
    return dict(seed=handle,base=start,checkpoint48=checkpoint,after61=raw(H),rows=rows)


def run(a):
    req=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(signed(req))
    check(p['entry']==[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()] and
          p['reader']==reader.actual() and p['producer']==producer.actual() and
          p['case']==os.environ['CASE'] and producer.CORE==p['core'],'Different experiment')
    core=producer.module(p["core"])
    doc=json.loads(signed(p['observed']))
    restore=json.loads(signed(p['restore']))
    binding=restore['execution_binding']
    arc=p['archive']
    check(doc['producer']==restore['entry']==p['producer'] and doc['read_complete'] and
          doc['physical_plan']==restore['plan'] and
          doc['accepted_count']==restore['accepted_count']==61 and doc['current_point']==restore['current_point'] and
          doc['primary_source']=='g5t512_rect32' and doc['adjacent_source']=='g5t512_rect16' and
          doc['original_W_retained'] and doc['natural_reference'] is None and
          doc['archive']==restore['archive']==binding['archive']==arc and
          doc['execution']==[arc[k] for k in ('run_id','job_id','source_commit')] and
          restore['readback']==[Path(p['observed'][0]).name,len(signed(p['observed'])),p['observed'][1]],
          'Different accepted sequence')
    a.grid_dir.mkdir(exist_ok=True,parents=True)
    path=a.grid_dir/'positive32_model_archive.zip'
    history=producer.module(reader.TRANSPORT).original_download(binding,path)
    check(path.stat().st_size==arc['archive_bytes'] and sha256(path.read_bytes()).hexdigest()==arc['archive_sha256'],
          'Different model archive')
    with ZipFile(path) as z:
        bank=reader.Archive(z)
        result=steps(bank,core,doc,restore)
    core.save(a.out/OUT,dict(request=req,source=producer.execution(),archive=arc,new_accepted_steps=0,
                           computed_shell_fields=0,original_job=history,**result))


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    try:
        run(args)
    except Exception as error:
        body = dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-4800:])
        (args.out/'H080_s657_update_comparison_stop.json').write_text(
            json.dumps(body,sort_keys=True,allow_nan=False)+'\n',encoding='utf-8')
        raise
