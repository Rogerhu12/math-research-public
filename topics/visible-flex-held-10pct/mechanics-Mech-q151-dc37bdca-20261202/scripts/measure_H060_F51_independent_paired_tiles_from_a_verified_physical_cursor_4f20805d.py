"""Measure a registered new range of original H060 paired material tiles. Save its actual prefix."""
import argparse
from pathlib import Path
from types import FunctionType, SimpleNamespace
import os
import shutil
import tempfile
import time
import traceback
from unittest.mock import patch

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
DELEGATE = ['scripts/contact_H060_F51_continue_committed_paired_work_in_sixty_minute_stages_4f20805d.py',
            '14b42aac4e0e3590475823864b7195632b3ecb9f28648811eff0eb25ab686077']
PARENT_PLAN = ['parameters/contact_H060_F51_continue_the_610_origin_and_23_paired_tiles_in_sixty_minute_stages_4f20805d.json',
               '10f9b102ebed0e911423bf2894d1d7733b7008a3b02600ba12de4d47e11a8c76']
PARENT_JOB = [PARENT_PLAN[0][:-5]+'_job.json','5f5b3ab8df030f24b6cee27d7b9af25a159f2a27b6439431f62d3f95543ac3a5']
TILES = ['scripts/preserve_and_fold_independent_H060_F51_paired_material_tiles_in_original_order_4f20805d.py','e6b2d29c646af544ef89ecc7b0f33031e3258b14ea76526d06daca093d46284e']
REPORT = 'H060_original_paired_tile_production.json'
FOLD = 'H060_original_ordered_pending_work.json'
STOP = 'H060_original_paired_tile_production_stop.json'
RECEIPT = 'H060_F51_committed_material_stage.json'
EXPECTED = dict(run_id=48492795085,job_id=148967635380,source_commit='67a88207cab41c016092e01ce9c245ebffc87add',
    archive_id=16382495691,archive_name='q151-extension-48492795085-1-H060-free80-F51-continue-23-paired-tiles-in-sixty-minute-stages',
    archive_bytes=465279189,archive_sha256='5ed53b45c46c5f3d572d4f151f6402300775b0dc082471804c03b534e434ce91')

delegate = io.module(DELEGATE)
tiles = io.module(TILES)
mark = delegate.mark
ORIGIN = delegate.ORIGIN


def binding(p):
    q = p['tile_range']
    old = p['continued']
    prior = io.doc(PARENT_PLAN)
    io.require(io.signed(p['entry']) == HERE and p['resource_stage'] == delegate.POLICY and
               {k:v for k,v in p.items() if k not in ('entry','continued','tile_range')} ==
               {k:v for k,v in prior.items() if k not in ('entry','continued')} and
               prior['entry'] == DELEGATE and old['plan'] == PARENT_PLAN and old['job'] == PARENT_JOB and
               old['archive'] == EXPECTED and q['helper'] == TILES and q['soft_minutes_from_input_delivery'] == 28,
               'Different original physical or tile execution registration')
    first, stop = q['first'], q['stop']
    io.require(type(first) is int and type(stop) is int and 151 <= first < stop <= 4436 and
               stop-first <= 128 and type(q['fold_from_base']) is bool and
               (not q['fold_from_base'] or first == 151),'Different registered tile range')
    prior_actual = io.doc(old['readback'])
    prior_stage = prior_actual['resource_stage']['actual']
    io.require(prior_actual['archive_read_complete'] is True and prior_actual['original_archive'] == EXPECTED and
               prior_stage['producer']['plan'] == PARENT_PLAN and prior_stage['producer']['job'] == PARENT_JOB and
               prior_stage['groups'][-1]['done'] == 151 and prior_stage['groups'][-1]['total'] == 4436 and
               prior_stage['groups'][-1]['member'] == q['parent']['work'][0] and prior_stage['latest'] == q['parent']['work'] and
               prior_stage['current'] == q['physical_inputs']['current'] and prior_stage['direction'] == q['physical_inputs']['direction']
               and prior_stage['stage_complete'] and q['parent']['done'] == 151 and
               q['parent']['readback'] == [old['readback'][0],io.signed(old['readback']).stat().st_size,old['readback'][1]],
               'Different verified prior physical readback, direction or committed cursor')
    return q


def contract(p):
    binding(p)
    fn = delegate.original.base.contract
    view = {k:v for k,v in p.items() if k != 'tile_range'}
    return FunctionType(fn.__code__,dict(fn.__globals__,HERE=HERE,POLICY=delegate.POLICY))(view)


def restore_inputs(p,a,transport):
    # The original numerical entry injects its own origin and generic, source-aware producer into this scope.
    binding(p)
    fn = delegate.original.original_restore
    view = {k:v for k,v in p.items() if k != 'tile_range'}
    view['entry'] = DELEGATE
    return FunctionType(fn.__code__,dict(fn.__globals__,ORIGIN=ORIGIN,producer=producer))(view,a,transport)


def checked_copy(working,out,ref):
    tiles.check_ref(ref)
    source = working/io.safe(ref[0])
    io.require(source.stat().st_size==ref[1] and io.digest(source)==ref[2],'Different inherited physical file '+ref[0])
    dest = out/io.safe(ref[0])
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(source,dest)
    io.require(dest.stat().st_size==ref[1] and io.digest(dest)==ref[2],'Incomplete inherited member copy')


def run(a):
    ref = [a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p = io.doc(ref)
    q = binding(p)
    # Execute the original profile while the process is still at the actual wrapper CLI.
    prior = io.module(p['original_worker'])
    core = prior.module(prior.CORE)
    FunctionType(core.profile.__code__,dict(core.profile.__globals__,HERE=HERE))()
    origin = mark(ref,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
    io.require(origin['case']==os.environ['CASE'] and a.minutes==270.,'Different actual tile execution')
    who = dict(run_id=origin['run_id'],source_commit=origin['source_commit'],attempt=origin['run_attempt'],
               case=origin['case'],request=ref)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    io.require(not a.out.resolve().is_relative_to(a.grid_dir.resolve()) and
               not a.grid_dir.resolve().is_relative_to(a.out.resolve()), 'Overlapping scientific input and output')
    io.save(a.out/ORIGIN,origin)
    class MeasuredRange(tiles.TileProducer):
        def begin(self,checkpoint,key,state,done,stream):
            super().begin(checkpoint,key,state,done,stream)
            for ref in (q['parent']['work'],*q['physical_inputs'].values()):
                checked_copy(working,a.out,ref)
            self.timings=[]
            self.first_start=time.monotonic()
        def store(self,key,stream,i,state,one,paired_tile,states):
            super().store(key,stream,i,state,one,paired_tile,states)
            now=time.monotonic()
            self.timings.append(dict(index=i,elapsed_from_first_block_start=now-self.first_start,
                                     elapsed_from_input_delivery=now-self.stage.start))
            if i+1 < self.stop and now-self.stage.start >= 60*q['soft_minutes_from_input_delivery']:
                raise tiles.ContributionsSaved()
    service = MeasuredRange(a.out,q['parent'],q['first'],q['stop'],who)
    cached = delegate.original
    build = cached.base.paired_with_stage
    def with_original_contributions(paired,stage):
        service.stage=stage
        return tiles.group_with_contributions(build(paired,stage),service)
    with tempfile.TemporaryDirectory(prefix='H060_physical_inputs_',dir=a.grid_dir) as tmp:
        working=Path(tmp)
        args=SimpleNamespace(**dict(vars(a),out=working))
        try:
            with (patch.object(cached,'HERE',HERE), patch.object(cached,'contract',contract),
                  patch.object(cached,'restore_inputs',restore_inputs), patch.object(cached.base,'POLICY',delegate.POLICY),
                  patch.object(cached.base,'paired_with_stage',with_original_contributions)):
                cached.run(args)
        except tiles.ContributionsSaved:
            pass
        else:
            raise ValueError('The registered pending paired group was not reached')
        old=q['parent']['work']
        local=tiles.LocalContributions(service)
        proof=None
        if q['fold_from_base']:
            base=cached.base
            target=a.out/'ordered_work'/'work.npz'
            proof=tiles.fold_original_partial(local,io.module(base.ACCUMULATOR),io.module(base.PAIRED),
                io.signed(p['continued']['readback']),working/io.safe(old[0]),old,q['parent']['done'],
                target,a.out/FOLD,q['physical_inputs'],working)
            io.require(proof['done']==local.stop,'Different actual sequential folded prefix')
        receipt=dict(schema=tiles.SCHEMA+'/producer',origin=origin,parent=q['parent'],continued=p['continued'],
                     physical_inputs=q['physical_inputs'],first=local.first,covered_stop=local.stop,
                     requested_stop=q['stop'],new_material_tiles=local.stop-local.first,
                     maximum_new_tiles=q['stop']-q['first'],physical_search_minutes=a.minutes,
                     soft_minutes_from_input_delivery=q['soft_minutes_from_input_delivery'],
                     timing=service.timings, runtime=service.index['runtime'], manifest=local.sources[0]['manifest'],
                     array_order='original b457/386 candidate and material schedule order', scientific_decision=None,
                     new_accepted_steps=0, folded=(['ordered_work/work.npz',proof['output_work'][1],proof['output_work'][2]]
                                                  if proof is not None else None))
        io.save(a.out/REPORT,receipt)
        return 0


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
        io.save(args.out/STOP,dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-5500:]))
        raise
