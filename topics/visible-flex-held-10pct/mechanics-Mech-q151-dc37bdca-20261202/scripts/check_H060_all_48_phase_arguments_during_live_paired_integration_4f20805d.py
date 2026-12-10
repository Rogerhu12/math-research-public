"""Use the registered 8192 call guard with room for all phase and side keys."""
from contextlib import contextmanager
import inspect
import json
from pathlib import Path
import verify_H060_8192_angle_shoulder_batches_in_each_physical_stream_4f20805d as original

BASE=Path(__file__).resolve().parents[1]
CHECK=["scripts/verify_H060_8192_angle_shoulder_batches_in_each_physical_stream_4f20805d.py","7c503ead8ee561223a18bf2a76c7bf201c2827ec56e8964c4aec95b4436dc784"]
SCRIPT=["scripts/compare_H060_8192_48_angles_in_the_material_frame_4f20805d.py","9e1188713f71f0efbbeb75d03c54b34342a2ad75ca7bde37f4fdad68597bb1e5"]
PLAN=["parameters/compare_H060_8192_48_angles_in_the_material_frame_4f20805d.json","f3fdaa4d901893f85895c362f8fb4eee5a525d6b2a5aef5a350d2204b39e70c2"]
MEASURED=["results/runs/48583157840/extension-1-compare-H060-8192-geometry-on-all-48-phase-arguments/output/actual_H060_8192_all_48_angular_arguments.json","b54195bd97cc286c74eb01dca71015358232cf56d6f4f31b374dcc7518b2c025"]
need=original.check


def verify():
    need(original.source(CHECK)==Path(original.__file__).resolve(),'Different original live geometry check')
    original.source(SCRIPT)
    p=json.loads(original.source(PLAN).read_bytes())
    study=json.loads(original.source(MEASURED).read_bytes())
    need(p['entry']==SCRIPT and p['degrees']==[i*3.75 for i in range(48)] and p['angular']==[8192]
         and study['entry']==SCRIPT and study['request']==PLAN and study['complete'] and
         study['all_sampled_bytes_equal'] and len(study['checks'])==10 and
         all(x['angles']==48 and x['n']==8192 and not x['mismatches'] and x['bitwise'] and
             len(x['raw_sha256_of_ordered_binary_digests'])==3 and
             len(set(x['raw_sha256_of_ordered_binary_digests']))==1 for x in study['checks']),
         'Different or incomplete comparison on the phase grid')
    # Change the number of admitted keys only; no arithmetic, sample frequency
    # or first-two-call checks change. The angular table still has its 192 MiB cap.
    source=inspect.getsource(original.verified_geometry)
    before,after='len(live)>=24:', 'len(live)>=768:'
    need(source.count(before)==1 and after not in source,'Changed region guard')
    scope=dict(original.verified_geometry.__wrapped__.__globals__)
    exec(compile(source.replace(before,after),str(__file__)+'::additional_slots','exec'),scope)
    return scope['verified_geometry']


@contextmanager
def verified_geometry(stream):
    with verify()(stream) as report:
        yield report
