"""Check two complete endpoint inequalities against the retained 30-change archive."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import time
import zipfile
from r938_outward_rolling_shape_values_at_the_attained_two_endpoint_pairs import point_pair_data

def main():
    arg=argparse.ArgumentParser()
    for field in ('request','archive','out'):arg.add_argument(field,type=Path)
    a=arg.parse_args();cfg=json.loads(a.request.read_bytes());cp=cfg['parent']
    data=a.archive.read_bytes()
    if len(data)!=cp['bytes'] or hashlib.sha256(data).hexdigest()!=cp['sha256']:
        raise ValueError('wrong official 30-change archive')
    with zipfile.ZipFile(a.archive) as z:
        names=[s for s in z.namelist() if Path(s).name=='state.json']
        if len(names)!=1:raise ValueError('ambiguous archived shape state')
        donor=json.loads(z.read(names[0]))
    q=donor['node_coefficients'];digest=hashlib.sha256()
    for slice_ in q:
        for row in slice_:digest.update(struct.pack('<3d',*row))
    if not (digest.hexdigest()==cp['q']==donor['coefficient_sha256'] and donor['identity']==cp['identity'] and
            donor['working_retained']==cp['accepted'] and donor['total_exclusive_ns']==cp['exclusive_ns'] and
            donor['material_clock_strength']==.5 and donor['spatial_section_amplitude']==0. and
            len(q)==17 and donor['time_nodes']==cfg['time_nodes'] and donor['local_cartesian_radius']==.063):
        raise ValueError('wrong coefficient array, scalar basis, inherited cost or endpoint time')
    a.out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns()
    try:
        result=point_pair_data(donor,cfg['spine_subintervals'])
    except Exception as exc:
        cost=time.perf_counter_ns()-tick
        row=dict(identity=cfg['identity'],coefficient_sha256=digest.hexdigest(),exclusive_ns=cost,error=repr(exc))
        (a.out/'failure.json').write_text(json.dumps(row,indent=2)+'\n')
        print('R938_ROLLING_OUTWARD_FAILURE',json.dumps(row),flush=True)
        raise
    cost=time.perf_counter_ns()-tick
    row=dict(identity=cfg['identity'],source_run=cp['run'],coefficient_sha256=digest.hexdigest(),
        numerical_model=cfg['model'],exclusive_ns=cost,**result)
    (a.out/'summary.json').write_text(json.dumps(row,allow_nan=False,indent=2)+'\n')
    print('R938_ROLLING_OUTWARD_ENDPOINTS',json.dumps(row,allow_nan=False),flush=True)
if __name__=='__main__':main()
