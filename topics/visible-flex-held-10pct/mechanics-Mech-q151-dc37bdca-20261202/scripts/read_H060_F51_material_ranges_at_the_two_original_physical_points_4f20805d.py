"""Read and verify the actual two-point H060 material inputs, original range and completed tiles."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import FunctionType, SimpleNamespace
from zipfile import ZipFile

import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
PHYSICAL=['scripts/measure_H060_F51_paired_ranges_in_the_original_stream_at_the_two_signed_points_4f20805d.py','ea60f4a743e90b30f16673f08ffc8139f5c6328949411966060b7f812f173318']
READER=['scripts/read_registered_H060_F51_paired_tile_ranges_from_the_complete_saved_request_4f20805d.py',
        'eb02402409d4d57a9db4eaa9f9c89a9e507023d38f274e40f021a0912c6dbc41']
worker=io.module(PHYSICAL)
base=io.module(READER)
ACTUAL,RESTORE=base.ACTUAL,base.RESTORE


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    with worker.signed_view(p['physical_plan']) as (registration,numerical):
        q=worker.binding(numerical)
        reference=registration['original_stream_reference']
        original=worker.original_stream(reference,q)
        actual=io.doc(numerical['continued']['readback'])
    call=FunctionType(base.run.__code__,dict(base.run.__globals__,HERE=HERE,PHYSICAL=PHYSICAL,worker=worker))
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as private:
        stage=Path(private)
        result=call(SimpleNamespace(**dict(vars(a),out=stage)))
        record=json.loads((stage/ACTUAL).read_bytes())
        continuation=json.loads((stage/RESTORE).read_bytes())
    with ZipFile(a.grid_dir/'actual_independent_H060_tiles.zip') as z:
        proof,proof_ref=base.previous.actual(z,worker.PROOF)
        manifest,_=base.previous.actual(z,worker.tiles.MANIFEST)
        refs=[actual['current']['source'],q['physical_inputs']['direction'],q['parent']['work'],
              q['physical_inputs']['current']]
        bodies=[base.previous.verified(z,row) for row in refs]
        _,points,owner,anchor,key=worker.inputs(q,actual,*bodies)
        point_ref=proof['points']
        io.require(point_ref[0]==worker.POINTS and anchor['source']==numerical['paired_tensor'] and
                   original['schedule']==manifest['schedule'] and manifest['group_identity_sha256']==
                   original['group_identity_sha256']==worker.tiles.sha(worker.tiles.encoded(key)),
                   'Different full-stream schedule or original paired identity')
        with np.load(BytesIO(base.previous.verified(z,point_ref)),allow_pickle=False) as bank:
            expected=dict(x1=points[0][0],d1=points[0][1],x2=points[1][0],d2=points[1][1])
            io.require(set(bank.files)==set(expected) and all(bank[k].dtype==a0.dtype and
                       bank[k].shape==a0.shape and worker.tiles.raw(bank[k])==worker.tiles.raw(a0)
                       for k,a0 in expected.items()),'Different material trial point payloads')
        expected=dict(schema=worker.ROUTE,plan=p['physical_plan'],full_frame_reference=reference,
                      numerical_registration=worker.delegate.original.base.NUMERICAL_PLAN,
                      geometry_constructor=worker.CAPTURE,stream_factory=worker.DRIVER,
                      paired_source=numerical['paired_response'],scalar_source=numerical['paired_kernel'],
                      tensor=numerical['paired_tensor'],state=refs[0],direction=refs[1],work=refs[2],current=refs[3],
                      points=point_ref,point_raw=owner['points'],owner=owner,
                      group_identity_sha256=manifest['group_identity_sha256'],schedule=manifest['schedule'])
        io.require(proof==expected,'Different direct stream input and source proof')
    extra=dict(source=proof_ref,actual=proof,fixed_545_field_source=actual['original_545_primary'],
               complete_original_schedule_verified=True,complete_trial_points_verified=True,
               reader_material_integrations=0)
    a.out.mkdir(parents=True,exist_ok=True)
    record['direct_stream_inputs']=extra
    io.save(a.out/ACTUAL,record)
    continuation['readback']=[ACTUAL,(a.out/ACTUAL).stat().st_size,io.digest(a.out/ACTUAL)]
    continuation['direct_stream_inputs']=extra
    io.save(a.out/RESTORE,continuation)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        io.save(args.out/base.previous.FAIL,dict(type=type(error).__name__,error=str(error),reader_material_integrations=0))
        raise
