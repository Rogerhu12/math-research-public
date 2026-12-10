"""Measure registered H060 subranges in one verified frozen material stream."""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import tempfile
import time
from types import FunctionType,SimpleNamespace
from unittest.mock import patch

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
DIRECT=['scripts/measure_H060_F51_paired_ranges_in_the_original_stream_at_the_two_signed_points_4f20805d.py','ea60f4a743e90b30f16673f08ffc8139f5c6328949411966060b7f812f173318']
BANK=['scripts/store_and_verify_H060_original_paired_tile_spans_in_single_execution_banks_4f20805d.py','874201ff55c032e65c38a3b6193086bd52f62713c75ee0a6557f4225c3b5b58a']
direct=io.module(DIRECT)
measure,compact,delegate,tiles=direct.measure,direct.compact,direct.delegate,direct.tiles
mark,ORIGIN,STOP=direct.mark,direct.ORIGIN,direct.STOP
PROOF=direct.PROOF
POINTS=direct.POINTS
SCHEMA='q151-H060-measured-material-lane-v1'
TERMINAL='H060_original_material_lane_summary.json'
SCHEDULE='H060_complete_original_material_schedule.npz'
POLICY=dict(physical_minutes=270,stop_new_tiles_minutes=240,section_minutes=60,maximum_section_tiles=128)
PURE_NAME='read_H060_F51_sparse_measured_spans_and_original_tile_banks_4f20805d.py'


TRIG_SOURCE=['scripts/reuse_H040_original_Fourier_tables_within_one_shoulder_angle_grid_4f20805d.py',
             '1525a47fc8815a3d422b2438c3d2f28523ce2857b815cfaf20009420a75bcbb6']


@contextmanager
def table_scope(stream,measurements,first):
    """Reuse only the four original trig results for the current live psi."""
    original=stream.block
    entry=dict(first=first,block_calls=0,block_ns=0)
    measurements.setdefault('sections',[]).append(entry)
    start=time.perf_counter_ns()
    def timed(*args,**kw):
        before=time.perf_counter_ns()
        try:
            return original(*args,**kw)
        finally:
            entry['block_calls']+=1
            entry['block_ns']+=time.perf_counter_ns()-before
    helper=io.module(TRIG_SOURCE)
    geometry=getattr(getattr(getattr(stream,'old',None),'_geom',None),'source',None)
    try:
        tables,shoulder=helper.scoped_shoulder(geometry)
    except (AttributeError,KeyError,OSError,TypeError,ValueError) as exc:
        entry['trig']=dict(active=False,reason=type(exc).__name__+': '+str(exc)[:150])
        try:
            with patch.object(stream,'block',timed):
                yield
        finally:
            entry['section_ns']=time.perf_counter_ns()-start
        return
    try:
        with patch.object(geometry,'_shoulder',shoulder),patch.object(stream,'block',timed):
            yield
    finally:
        entry['section_ns']=time.perf_counter_ns()-start
        entry['trig']=tables.summary()
        tables.clear()


def previous_intervals(plan,numerical):
    result=[]
    for row in plan['verified_coverage']:
        doc=io.doc(row['readback']); restore=io.doc(row['restore']); r=io.doc(restore['reader'])
        source=io.signed(row['readback'])
        io.require(doc['archive_read_complete'] is True and doc['reader']==restore['reader'] and
                   doc['original_execution']==restore['original_execution']==r['original_execution'] and
                   doc['archive']==restore['archive']==r['archive'] and doc['parent']==restore['parent']==numerical['tile_range']['parent']
                   and doc['physical_inputs']==restore['physical_inputs']==numerical['tile_range']['physical_inputs'] and
                   doc['accepted_steps_added']==restore['accepted_steps_added']==0 and
                   restore['readback']==[Path(row['readback'][0]).name,source.stat().st_size,row['readback'][1]],
                   'Different authenticated prior coverage')
        if r['entry']==direct.SCHEDULE_READER:
            io.require(doc['physical_plan']==compact.BASE_REQUEST and restore['measured_range']==doc['measured_range'],
                       'Different first material prefix')
            result.append(restore['measured_range'])
        else:
            io.require(r['entry']==plan['coverage_reader'] and Path(r['entry'][0]).name==PURE_NAME and
                       io.signed(r['entry']).is_file() and r['physical_entry']==plan['entry'] and
                       doc['coverage']==restore['coverage'] and doc['reader_material_integrations']==0 and
                       doc['original_stream_reference']==plan['original_stream_reference'] and
                       restore['physical_plan']==r['physical_plan'] and restore['physical_job']==r['physical_job'],
                       'Different verified original-stream lane')
            result.extend(restore['coverage'])
    return result


def load_sections(ref):
    helper=io.module(BANK)
    read=io.doc
    plan=read(ref)
    standard={'schema','base','entry','lane','policy','original_stream_reference','sections',
              'coverage_reader','verified_coverage'}
    io.require(set(plan)==standard and plan['schema']==SCHEMA and plan['base']==compact.BASE_REQUEST and
               io.signed(plan['entry'])==HERE and plan['policy']==POLICY and
               Path(plan['coverage_reader'][0]).name==PURE_NAME and io.signed(plan['coverage_reader']).is_file() and
               isinstance(plan['verified_coverage'],list) and isinstance(plan['sections'],list),
               'Different signed multi-span registration')
    first,last=plan['lane']
    io.require(type(first) is type(last) is int and 151<=first<last<=4436,'Different assigned material lane')
    base=read(compact.BASE_REQUEST)
    verified=previous_intervals(plan,base)
    covered,pending=helper.complement(plan['lane'],verified)
    io.require(pending==[s['range'] for s in plan['sections']] and pending,
               'New spans must exactly partition the remaining lane')
    records=[]
    for row in plan['sections']:
        io.require(set(row)=={'range','effective_numerical_request'},'Different section registration fields')
        small=dict(schema=compact.SCHEMA,entry=plan['entry'],base=compact.BASE_REQUEST,
                   range=row['range'],soft_minutes=60,effective_numerical_request=row['effective_numerical_request'],
                   original_stream_reference=plan['original_stream_reference'])
        def one(key):
            return small if key==ref else read(key)
        with patch.object(io,'doc',one),patch.object(direct,'HERE',HERE):
            registered,numerical=direct.expand(ref)
        records.append((registered,numerical))
    return plan,covered,records


def clock_origin(a,ref):
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    owner=[ref,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_RUN_ATTEMPT'],os.environ['CASE']]
    path=a.grid_dir/'original_lane_profile_clock.json'
    now=time.monotonic()
    if path.is_file():
        old=json.loads(path.read_bytes())
        io.require(old['owner']==owner and 0<=old['start']<=now,'Different execution time origin')
        return old['start']
    io.save(path,dict(owner=owner,start=now))
    return now


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    started=clock_origin(a,ref)
    base_plan=io.doc(compact.BASE_REQUEST)
    prior=io.module(base_plan['original_worker'])
    profile=prior.module(prior.CORE).profile
    FunctionType(profile.__code__,dict(profile.__globals__,HERE=HERE))()
    bank=io.module(BANK)
    plan,covered,sections=load_sections(ref)
    head,first_plan=sections[0]
    direct_view=direct.signed_view
    def section_expand(signed_ref):
        io.require(signed_ref==ref,'Different actual lane request')
        return head,first_plan
    @contextmanager
    def first_view(signed_ref):
        with patch.object(direct,'expand',section_expand):
            with direct_view(signed_ref) as first:
                yield first
    def physical(args):
        q=first_plan['tile_range']
        origin=mark(ref,os.environ['GITHUB_RUN_ID'],os.environ['GITHUB_SHA'],os.environ['GITHUB_RUN_ATTEMPT'])
        io.require(origin['case']==os.environ['CASE'] and args.minutes==270.,'Different actual material-lane execution')
        who=dict(run_id=origin['run_id'],source_commit=origin['source_commit'],attempt=origin['run_attempt'],
                 case=origin['case'],request=ref)
        args.out.mkdir(parents=True,exist_ok=True)
        origin_file=args.out/ORIGIN
        if origin_file.is_file():
            io.require(json.loads(origin_file.read_bytes())==origin,'Different retained lane execution')
        elif (args.out/bank.INDEX).exists() or (args.out/'material_banks').exists() or (args.out/bank.PRIVATE).exists():
            raise ValueError('Retained lane work has no original execution marker')
        io.save(origin_file,origin)
        stage_code=delegate.original
        original_build=stage_code.base.paired_with_stage
        manifest=direct.original_stream(plan['original_stream_reference'],q)
        limit=started+POLICY['stop_new_tiles_minutes']*60.
        reasons=[]
        milestones={}
        bank_refs=[]
        index=dict(schema=SCHEMA,entry=plan['entry'],plan=ref,execution=who,policy=POLICY,parent=q['parent'],
                   physical_inputs=q['physical_inputs'],inherited=first_plan['continued'],lane=plan['lane'],
                   verified_coverage=covered,sections=[s[0]['range'] for s in sections],banks=bank_refs,
                   original_stream_reference=plan['original_stream_reference'],bank_helper=BANK)
        def publish():
            tiles.save_document(args.out/bank.INDEX,index)
            io.require((args.out/bank.INDEX).stat().st_size<100000,'Oversized public bank index')
        def attach(paired,stage):
            fn=original_build(paired,stage)
            def many(high,points,x,key,anchor,folder,standard,guard,packed,unpack,sweep,tensor):
                milestones.update(input_delivery_seconds=stage.start-started,enter_material_group_seconds=time.monotonic()-started)
                for inherited in (q['parent']['work'],*q['physical_inputs'].values()):
                    measure.checked_copy(working,args.out,inherited)
                work=working/io.safe(q['parent']['work'][0])
                with bank.np.load(work,allow_pickle=False) as f:
                    mask=f['valid'].tolist()
                identity=dict(schedule=manifest['schedule'],key=manifest['group_identity_sha256'],valid=mask)
                rows=[[chart,side,tiles.stamp(q0),tiles.stamp(w0)] for chart,side,q0,w0 in high.stream.schedule]
                row_bytes=tiles.encoded(rows)
                io.require(tiles.sha(row_bytes)==identity['schedule']['rows_sha256'] and len(rows)==4436,
                           'Different original radial row sequence')
                schedule_path=args.out/SCHEDULE
                if schedule_path.is_file():
                    with bank.np.load(schedule_path,allow_pickle=False) as existing:
                        io.require(set(existing.files)=={'rows_utf8'} and existing['rows_utf8'].dtype==bank.np.uint8 and
                                   existing['rows_utf8'].tobytes()==row_bytes,'Different retained original schedule')
                else:
                    tiles.atomic(schedule_path,lambda out:bank.np.savez_compressed(out,rows_utf8=bank.np.frombuffer(row_bytes,dtype=bank.np.uint8)))
                schedule_ref=[SCHEDULE,schedule_path.stat().st_size,io.digest(schedule_path)]
                io.require(0<schedule_ref[1]<bank.MAX_FILE,'Oversized full schedule input')
                index.update(schedule_member=schedule_ref,runtime=tiles.numerical_runtime(),original_schedule=identity['schedule'],
                             group_identity_sha256=identity['key'],input_valid=mask)
                sealed={v[0]['range'][0]:{} for v in sections}
                sections_by_start={v[0]['range'][0]:v[0]['range'] for v in sections}
                old_index=args.out/bank.INDEX
                declared={}
                if old_index.is_file():
                    old_doc=json.loads(old_index.read_bytes())
                    io.require(all(old_doc[k]==v for k,v in index.items() if k!='banks'),
                               'Different original input for retained lane banks')
                    declared={v[0][0]:v for v in old_doc['banks']}
                for path in sorted((args.out/'material_banks').glob('span_*_tile_*.npz')):
                    name=path.relative_to(args.out).as_posix()
                    match=bank.BANK_NAME.fullmatch(name)
                    io.require(match and path.stat().st_size<bank.MAX_FILE,'Unexpected prior bank')
                    section=sections_by_start[int(match.group(1))]
                    owner=dict(execution=who,parent=q['parent'],section=section,schedule=identity['schedule'],
                               group_identity_sha256=identity['key'],input_valid=mask,runtime=index['runtime'],original_helper=bank.ENGINE)
                    data=path.read_bytes();reg=[name,len(data),tiles.sha(data)]
                    info,members,_=bank.read_bank(data,reg,owner)
                    row=[reg,info['covered'],section]
                    if name in declared:
                        io.require(declared.pop(name)==row,'Different committed earlier bank')
                    for i,tref in enumerate(info['members'],info['covered'][0]):
                        o,_=bank.verify_tile(members[tref[0]],identity['key'],identity['schedule'],mask,q['parent'],i)
                        io.require([o['chart'],o['side'],o['q'],o['weights']]==rows[i] and i not in sealed[section[0]],
                                   'Different or overlapping previous measured tile')
                        sealed[section[0]][i]=tref
                    bank_refs.append(row)
                io.require(not declared,'A previous committed bank is absent')
                publish()
                for number,(registered,p) in enumerate(sections):
                    lo,hi=registered['range']
                    now=time.monotonic()
                    since=stage.start if number==0 else now
                    if now>=limit or now>=since+60*POLICY['section_minutes']:
                        reasons.append([lo,lo,'time_before_next_span'])
                        break
                    def committed(row,interval,owner):
                        bank_refs.append([row,interval,registered['range']])
                        publish()
                    writer=bank.BankWriter(args.out,q['parent'],registered['range'],who,
                                           dict(begin=started,inputs=stage.start,section=since),committed,
                                           (limit,since+60*POLICY['section_minutes']),identity)
                    writer.sealed=sealed[lo]
                    try:
                        def before_tile():
                            guard()
                            current=time.monotonic()
                            if current>=min(writer.stop_after):
                                writer.reason='lane_time' if current>=writer.stop_after[0] else 'section_time'
                                raise tiles.ContributionsSaved()
                        call=tiles.group_with_contributions(fn,writer)
                        with table_scope(high.stream,milestones,lo):
                            call(high,points,x,key,anchor,folder,standard,before_tile,packed,unpack,sweep,tensor)
                    except tiles.ContributionsSaved:
                        pass
                    finally:
                        writer.flush()
                    done=lo+len(writer.index['files'])
                    reasons.append([lo,done,writer.reason])
                    if done<hi or time.monotonic()>=limit:
                        break
                raise tiles.ContributionsSaved()
            return many
        with tempfile.TemporaryDirectory(dir=args.grid_dir) as temp:
            working=Path(temp)
            delegated=SimpleNamespace(**dict(vars(args),out=working))
            with (patch.object(stage_code,'HERE',HERE),patch.object(stage_code,'contract',measure.contract),
                  patch.object(stage_code,'restore_inputs',measure.restore_inputs),patch.object(stage_code.base,'POLICY',delegate.POLICY),
                  patch.object(stage_code.base,'paired_with_stage',attach)):
                try:
                    stage_code.run(delegated)
                except tiles.ContributionsSaved:
                    pass
                else:
                    raise ValueError('Original pending material group was not reached')
        elapsed=time.monotonic()-started
        io.save(args.out/TERMINAL,dict(schema=SCHEMA,origin=origin,section_exits=reasons,
                elapsed_seconds=elapsed,preparation=milestones,index=[bank.INDEX,(args.out/bank.INDEX).stat().st_size,io.digest(args.out/bank.INDEX)],
                accepted_steps_added=0,mathematical_trial_decision=None))
        return 0
    with (patch.object(direct,'HERE',HERE),patch.object(direct,'signed_view',first_view),
          patch.object(measure,'run',physical)):
        return direct.run(a)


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
        io.save(args.out/STOP,dict(type=type(error).__name__,error=str(error),trace=traceback.format_exc()[-5000:]))
        raise
