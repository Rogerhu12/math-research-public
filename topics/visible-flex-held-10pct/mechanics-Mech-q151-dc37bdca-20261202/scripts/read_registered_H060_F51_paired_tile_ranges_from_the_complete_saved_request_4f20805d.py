"""Read the actual compact H060 range job and verify its complete effective numerical registration."""
import argparse
import json
from pathlib import Path
from types import FunctionType
from zipfile import ZipFile

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
PHYSICAL=['scripts/measure_registered_H060_F51_paired_tile_ranges_from_the_complete_saved_request_4f20805d.py','667032551010a10dc5cb69131047d6dc81248d084694c20bbde4c50bbe7ab37e']
READER=['scripts/read_H060_F51_independent_paired_tiles_and_original_ordered_pending_work_4f20805d.py','562ad49c9dc576e860c53f943372b1466330df1e7918996453dfe2168480f990']
worker=io.module(PHYSICAL)
previous=io.module(READER)
ACTUAL=previous.ACTUAL
RESTORE=previous.RESTORE


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    with worker.signed_view(p['physical_plan']) as (r,numerical):
        scope=dict(previous.run.__globals__,HERE=HERE,WORKER=PHYSICAL,worker=worker)
        result=FunctionType(previous.run.__code__,scope)(a)
    with ZipFile(a.grid_dir/'actual_independent_H060_tiles.zip') as z:
        proof,source=previous.actual(z,worker.COMPACT_PROOF)
    expected=dict(schema=worker.SCHEMA,actual_plan=p['physical_plan'],actual_entry=PHYSICAL,
            fixed_complete_base=worker.BASE_REQUEST,effective_numerical_request=r['effective_numerical_request'],
            requested_range=r['range'],soft_minutes=r['soft_minutes'])
    io.require(proof==expected,'Different full effective request or actual compact execution')
    doc=json.loads((a.out/ACTUAL).read_bytes())
    restore=json.loads((a.out/RESTORE).read_bytes())
    doc['compact_request']=dict(source=source,proof=proof)
    io.save(a.out/ACTUAL,doc)
    restore['readback']=[ACTUAL,(a.out/ACTUAL).stat().st_size,io.digest(a.out/ACTUAL)]
    restore['compact_request']=doc['compact_request']
    io.save(a.out/RESTORE,restore)
    return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        io.save(args.out/previous.FAIL,dict(type=type(error).__name__,error=str(error),reader_material_integrations=0))
        raise
