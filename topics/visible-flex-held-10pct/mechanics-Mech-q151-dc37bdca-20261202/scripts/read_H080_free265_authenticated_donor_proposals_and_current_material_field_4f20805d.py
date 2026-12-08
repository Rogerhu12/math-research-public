"""Read the free-265 donor proposal epoch and register its actual archived work for restoration."""
import argparse
import importlib
import inspect
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
OUT = 'actual_H080_free265_donor_proposals_field_and_material_progress.json'
RESTORE = 'restore_H080_free265_donor_proposals_and_current_material_sources.json'
RESULT_SCHEMA = 'q151-h080-free265-donor-proposal-readback-v1'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def imported(ref):
    from hashlib import sha256
    path=BASE/ref[0]
    check(sha256(path.read_bytes()).hexdigest()==ref[1],'Changed registered source '+ref[0])
    module=importlib.import_module(path.stem)
    check(Path(module.__file__).resolve()==path.resolve(),'Different imported reader or worker')
    return module


def epoch_trial_reader(w, old):
    body=inspect.getsource(old.trial_group)
    original="folder='peak_field/joint_trials_'+x+'/';name=folder+'candidates.npz'"
    check(body.count(original)==1,'Different signed candidate reader')
    # All original guards, array checks, travel reconstruction and current source checks still run.
    new="folder='peak_field/'+epoch_folder+'/joint_trials_'+x+'/';name=folder+'candidates.npz'"
    scope=dict(old.trial_group.__globals__,epoch_folder=w.FOLDER)
    exec(compile(body.replace(original,new),str(Path(old.__file__))+'::donor_epoch_directory','exec'),scope)
    return scope['trial_group']


def book_archive(w,old,arc,path):
    old.files.archive_download(arc,path)
    check(path.stat().st_size==arc['archive_bytes'] and w.sha(path.read_bytes())==arc['archive_sha256'],
          'Different registered physical ZIP')


def receipt(w,e,b,spec):
    arc=spec['archive']
    mark,_=b.doc(w.ORIGIN)
    w.verify_origin(mark,arc,e.ref,w.document(spec['physical_job']))
    restored=None
    if w.RESTORED in b.names:
        restored,ref=b.doc(w.RESTORED)
        prev=e.q['continued']
        if prev is None:
            check(restored==dict(continued=None,source=e.q['original_restore'],archive=e.orig['archive'],
                                 verified_count=len(e.orig['outputs'])),'Different original four-file restoration')
        else:
            before=w.document(prev)
            check(restored==dict(continued=prev,archive=before['archive'],verified_count=before['inventory']['count']),
                  'Different completed epoch restart')
        return mark,dict(record=restored,member=ref)
    return mark,None


def donor(w,e,b):
    g=e.group0
    ref=g['candidates']
    if ref[0] not in b.names:
        return None
    meta,v,actual=b.packed(ref[0])
    check(actual==ref and meta['identity']==e.oldid and meta['payload']==g['payload'] and
          v['vectors'].shape==(5,3023) and np.isfinite(v['vectors']).all() and
          v['parents'].tolist()==g['trial_parents'] and
          (str(Path(ref[0]).parent)+'/actual_tiles.npz') not in b.names,
          'Different original donor bank or historical source cursor')
    return dict(member=actual,identity=meta['identity'],payload=meta['payload'],parents=v['parents'].tolist())


def check_groups(w,old,e,b,trial,current,frame,d_current):
    rows=[]
    pattern=re.compile('peak_field/'+w.FOLDER+'/joint_trials_([0-9a-f]{64})/candidates[.]npz')
    marks=[item for item in sorted(b.names) if pattern.fullmatch(item)]
    for name in marks:
        group=str(Path(name).parent)+'/'
        m,a,member=b.packed(name)
        who=m['identity'];x=pattern.fullmatch(name)[1];d=who['d']
        check(who['progress_parent']==x and who['optimizer_epoch']==e.stable and
              who['helper']==e.q['candidate_helper'][1] and who['operator']==e.live['operator'] and
              who['W']==e.live['W'] and who['source']=='g5t4096' and who['search']=='g5t512' and
              a['parents'].tolist() in ([-1,-1,-1],[-1,-1,-1,0,0]) and
              a['vectors'].shape==(len(a['parents']),3023) and np.isfinite(a['vectors']).all(),
              'Different production proposal bank')
        initial=[x,d]==e.orig['current']['point']
        rec=dict(candidate=member,point=[x,d],parent_gradient=who['g'],donor=initial,
                 original_payload=m['payload'],source=None,decisions=[])
        proof=group+w.PROOF
        if initial:
            check(who==dict(e.live,optimizer_epoch=e.stable) and m['payload']==e.group0['payload'] and
                  m['original_candidate']==e.group0['candidates'] and m['original_identity']==e.oldid,
                  'Different attribution of the five donor proposals')
            if proof in b.names:
                v,r=b.doc(proof)
                check(v==dict(optimizer_epoch=e.stable,original_candidate=e.group0['candidates'],
                              original_identity=e.oldid,actual_identity=e.live,new_candidate=member,
                              original_unpack_passed=True,original_payload=e.group0['payload'],historical_actual_tiles=None),
                      'Different original payload verification')
                rec['donor_verification']=r
        else:
            check(proof not in b.names and 'original_candidate' not in m,'Other parent relabeled as donor')
        points=group+w.POINTS
        if points in b.names:
            v,r=b.doc(points);obs=v['base_actual'];base=np.asarray(v['base_travel'],dtype=np.float64)
            check(v['identity']==who and base.shape==(2,) and np.isfinite(base).all() and old.raw(base)==d and
                  (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                  (x,d,who['operator'],'g5t4096') and np.array_equal(base,obs['finger_travel_mm']) and
                  len(v['points'])==len(a['parents']) and all(len(pair)==2 and all(re.fullmatch('[0-9a-f]{64}',h)
                  for h in pair) for pair in v['points']),'Different true candidate coordinates')
            row=trial(b,dict(point=[x,d],actual=obs),frame,base,e.q['candidate_helper'][1],e.q['source_kernel'][1])
            check(row['candidates']==member and [z[1] for z in v['points']]==row['trial_travel_sha256']
                  and ('cursor' not in row or [z[0] for z in v['points']]==row['trial_x_sha256']),
                  'Different measured tile owners or daughter travels')
            if initial:
                check(rec.get('donor_verification') and row['trial_travel_sha256']==e.group0['trial_travel_sha256'],
                      'Different archived donor travels or points predating verification')
            rec.update(points_member=r,points=v['points'],source=row)
            for j,parent in enumerate(a['parents'].tolist()):
                child=group+'decision_'+str(j)+'.json'
                if child not in b.names:
                    continue
                dec,rr=b.doc(child)
                roots={v['candidate']:v for v in rec['decisions']}
                check(parent<0 or (parent in roots and roots[parent]['accepted']),
                      'Decision used an unaccepted parent')
                from_point=[x,d] if parent<0 else v['points'][parent]
                force=who['g'] if parent<0 else roots[parent]['trial_gradient']
                base_energy=who['energy_Nmm'] if parent<0 else roots[parent]['trial_Nmm']
                accepted=(dec['slope_Nmm']<0 and dec['proper_pose'] and dec['constraint_residual']<1e-7
                          and dec['finite_gradient'] and dec['trial_Nmm']<=base_energy+1e-4*dec['slope_Nmm'])
                check(dec['candidate']==j and dec['parent']==parent and dec['from_point']==from_point and
                      dec['parent_gradient']==force and dec['base_Nmm']==base_energy and
                      dec['point']==v['points'][j] and dec['vector']==old.raw(a['vectors'][j]) and
                      dec['accepted'] is bool(accepted) and
                      'cursor' in row and row['remaining']==0 and row['valid'][j],
                      'Different true-source Armijo decision or gradient owner')
                rec['decisions'].append(dict(dec,member=rr))
        else:
            check(group+'actual_tiles.npz' not in b.names and not any(n.startswith(group+'decision_') for n in b.names),
                  'Material work has no registered trial points')
            if current and current['point']==[x,d]:
                rec['source']=trial(b,current,frame,d_current,e.q['candidate_helper'][1],e.q['source_kernel'][1])
        rows.append(rec)
    return rows


def coverage(w,old,e,spec,current,inventory,folder):
    prev=e.q['continued']
    if not prev:
        return dict(previous=None,verified=True)
    r=w.document(prev)
    path=folder/'previous.zip'
    book_archive(w,old,r['archive'],path)
    with ZipFile(path) as z:
        b=old.Source(z)
        m,_=b.doc(w.ORIGIN)
        w.verify_origin(m,r['archive'],r['producer_plan'],w.document(r['producer_job']))
        oldwork=w.inventory(z)
        check(r['inventory']==dict(count=len(oldwork),sha256=w.sha(w.encoded(oldwork))),
              'Different predecessor inventory')
        missing=[]
        for n,value in oldwork.items():
            if inventory.get(n)==value:
                continue
            if n not in inventory:
                # Original snapshot keeps two accepted states; keep() prunes older shell derivatives.
                if current and ((n.startswith('peak_field/states/') and n!=current['state'][0]) or
                                (n.startswith('peak_field/saved_g5_') and current.get('saved_shell_gradient') and
                                 n!=current['saved_shell_gradient']['source'][0])):
                    continue
                missing.append(n)
                continue
            if n.endswith('/actual_tiles.npz'):
                m0,_,_=b.packed(n)
                m1,_,_=spec.packed(n)
                if (m0['identity']==m1['identity'] and m1['done']>=m0['done'] and
                   (m1['done']!=m0['done'] or m1['payload']==m0['payload'])):
                    continue
            if n.endswith('/current_source_partial.npz'):
                ms,_,_=b.arrays(n,['sums','gradient','peaks']);mt,_,_=spec.arrays(n,['sums','gradient','peaks'])
                if (ms['identity']==mt['identity'] and mt['next_tile']>=ms['next_tile'] and
                    (mt['next_tile']!=ms['next_tile'] or mt['payload']==ms['payload'])):
                    continue
            if n in ('peak_field/progress.json','peak_field/terminal.json') and current:
                continue
            missing.append(n)
        return dict(previous=prev,verified=not missing,missing_or_regressed=missing[:24],
                    count_missing_or_regressed=len(missing))


def run(a):
    from hashlib import sha256
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    data=a.plan.read_bytes()
    check(sha256(data).hexdigest()==ref[1],'Different read request')
    q=json.loads(data)
    check(q['schema']==RESULT_SCHEMA and q['archive'] and q['expected_execution'] and
          q['solver_step'] in ('success','failure'),'Missing actual physical execution')
    check((BASE/q['entry'][0]).resolve()==HERE and sha256(HERE.read_bytes()).hexdigest()==q['entry'][1],
          'Different epoch receiver')
    w=imported(q['physical_entry'])
    e=w.Epoch(a,q['physical_plan'])
    check(e.q['entry']==q['physical_entry'] and q['entry'][0]==w.READER,'Different physical entry or epoch contract')
    old=imported(e.q['source_reader']);arc=q['archive']
    check([arc['run_id'],arc['job_id'],arc['source_commit']]==q['expected_execution'],'Different actual execution')
    job=w.document(q['physical_job'])
    # The artifact API identifies its producing run. The job endpoint binds the
    # separately registered numeric job and the actual shell-step outcome.
    from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import recover
    actual_job=recover.metadata('/actions/jobs/'+str(arc['job_id']))
    steps=[st for st in actual_job['steps'] if st['number']==7 and st['name']=='Run the requested shell calculation']
    check(actual_job['id']==arc['job_id'] and actual_job['run_id']==arc['run_id'] and
          actual_job['name']==job['name'] and len(steps)==1 and steps[0]['status']=='completed' and
          steps[0]['conclusion']==q['solver_step'],'Different physical job or original solver step')
    if q.get('original_manifest'):
        manifest=w.document(q['original_manifest'])
        check(manifest['run_id']==str(arc['run_id']) and manifest['case']==job['name'] and
              manifest['source_sha']==arc['source_commit'] and manifest['script_sha256']==q['physical_entry'][1] and
              manifest['job']==job and manifest['solver_step']==q['solver_step'],'Different signed physical manifest')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    result=dict(schema=RESULT_SCHEMA,archive=arc,expected_execution=q['expected_execution'],reader_request=ref,
                receipt_generator=q['entry'],physical_entry=q['physical_entry'],producer_plan=q['physical_plan'],
                producer_job=q['physical_job'],solver_step=q['solver_step'],original_manifest=q.get('original_manifest'),
                optimizer_epoch=e.stable,actual_job=dict(id=actual_job['id'],name=actual_job['name'],step=steps[0]),
                archive_read_complete=False,continued=None,existing_recovery=e.q['continued'] or e.q['original_restore'],
                new_integrations=0,new_equilibria=0)
    try:
        with TemporaryDirectory(dir=a.grid_dir) as tmp:
            root=Path(tmp);path=root/'current.zip'
            book_archive(w,old,arc,path)
            with ZipFile(path) as z:
                b=old.Source(z);items=w.inventory(z);mark,inputs=receipt(w,e,b,q)
                p=w.document(e.q['original_plan'])
                parent=w.document(p['actual_3023']);cert=w.document(p['source_check_receipt'])
                check(parent['terminal']['stage']=='real source field' and parent['stationarity'] and cert['all_sources_stationary']
                      and ['peak_field/progress.json',10458,'36f73d9409e49d341aab986ce4ff5110c17021d7f8efcbe8b69bf5dae1df9636'] in parent['source_members']
                      and cert['angular_pair']==['g5t4096','g5t8192'] and cert['primary']==parent['terminal']['final']
                      and cert['endpoint']==parent['last_current']['state_sha256'] and cert['previous_g5t2048']['stationary'] is False,
                      'Different original accepted 270-degree physical control')
                cert_case=dict(archive=arc,candidate_helper=e.q['candidate_helper'],source_kernel=e.q['source_kernel'])
                trial=epoch_trial_reader(w,old)
                with patch.object(old,'trial_group',trial):
                    actual=old.collect(b,cert_case,p,parent,cert,job)
                cur=actual['current'];frame=actual.get('frame',e.orig['frame'])
                g=donor(w,e,b)
                if cur:
                    check(inputs and g and frame==e.orig['frame'],'Different original restored frame or donor')
                d=np.asarray(cur['actual']['finger_travel_mm'],dtype=np.float64) if cur else None
                rows=check_groups(w,old,e,b,trial,cur,frame,d)
                previous=coverage(w,old,e,b,cur,items,root) if inputs else dict(previous=e.q['continued'],verified=False)
                result.update(physical_registration=mark,verified_restore=inputs,original_donor=g,actual=actual,
                              restore_coverage=previous,inventory=dict(count=len(items),sha256=w.sha(w.encoded(items))),
                              stop=b.doc(w.STOP) if w.STOP in b.names else None,group_count=len(rows),group_pages=[])
                for i,row in enumerate(rows):
                    name='free265_epoch_group_'+str(i)+'.json'
                    w.put(a.out/name,row)
                    result['group_pages'].append(w.ref_for(a.out/name,a.out))
                result['archive_read_complete']=True
                if cur and inputs and g and previous['verified']:
                    rec=dict(schema=w.SCHEMA+'/restore',receipt_generator=q['entry'],producer_plan=q['physical_plan'],
                             producer_job=q['physical_job'],optimizer_epoch=e.stable,archive=arc,inventory=result['inventory'])
                    w.put(a.out/RESTORE,rec)
                    result['continued']=w.ref_for(a.out/RESTORE,a.out)
    except Exception as exc:
        result['archive_read_complete']=False
        result['error']=dict(type=type(exc).__name__,reason=str(exc))
        w.put(a.out/OUT,result)
        raise
    w.put(a.out/OUT,result)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
