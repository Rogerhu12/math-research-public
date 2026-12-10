"""Audit the first and second recovery epochs and each signed later physical parent.

The already accepted history, same-point calls, forces, coordinates, original
paired work and Armijo checks all come from the registered readers.
"""
import argparse
import inspect
from pathlib import Path

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io
import read_H080_neighbours_after_the_registered_second_parent_replay_4f20805d as earlier

HERE=Path(__file__).resolve()
PHYSICAL=["scripts/contact_H080_neighbours_resume_the_specific_registered_later_trial_group_4f20805d.py","3aab25a1a6229a9828e6761230c438b3c433ea130c4cbbb274e04c21bcb0da2e"]
READER=["scripts/read_H080_neighbours_after_the_registered_second_parent_replay_4f20805d.py","42c8d85d21cba8d4e787b2556a054c2b2f71af3c4ca64bcea1ed9789cfb08fbb"]
ORIGINAL=earlier.ORIGINAL
PREVIOUS_READER=earlier.PREVIOUS_READER
previous_reader=earlier.previous_reader


def audit_later(b,p,report,original,worker):
    io.require(io.module(READER) is earlier,'Different registered parent audit')
    base,keys=worker.contract(p)
    second=worker.second
    first_plan=io.doc(io.doc(base[second.EXTRA])['failed_request'])
    report['same_point_recovery']=previous_reader.audit(b,first_plan,report,original,second.previous)
    report['accepted_parent_recovery']=earlier.audit_second(b,base,report,original,second)
    records=[]
    for key in keys:
        spec,prior,pending=worker.binding(p,key)
        idx=spec['index']
        state=prior['current']['source']
        saved=b.npz(state[0])
        io.require(b.read[state[0]]==state,'Changed registered physical state')
        name='search/directions/%d.npz'%idx
        b.npz(name)
        c=worker.context(p,key,saved,b.read[name])
        # All prior scalar, array, owner and material checks remain. The new
        # anchors are registered time limits, not failed state comparisons.
        fn=worker.adapted(earlier.audit_second,[
            ("'search/directions/2.npz'","DIRECTION_PATH",4),
            ("'search/step_0002/'","STEP_PATH",2),
            ('spec=io.doc(p[worker.EXTRA])','spec=worker.spec',2),
            ("'H080_second_parent_replay'","PAGE_NAME",1),
            ("source_stop=spec['failed_stop'],source_manifest=spec['failed_manifest']",
             "source_stop=prior['stop']['type'],source_readback=spec['source']['readback']",1)],
            DIRECTION_PATH=name,STEP_PATH='search/step_%04d/'%idx,
            PAGE_NAME='H080_later_parent_%04d'%idx,PHYSICAL=PHYSICAL)
        audit=fn(b,p,report,original,c)
        records.append(dict(index=idx,registration=p[key],available=audit['available'],
                       original_state=state,work=pending['member'],records=audit['records'],
                       qualified_replays=audit['qualified_replays'],original_decisions_retained=True))
    report['later_registered_parents']=records


def run(a):
    q=io.doc([a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256])
    p=io.doc(q['physical_plan'])
    io.FIXED={r['path']:r for r in p['fixed_sources']}
    io.CACHE=a.grid_dir/'fixed_source'
    io.require(p['entry']==PHYSICAL,'Different registered-parent physical producer')
    io.require(io.module(PREVIOUS_READER) is previous_reader, 'Different original first-parent reader')
    worker=io.module(PHYSICAL)
    original=io.module(ORIGINAL)
    source=inspect.getsource(original.run)
    anchor="            report['archive_read_complete']=True"
    io.require(source.count(anchor)==1,'Different original readback completion boundary')
    def replay_audits(b,p,report):
        audit_later(b,p,report,original,worker)
    replacement="            replay_audits(b,p,report)\n"+anchor
    scope=dict(original.run.__globals__,HERE=HERE,replay_audits=replay_audits)
    io.OUTPUT_FOR_REPLAY=a.out
    try:
        exec(compile(source.replace(anchor,replacement),str(HERE)+'::original_coordinate_readback','exec'),scope)
        return scope['run'](a)
    except Exception:
        target=a.out/original.RESTORE
        if target.exists():
            target.unlink()
        raise
    finally:
        del io.OUTPUT_FOR_REPLAY


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plan',type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    a.out.mkdir(parents=True,exist_ok=True)
    run(a)
