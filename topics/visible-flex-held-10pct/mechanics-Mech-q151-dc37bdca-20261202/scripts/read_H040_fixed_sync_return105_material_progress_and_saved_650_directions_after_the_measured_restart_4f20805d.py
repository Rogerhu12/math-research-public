"""Read the measured return-105 direction, accepted-field record and positive-material source cursors."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from types import FunctionType
from zipfile import ZipFile

import numpy as np
import read_H040_fixed_sync_return105_actual_stop_and_material_field_changes_after_tile_1722_4f20805d as earlier

check,raw,save,signed=earlier.check,earlier.raw,earlier.save,earlier.signed
OUTPUT='actual_H040_return105_650_material_fields_and_directions_after_the_measured_restart.json'
HISTORY='return105_direction_history/'


def blob(z,name):
    data=z.read(name)
    return data,dict(member=name,bytes=len(data),sha256=sha256(data).hexdigest())


def bank(z,name,layout):
    data,ref=blob(z,name)
    with np.load(BytesIO(data),allow_pickle=False) as f:
        m=json.loads(f['metadata'].item())
        check(set(f.files)==set(layout)|{'metadata'},'Different numerical record members')
        v={k:f[k].copy() for k in layout}
    check(m['payload']=={k:raw(q) for k,q in v.items()} and all(q.shape==layout[k] and np.isfinite(q).all()
          for k,q in v.items()),'Different 650-direction record or numerical payload')
    return m,v,ref


def verify_search(z,marker,model,initial,shape,source,result,out):
    names=set(z.namelist())
    old_points={r['x'] for r in initial['material_progress'] if r['x']!=model['x']}
    original=source['trial_x']
    check(len(old_points)==9 and original in old_points,'Different original nine trial fields')
    history=result['persisted']['actual_updates']
    owner=shape['sources']['g5t1024']['field_identity']
    h0=next(r['positive_rectangles']['H0'] for r in initial['material_progress'] if r['x']==model['x'])
    prefix=lambda x:'material_fields/'+x+'_'+model['d']+'/g5t1024'
    def observation(x):
        key=prefix(x)+'_measured.json'
        return json.loads(z.read(key))['orders']['8'] if key in names else None
    changed={(r['x'],r['d'],r['rule']):r for r in result['material_updates']}
    starting={(r['x'],r['d'],r['rule']):r for r in initial['material_progress']}
    studied={};stored=set();selected={}
    for name in sorted(n for n in names if n.startswith(HISTORY) and n.endswith('/direction.npz')):
        it=int(Path(name).parts[-2]);fixed=model['d']
        check(0<=it<=len(history) and it not in studied,'Different direction iteration')
        expected=model['x'] if it==0 else history[it-1]['x']
        m,v,ref=bank(z,name,dict(x=(657,),d=(2,),gradient=(650,),delta=(650,)))
        actual=observation(expected)
        check(m['marker']==marker and m['i']==it and m['operator']==model['operator'] and
              (m['A'],m['W'],m['H0'])==(owner['A'],owner['W'],h0) and
              (m['x'],m['d'],m['gradient'],m['delta'])==(raw(v['x']),raw(v['d']),raw(v['gradient']),raw(v['delta'])) and
              (m['x'],m['d'])==(expected,fixed) and actual is not None and
              actual['arrays']['projected_total']['raw_sha256']==m['gradient'] and
              abs(m['energy_Nmm']/1000-actual['actual']['total_potential_J'])<1e-12 and
              m['slope_Nmm']<0 and m['radius']>0 and m['unfinished_old_trial']==original,
              'Different direction parent, actual material gradient or constraints')
        folder=name.rsplit('/',1)[0]+'/'
        doc=folder+'direction.json'
        if doc in names:check(json.loads(z.read(doc))=={k:w for k,w in m.items() if k!='payload'},'Different direction receipt')
        exact=m['original_cursor_selected'];indices=m['old_indices'];probes=m['rebuilt_trial_hashes']
        found={}
        for j,probe in enumerate(probes):
            q=probe['x']
            check(probe['j']==j and probe['alpha']==2.**-j and probe['d']==fixed and probe['matched']==(q in old_points),
                  'Different original direction comparison')
            if q in old_points:found[q]=j
        check(found==m['observed_old_matches'] and type(exact) is bool and
              (len(probes)==13 if it==0 else not probes) and
              (m['mode']=='exact original dyadic search')==exact and
              (indices==found and set(found)==old_points and indices[original]==max(indices.values()) if exact else indices=={}),
              'Different old trial selection')
        tests=[]
        for path in sorted(k for k in names if k.startswith(folder+'trial_') and k.endswith('.npz')):
            tm,t,ts=bank(z,path,dict(trial_x=(657,),trial_d=(2,)))
            alpha=tm['alpha'];x=raw(t['trial_x']);d=raw(t['trial_d']);stored.add(path)
            check(path==folder+'trial_'+float(alpha).hex()+'.npz' and np.isfinite(alpha) and 0<alpha<=1 and
                  (tm['parent_x'],tm['parent_d'],tm['delta'],tm['i'],tm['operator'],tm['A'],tm['W'],tm['marker'])==
                  (expected,fixed,m['delta'],it,model['operator'],m['A'],m['W'],marker) and d==fixed,
                  'Different actual trial or numerical direction')
            scheduled=[q for q,j in indices.items() if 2.**(-j)==alpha]
            if scheduled:check(scheduled==[x],'Original trial source and selected field differ')
            key=(x,d,'g5t1024')
            measure=changed.get(key,starting.get(key,{}))
            where=folder+'decision_'+float(alpha).hex()+'.json'
            decision=None
            if where in names:
                data,decision_ref=blob(z,where);dec=json.loads(data);stored.add(where)
                ob=observation(x);check(ob is not None,'Recorded decision lacks a measured source')
                f=ob['actual'];diff=dec['difference_Nmm'];target=dec['armijo_work_Nmm']
                check((dec['i'],dec['mode'],dec['parent_x'],dec['x'],dec['d'],dec['delta'],dec['alpha'])==
                      (it,m['mode'],expected,x,d,m['delta'],alpha) and
                      dec['parent_Nmm']==m['energy_Nmm'] and diff==dec['measured_Nmm']-dec['parent_Nmm'] and
                      abs(dec['measured_Nmm']/1000-f['total_potential_J'])<1e-12 and dec['balance']==f['projected_inf']
                      and target==1.e-4*alpha*m['slope_Nmm'] and type(dec['accepted']) is bool and
                      dec['accepted']==bool(f['proper_pose'] and f['constraint_residual']<1.e-7 and diff<=target),
                      'Different measured potential change or Armijo decision')
                if dec['accepted']:
                    check(it not in selected,'Two accepted trials at one parent');selected[it]=dec
                decision=dict(record=dec,source=decision_ref)
            tests.append(dict(x=x,d=d,alpha=alpha,source=ts,original_replay=bool(scheduled),
                uniform=measure.get('uniform_tiles'),rectangle=measure.get('positive_rectangles'),
                projected=measure.get('residuals'),decision=decision))
        tests.sort(key=lambda x:-x['alpha'])
        studied[it]=dict(i=it,parent_x=expected,d=fixed,parent_projected=m['gradient'],delta=m['delta'],
                         mode=m['mode'],selected_original_cursor=exact,matches=found,all_13_comparisons=probes,
                         source=ref,original_direction=m['original_direction'],slope_Nmm=m['slope_Nmm'],trials=tests)
    all_rows={n for n in names if re.fullmatch(HISTORY+r'\d+/(trial_.*\.npz|decision_.*\.json)',n)}
    check(stored==all_rows,'Unmatched saved trial or decision')
    for step in history:
        rec=selected[step['i']]
        check((step['x'],step['d'],step['alpha'],step['residual'])==(rec['x'],rec['d'],rec['alpha'],rec['balance']),
              'Different persisted accepted field and measured decision')
    rows=[studied[k] for k in sorted(studied)]
    result['directions']=rows
    if len(json.dumps(rows,separators=(',',':')).encode())>30000:
        result['directions']=[]
        for row in rows:
            leaf='direction_and_trials_'+str(row['i'])+'.json'
            save(out/leaf,row)
            result['directions'].append(dict(i=row['i'],mode=row['mode'],count=len(row['trials']),
                source=row['source'],leaf=leaf,sha256=sha256((out/leaf).read_bytes()).hexdigest()))


def run(a):
    p=signed([str(a.plan),a.plan_sha256]);arc=p['archive'];job=signed(p['producer_job'])
    plan=signed(p['producer_plan']);earlier.fixed_file(p['producer']);earlier.fixed_file(p['previous_reader'])
    check(arc and (arc['source_commit'],arc['run_id'],arc['job_id'])==(p['source_commit'],p['run_id'],p['job_id']) and
          arc['archive_name']=='q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and job['script']==Path(p['producer'][0]).name and
          job['args'][:4]==['--plan','{task}/'+p['producer_plan'][0],'--plan-sha256',p['producer_plan'][1]],
          'Different physical run or recovery entry')
    failed=signed(plan['observed_stop']);parent=signed(failed['producer_plan']);model=signed(parent['physical_plan'])
    initial=signed(parent['measured']);old_plan=signed(parent['reader_plan']);earlier.fixed_file(parent['reader'])
    check(failed['read_complete'] and failed['producer']==plan['previous_worker'] and failed['persisted']['actual_updates']==[] and
          failed['member_comparison']==dict(previous=63,present=63,unchanged_count=63,changed={},added={},absent=[]) and
          failed['starting_trial']['current']['uniform_tiles']['done']==1722 and model['case']=='fixed_sync105' and
          model['W_shape']==[657,650] and model['A_shape']==[7,657] and old_plan['physical_plan']==parent['physical_plan'] and
          initial['archive']==old_plan['archive']==parent['archive'],'Different original fixed 105-degree search')
    result=dict(archive=arc,producer=p['producer'],producer_plan=p['producer_plan'],incoming=plan['observed_stop'],
                initial_endpoint=model['endpoint'],initial_x=model['x'],fixed_d=model['d'],restart_record=None,
                directions=[],source_integrations_performed=0,new_path_controls=0,read_complete=False)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True);dest=a.out/OUTPUT
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        pack=Path(tmp)/'actual.zip';earlier.prior.transport.archive_download(arc,pack)
        check(pack.stat().st_size==arc['archive_bytes'] and sha256(pack.read_bytes()).hexdigest()==arc['archive_sha256'],
              'Different numerical archive bytes')
        try:
            with ZipFile(pack) as z:
                # Reuse the original current-field, source-array, face and stop checks. Write all intermediate results to this receipt.
                receive=FunctionType(earlier.collect.__code__,dict(earlier.collect.__globals__,OUTPUT=OUTPUT))
                receive(z,parent,model,initial,old_plan,result,a.out)
                name='return105_material_restart.json'
                marker=dict(script=p['producer'][1],observed=plan['observed_stop'],original_plan=parent['physical_plan'],
                            original_source=parent['measured'],field=failed['accepted_input'])
                if name in z.namelist():
                    data,ref=blob(z,name);doc=json.loads(data);check(doc['marker']==marker,'Different actual restart marker')
                    result['restart_record']=dict(source=ref,original=doc)
                if any(n.startswith(HISTORY) for n in z.namelist()):
                    check(result['restart_record'] is not None,'Missing actual registered return-105 restart')
                    verify_search(z,marker,model,initial,signed(model['received']),parent,result,a.out)
                result['read_complete']=True
        except Exception as exc:
            result['reader_error']=dict(type=type(exc).__name__,message=str(exc));save(dest,result);raise
    save(dest,result)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for n in ('plan','out','grid-dir'):cli.add_argument('--'+n,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);run(cli.parse_args())
