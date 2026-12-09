"""Read the true future-radius outer while retaining the original free50 reader.

The original accepted fields, material sources, trials, ordinary Armijo
decisions and total-gradient model inputs retain their full signed parsers.
Additional records distinguish proposal ownership from radius-policy execution.
"""
import argparse
from hashlib import sha256
import importlib
import json
from pathlib import Path
import traceback

import read_H080_fixed_free50_recent_total_gradient_epoch_and_preserved_searches_4f20805d as original

HERE=Path(__file__).resolve()
READER=['scripts/read_H080_fixed_free50_recent_total_gradient_epoch_and_preserved_searches_4f20805d.py',
        'ed2ba8672b4af3c40bc2bfcc95b4f59a83940f9bb8738462f9fdacf14ce195f2']
PRODUCER=["scripts/contact_H080_free50_continue_the_saved_radius_search_with_the_measured_K32_reference_4f20805d.py","770647ac97c5eef7782bac9998d6d6fe32aeeca657c2d108d541c9a141d18c1e"]
RESULT=original.RESULT
FAILURE='H080_free50_future_conditional_radius_read_failure.json'
old,np=original.old,original.np
BASE,check=original.BASE,original.check


def entry():
    return [HERE.relative_to(BASE).as_posix(),sha256(HERE.read_bytes()).hexdigest()]


def policy_records(b,result,arrays,w,policy_epoch,previous):
    history=result['accepted_field']['history']
    directions=old.compact.records(result['_all_recent_directions'])
    by_i={row['iteration']:row for row in directions}
    check(len(by_i)==len(directions),'Repeated original direction iteration')
    names=sorted(n for n in b.names if w.is_radius_member(n))
    members=[];used=set();records=[];pending=[]
    for name in names:
        w.member_location(name)
        data,ref=b.read(name)
        check(len(data)<100000,'Oversize conditional-radius source member')
        members.append(list(ref[:3]))
    registered={row[0]:row for row in members}
    for ref in previous.get('radius_policy_members',[]):
        check(registered.get(ref[0])==ref,'Changed inherited radius-policy source')
    for row in directions:
        i=row['iteration'];folder=w.EPOCH+'/'+str(i)+'/'
        policy_name=folder+w.DIRECTION_POLICY
        update_names=sorted(n for n in names if n.startswith(folder+w.UPDATE_PREFIX))
        eligible=row['source'][0].startswith(w.EPOCH+'/') and row['mode']==w.TOTAL and i>=w.FIRST
        if not eligible:
            check(policy_name not in b.names and not update_names,
                  'A protected or fallback direction acquired a future-radius policy')
            continue
        owner,hashes,vectors,ref=old.fields.search_arrays(b,row['source'][0])
        check(owner['i']==i and ref==row['source'] and owner['delta']==hashes['delta'],
              'Different original TOTAL direction for radius readback')
        trial_names=sorted(n for n in b.names if n.startswith(folder+'trial_') and n.endswith('.npz'))
        decision_names=sorted(n for n in b.names if n.startswith(folder+'decision_') and n.endswith('.json'))
        if policy_name not in b.names:
            check(i==len(history) and not trial_names and not decision_names and not update_names,
                  'A trial or accepted field is missing its new radius-policy source')
            pending.append(dict(i=i,direction=ref,
                status='saved original proposal before its future-radius policy was committed'))
            continue
        policy,policy_ref=b.doc(policy_name)
        check(policy==w.direction_record(owner,ref,policy_epoch),
              'Different recorded future-only radius direction')
        used.add(policy_name)
        updates=[]
        for name in update_names:
            record,record_ref=b.doc(name)
            alpha=record['alpha']
            check(np.isfinite(alpha) and alpha>0 and
                  name==folder+w.UPDATE_PREFIX+float(alpha).hex()+'.json',
                  'Different actual radius-update alpha or member')
            decision_name=folder+'decision_'+float(alpha).hex()+'.json'
            decision,decision_ref=b.doc(decision_name)
            norm=record['direction_norm'];recomputed=float(np.linalg.norm(vectors['delta']))
            check(np.isfinite([norm,recomputed]).all() and norm>0 and
                  np.isclose(norm,recomputed,rtol=8*len(vectors['delta'])*np.finfo(float).eps,atol=0.),
                  'Different saved direction norm at the accepted radius update')
            expected,branch=w.expected_radius(owner['radius'],alpha,norm)
            expected_record=dict(schema=w.RADIUS_SCHEMA+'/accepted',
                epoch_sha256=sha256(w.encoded(policy_epoch)).hexdigest(),i=i,alpha=alpha,delta=owner['delta'],
                direction_policy=policy_ref,decision=decision_ref,radius_before=owner['radius'],
                direction_norm=norm,radius_after=expected,branch=branch,
                committed_state_is_separately_checked=True,paired_work_Nmm=None,
                scientific_acceptance_changed=False)
            check(record==expected_record and decision['accepted'] is True and
                  decision['i']==i and decision['alpha']==alpha and decision['delta']==owner['delta'] and
                  [decision['parent'],decision['parent_d']]==[owner['x'],owner['d']],
                  'Different original accepted decision or conditional-radius result')
            committed=i<len(history)
            next_source=None
            if committed:
                accepted=history[i]
                check(accepted['i']==i and accepted['alpha']==alpha and
                      [accepted['x'],accepted['d']]==[decision['x'],decision['d']],
                      'Different accepted field at a radius transition')
                if i+1 in by_i:
                    next_row=by_i[i+1]
                    check(next_row['radius']==expected,'Different next original direction radius')
                    next_source=next_row['source']
                elif i==len(history)-1:
                    check(result['accepted_field']['state']['radius']==expected,
                          'Different actual accepted-state radius')
                    next_source=result['accepted_field']['state']['source']
                else:
                    raise ValueError('Missing next saved original direction after a committed radius update')
            else:
                check(i==len(history),'Radius update extends beyond the current uncommitted direction')
            updates.append(dict(source=record_ref,alpha=alpha,decision=decision_ref,
                radius_before=owner['radius'],radius_after=expected,branch=branch,
                direction_norm=norm,recomputed_norm_relative_difference=abs(recomputed-norm)/norm,
                accepted_state_committed=committed,next_radius_source=next_source))
            used.add(name)
        check(len(updates)<=1,'Multiple accepted radius transitions at one original direction')
        if i<len(history):
            check(len(updates)==1,'Missing radius source for a committed future TOTAL direction')
        records.append(dict(i=i,direction=ref,policy=policy_ref,updates=updates))
    check(used==set(names),'Unreferenced conditional-radius source member')
    anchor=w.signed(w.ANCHOR)
    check(history[:53]==anchor['accepted_field']['history'],'Changed the protected accepted prefix')
    return dict(radius_policy_epoch=policy_epoch,radius_policy_records_verified=True,
        radius_policy_members=members,future_conditional_radius_records=records,
        uncommitted_radius_policy_directions=pending,
        protected_boundary=dict(protected_through_direction=53,first_updated_direction=54,
            first_possible_expanded_input_direction=55,original_accepted_prefix_matches=True),
        original_proposal_source=w.PARENT,original_recent_reader=READER,
        ordinary_energy_difference_unchanged=True,paired_work_Nmm=None,
        radius_norm_scope='Saved execution norm; finite-arithmetic readback check, not bitwise BLAS replay',
        scientific_acceptance_changed=False)


def read_case(p,a,errors):
    original.signed_module(original,READER)
    check(p['original_recent_reader']==READER,'Different original recent-gradient reader')
    w=importlib.import_module(Path(PRODUCER[0]).stem)
    original.signed_module(w,PRODUCER)
    q=w.signed(p['producer_request'])
    policy_epoch=w.radius_epoch(q)
    previous=w.signed(q['received'])
    def models(b,result,arrays,worker,helper,epoch,policy):
        # This exact original function keeps PRODUCER=f0bf in its own globals:
        # it checks the real proposal selector and model owner, not this outer.
        rows,pending=original.models(b,result,arrays,worker,helper,epoch,policy)
        try:
            result.update(policy_records(b,result,arrays,worker,policy_epoch,previous))
        except Exception as exc:
            errors.append((exc,traceback.format_exc()[-6000:]))
            result.update(radius_policy_epoch=policy_epoch,radius_policy_records_verified=False,
                radius_policy_error=dict(type=type(exc).__name__,error=str(exc)),
                original_proposal_source=worker.PARENT,original_recent_reader=READER)
        try:
            proof, source = b.doc(w.native_reference.REPORT)
            w.native_reference.check_receipt(proof, w.REFERENCE_REQUEST, p['archive'])
            result.update(native_reference_verified=True, native_reference_source=source,
                original_native_allowed_W=proof['true_native_W'], original_native_H0=proof['true_native_H0'],
                six_control_row_relative_upper_estimates=proof['original_row_relative_upper_estimates'],
                measured_normalized_AW_inf=proof['measured_sample']['upper_times_W_inf'],
                historical_native_A_reread=False, historical_native_endpoint_reread=False)
        except Exception as exc:
            errors.append((exc,traceback.format_exc()[-6000:]))
            result.update(native_reference_verified=False, native_reference_error=str(exc))
        return rows,pending
    execute=w.cloned(original.read_case,PRODUCER=PRODUCER,models=models,__file__=str(HERE))
    out=execute(p,a)
    out['document_generators'].insert(1,READER)
    return out


def run(a):
    p=old.compact.signed([str(a.plan),a.plan_sha256])
    check(p['entry']==entry(),'Different registered future-radius pure reader')
    errors=[]
    try:
        out=read_case(p,a,errors)
        original.publish(out,a.out)
        if errors:
            raise errors[0][0]
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        failure=dict(archive=p.get('archive'),archive_read_complete=False,type=type(exc).__name__,error=str(exc),
            trace=traceback.format_exc()[-6000:],new_integrations=0,new_equilibria=0,
            original_field_readback_written=bool(errors))
        (a.out/FAILURE).write_bytes(old.compact.encoded(failure))
        raise


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
