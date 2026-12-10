"""Check original 265 degree recovery and the one two-finger replay at state 3.

An old raw equality that failed remains false. Qualification to resume the
registered group is recorded separately. This reader performs no quadrature.
"""
import argparse
import json
from pathlib import Path
import re
from types import SimpleNamespace

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
PHYSICAL=["scripts/contact_H080_free265_resume_exact_recorded_finger_pairs_at_step_0003_4f20805d.py","58c40d156f10417e4b81f3072069e1e448b0da595ac0ddd077c0c39b4c21ab0d"]
READER=["scripts/read_H080_neighbours_and_verify_each_registered_later_parent_4f20805d.py","a8945f8cef80662faa5a3f349d60460cf2e56f124d468e5b4b595398c0d72540"]
reader=io.module(READER)
engine=io.module(PHYSICAL)
audit=engine.audit
raw=engine.raw


def verification(b,p,doc,f):
    # The registered audit has already checked payload, observations and all original comparisons.
    expected=audit.classify(doc,f)
    io.require(expected==doc['finger_pair_comparison'] and
               doc['anchor_resume_qualified'] is expected['resume_from_registered_parent'],
               'Different exact joint comparison or recovery use')
    theoretical=engine.route(p)
    record=doc['candidate_geometry']
    previous,direct=theoretical['previous_state'],theoretical['previous_direction']
    parent=b.npz(previous[0])
    direction=b.npz(direct[0])
    owner=theoretical['group_owners'][0]
    md=json.loads(direction['metadata'].item())
    io.require(b.read[previous[0]]==previous and b.read[direct[0]]==direct and
               raw(direction['delta'])==md['delta']==owner['direction'] and
               md['owner']['index']==2 and md['owner']['operator']==owner['operator'] and
               md['owner']['state']==previous[2] and
               record['parent_raw']==[raw(parent['x']),raw(parent['d'])] and
               {k:v for k,v in record.items() if k not in
                ('parent_raw','reconstructed_rejected_points','calls','applied')}==theoretical,
               'Different source, previous direction or broad-phase route')
    def hashes(values):
        return isinstance(values,list) and all(isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h) for h in values)
    attempted=record['reconstructed_rejected_points']
    io.require(len(attempted)==2 and all(hashes(row) and len(row)==2 for row in attempted) and
               record['applied'] is (attempted==owner['points']),'Different reconstructed trial-pair identity')
    calls=record['calls']
    names=theoretical['call_order'] if record['applied'] else []
    io.require([row['point'] for row in calls]==names and
               all(len(row['candidates_by_band'])==len(row['anchor_x'])==25 and hashes(row['anchor_x']) and
                   all(type(n) is int and n>=0 for n in row['candidates_by_band']) for row in calls),
               'Different candidate replay execution record')
    return expected['resume_from_registered_parent']


def third(fn,edits,**kw):
    io.require(fn is reader.earlier.audit_second and kw['DIRECTION_PATH']=='search/directions/3.npz'
               and kw['STEP_PATH']=='search/step_0003/' and kw['PHYSICAL']==PHYSICAL,
               'Different registered step-3 audit')
    # Only change the progress authorization, preserving all exact comparisons and their result.
    extra=[
        ('    qualified=[]','    qualified=[]\n    exact_count=0',1),
        ("        direction_name=folder+'direction.json'",
         "        resume=joint_verify(b,p,doc,f)\n        direction_name=folder+'direction.json'",1),
        ("        if doc['qualified'] and direction_passed:",
         "        exact_count+=int(doc['qualified'] and direction_passed)\n        if resume and direction_passed:",1),
        ("producer=producer,qualified=doc['qualified'],",
         "producer=producer,qualified=doc['qualified'],anchor_resume_qualified=resume,\n"
         "                            exact_checks=doc['checks'],joint_comparison=doc['finger_pair_comparison'],",1),
        ("qualified_replays=len(qualified),current_execution=origin,",
         "qualified_replays=exact_count,resume_replays=len(qualified),current_execution=origin,",1)]
    return engine.later.adapted(fn,edits+extra,joint_verify=verification,**kw)


def later_audit(b,p,report,original,worker):
    io.require(worker is engine and io.module(engine.PAIR_AUDIT) is audit,'Different two-finger auditor')
    _,ref=audit.reference()
    # Only the later-parent adapter gets the extra check; state 1 and state 2 use the original functions.
    view=SimpleNamespace(contract=engine.contract,binding=engine.binding,second=engine.second,
                         context=engine.context,adapted=third)
    changed=engine.later.adapted(reader.audit_later,[
        ("        records.append(dict(index=idx,registration=p[key],available=audit['available'],",
         "        records.append(dict(index=idx,registration=p[key],available=audit['available'],\n"
         "                       recovery_replays=audit.get('resume_replays',0),",1),
    ],PHYSICAL=PHYSICAL)
    changed(b,p,report,original,view)
    report['finger_pair_recovery']=dict(schema=audit.SCHEMA,source=ref['source_629'],initial_work=ref['original_work'],
        observed_only_at=ref['original_state'],old_exact_count_field='qualified_replays',
        effective_recovery_count_field='recovery_replays',trial_acceptance_changed=False)


def run(a):
    io.require(reader.PHYSICAL==engine.LEGACY and reader.READER[1] ==
               '42c8d85d21cba8d4e787b2556a054c2b2f71af3c4ca64bcea1ed9789cfb08fbb',
               'Different original later-parent or second-parent reader')
    return engine.later.scoped(reader.run,HERE=HERE,PHYSICAL=PHYSICAL,audit_later=later_audit)(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    run(a)
