"""Read the actual free-275 field and the saved-material/live-gradient continuation evidence."""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
SCHEMA='q151-free275-original-material-owner-live-gradient-v1/read'
PHYSICAL='scripts/contact_H080_soft_free275_preserve_registered_trials_and_use_the_live_decision_gradient_4f20805d.py'
ACTUAL='actual_H080_soft_free_275_current_field_sources_and_trial_progress.json'
RESTORE='restore_H080_soft_free_275_current_field_and_trials.json'


def check(ok,message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def signed(ref):
    check(isinstance(ref,list) and len(ref)==2,'Missing signed reader input')
    path=Path(ref[0])
    check(not path.is_absolute() and '..' not in path.parts,'Invalid signed reader path')
    file=BASE/path
    check(digest(file)==ref[1],'Different reader input '+ref[0])
    return json.loads(file.read_bytes())


def imported(ref):
    path=BASE/ref[0]
    check(digest(path)==ref[1],'Different reader implementation')
    mod=importlib.import_module(path.stem)
    check(Path(mod.__file__).resolve()==path.resolve(),'Different imported reader source')
    return mod


def same_ref(ref,old):
    check(list(ref[:3])==list(old[:3]),'Different registered member bytes')


def safe_members(b):
    for name in sorted(b.names):
        path=Path(name)
        if path.parts and path.parts[0] in ('peak_field','terminal_face_grids') and path.suffix in ('.json','.npz'):
            check(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name,
                  'Invalid retained work member')
            _,ref=b.read(name)
            b.retain(ref)


def inspect_replay(b,w,plan_ref,job,arc,result,raw):
    p=w.read_plan(plan_ref)
    pri,rec,row=w.previous(p)
    mark,markref=b.doc(w.ORIGIN)
    w.verify_origin(mark,plan_ref,job,arc)
    prefix=w.AUDIT+'/'+p['received'][1]
    check(mark['audit']==prefix,'Different actual restart evidence directory')
    out=dict(origin=mark,origin_source=markref,source_provenance_verified=True,
             prior_work_preserved=False,previous_readback=p['received'],previous_restore=p['continued'],
             previous_current=pri['current']['point'],registered_group=row,
             comparison=None,points=None,complete_trial_results=None,decisions=[],
             numerical_change='None: original candidates, material accumulation and live-gradient Armijo.')
    # The original source validator above owns the current field and all scientific conclusions.
    if row is None or not row.get('cursor'):
        # A new group without prior material work follows the unchanged original key and search.
        check(prefix+'/comparison.json' not in b.names and prefix+'/points.json' not in b.names,
              'Unexpected identity override without an inherited material cursor')
        if row is not None:
            m,va,bref=b.packed(row['candidates'][0])
            same_ref(bref,row['candidates'])
            owner=m['identity']
            check(set(owner)==set(w.KEYS) and m['payload']==row['payload'] and
                  set(va)=={'parents','vectors'} and va['parents'].tolist()==row['trial_parents'] and
                  va['vectors'].shape==(row['trial_count'],3023) and
                  owner['g']==row['projected_gradient_sha256'] and owner['energy_Nmm']==row['energy_Nmm'] and
                  (owner['progress_parent'],owner['d'],owner['operator'],owner['W'])==
                  (*pri['current']['point'],pri['current']['actual']['operator_identity'],pri['frame']['W']) and
                  owner['helper']==w.SHARED[1] and owner['source']=='g5t4096' and owner['search']=='g5t512',
                  'Different original candidate bank without material work')
            cursor_name=str(Path(row['candidates'][0]).with_name('actual_tiles.npz'))
            if cursor_name in b.names:
                cm,ca,cr=b.packed(cursor_name)
                ci=cm['identity'];n=row['trial_count']
                check(ci['group']==owner and ci['scalar']==w.KERNEL[1] and
                      ci['source']['order']==5 and ci['source']['nt']==4096 and
                      ci['schedule_length']==4436 and ci['material_rows_per_tile']==2 and
                      len(ci['state_sha256'])==n and type(cm['done']) is int and 0<=cm['done']<=4436 and
                      set(ca)=={'U','G','area','lo','hi','valid'} and ca['U'].shape==(n,2) and
                      ca['G'].shape==(n,3027) and ca['area'].shape==ca['valid'].shape==(n,) and
                      ca['lo'].shape==ca['hi'].shape==(n,3) and ca['valid'].dtype==np.bool_,
                      'Different newly saved original material cursor')
                out['current_original_material_cursor']=dict(source=cr,done=cm['done'],total=4436,payload=cm['payload'])
        safe_members(b)
        mutable={'peak_field/progress.json','peak_field/terminal.json'}
        for tag,before in pri.get('independent_sources',{}).items():
            if not before.get('matches_current'):
                continue
            after=result['independent_sources'].get(tag)
            check(after and after.get('matches_current') and
                  after['done']>=before['done'],'Lost original independent-source progress')
            if after['done']==before['done']:
                check(after['payload']==before['payload'],'Changed same-cursor independent source')
            mutable.add(before['cursor'][0])
        for name,spec in pri['outputs'].items():
            if name in mutable:
                check(name in b.names,'Missing current original field/source member')
            elif name in b.names:
                _,ref=b.read(name)
                check(list(ref[1:3])==[spec['bytes'],spec['sha256']],'Changed retained original member '+name)
            elif Path(name).name=='saved_g5_'+pri['current']['point'][0]+'.npz' and result['current']['point']!=pri['current']['point']:
                pass
            else:
                raise ValueError('Missing retained original work '+name)
        out.update(prior_work_preserved=True,source_member_count=len(b.restore),
                   scope='Unchanged original search and original source/face work; no inherited material cursor overridden')
        return out
    bank=row['candidates'][0]
    m,vectors,bankref=b.packed(bank)
    same_ref(bankref,row['candidates'])
    saved=m['identity']
    check(set(saved)==set(w.KEYS) and m['payload']==row['payload'] and
          set(vectors)=={'vectors','parents'} and vectors['vectors'].shape==(row['trial_count'],3023) and
          vectors['parents'].tolist()==row['trial_parents'] and
          saved['g']==row['projected_gradient_sha256'] and saved['energy_Nmm']==row['energy_Nmm'] and
          (saved['progress_parent'],saved['d'],saved['operator'],saved['W'])==
          (*pri['current']['point'],pri['current']['actual']['operator_identity'],pri['frame']['W']) and
          saved['helper']==w.SHARED[1] and saved['source']=='g5t4096' and saved['search']=='g5t512',
          'Different original preserved candidate owner or vectors')
    cm,arrays,cursor=b.packed(row['cursor'][0])
    identity=cm['identity']
    check(identity==dict(group=saved,source=row['rule'],state_sha256=row['trial_x_sha256'],
                        scalar=w.KERNEL[1],schedule_length=4436,material_rows_per_tile=2) and
          type(cm['done']) is int and row['done']<=cm['done']<=4436 and
          set(arrays)=={'U','G','area','lo','hi','valid'} and arrays['U'].shape==(row['trial_count'],2) and
          arrays['G'].shape==(row['trial_count'],3027) and arrays['area'].shape==arrays['valid'].shape==(row['trial_count'],) and
          arrays['lo'].shape==arrays['hi'].shape==(row['trial_count'],3) and arrays['valid'].dtype==np.bool_,
          'Different retained material identity or backward cursor')
    if cm['done']==row['done']:
        same_ref(cursor,row['cursor'])
        check(cm['payload']==row['accumulator_sha256'],'Changed arrays at the same original material cursor')
    comparison_name=prefix+'/comparison.json'
    comparison=None
    live_gradient=None
    live_meta=None
    if comparison_name in b.names:
        comparison,cref=b.doc(comparison_name)
        check(comparison['registration']==mark['registration'] and comparison['bank']==row['candidates'] and
              comparison['saved']==saved,'Different original material-owner comparison')
        live=comparison['live']
        keys=sorted(set(saved)|set(live))
        changed=[k for k in keys if saved.get(k)!=live.get(k)]
        exact=set(saved)==set(live)==set(w.KEYS)
        equal=exact and all(saved[k]==live[k] for k in w.KEYS if k!='g')
        check(comparison['changed_keys']==changed and comparison['exact_original_keys']==exact and
              comparison['non_gradient_fields_equal']==equal and
              comparison['material_owner']=='saved candidate identity' and
              comparison['decision_gradient']=='live total projected gradient',
              'Different recorded identity differences')
        if not equal:
            check(comparison['status']=='identity_mismatch' and cm['done']==row['done'],
                  'A changed non-gradient identity advanced the material cursor')
        else:
            check(comparison['status'] in ('identity_checked','candidate_payload_verified'),
                  'Unknown material-identity comparison state')
        if comparison.get('live_gradient'):
            gm,ga,gref=b.packed(prefix+'/live_gradient.npz')
            same_ref(gref,comparison['live_gradient'])
            check(equal and gm['identity']==dict(registration=mark['registration'],live=live) and
                  set(ga)=={'gradient'} and ga['gradient'].shape==(3023,) and np.isfinite(ga['gradient']).all(),
                  'Different live total-gradient record')
            # Source.packed already verified every raw payload; do not reproject the physical field.
            check(raw(ga['gradient'])==live['g'] and gm['energy_Nmm']==live['energy_Nmm'] and
                  (gm['field']['x_sha256'],gm['field']['d_sha256'],gm['field']['operator_identity'],gm['field']['source_rule'])==
                  (live['progress_parent'],live['d'],live['operator'],'g5t4096'),
                  'Different live-gradient field or energy')
            live_gradient,live_meta=ga['gradient'],gm
        out['comparison']=dict(source=cref,changed_keys=changed,non_gradient_fields_equal=equal,
                               saved=saved,live=live,status=comparison['status'],
                               live_gradient=comparison.get('live_gradient'))
    points_name=prefix+'/points.json'
    points=None
    if points_name in b.names:
        points,pref=b.doc(points_name)
        expected=list(map(list,zip(row['trial_x_sha256'],row['trial_travel_sha256'])))
        equal=points['points']==expected
        check(comparison and comparison['non_gradient_fields_equal'] and live_gradient is not None and
              points['registration']==mark['registration'] and points['bank']==row['candidates'] and
              points['expected']==expected and points['trial_count']==row['trial_count'] and
              points['all_registered_points_equal']==equal and
              points['material_cursor']==row['cursor'],
              'Different actual candidate-coordinate comparison')
        if points['cursor_verified']:
            check(equal and points['done']==row['done'] and points['total']==4436 and
                  points['payload']==row['accumulator_sha256'],'Different verified original material cursor')
        else:
            check(cm['done']==row['done'],'Unverified original points advanced material work')
        out['points']=dict(source=pref,**points)
    if cm['done']>row['done']:
        check(points and points['all_registered_points_equal'] and points['cursor_verified'],
              'Missing original-candidate proof before new material work')
    complete_name=prefix+'/completed_trials.npz'
    complete=None
    if complete_name in b.names:
        rm,ra,rref=b.packed(complete_name)
        ids=ra['indices'].tolist()
        expected=list(map(list,zip(row['trial_x_sha256'],row['trial_travel_sha256'])))
        check(points and points['cursor_verified'] and cm['done']==4436 and
              rm['identity']==dict(registration=mark['registration'],material_owner=saved,points=expected) and
              set(ra)=={'indices','gradients','energies'} and ra['indices'].dtype.kind in 'iu' and
              ids==[i for i,v in enumerate(arrays['valid']) if v] and
              ra['gradients'].shape==(len(ids),3023) and ra['energies'].shape==(len(ids),) and
              set(rm['fields'])=={str(i) for i in ids} and rm['source_progress']['tiles_total']==4436,
              'Different completed original candidate-source results')
        complete={i:(float(ra['energies'][n]),ra['gradients'][n],rm['fields'][str(i)]) for n,i in enumerate(ids)}
        for i,(energy,g,obs) in complete.items():
            check((obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
                  (*expected[i],saved['operator'],'g5t4096') and
                  np.isclose(energy/1000.,obs['total_potential_J'],rtol=2e-13,atol=1e-17),
                  'Different completed candidate field')
        out['complete_trial_results']=rref
    selected=-1
    basepoint=pri['current']['point']
    baseg=live_gradient
    baseenergy=None if live_meta is None else live_meta['energy_Nmm']
    for j,parent in enumerate(row['trial_parents']):
        name=prefix+'/decision_'+str(j)+'.json'
        if name not in b.names:
            continue
        doc,dref=b.doc(name)
        check(complete is not None and j in complete and parent==selected and baseg is not None,
              'Different original root/child decision order')
        energy,g,obs=complete[j]
        point=[row['trial_x_sha256'][j],row['trial_travel_sha256'][j]]
        slope=doc['slope_Nmm']
        accepted=bool(slope<0 and obs['proper_pose'] and obs['constraint_residual']<1e-7 and
                      np.isfinite(g).all() and energy<=baseenergy+1e-4*slope)
        check(doc['registration']==mark['registration'] and doc['candidate']==j and doc['parent']==parent and
              doc['base']==basepoint and doc['point']==point and doc['base_gradient']==raw(baseg) and
              doc['trial_gradient']==raw(g) and doc['parent_Nmm']==baseenergy and doc['trial_Nmm']==energy and
              doc['material_owner']==saved and doc['live_root']==comparison['live'] and
              doc['completed_trials']==out['complete_trial_results'] and doc['accepted']==accepted and
              np.isfinite(slope),'Different original live-gradient Armijo decision')
        out['decisions'].append(dict(source=dref,candidate=j,parent=parent,accepted=accepted,point=point,
                                     base_gradient=doc['base_gradient'],trial_gradient=doc['trial_gradient'],
                                     slope_Nmm=slope,parent_Nmm=baseenergy,trial_Nmm=energy))
        if accepted:
            selected=j
            basepoint,baseg,baseenergy=point,g,energy
    # A retained byte stream is never inferred from solver success.
    safe_members(b)
    preserved=[]
    retired_gradient=[]
    for name,spec in pri['outputs'].items():
        path=Path(name)
        if name==row['cursor'][0]:
            preserved.append(name)
        elif name=='peak_field/progress.json':
            check(result['current'] is not None,'Missing actual current field after recovery')
            preserved.append(name)
        elif name in b.names:
            _,ref=b.read(name)
            check(list(ref[1:3])==[spec['bytes'],spec['sha256']],'Changed retained prior member '+name)
            preserved.append(name)
        elif path.name=='saved_g5_'+pri['current']['point'][0]+'.npz' and result['current'] and result['current']['point']!=pri['current']['point']:
            # This is the original keep() deletion of a superseded gradient, not lost material work.
            retired_gradient.append(name)
        else:
            raise ValueError('Missing retained prior work '+name)
    out.update(prior_work_preserved=True,preserved_member_count=len(preserved),
               original_keep_retired_gradient=retired_gradient,
               current_original_material_cursor=dict(source=cursor,done=cm['done'],total=4436,payload=cm['payload']),
               source_member_count=len(b.restore),
               decision_slope_source='Original search scalar recorded beside its unchanged Armijo call; no new force projection.')
    return out


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=signed(ref)
    check(q['schema']==SCHEMA and q['entry']==[HERE.relative_to(BASE).as_posix(),digest(HERE)] and
          q['physical_entry'][0]==PHYSICAL,'Different free-275 reader request')
    for key in ('physical_plan','physical_job','archive','expected_execution','solver_step'):
        check(q.get(key),'Unbound actual free-275 reader input: '+key)
    w=imported(q['physical_entry'])
    p=w.read_plan(q['physical_plan'])
    check(p['entry']==q['physical_entry'],'Different actual physical producer source')
    job=signed(q['physical_job'])
    check(job['script']==Path(PHYSICAL).name and job['args']==w.arguments(q['physical_plan']),
          'Different actual outer physical job')
    old=imported(w.OLD_READER)
    physical=signed(w.LEGACY_PLAN)
    parent=old.files.signed(physical['actual_3023'])
    cert=old.files.signed(physical['source_check_receipt'])
    check(parent['terminal']['stage']=='real source field' and parent['stationarity'] and cert['all_sources_stationary'] and
          ['peak_field/progress.json',10458,'36f73d9409e49d341aab986ce4ff5110c17021d7f8efcbe8b69bf5dae1df9636'] in parent['source_members'] and
          cert['angular_pair']==['g5t4096','g5t8192'] and cert['primary']==parent['terminal']['final'] and
          cert['endpoint']==parent['last_current']['state_sha256'] and cert['previous_g5t2048']['stationary'] is False,
          'Different original measured 270-degree parent')
    c=dict(target_degree=275,worker=q['physical_entry'],candidate_helper=w.SHARED,source_kernel=w.KERNEL,
           archive=q['archive'],expected_execution=q['expected_execution'],solver_step=q['solver_step'],
           original_manifest=q.get('original_manifest'))
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    original=old.collect
    failures=[]
    def collect(b,c,p,parent,cert,job):
        result=original(b,c,p,parent,cert,job)
        try:
            result['material_identity_replay']=inspect_replay(b,w,q['physical_plan'],job,c['archive'],result,old.raw)
        except Exception as exc:
            failures.append(exc)
            result['material_identity_replay']=dict(source_provenance_verified=False,prior_work_preserved=False,
                type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-4000:],
                previous_readback=w.read_plan(q['physical_plan'])['received'],
                previous_restore_to_retain=w.read_plan(q['physical_plan'])['continued'])
        return result
    with patch.object(old,'collect',collect):
        old.read_case(a,c,physical,job,parent,cert,q['reader_case'])
    if failures:
        # The original valid field is already written. An unverified outer source gets no new restore claim.
        path=a.out/RESTORE
        if path.exists():
            path.unlink()
        raise failures[0]


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
