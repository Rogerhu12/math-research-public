"""Verify the original free-275 scientific work and the two generations retained by snapshot."""
import argparse
from hashlib import sha256
from importlib import import_module
import inspect
import json
import os
from pathlib import Path
from types import FunctionType

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-free275-original-snapshot-generations-v1'
BASE_READER = ["scripts/read_H080_soft_free275_preserved_trials_and_live_decision_gradient_4f20805d.py","e5ef177edc3147dd75c27975f1986975f8acc3cbbecc68f304b97a52df3c3720"]
PHYSICAL_WORKER = ["scripts/contact_H080_soft_free275_preserve_registered_trials_and_use_the_live_decision_gradient_4f20805d.py","97a4d6c51c5d8c9ead99c62f073b248505afba168eb7360b19abc3da09d38314"]
SNAPSHOT_CHAIN = [["scripts/contact_F15_30deg_fine_4f20805d.py","98f2df37f7b7a23773708953c47c0be5d3e3b09c3a278818b0f5173a35821c73"],["scripts/contact_pressure_phase_stationary_4f20805d.py","bba808515d8b54a0c2eb4c6045017ab58975125c514c66f498a0584981be4c69"],["scripts/contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d.py","b4579b5744e82cf60c4d1790c5ff9199602f740c562b67a5335665fd951a8f8e"],["scripts/contact_H080_soft_free270_two_measured_membrane_windows_4f20805d.py","df097e8a6264d5dba89fbdab14dbe063990cbb4860428dd19d5e0fe39d663bef"],["scripts/contact_H080_soft_free270_curvature_at_two_measured_surface_extrema_4f20805d.py","aa27491419036ac108b9ab7aa0d1d89502f4e8a5003a3ca54f056ae283657657"],["scripts/contact_H080_soft_free_neighbour_control_from_the_source_checked_3023_field_4f20805d.py","2d16026663cf343eb88b81f3fd59ac8bedd7e1a2a5dd4f3a5ee75fe6e7afe74b"],["scripts/contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d.py","343c58985ea2511c843e3e77e2fe8f77e38931a83f8726e261b44f8573de647d"]]
INITIAL_READER = ["scripts/read_H080_soft_free275_original_snapshot_retirement_after_two_accepted_trials_4f20805d.py","e554152d5e8e6bce71eb7d79988911b3dc19eec8cb37858eb831a74918d07461"]
INITIAL_RECEIPT = ["results/runs/48254214494/extension-1-read-H080-soft-free275-original-snapshot-retirement-after-two-accepted-trials/output/actual_H080_soft_free_275_current_field_sources_and_trial_progress.json","4689827e7bb8fddaa932b8ff70e79d473b4b847b4596b740b2ce9381945eb34b"]
POINTER = 'peak_field/progress.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def entry():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def state_name(h):
    check(isinstance(h,str) and len(h)==64 and all(c in '0123456789abcdef' for c in h),
          'Invalid original snapshot digest')
    return 'peak_field/states/'+h+'.npz'


def as_ref(outputs, name):
    s=outputs[name]
    check(set(s)=={'bytes','sha256'} and s['sha256']==Path(name).stem and
          name==state_name(s['sha256']) and type(s['bytes']) is int and s['bytes']>0,
          'Different signed snapshot registration')
    return [name,s['bytes'],s['sha256']]


def initial_pair(prior, received):
    evidence=prior['material_identity_replay']
    cur=prior['current']
    current=as_ref(prior['outputs'],cur['state'][0])
    previous=as_ref(prior['outputs'],state_name(cur['previous']))
    check(current==cur['state'] and current[0]==state_name(current[2]) and
          evidence['source_provenance_verified'] and evidence['prior_work_preserved'] and
          prior['outputs'][POINTER]==dict(bytes=cur['pointer'][1],sha256=cur['pointer'][2]),
          'Different previous snapshot inventory')
    if received==INITIAL_RECEIPT:
        record=evidence['original_snapshot_retirement']
        accepted=record['actual_accepted_snapshots']
        check(evidence['reader_sources']==[INITIAL_READER,BASE_READER] and
              record['current_pointer']==cur['pointer'] and len(accepted)==2 and
              accepted[0]['accepted_state']==previous==accepted[1]['parent_state'] and
              accepted[1]['accepted_state']==current and accepted[1]['accepted_point']==cur['point'],
              'The original two verified 519 snapshots differ')
    else:
        check(evidence['reader_sources']==[entry(),BASE_READER] and
              evidence['snapshot_generations']['final_pointer']==cur['pointer'] and
              evidence['snapshot_generations']['final_current']['state']==current and
              evidence['snapshot_generations']['final_previous']['state']==previous,
              'Unverified previous two-generation source')
    return current,previous


def final_pair(b,result,raw):
    cur=result['current']
    ptr,pr=b.doc(POINTER)
    s0=ptr['state_sha256']
    s1=ptr['previous']
    check(list(pr[:3])==cur['pointer'] and cur['state'][0]==state_name(s0) and cur['state'][2]==s0 and
          s1==cur['previous'] and ptr['file']=='states/'+s0+'.npz' and ptr['observed']==cur['actual'] and
          ptr['origin']==result['origin'] and ptr['rule']=='g5t4096','Different current signed snapshot pointer')
    def inspect_state(h):
        name=state_name(h)
        m,x,d,ref=b.state(name)
        obs=m['observed']
        point=[raw(x),raw(d)]
        check(ref[0]==name and type(ref[1]) is int and ref[1]>0 and ref[2]==h and point==[m['x_sha256'],m['d_sha256']]==
              [obs['x_sha256'],obs['d_sha256']] and m['origin']==ptr['origin'] and
              m['model_contract']==ptr['model_contract'] and m['rule']==ptr['rule']==obs['source_rule'] and
              obs['operator_identity']==ptr['model_contract']['local_control'] and
              obs['proper_pose'] and obs['constraint_residual']<1e-7 and d.tolist()==obs['finger_travel_mm'],
              'Different original retained snapshot arrays, owner or physical observations')
        b.retain(ref)
        return dict(state=list(ref[:3]),point=point),obs
    current,obs=inspect_state(s0)
    check(current['state']==cur['state'] and current['point']==cur['point'] and obs==cur['actual'],
          'The current snapshot changed in the physical archive')
    if s1==s0:
        return list(pr[:3]),current,current,{s0:obs}
    previous,earlier_obs=inspect_state(s1)
    return list(pr[:3]),current,previous,{s0:obs,s1:earlier_obs}


def original_read_with_generations(reader,request):
    original=inspect.getsource(reader.inspect_replay)
    # A missing work member still fails inside the original loop. Only the
    # two files named by the authenticated input pointer can reach retirement.
    for spaces,message in [(12,'Missing retained original work '),(8,'Missing retained prior work ')]:
        pad=' '*spaces
        before=pad+"else:\n"+pad+"    raise ValueError('"+message+"'+name)"
        after=(pad+"elif name in generation_candidates:\n"+pad+"    pending_retirement.append(name)\n"+before)
        check(original.count(before)==1,'Different original retained-work check')
        original=original.replace(before,after)
    # Preserve the exact observations the original reader has already validated.
    record_point="    selected=-1\n    basepoint=pri['current']['point']"
    check(original.count(record_point)==1,'Different original decision sequence')
    observation_hook=("    if complete is not None:\n"
                      "        recorded_observations.update({j:v[2] for j,v in complete.items()})\n")
    original=original.replace(record_point,observation_hook+record_point)
    def read(book,w,plan,job,arc,result,raw):
        physical=w.read_plan(plan)
        prior,_,registered=w.previous(physical)
        check(physical['received']==request['prior_readback'] and physical['continued']==request['prior_restore'],
              'Different actual physical input source')
        start,older=initial_pair(prior,physical['received'])
        permitted={start[0],older[0]}
        pending=[]
        recorded={}
        scope=dict(reader.inspect_replay.__globals__,generation_candidates=permitted,
                   pending_retirement=pending,recorded_observations=recorded)
        exec(compile(original,str(HERE)+'::original_material_readback','exec'),scope)
        out=scope['inspect_replay'](book,w,plan,job,arc,result,raw)
        check(out['source_provenance_verified'] and out['prior_work_preserved'] and
              set(pending)=={n for n in permitted if n not in book.names} and len(pending)==len(set(pending)),
              'Unresolved original scientific inventory')
        pointer,current,previous,fields=final_pair(book,result,raw)
        check(result['origin']==prior['origin'] and result['frame']==prior['frame'] and
              result['parent_270']==prior['parent_270'] and
              result['current']['actual']['operator_identity']==prior['current']['actual']['operator_identity'],
              'Different physical model or source parent between the two snapshot generations')
        final_names={current['state'][0],previous['state'][0]}
        check(not final_names.intersection(pending) and all(n not in book.restore for n in pending),
              'A live snapshot was treated as retired')
        if pointer==prior['current']['pointer']:
            check(current['state']==start and previous['state']==older,'Unchanged pointer has different members')
        # In the original snapshot(), zero writes leave the entire progress
        # file unchanged. One write always sets previous to the previous
        # current digest. These are lower bounds on pointer writes, including
        # a final keep() that can record the same physical point.
        writes=(0 if pointer==prior['current']['pointer'] else
                1 if previous['state'][2]==start[2] else 2)
        retired=[]
        for n in pending:
            was_current=n==start[0]
            check(writes>=(2 if was_current else 1),'Insufficient observed pointer writes for retirement '+n)
            item=start if was_current else older
            retired.append(dict(state=item,role_at_restore='current' if was_current else 'previous',
                                original_archive=prior['archive']['archive_id'],included_in_current_archive=False))
        witnessed=[]
        for item in out.get('decisions',[]):
            if not item['accepted']:
                continue
            doc,dref=book.doc(item['source'][0])
            check(list(dref[:3])==list(item['source'][:3]) and doc['accepted'] and doc['point']==item['point'],
                  'Different verified registered-candidate decision')
            actual=recorded[item['candidate']]
            check([actual['x_sha256'],actual['d_sha256']]==doc['point'],
                  'Different recorded candidate observation')
            matches=[]
            for state in (previous,current):
                name=state['state'][0]
                if state['point']==doc['point'] and not any(k['state'][0]==name for k in matches):
                    matches.append(dict(state=state['state'],same_observation=fields[state['state'][2]]==actual))
            witnessed.append(dict(decision=list(dref[:3]),candidate=item['candidate'],base=doc['base'],
                                  point=doc['point'],matching_final_snapshots=matches))
        out['snapshot_generations']=dict(
            source=SNAPSHOT_CHAIN[0],initial_pointer=prior['current']['pointer'],
            initial_current=start,initial_previous=older,final_pointer=pointer,
            final_current=current,final_previous=previous,minimum_pointer_writes=writes,
            explicitly_retired=retired,retained_initial_states=[x for x in (start,older) if x[0] in book.names],
            verified_registered_accepts=witnessed,registered_group=(registered['candidates'] if registered else None),
            physical_source='Original snapshot writes the current state and previous digest, then removes only its previous predecessor.',
            decision_scope='The original reader verified each recorded decision of the restored candidate group. Other groups or final writes are not counted as verified Armijo decisions.',
            entire_physical_acceptance_sequence_reconstructed=False)
        out['prior_work_preservation_scope']='Original work validated. Snapshot retirements and the original keep() gradient replacement have separate provenance.'
        out['reader_sources']=[entry(),BASE_READER]
        return out
    return read



def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    file=BASE/BASE_READER[0]
    check(sha256(file.read_bytes()).hexdigest()==BASE_READER[1],'Different signed original reader')
    reader=import_module(file.stem)
    check(Path(reader.__file__).resolve()==file.resolve(),'Different loaded original reader')
    q=reader.signed(ref)
    check(q['schema']==SCHEMA and q['entry']==entry() and q['physical_entry']==PHYSICAL_WORKER and
          q['base_reader']==BASE_READER and q['snapshot_sources']==SNAPSHOT_CHAIN and
          q['reader_case']==os.environ['CASE'],'Different future free-275 physical readback registration')
    for name,h in SNAPSHOT_CHAIN+[INITIAL_READER]:
        check(sha256((BASE/name).read_bytes()).hexdigest()==h,'Different signed original snapshot consumer '+name)
    original=reader.run
    fn=FunctionType(original.__code__,
                    dict(original.__globals__,HERE=HERE,SCHEMA=SCHEMA,
                         inspect_replay=original_read_with_generations(reader,q)),
                    original.__name__,original.__defaults__,original.__closure__)
    fn.__kwdefaults__=original.__kwdefaults__
    return fn(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
