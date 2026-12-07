"""Read the recorded return-105 stop and the changes to the same material trial archive."""
import argparse
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import read_H040_fixed_sync_return105_actual_positive_source_correction_and_material_cursors_4f20805d as prior

BASE=Path(__file__).resolve().parents[1]
OUTPUT='actual_return105_650_stop_and_changed_material_trials_after_1722.json'
STOP='actual_positive_material_source_stop.json'
RECEIVED='received_positive_material_correction_cursor.json'
PENDING='pending_positive_material_trial.npz'
LAST='last_positive_material_line_search.json'
check,raw,save,signed=prior.check,prior.raw,prior.save,prior.signed

def fixed_file(spec):
    check(sha256((BASE/spec[0]).read_bytes()).hexdigest()==spec[1],'Different source '+spec[0])

def collect(z,parent,model,initial,old_plan,r,out):
    names=z.namelist()
    check(len(set(names))==len(names),'Duplicate archive member')
    def original(name):
        data=z.read(name)
        return json.loads(data),[len(data),sha256(data).hexdigest()]
    if STOP in names:
        r['producer_stop'],r['producer_stop_member']=original(STOP)
        (out/STOP).write_bytes(z.read(STOP))
    r['producer_stop_present']=STOP in names
    save(out/OUTPUT,r)
    if RECEIVED in names:
        doc,spec=original(RECEIVED)
        r['received_cursor']=dict(member=spec,original=doc)
        save(out/OUTPUT,r)
        check(doc['source']==parent['measured'] and doc['archive']==parent['archive'] and doc['current']==model['x']
              and doc['travel']==model['d'] and doc['endpoint']==model['endpoint'] and doc['signed_source']==parent['physical_plan'],
              'Different incoming material trial source')
    before={k:v for k,v in initial['member_sources'].items() if k.startswith('material_fields/')}
    check(len(before)==63,'Different archived material member set')
    seen={}
    for name in sorted(n for n in names if n.startswith('material_fields/') and not n.endswith('/')):
        data=z.read(name)
        seen[name]=[len(data),sha256(data).hexdigest()]
    r['member_comparison']=dict(previous=len(before),present=len(seen),
        unchanged_count=sum(before.get(n)==sig for n,sig in seen.items()),
        changed={n:dict(previous=before[n],current=sig) for n,sig in seen.items() if n in before and before[n]!=sig},
        added={n:sig for n,sig in seen.items() if n not in before},absent=sorted(set(before)-set(seen)))
    save(out/OUTPUT,r)
    # The resumed search also permits measured positive step lengths between the old dyadic trials.
    fn=inspect.getsource(prior.collect)
    anchor="row['alpha'] in [2.**-j for j in range(13)]"
    check(fn.count(anchor)==1,'Different recorded trial predicate')
    env=dict(prior.collect.__globals__)
    exec(compile(fn.replace(anchor,"(np.isfinite(row['alpha']) and 0<row['alpha']<=1)"),
                 str(Path(prior.__file__).resolve())+'::continued_trial_scales','exec'),env)
    state={}
    env['collect'](z,old_plan,model,signed(model['received']),state)
    old_rows={(q['x'],q['d'],q['rule']):q for q in initial['material_progress']}
    prior_key=(parent['trial_x'],model['d'],'g5t1024')
    first=old_rows[prior_key]
    check(first['uniform_tiles']['done']==1722 and first['uniform_tiles']['total']==2218,'Different starting cursor')
    observed={}
    for q in state['material_progress']:
        key=(q['x'],q['d'],q['rule'])
        observed[key]=q
    r['starting_trial']=dict(x=parent['trial_x'],previous=first,current=observed.get(prior_key))
    r['material_updates']=[q for key,q in observed.items() if old_rows.get(key)!=q]
    r['persisted']=dict(x=state['last_persisted_x'],d=state['last_persisted_d'],
        actual_updates=state['accepted_updates'],accepted_state_member=state.get('accepted_state_file'),
        stage=state['stage'],current_reported=state['last_reported_response'],
        rules=state['measured_rules'],faces=state['face_grids'],step_stop=state['step_stop'],
        adjacent_material_outputs=state['adjacent_material_outputs'])
    r['actual_trials']=state['actual_trials']
    r['trial_log_present']=state['trial_log_present']
    if LAST in names:
        doc,spec=original(LAST)
        check(doc['origin']==model['endpoint'] and doc['current_d']==model['d'] and
              all(np.isfinite(t['alpha']) and 0<t['alpha']<=1 for t in doc['rejected']),
              'Different recorded line search')
        r['line_search']=dict(member=spec,original=doc)
    if PENDING in names:
        data=z.read(PENDING)
        with np.load(BytesIO(data),allow_pickle=False) as bank:
            meta=json.loads(bank['metadata'].item())
            arrays=[bank[k].copy() for k in ('parent_x','parent_d','delta','trial_x','trial_d')]
        check(meta['plan']==parent['physical_plan'][1] and meta['origin']==model['endpoint'] and
              meta['operator']==model['operator'] and meta['payload']==[raw(v) for v in arrays] and
              [v.shape for v in arrays]==[(657,),(2,),(650,),(657,),(2,)] and
              all(np.isfinite(v).all() for v in arrays) and raw(arrays[1])==raw(arrays[4])==model['d'] and
              np.isfinite(meta['slope']) and meta['slope']<0 and 0<meta['alpha']<=1,
              'Different pending material trial')
        r['pending_trial']=dict(member=[len(data),sha256(data).hexdigest()],metadata=meta)
    save(out/OUTPUT,r)

def run(a):
    p=signed([str(a.plan),a.plan_sha256])
    parent=signed(p['producer_plan']);job=signed(p['producer_job']);fixed_file(p['worker'])
    check(job['script']==Path(p['worker'][0]).name and job['args'][:4]==['--plan','{task}/'+p['producer_plan'][0],
          '--plan-sha256',p['producer_plan'][1]],'Different resumed producer')
    old_plan=signed(parent['reader_plan']);fixed_file(parent['reader'])
    model=signed(parent['physical_plan']);initial=signed(parent['measured'])
    check(initial['archive']==old_plan['archive']==parent['archive'] and initial['read_complete'] and
          old_plan['physical_plan']==parent['physical_plan'] and old_plan['worker']==initial['physical_worker'] and
          model['case']=='fixed_sync105' and model['W_shape']==[657,650] and model['A_shape']==[7,657] and
          model['fixture']==[.4,'fixed','sync',123] and
          p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+job['name'],
          'Different fixed 105-degree fork or physical archive')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    target=a.grid_dir/'actual_resumed_105_material_archive.zip';archive=p['archive']
    prior.transport.archive_download(archive,target)
    check(target.stat().st_size==archive['archive_bytes'] and sha256(target.read_bytes()).hexdigest()==archive['archive_sha256'],
          'Different saved resumed material archive')
    result=dict(archive=archive,producer=p['worker'],producer_plan=p['producer_plan'],prior_source=parent['measured'],
                accepted_input=dict(x=model['x'],d=model['d'],endpoint=model['endpoint'],operator=model['operator']),
                source_integrations_performed=0,read_complete=False)
    try:
        with ZipFile(target) as z:collect(z,parent,model,initial,old_plan,result,a.out)
    except Exception as exc:
        result['reader_error']=dict(type=type(exc).__name__,message=str(exc))
        save(a.out/OUTPUT,result)
        raise
    result['read_complete']=True
    save(a.out/OUTPUT,result)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
