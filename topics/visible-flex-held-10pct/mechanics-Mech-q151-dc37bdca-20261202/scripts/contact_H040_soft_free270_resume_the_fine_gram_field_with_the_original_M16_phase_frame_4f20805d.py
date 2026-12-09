"""Resume the original fine-Gram field with an independently recovered M16 phase frame."""
import argparse
from pathlib import Path
import sys
import time
import traceback

import contact_H040_soft_free270_fine_gram_with_the_exact_embedded_K20_parent_4f20805d as previous
import access_H040_original_M16_phase_and_pressure_frame_at_the_measured_1024_consumer_4f20805d as phase_input

HERE=Path(__file__).resolve()
BASE=previous.BASE
SCHEMA='q151-H040-fine-gram-M16-phase-recovery-v1'
PARENT=['scripts/contact_H040_soft_free270_fine_gram_with_the_exact_embedded_K20_parent_4f20805d.py',
        '476b0b40dc0b4d6f48ce2440c96e9ea30162367c8467f472729447accff826b3']
PHASE=['scripts/recover_H040_soft_free270_original_twelve_phase_columns_from_the_preserved_M16_parent_4f20805d.py',
       'cd0ba58f5db8ec800b8fbe65c9c184730c5a0c611d78ca9618e72ef4b52248b3']
CLOCK=['scripts/observe_H040_existing_uniform_material_stages_at_the_original_scalar_cursor_4f20805d.py',
       '6897298caee8b6c52d9095a31188c390d9026b10a2c26aa6849a88b4f297e32d']
ENGINE,ORIGIN,CYCLE_RECEIPT,FIRST_READER=previous.ENGINE,previous.ORIGIN,previous.CYCLE_RECEIPT,previous.FIRST_READER
quality=previous.quality
ancestry=previous.ancestry
verify_link,verify_delivery,delivery_name=previous.verify_link,previous.verify_delivery,previous.delivery_name
ORIGINAL_ARCHIVES=previous.ORIGINAL_ARCHIVES
signed,digest,check,canonical=previous.signed,previous.digest,previous.check,previous.canonical


def self_ref():
    return [HERE.relative_to(BASE).as_posix(),digest(HERE)]


def expected_origin(ref):
    q=signed(ref)
    check(q['schema']==SCHEMA and q['entry']==self_ref() and q['earlier_worker']==PARENT and
          digest(Path(previous.__file__))==PARENT[1] and q['phase_helper']==PHASE and q['timing_observer']==CLOCK and
          q['phase_input']==[Path(phase_input.__file__).resolve().relative_to(BASE).as_posix(),
                             digest(Path(phase_input.__file__))] and
          all(digest(BASE/k)==v for k,v in (PHASE,CLOCK)), 'Different physical source recovery')
    inner=previous.expected_origin(q['earlier_request'])
    # The signed proposal and radius records have the original 476b epoch.
    # The new physical entry and its scientific input delivery have their own registration.
    return dict(inner,entry=self_ref(),request=ref,earlier_worker=PARENT,earlier_request=q['earlier_request'],
                prior_producers=[*inner['prior_producers'],self_ref()],
                phase_helper=PHASE,phase_input=q['phase_input'],timing_observer=CLOCK)


def source_implementation(entry):
    return sys.modules[__name__] if entry==self_ref() else previous.source_implementation(entry)


def verify_phase(item,ref,registration):
    encoded=canonical(item)+b'\n'
    check(ref==[phase_input.RECEIPT,len(encoded),previous.sha256(encoded).hexdigest()] and
          item['request']==registration['request'] and item['frame_verified'] is True and
          item['historical_phase_endpoint']=='079581011da9f74bc13e8b457d826a05b1ddbd763392d0283ba0908ea078b607' and
          item['pressure_operator']=='ec954317f8a3805df8cf3c126737c3575f3f18081db1707d9530a7df20d23d65' and
          len(item['preserved_phase_members'])==3 and
          len({row[0] for row in item['preserved_phase_members']})==3,
          'Different actual M16 frame and signed 512-point source')


def verified_source_request(receipt,previous_ref=None):
    if receipt['fine_gram_producer']['entry']!=self_ref():
        return previous.verified_source_request(receipt,previous_ref)
    fn=quality.in_scope(previous.verified_source_request,source_implementation=source_implementation,
                        self_ref=self_ref,expected_origin=expected_origin)
    body=fn(receipt,previous_ref)
    source=receipt['outer_source']
    verify_phase(source['M16_pressure_frame'],source['M16_pressure_frame_source'],
                 expected_origin(receipt['fine_gram_producer']['physical_request']))
    return body


def constructor(core,previous_ref):
    def received(receipt):
        return verified_source_request(receipt,previous_ref)
    return quality.in_scope(quality.transport.continuation_constructor(core),verified_source_request=received)


def run(a):
    started=time.perf_counter_ns()
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    owner=expected_origin(ref)
    prior_ref=signed(owner['inner_request'])['continued_receipt']
    prior=signed(prior_ref)
    def from_previous(core):return constructor(core,prior_ref)
    runner=quality.in_scope(quality.run,expected_origin=expected_origin,constructor=from_previous)
    with phase_input.at_pressure_consumer(a,owner,prior,started), previous.original_parent_archives(a,owner), \
            ancestry.at_k24_consumer(a.out,owner):
        return runner(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        quality.transport.save(args.out/'fine_gram_material_search_stop.json',dict(
            type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:],
            outer_entry=self_ref()[0],outer_entry_sha256=self_ref()[1]))
        raise
