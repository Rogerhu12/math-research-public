"""Continue original synchronous-frame work; use new block models only after the last real record."""
import argparse
from pathlib import Path
import traceback

import contact_H040_return105_continue_with_the_verified_identical_synchronous_frame_4f20805d as frame
import use_H040_return105_positive_TOTAL_blocks_only_for_new_directions_4f20805d as method

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
FRAME=["scripts/contact_H040_return105_continue_with_the_verified_identical_synchronous_frame_4f20805d.py","92ff30a8977a450d9c481db1144af7ba5d00fde57b9853ba10dc6c55fae2876b"]
METHOD=["scripts/use_H040_return105_positive_TOTAL_blocks_only_for_new_directions_4f20805d.py","4fc0b39f73cb91b25d0262eb3525c124079f9c8b9f5adcf215c5ff2e9809a094"]
OBSERVED70=["results/runs/48495121243/extension-1-read-H040-return105-after-601-preserved-synchronous-frame/output/actual_H040_fixed_sync_return105_current_field_and_measured_search.json","c12ff9e00e3e30e3b995b2fb0a5eae34d47a6497b32b3bb91d21674b694b975e"]
FIRST=[48499619982,148990442649,'f5f1e3a63001f78505355693b1a4147a00527ebe']
parent=frame.parent
access=frame.access
SCHEMA=frame.SCHEMA
QUALITY,HELPER,LEGACY,NATIVE=frame.QUALITY,frame.HELPER,frame.LEGACY,frame.NATIVE
ORIGIN,RESTORED,STOP=frame.ORIGIN,frame.RESTORED,frame.STOP
RADIUS_DIRECTION,RADIUS_POLICY=frame.RADIUS_DIRECTION,frame.RADIUS_POLICY
policy_record,inner_request,imported,signed=frame.policy_record,frame.inner_request,frame.imported,frame.signed
original,check,scoped=frame.original,frame.check,frame.scoped


def own():
    return [HERE.relative_to(BASE).as_posix(),parent.digest(HERE)]


def settings(ref):
    check(parent.fixed(FRAME)==Path(frame.__file__).resolve() and
          parent.fixed(METHOD)==Path(method.__file__).resolve() and
          parent.fixed(frame.PARENT)==Path(parent.__file__).resolve() and
          parent.fixed(frame.ACCESS)==Path(access.__file__).resolve() and access.REQUEST==frame.FRAME_REQUEST,
          'Different frame, radius or block producer')
    q=signed(ref)
    first=q['expected_parent_execution']==FIRST
    expected=FRAME if first else own()
    def radius(c):
        fn=parent.adapted(parent.radius_contract,[
            ("previous['physical_worker']==own()","previous['physical_worker']==expected_physical")],
            expected_physical=expected)
        return fn(c)
    c=scoped(parent.settings,HERE=HERE,radius_contract=radius)(ref)
    previous=c['previous']
    check(q==c['q'] and q['block_helper']==METHOD and q['frame_source']==frame.FRAME_REQUEST and
          q['frame_reader']==frame.ACCESS and previous['fixed_frame_input_verified'] is True and
          previous['physical_worker']==expected,'Different inherited fixed-frame or radius owner')
    anchor=c['helper'].expand_receipt(q['block_anchor'])
    root=c['helper'].expand_receipt(OBSERVED70)
    arc=anchor['physical_archive']
    check(anchor['source_read_complete'] and anchor['source_reader_error'] is None and
          anchor['accepted_prefix_matches'] and root['accepted_steps']==anchor['accepted_steps'][:70] and
          [arc[k] for k in ('run_id','job_id','source_commit')]==FIRST and
          c['parent']['accepted_steps'][:len(anchor['accepted_steps'])]==anchor['accepted_steps'],
          'Different measured 70-step field or first actual later archive')
    c['block_epoch']=method.contract(c['helper'],c['quality'],q['block_anchor'])
    if first:
        check(q['received']==q['block_anchor'],'Different first source')
    else:
        check(previous['block_epoch']==c['block_epoch'] and previous['block_verified'] is True,
              'Missing preceding physical block audit')
    return c


def actual_job(ref):
    return scoped(parent.actual_job,HERE=HERE)(ref)


def expected_marker(ref,c,jobref,job,execution):
    v=frame.expected_marker(ref,c,jobref,job,execution)
    v.update(block_epoch=c['block_epoch'],proposal_algorithm_changed=True,
             numerical_change='Only unsaved directions may use the positive TOTAL block trust model')
    return v


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    q=signed(ref)
    def new_search(legacy,quality,quality_epoch,proposal_epoch,contract):
        base=parent.radius_search_class(legacy,quality,quality_epoch,proposal_epoch,contract)
        helper=imported(HELPER)
        return method.search_class(base,legacy,helper,quality,method.contract(helper,quality,q['block_anchor']))
    fn=scoped(parent.run,HERE=HERE,settings=settings,actual_job=actual_job,
              expected_marker=expected_marker,radius_search_class=new_search)
    with access.installed(a.out,q['preserved_input']):
        return fn(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    a=cli.parse_args()
    try:run(a)
    except Exception as exc:
        parent.save(a.out/STOP,dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
