"""Resume the ten directed addresses without repeating the preceding 54,640,659 good leaves."""
from pathlib import Path
import json
import os
import subprocess
import numpy as np
from attained_stress_window import main
from directed_remaining_rectangles import compile_remaining_rectangles

OUT='remaining_ten_physical_and_material_rectangles_of_the_new_uniform_metric_decrease.json'
RUN=48957222067
HASH='03cbcd5457f85856449f5e557e11f2d6062ecae57dd0d38aa52d06ed3e49e9a1'
def proof(meta,o):
    p=Path('previous')
    d=json.loads((p/'universal_fixed_initial_metric_after_the_harmonic_and_rolling_radius_world_stress_step.json').read_text())
    for key in ('source','zip','body','tolerance','initial_cap','old_directed_lower'):
        if d[key]!=meta[key]:raise ArithmeticError(('different world certificate',key))
    pending=(p/'ten_pending_physical_rectangles.txt').read_text().splitlines();old=np.loadtxt(p/'tile_counts_before_the_last_ten.txt',dtype=np.int64,ndmin=2)
    if not d['finished'] or d['left']!=10 or d['leaves']!=54640659 or len(pending)!=10 or len(set(pending))!=10 or old.shape!=(97*101,5) or set(map(tuple,old[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or tuple(old[:,2:].sum(axis=0))!=(d['visits'],d['leaves'],d['left']):raise ValueError('wrong physical material-time partition')
    Path('remaining-addresses.meta').write_text('\n'.join(pending)+'\n');compile_remaining_rectangles(len(pending))
    subprocess.run(['./resume_true_tensor',str(int(os.environ['BOUR_SCIENCE_START'])+290*60)],check=True)
    v=np.loadtxt(o/'resumed-tensor-rectangles.txt',dtype=np.int64,ndmin=2)
    if v.shape!=(10,4) or not np.array_equal(v[:,0],np.arange(10)):raise ValueError('lost a residual physical address')
    visits,leaves,left=map(int,v[:,1:].sum(axis=0))
    result=dict(finished=True,parent=RUN,zip=HASH,tolerance=d['tolerance'],body=meta['body'],source_world=meta['source'],old_directed_lower=meta['old_directed_lower'],old_positive_leaves=d['leaves'],visits=visits,leaves=leaves,left=left,complete=left==0,total_positive_leaves=leaves+d['leaves'],rigorous_sup_decrease=left==0 and 49/64<meta['old_directed_lower']-1)
    (o/OUT).write_text(json.dumps(result));print('ten final physical rectangles and comparison to the old global maximum',result,flush=True)
if __name__=='__main__':main(residual_job=proof)
