"""Continue the original full F51 search from audited, already folded material inputs."""
import argparse
import json
import os
from pathlib import Path
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
ORIGINAL=['scripts/contact_H060_F51_continue_committed_paired_work_in_sixty_minute_stages_4f20805d.py',
          '14b42aac4e0e3590475823864b7195632b3ecb9f28648811eff0eb25ab686077']
AUDIT=['scripts/read_H060_F51_independent_paired_tiles_and_original_ordered_pending_work_4f20805d.py','562ad49c9dc576e860c53f943372b1466330df1e7918996453dfe2168480f990']
AGGREGATE=['scripts/fold_H060_verified_multi_span_material_banks_in_original_global_order_4f20805d.py','1d0536b7bf21424981cc94dd9392a19a0ce3efd94685b57f7f5abfc4b7d6e42e']
MEASURE=['scripts/measure_H060_F51_independent_paired_tiles_from_a_verified_physical_cursor_4f20805d.py','c0f8198452f99fdfc3d2faa34a44e40c59df8ee96cf5f9db9ca6b890ea6ab807']
TRANSPORT=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
           '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
PROOF='search/H060_verified_independent_material_delivery.json'
old=io.module(ORIGINAL)
ORIGIN=old.ORIGIN
RECEIPT=old.RECEIPT
PRECEDING=["scripts/contact_H060_F51_resume_the_full_physical_search_after_verified_ordered_tile_delivery_4f20805d.py","d022791f517334a4237b6ba55eb0d6a95948c21a259eba68350a975cb4ba2718"]
ALL_PHASES=["scripts/check_H060_all_48_phase_arguments_during_live_paired_integration_4f20805d.py","285c128a11f8c2ff893d602d7f40b30f5e58b94ca99f792b4a46b0260a6e5a04"]
ORDERED=["scripts/ordered_local_paired_tiles_at_4096_and_8192_angles_4f20805d.py","484e4db3dfa9809170d210bcadd92ce7ea6e91493f555a54169ef577c45100f9"]
MATERIALS=["scripts/preserve_and_fold_independent_H060_F51_paired_material_tiles_in_original_order_4f20805d.py","e6b2d29c646af544ef89ecc7b0f33031e3258b14ea76526d06daca093d46284e"]
JETS4096=["scripts/verify_live_64_angle_shoulder_batches_with_original_chart_guards_4f20805d.py","3cb759251e49d37379ae3ba3a594eba91da4331c935a529ed162950d33a2e93c"]
JETS=["scripts/verify_H060_8192_angle_shoulder_batches_in_each_physical_stream_4f20805d.py","7c503ead8ee561223a18bf2a76c7bf201c2827ec56e8964c4aec95b4436dc784"]
POLICY=dict(old.POLICY,maximum_new_paired_tiles=20000,soft_minutes_after_input_delivery=230)
DELEGATE=old.DELEGATE
NUMERICAL_PLAN=old.NUMERICAL_PLAN
OBSERVATION=old.OBSERVATION
OBSERVATION_SCHEMA=old.OBSERVATION_SCHEMA
BASE_STAGE=old.BASE_STAGE
COEFFICIENTS=old.COEFFICIENTS
mark=old.mark


def pending(p):
    bundle=p['ordered_material_input']
    r=io.doc(bundle['restore']); proof=io.doc(bundle['readback'])
    readplan=io.doc(r['reader'])
    data=io.signed(bundle['readback'])
    io.require(r['schema']=='q151-H060-ordered-paired-tile-contributions-v1/continued' and
               r['reader']==proof['reader'] and ((readplan['entry']==AUDIT and readplan['physical_entry']==MEASURE and
                proof['schema']=='q151-H060-ordered-paired-tile-contributions-v1/readback') or
               (readplan['entry']==AGGREGATE and readplan['mode']=='read' and readplan['aggregate_entry']==AGGREGATE and
                proof['schema']=='q151-H060-ordered-paired-tile-contributions-v1/aggregate/verified')) and
               r['readback']==[Path(bundle['readback'][0]).name,data.stat().st_size,io.digest(data)] and
               r['archive']==proof['archive']==readplan['archive'] and r['original_execution']==proof['original_execution'] and
               r['original_step_conclusions']==proof['original_step_conclusions']==readplan['original_step_conclusions'] and
               r['inherited']==proof['inherited'] and r['parent']==proof['parent'] and r['physical_inputs']==proof['physical_inputs']
               and r['pending'] is not None and r['pending']==proof['pending'] and
               r['measured_range']==proof['measured_range'] and r['parent']['done']==r['measured_range'][0] and
               r['pending']['state']['done']==r['measured_range'][1]>r['measured_range'][0] and
               proof['archive_read_complete'] and proof['reader_material_integrations']==0 and
               r['accepted_steps_added']==proof['accepted_steps_added']==0 and proof['mathematical_trial_decision'] is None,
               'Different audited original material contribution delivery')
    return r


def contract(p):
    pending(p)
    fn=old.original.base.contract
    view={k:v for k,v in p.items() if k!='ordered_material_input'}
    return FunctionType(fn.__code__,dict(fn.__globals__,HERE=HERE,POLICY=POLICY))(view)


def restore_inputs(p,a,transport):
    r=pending(p)
    prior=p['continued']
    previous=io.doc(prior['plan'])
    first=previous['entry']==ORIGINAL
    if first:
        io.require(prior==r['inherited'],'Different complete original field predecessor')
        view={k:v for k,v in p.items() if k!='ordered_material_input'}
        view['entry']=ORIGINAL
    elif previous['entry']==PRECEDING:
        io.require({k:v for k,v in previous.items() if k not in ('entry','continued','resource_stage')}==
                   {k:v for k,v in p.items() if k not in ('entry','continued','resource_stage')} and
                   previous['resource_stage']==old.POLICY,'Changed inherited numerical inputs')
        view=dict(previous,continued=prior)
    else:
        io.require(previous['entry']==p['entry'] and previous['ordered_material_input']==p['ordered_material_input'],
                   'Different resumed material delivery')
        view=p
    fn=old.original.original_restore
    FunctionType(fn.__code__,dict(fn.__globals__,ORIGIN=ORIGIN,producer=producer))(view,a,transport)
    if not first:
        prior_proof=json.loads((a.out/PROOF).read_bytes())
        io.require(prior_proof['input']==p['ordered_material_input'] and prior_proof['pending']==r['pending'],
                   'Different inherited original material proof')
        return
    for ref in [r['parent']['work'],*r['physical_inputs'].values()]:
        path=a.out/io.safe(ref[0])
        io.require(path.stat().st_size==ref[1] and io.digest(path)==ref[2],'Changed original parent '+ref[0])
    arc=r['archive']; delivery=a.grid_dir/'verified_independent_material_source.zip'
    name=r['pending']['member']
    io.require(name[0]=='ordered_work/work.npz' and name[1]<5000000,'Different folded material member')
    executed=io.module(TRANSPORT).original_download(dict(original_execution=r['original_execution'],archive=arc,
                              original_step_conclusions=r['original_step_conclusions']),delivery)
    io.require(executed['name']==r['original_execution']['case'] and delivery.stat().st_size==arc['archive_bytes']
               and io.digest(delivery)==arc['archive_sha256'],'Different completed original contribution archive')
    with ZipFile(delivery) as pack:
        io.require(len(pack.namelist())==len(set(pack.namelist())) and pack.getinfo(name[0]).file_size==name[1],
                   'Different original ordered array member')
        body=pack.read(name[0])
    import hashlib
    io.require(len(body)==name[1] and hashlib.sha256(body).hexdigest()==name[2],'Different ordered material bytes')
    dest=a.out/io.safe(r['parent']['work'][0])
    io.write(dest,body)
    io.require(dest.stat().st_size==name[1] and io.digest(dest)==name[2],'Incomplete material installation')
    io.save(a.out/PROOF,dict(input=p['ordered_material_input'],pending=r['pending'],parent=r['parent'],
                physical_inputs=r['physical_inputs'],inherited=r['inherited'],archive=arc,execution=executed,
                measured_range=r['measured_range'],installed=[r['parent']['work'][0],name[1],name[2]],
                new_material_integrations=0,new_accepted_steps=0))


def run(a):
    # Same numerical profile and trial test. Bound the local parallel stream by time or committed tile count.
    cached=old.original
    lanes=io.module(ORDERED)
    io.require(Path(lanes.jets4096.__file__).resolve()==io.signed(JETS4096) and
               Path(lanes.tiles.__file__).resolve()==io.signed(MATERIALS) and
               Path(lanes.jets.__file__).resolve()==io.signed(JETS),'Different ordinal tile or geometry code')
    extended=io.module(ALL_PHASES)
    extended.verify()
    run_group=cached.base.paired_with_stage
    observe=cached.ObservedStage.observe_commit
    def ordered(paired,stage):
        original=run_group(paired,stage)
        def apply(high,*args,**kwargs):
            if lanes.parallel_width()<2:
                with extended.verified_geometry(high.stream):
                    return original(high,*args,**kwargs)
            return lanes.attach(original)(high,*args,**kwargs)
        return apply
    def prefix(self,name,done,ordinal,atomic):
        if ordinal<=32:
            observe(self,name,done,ordinal,atomic)
    with (patch.object(lanes,'jets',extended),patch.object(cached.ObservedStage,'observe_commit',prefix),
          patch.object(cached.base,'paired_with_stage',ordered),
          patch.object(cached,'HERE',HERE),patch.object(cached,'contract',contract),
          patch.object(cached,'restore_inputs',restore_inputs),patch.object(cached.base,'POLICY',POLICY)):
        return cached.run(a)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,required=True)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        import traceback
        io.save(args.out/'H060_mobile_F51_stop.json',dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-4500:]))
        raise
