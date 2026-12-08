"""Read the true 265-degree material batch, its proposal origin and the live Armijo source."""
import argparse
import inspect
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
import read_H080_free265_authenticated_donor_proposals_and_current_material_field_4f20805d as legacy
import contact_H080_soft_free265_keep_registered_material_tiles_and_use_the_live_decision_gradient_4f20805d as producer

HERE=Path(__file__).resolve()
check=producer.check
PREFIX='peak_field/'+producer.FOLDER+'/joint_trials_'
OUT='actual_H080_free265_preserved_shared_tiles_and_live_decisions.json'


def review_source(book,old,e,path):
    record,ref=book.doc(path)
    req=record['request']
    registration=producer.origin(req)
    check(registration['prior_receipt']==record['prior_receipt'] and
          record['schema']==producer.REQUEST_SCHEMA+'/comparison','Different resumed source observation')
    prior=producer.document(record['prior_receipt'])
    group=path.split('/restart_sources/')[0]
    folder=(producer.BASE/record['prior_receipt'][0]).parent
    pages=[producer.page(folder,item) for item in prior['group_pages']]
    old_rows=[r for r in pages if r['candidate'][0]==group+'/candidates.npz']
    check(prior['archive_read_complete'] and prior['archive']==record['previous_archive'] and len(old_rows)==1,
          'Different predecessor archive or registered proposal group')
    previous=old_rows[0];source=previous['source']
    meta,arrays,bank=book.packed(group+'/candidates.npz')
    saved,live=record['saved_identity'],record['live_identity']
    fields={k:dict(saved=saved.get(k),live=live.get(k),same=k in saved and k in live and saved[k]==live[k])
            for k in sorted(set(saved)|set(live))}
    changed=[k for k in fields if not fields[k]['same']]
    check(ref[0]==path and bank==record['candidate']==previous['candidate'] and meta['identity']==saved and
          meta['payload']==previous['original_payload'] and record['previous_cursor']==source['cursor'] and
          record['previous_done']==source['done'] and record['total']==source['total'] and
          record['points_member']==previous['points_member'] and record['fields']==fields and
          record['different_fields']==changed and type(record['material_owner_checked']) is bool,
          'Different actual saved/live identity comparison or previous accumulated work')
    proof=record.get('decision_gradient_source')
    if proof:
        m,vec,f=book.packed(proof[0])
        owner=producer.decision_owner(pages,previous['point'],saved['g'])
        a=record['actual_parent']
        check(not (set(changed)-{'g'}) and set(live)==set(saved) and f==proof and
              proof[0]==path[:-5]+'.npz' and set(vec)=={'gradient'} and vec['gradient'].shape==(3023,) and
              np.isfinite(vec['gradient']).all() and vec['gradient'].dtype==np.float64 and
              m==dict(field=previous['point'],operator=live['operator'],payload=dict(gradient=live['g'])) and
              (a['x_sha256'],a['d_sha256'],a['operator_identity'],a['source_rule'])==
              (*previous['point'],live['operator'],live['source']) and
              record['original_accepted_gradient']==owner and saved['g']==previous['parent_gradient'],
              'Different measured live parent or original committed gradient')
        m0,_,cursor=book.packed(source['cursor'][0])
        k=m0['identity']
        check(k==record['accumulator_identity'] and k['group']==saved and k['source']==source['rule'] and
              k['scalar']==e.q['source_kernel'][1] and k['state_sha256']==[pt[0] for pt in previous['points']] and
              k['schedule_length']==source['total'] and k['material_rows_per_tile']==source['material_rows_per_tile'] and
              source['accumulator_sha256']==record['accumulator_payload'] and source['done']<=m0['done']<=source['total'] and
              (m0['done']!=source['done'] or (m0['payload']==record['accumulator_payload'] and cursor==source['cursor'])),
              'Different original partial work owner or a regressed material cursor')
    if record['material_owner_checked']:
        completed,actual=book.doc(group+'/'+producer.POINTS)
        check(proof and actual==record['points_member'] and completed['identity']==saved and
              completed['points']==previous['points']==record['actual_points'] and
              len(record['actual_points'])==len(arrays['parents']) and
              record['stage']=='using original material cursor with live decision gradient',
              'Different reconstructed material coordinates')
    return record,ref


def inspect_groups(w,old,e,b,trial,current,frame,d_current):
    checks={}
    for name in sorted(n for n in b.names if n.startswith(PREFIX) and '/restart_sources/run_' in n and n.endswith('.json')):
        checks[name]=review_source(b,old,e,name)
    prior_decisions={d['member'][0] for r in e.groups for d in r['decisions']}

    def force(record,name,owner,parent,original_force):
        origin=record.get('restart_source')
        group=name.rsplit('/',1)[0]
        if origin is None:
            check(name in prior_decisions or not any(n.startswith(group+'/restart_sources/') and
                  data['material_owner_checked'] for n,(data,_) in checks.items()),
                  'New resumed decision is missing its live source')
            return original_force
        check(origin[0].startswith(group+'/restart_sources/') and origin[0] in checks,'Missing live decision source')
        data,actual=checks[origin[0]]
        check(origin==actual and data['material_owner_checked'] and data['saved_identity']==owner and
              record['proposal_parent_gradient']==owner['g'],'Different proposal and live decision provenance')
        return data['live_identity']['g'] if parent<0 else original_force

    fn=legacy_check_groups
    body=inspect.getsource(fn)
    anchor="                force=who['g'] if parent<0 else roots[parent]['trial_gradient']"
    check(body.count(anchor)==1,'Different signed parent/child gradient check')
    scope=dict(fn.__globals__,verified_force=force)
    exec(compile(body.replace(anchor,anchor+'\n                force=verified_force(dec,child,who,parent,force)'),
                 fn.__code__.co_filename+'::registered_decision_source','exec'),scope)
    rows=scope[fn.__name__](w,old,e,b,trial,current,frame,d_current)
    by_group={r['candidate'][0].rsplit('/',1)[0]:r for r in rows}
    for i,(path,(doc,ref)) in enumerate(sorted(checks.items())):
        scope=by_group[path.split('/restart_sources/')[0]]
        dest=e.a.out/('free265_live_decision_identity_'+str(i)+'.json')
        w.put(dest,dict(physical_member=ref,actual=doc))
        scope.setdefault('restart_observations',[]).append(w.ref_for(dest,e.a.out))
    return rows


legacy_check_groups=legacy.check_groups


def run(a):
    ref=[a.plan.resolve().relative_to(producer.BASE).as_posix(),a.plan_sha256]
    q=producer.document(ref)
    check(q['entry']==[HERE.relative_to(producer.BASE).as_posix(),producer.sha(HERE.read_bytes())] and
          q['prior_reader']==[Path(legacy.__file__).resolve().relative_to(producer.BASE).as_posix(),producer.ORIGINAL_READER]
          and producer.sha(producer.signed(q['prior_reader']))==producer.ORIGINAL_READER,
          'Different preserved-work readback or its original implementation')
    with patch.object(legacy,'HERE',HERE), patch.object(legacy,'OUT',OUT), patch.object(legacy,'check_groups',inspect_groups):
        return legacy.run(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
