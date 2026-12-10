"""Evaluate registered H060 pending tiles at the two original physical endpoints."""
import argparse
from contextlib import contextmanager
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
from types import FunctionType
from unittest.mock import patch

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
COMPACT = ['scripts/measure_registered_H060_F51_paired_tile_ranges_from_the_complete_saved_request_4f20805d.py',
           '667032551010a10dc5cb69131047d6dc81248d084694c20bbde4c50bbe7ab37e']
compact = io.module(COMPACT)
original_expand = compact.expand
measure, tiles, delegate = compact.measure, compact.tiles, compact.delegate
BASE_REQUEST, SCHEMA = compact.BASE_REQUEST, compact.SCHEMA
mark, ORIGIN, REPORT, FOLD, STOP = measure.mark, measure.ORIGIN, measure.REPORT, measure.FOLD, measure.STOP
COMPACT_PROOF = compact.COMPACT_PROOF
PROOF = 'H060_original_stream_and_two_signed_physical_points.json'
POINTS = 'H060_actual_two_trial_points.npz'
ROUTE = 'q151-H060-independent-original-stream-at-registered-points-v1'
CAPTURE = ['scripts/measure_H060_F51_embedded_4197_forces_with_the_signed_material_cursor_4f20805d.py',
           'e0be361829ce30d2fc7809c41f1511444933bba6c19c987e9a7c09986cf5f52e']
DRIVER = ['scripts/contact_H060_fixed_free80_correct_the_F51_field_from_the_verified_common_G5_parent_4f20805d.py',
          '1b738e8e733c2d1d87adc8f6a0a045e7c567a93467c9c9a33de097c9e50981b7']
SCHEDULE_READER = ['scripts/read_H060_F51_independent_paired_tiles_and_original_ordered_pending_work_4f20805d.py',
                   '562ad49c9dc576e860c53f943372b1466330df1e7918996453dfe2168480f990']


def expand(ref):
    read = io.doc
    actual = read(ref)
    registration = dict(actual)
    compare = registration.pop('original_stream_reference')
    io.require(isinstance(compare, dict) and set(compare) == {'readback','manifest'},
               'Missing reference from the original physical stream')
    for pair in compare.values():
        io.require(isinstance(pair,list) and len(pair)==2 and io.signed(pair).is_file(),
                   'Invalid original stream evidence')
    def compact_view(pair):
        return registration if pair == ref else read(pair)
    fn = FunctionType(original_expand.__code__,dict(original_expand.__globals__,HERE=HERE))
    with patch.object(io,'doc',compact_view):
        _, numerical = fn(ref)
    return actual, numerical


@contextmanager
def signed_view(ref):
    with (patch.object(compact,'expand',expand),patch.object(compact,'HERE',HERE)):
        with compact.signed_view(ref) as result:
            yield result


def binding(p):
    return measure.binding(p)


def original_stream(reference, q):
    receipt = io.doc(reference['readback'])
    manifest = io.doc(reference['manifest'])
    evidence = receipt['producer_manifest']
    io.require(receipt['archive_read_complete'] and receipt['physical_plan']==BASE_REQUEST and
               io.doc(receipt['reader'])['entry']==SCHEDULE_READER and
               evidence==[tiles.MANIFEST,io.signed(reference['manifest']).stat().st_size,reference['manifest'][1]]
               and receipt['parent']==q['parent'] and receipt['physical_inputs']==q['physical_inputs']
               and receipt['measured_range'][0]==151 and receipt['measured_range'][1]>151 and
               manifest['parent']==q['parent'] and manifest['producer_source_sha256']==measure.TILES[1]
               and manifest['execution']['request']==BASE_REQUEST and manifest['first']==151 and
               manifest['schedule']['count']==4436 and manifest['schedule']['size']==4227,
               'Different original controlled-stream observation')
    return manifest


def checked_data(root, ref):
    tiles.check_ref(ref)
    path=root/io.safe(ref[0])
    io.require(path.stat().st_size==ref[1] and io.digest(path)==ref[2],'Different physical input '+ref[0])
    return path.read_bytes()


def inputs(q, actual, state_bytes, direction_bytes, work_bytes, pointer_bytes):
    import numpy as np
    state_ref = actual['current']['source']
    pairs = ((state_ref,state_bytes),(q['physical_inputs']['direction'],direction_bytes),
             (q['parent']['work'],work_bytes),(q['physical_inputs']['current'],pointer_bytes))
    for ref,data in pairs:
        io.require(len(data)==ref[1] and sha256(data).hexdigest()==ref[2],'Different signed physical bytes '+ref[0])
    ptr=json.loads(pointer_bytes)
    with np.load(BytesIO(state_bytes),allow_pickle=False) as f:
        x,d,gs=(f[key].copy() for key in ('x','d','gs'))
        state=json.loads(f['metadata'].item())
    with np.load(BytesIO(direction_bytes),allow_pickle=False) as f:
        io.require(set(f.files)=={'delta','displacement','metadata'},'Different recorded physical direction')
        model=json.loads(f['metadata'].item())
        delta,displacement=f['delta'].copy(),f['displacement'].copy()
    with np.load(BytesIO(work_bytes),allow_pickle=False) as f:
        work=json.loads(f['metadata'].item())
        io.require(set(f.files)=={'metadata',*work['payload']} and
                   work['payload']=={k:tiles.raw(f[k]) for k in work['payload']},
                   'Different complete ordered material partial')
    raw=tiles.raw
    owner,anchor=work['identity']['group'],work['identity']['paired']
    obs=actual['current']['actual']
    io.require(ptr['index']==owner['index']==model['owner']['index']==0 and
               ptr['sha256']==state_ref[2]==model['owner']['state']==owner['parent'] and
               'search/'+ptr['member']==state_ref[0] and ptr['bytes']==state_ref[1] and
               ptr['parent']==state['parent'] is None and state['index']==ptr['index'] and
               state['x']==raw(x) and state['d']==raw(d) and
               actual['current']['x']==raw(x)==obs['x_sha256'] and
               actual['current']['d']==raw(d)==obs['d_sha256'] and
               state['gs']==actual['current']['shell_gradient']==raw(gs) and
               obs['operator_identity']==model['owner']['operator']==owner['operator'] and
               obs['physical_total']==model['owner']['physical'] and obs['travel_total']==model['owner']['fingers'] and
               state['observed']['physical_total']==obs['physical_total'] and
               work['done']==q['parent']['done']==151 and work['identity']['schedule_length']==4436 and
               owner['direction']==model['delta']==raw(delta) and model['physical_displacement']==raw(displacement) and
               x.shape==gs.shape==displacement.shape==(4227,) and delta.shape==(4221,) and
               d.shape==(2,) and not np.any(d) and owner['alphas']==[1.,.5] and
               anchor==dict(parent=ptr['sha256'],parent_x=raw(x),parent_d=raw(d),
                            source=anchor['source'],operator=owner['operator'],group=owner),
               'Different physical point, accepted source, group, operator or direction')
    points=[(x+alpha*displacement,d.copy()) for alpha in owner['alphas']]
    io.require([[raw(xx),raw(dd)] for xx,dd in points]==owner['points']==
               [[v,raw(d)] for v in work['identity']['state_sha256']],
               'The measured physical displacement does not reproduce both original trial points')
    return x,points,owner,anchor,work['identity']


def short_entry(original):
    # Preserve the registered full-source freezer and originals() call inside the original try/finally.
    io.require(io.digest(Path(original.__file__).resolve())==delegate.original.base.DELEGATE[1],
               'Different original F51 numerical entry')
    text=inspect.getsource(original.run)
    match='source.originals(\n                p,paths,a,prior,stage,driver)'
    text=compact.changed(text,match,match.replace('p,paths','stage_frame_registration,paths'))
    first='            ctrl,oracle,frame=source.physical_frame('
    last='        finally:\n            sys.path.remove(str(frozen))'
    io.require(text.count(first)==text.count(last)==1,'Different original physical frame/stream lifetime')
    before,tail=text.split(first)
    removed,after=tail.split(last)
    build='            make=driver.stream_factory(reg,foot,a.grid_dir,guard,2)'
    io.require(removed.count(build)==1 and removed.count('ptr,point,observed=search(')==1 and
               removed.count('result=verification(')==1,'Different original controlled-stream location')
    text=before+build+'\n            return search(a,p,primary,initial,reg,foot,make,guard)\n'+last+after
    local={}
    exec(compile(text,str(HERE)+'::original_input_recovery', 'exec'),original.run.__globals__,local)
    return local['run']


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    with signed_view(ref) as (registration,numerical):
        original=io.module(delegate.original.base.DELEGATE)
        prior=io.module(numerical['original_worker'])
        core=prior.module(prior.CORE)
        FunctionType(core.profile.__code__,dict(core.profile.__globals__,HERE=HERE))()
        q=measure.binding(numerical)
        reference=registration['original_stream_reference']
        manifest=original_stream(reference,q)
        actual=io.doc(numerical['continued']['readback'])
        def at_points(args,p,primary,initial,reg,foot,make,guard):
            import numpy as np
            io.require(p==numerical and p['original_worker']==CAPTURE and prior.DRIVER==DRIVER and
                       Path(prior.module(DRIVER).stream_factory.__globals__['__file__']).resolve()==io.signed(DRIVER).resolve(),
                       'Different registered physical geometry or stream factory')
            refs=[actual['current']['source'],q['physical_inputs']['direction'],q['parent']['work'],
                  q['physical_inputs']['current']]
            bodies=[checked_data(args.out,r) for r in refs]
            x,points,key,anchor,identity=inputs(q,actual,*bodies)
            io.require(anchor['source']==p['paired_tensor'] and
                       all(tiles.raw(v)==h for v,h in zip(initial[:3],
                           [actual['current']['x'],actual['current']['d'],actual['current']['shell_gradient']],strict=True))
                       and reg['bulk'].size==4155 and reg['x'].shape==(4227,),
                       'Different measured 545 field or F51 material columns')
            high=make(5,8192,32,0.)
            schedule=tiles.schedule_stamp(high.stream)
            io.require(schedule==manifest['schedule'] and high.stream.old is reg['bulk'] and
                       high.stream.foot is foot and identity['source']==high.stream.rule and
                       tiles.sha(tiles.encoded(identity))==manifest['group_identity_sha256'],
                       'Different measured material grid, order or paired checkpoint identity')
            a.out.mkdir(parents=True,exist_ok=True)
            io.write(a.out/io.safe(refs[0][0]),bodies[0])
            with BytesIO() as buf:
                np.savez_compressed(buf,x1=points[0][0],d1=points[0][1],x2=points[1][0],d2=points[1][1])
                body=buf.getvalue()
            io.write(a.out/POINTS,body)
            io.save(a.out/PROOF,dict(schema=ROUTE,plan=ref,full_frame_reference=reference,
                    numerical_registration=delegate.original.base.NUMERICAL_PLAN,geometry_constructor=CAPTURE,
                    stream_factory=DRIVER,paired_source=p['paired_response'],scalar_source=p['paired_kernel'],
                    tensor=p['paired_tensor'],state=refs[0],direction=refs[1],work=refs[2],current=refs[3],
                    points=[POINTS,len(body),sha256(body).hexdigest()],point_raw=key['points'],
                    owner=key,group_identity_sha256=manifest['group_identity_sha256'],schedule=schedule))
            paired=io.module(p['paired_response'])
            tensor,_,_=paired.components(p['paired_tensor'])
            packed,unpack,sweep=io.module(p['paired_kernel']).numerical_support()
            group=(args.out/io.safe(q['parent']['work'][0])).parent
            # The stage-controlled wrapper has already installed the signed paired_group here.
            return paired.paired_group(high,points,x,key,anchor,group,group/'tiles.npz',guard,packed,unpack,sweep,tensor)
        a.out.mkdir(parents=True,exist_ok=True)
        io.save(a.out/COMPACT_PROOF,dict(schema=SCHEMA,actual_plan=ref,actual_entry=registration['entry'],
                fixed_complete_base=BASE_REQUEST,effective_numerical_request=registration['effective_numerical_request'],
                requested_range=registration['range'],soft_minutes=registration['soft_minutes']))
        with (patch.object(delegate.original.base,'staged_entry',short_entry),patch.object(original,'search',at_points)):
            return measure.run(a)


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
