"""Test the registered future proposal in original coordinates. No shell, contact, pose solve or trial evaluation."""
import argparse

from hashlib import sha256

import json
import os
from pathlib import Path
import traceback
from zipfile import ZipFile

import numpy as np
import scipy
from scipy import linalg

import read_H080_sync657_saved_positive32_with_verified_reduction_replay_4f20805d as reader

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
OUT='H080_s657_measured_quadratic_forms_for_future_directions.json'
producer = reader.producer
check, raw, signed = producer.check, reader.raw, producer.signed


def investigate(bank,core,doc,frame,W,rows,item,ray,solver):
    i=item['i']
    check(item['source'][0]==core.FOLDER+'/surface_search/'+str(i)+'/direction.npz',
          'Different source directory')
    meta,a=reader.named_arrays(bank.get(item['source'][0],item['source']))
    m=meta['positive32_coupled_model']
    tag,mats=reader.named_arrays(bank.relative(core.FOLDER,m['matrix']))
    owner={k:meta[k] for k in ('i','plan','endpoint','operator','x','d','g','radius','potential_Nmm')}
    H,g,x,d,v=mats['matrix'],a['g'],a['x'],a['d'],a['delta']
    check(meta==item['original'] and m==item['model'] and i==meta['i'] and
          meta['operator']==frame['operator'] and meta['plan']==doc['physical_plan'][1] and
          m['original_seed']==doc['seed'] and m['epoch']==tag['owner']['epoch'] and
          not m['exact_current_hessian'] and tag['owner']['source_order']==32 and
          tag['owner']['owner']==owner and tag['owner']['shift_method']==core.DIRECTION and
          m['shift']==meta['shift'] and m['radius']==meta['radius'] and
          H.shape==(652,652) and v.shape==g.shape==(652,) and x.shape==(657,) and d.shape==(2,) and
          raw(H)==m['matrix_sha256'] and raw(g)==m['g']==meta['g']==raw(mats['g']) and
          raw(v)==m['delta']==raw(mats['delta']) and raw(x)==meta['x'] and raw(d)==meta['d'],
          'Different stored local data')
    from io import BytesIO
    trial,shift,radius,tag=chooser.choose(H,g,m['radius'],True,solver,exact,
                                        producer.module(core.DIRECTION).direction)
    # Store the choice and replay it in memory. It is not a numerical direction
    # in the physical journal; no accepted or in-progress member is replaced.
    entry=dict(i=i,source=item['source'],parent=[raw(x),raw(d)],H=raw(H),g=raw(g),
               delta=raw(trial),radius=radius,incoming=m['radius'],shift=shift,tag=tag)
    buf=BytesIO()
    np.savez(buf,metadata=np.array(json.dumps(entry,allow_nan=False)),delta=trial,g=g)
    with np.load(BytesIO(buf.getvalue()),allow_pickle=False) as saved:
        copy=json.loads(saved['metadata'].item())
        check(copy==entry and raw(saved['delta'])==entry['delta'] and raw(saved['g'])==entry['g'],
              'Different reconstructed direction, parent or radius')
        if tag['exact'] is not None:
            check(exact.reference_check(H,saved['g'],saved['delta'],copy['radius'],
                        copy['tag']['rotated_drop_Nmm'])==tag['exact'],'Different exact form')
    return dict(choice=entry,physical=_ref.displacement(trial,W,rows,x,d),
            exact_repeat=tag['exact'] is not None,step_norm=float(np.linalg.norm(trial)),
            measured_material_trial=None)


def run(a):
    global _ref, chooser, exact
    req=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    p=json.loads(signed(req))
    check(p['entry']==[HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()] and
          p['reader']==reader.actual() and p['producer']==producer.actual() and
          p['case']==os.environ['CASE'] and producer.CORE==p['core'],'Different experiment')
    chooser=producer.module(p['chooser'])
    reread=producer.module(p['reread'])
    exact=producer.module(p['exact'])
    check(chooser.self_ref()==p['chooser']==reread.OUTER and
          reread.actual()==p['reread'] and reread.execution is chooser and
          chooser.POLICY['model_check']==p['exact'] and chooser.POLICY['proposal']==p['solver'],
          'Different selected direction or audit')
    producer.module(p["base_solver"])
    core,ray,solver,_ref=[producer.module(p[k]) for k in ('core','ray','solver','inputs')]
    check(_ref.reader is reader and ray.DIRECTION==core.DIRECTION,'Different physical reader')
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
    import read_H080_sync657_decision_dot_products_from_registered_uniform_archive_4f20805d as delivery
    check(producer.module(p['delivery']) is delivery,'Different physical page transport')
    request=json.loads(signed(p['delivery_plan']))
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    prefix=Path(p['observed'][0]).parent
    items={}
    with ZipFile(delivery.fetch(request,a.grid_dir)) as pages:
        check(len(set(pages.namelist()))==len(pages.namelist()) and
              pages.read(delivery.RESTORE)==signed(p['restore']) and
              delivery.member(pages,restore['readback'])==signed(p['observed']),
              'Different retained direction source')
        for rec in doc['direction_pages']:
            name,n,h=rec
            check(Path(name).name==name and name.startswith('H080_657_saved_basis32_directions_'),
                  'Unsafe direction page')
            page=delivery.member(pages,rec)
            check(len(page)==n and sha256(page).hexdigest()==h,'Different model page')
            for row in json.loads(page)['members']:
                check(row['i'] not in items,'Repeated proposal')
                items[row['i']]=row
    check(sorted(items)==list(range(48,max(items)+1)) and max(items) in (60,61),'Different original steps')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    path=a.grid_dir/'positive32_model_archive.zip'
    history=producer.module(reader.TRANSPORT).original_download(binding,path)
    check(path.stat().st_size==arc['archive_bytes'] and sha256(path.read_bytes()).hexdigest()==arc['archive_sha256'],
          'Different model archive')
    with ZipFile(path) as z:
        bank=reader.Archive(z)
        frame,W,rows,_,physical=_ref.inputs(bank,core,doc,restore)
        samples=[investigate(bank,core,doc,frame,W,rows,items[i],ray,solver) for i in (52,56,max(items))]
    core.save(a.out/OUT,dict(request=req,source=producer.execution(),archive=arc,
        models=samples,physical=physical,original_count=doc['accepted_count'],
        original_job=history,computed_shell_fields=0,new_accepted_steps=0,model_comparisons_only=True))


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
        (args.out/'H080_s657_rotated18_comparison_stop.json').write_text(
            json.dumps(body,sort_keys=True,allow_nan=False)+'\n',encoding='utf-8')
        raise
