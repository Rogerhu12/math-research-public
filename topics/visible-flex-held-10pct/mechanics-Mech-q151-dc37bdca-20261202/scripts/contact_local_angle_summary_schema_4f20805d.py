"""Exercise the exact refined-path summary and comparison expressions on archived L2 rows."""
import argparse
import ast
import gzip
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np


def sha(x):
    return hashlib.sha256(x).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--archive',type=Path,required=True)
    p.add_argument('--driver',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    tree=ast.parse(a.driver.read_bytes())
    call=next(n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)
              and isinstance(n.func.value,ast.Name) and n.func.value.id=='summary' and n.func.attr=='append')
    summarize=compile(ast.Expression(call.args[0]),str(a.driver),'eval')
    loop=next(n for n in ast.walk(tree) if isinstance(n,ast.For) and isinstance(n.target,ast.Name) and n.target.id=='k'
              and isinstance(n.iter,ast.Tuple) and any(isinstance(o,ast.Constant) and o.value=='C_over_C0' for o in n.iter.elts))
    compare=compile(ast.Module(body=[loop],type_ignores=[]),str(a.driver),'exec')
    with ZipFile(a.archive) as archive:
        blobs={k:archive.read(k) for k in ('cycle.json','states.npz','readback.json.gz')}
    cycle=json.loads(blobs['cycle.json'])
    read=json.loads(gzip.decompress(blobs['readback.json.gz']))
    assert read['state_archive_sha256']==sha(blobs['states.npz'])
    with np.load(io.BytesIO(blobs['states.npz']),allow_pickle=False) as fields:
        x=fields['x']
    records=[]
    for rec in read['records']:
        if rec['group']!='loaded':
            continue
        i=rec['index']
        # x_sha256 is produced by the new worker on every solved row.
        row=dict(cycle['states'][i],x_sha256=sha(np.ascontiguousarray(x[i]).tobytes()))
        assert rec['coefficient_raw_sha256']==row['x_sha256']
        records.append(eval(summarize,{},dict(step=2.5,direction=row['direction'],row=row,cycle=cycle,rec=rec)))
    assert len(records)==145
    changes={}
    exec(compare,{},dict(row=records[6],right=records[138],changes=changes))
    zero={}
    exec(compare,{},dict(row=records[0],right=records[0],changes=zero))
    assert all(v['relative_to_fine'] is None for v in zero.values() if v['fine_zero'])
    assert set(changes)=={'torque_Nm','potential_J','C_over_C0','projected_amplitude_ratio','membrane_J','bending_J',
                          'surface_abs','plus_finger_N','minus_finger_N'}
    result=dict(schema='q151-refined-angle-parent-schema-execution-v1',script_sha256=sha(Path(__file__).read_bytes()),
        driver_sha256=sha(a.driver.read_bytes()),archive_sha256=sha(a.archive.read_bytes()),member_sha256={k:sha(v) for k,v in blobs.items()},
        source_run='46979218720',source_commit='394640d9d1a79e4ce556fc6dba7dcfa969b0e94e',archive_id=15670344876,
        stage='complete',original_loaded_rows_executed_with_actual_summary_expression=len(records),
        loaded_ids=[5,6,7,137,138,139],samples=[records[i] for i in (5,6,7,137,138,139)],
        comparison_expression_executed_for_archived_rows=[6,138],
        comparison_field_names=list(changes),fine_zero_tested_keys=[k for k,v in zero.items() if v['fine_zero']],
        zero_fine_denominators_are_null=True,states_optimized=0,
        caveat='The archived rows are schema fixtures. The step_deg placeholder is for schema execution and does not relabel the native 5-degree path.')
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
