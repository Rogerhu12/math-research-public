"""Refine the 11322 original focal addresses returned by the two changed slabs of the third torus."""
import hashlib
import inspect
import io
import json
from pathlib import Path
import zipfile

import numpy as np
import actual_remaining_successive_cells as cells

ID=48728626601
ZIP='ae5a0ff1f0c28e4f36d76691b4d3394e99a51d9fff19a8beeef66f51bfd21061'
WORLD='2d663fd9090eebb530d104d13f718058814d65baf8b46f5d62126d9fa9644af5'
OUT='the_refined_two_early_slabs_of_the_third_globally_selected_torus_graph.json'


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    control=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if control['run']!=ID or control['sha256']!=ZIP:raise ArithmeticError('unexpected geometric parent')
    nr=[(int(f.stem.split('-')[-1]),f) for f in Path('..').glob('saved-*.zip')]
    arc=max(nr,default=(0,Path('..')/'saved.zip'))[1]
    with arc.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=ZIP:raise ArithmeticError('different focal address archive')
    with zipfile.ZipFile(arc) as z:
        files={Path(n).name:n for n in z.namelist()}
        r=json.loads(z.read(files['the_exact_changed_slabs_and_marked_energies_of_the_third_selected_integer_torus_and_its_unchanged_complement.json']))
        addresses=np.loadtxt(io.BytesIO(z.read(files['remaining-full-step-focal.txt'])),ndmin=2,dtype=np.int64)
        if z.read(files['remaining-full-step-doubly-normal.txt']).strip():raise ArithmeticError('different separated remainder')
        name='third_graph_0_1_slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz'
        with np.load(io.BytesIO(z.read(files[name]))) as f:counts=f['counts'].copy()
        if (r['world']!=WORLD or r['full_indices']!=[0,1] or r['changed_knots']!=[1] or
            r['focal_remaining']!=11322 or r['remote_remaining']!=0 or addresses.shape!=(11322,4)
            or not np.array_equal(np.bincount(addresses[:,0],minlength=2),counts[:,5])):
            raise ArithmeticError('the actual early cell counts differ')
        with np.load(io.BytesIO(z.read(files['complete_integer_world_clock_and_rational_pole_map_of_the_third_globally_selected_torus.npz']))) as a:
            K=a['integer_world'].copy();ts=a['clock'].copy();maps=dict(centers=a['pole_centers'].copy(),
                knots=a['pole_knots'].copy(),denominator=int(a['pole_denominator']))
    digest=hashlib.sha256(K.astype('<i8').tobytes()).hexdigest()
    if digest!=WORLD:raise ArithmeticError('different saved world')
    src=inspect.getsource(cells.main)
    src=src.replace("Path('..')/'saved.zip'","VERIFIED_ARCHIVE")
    src=src.replace("paths['slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz']","paths[AREA_CELLS]")
    lo=src.index('    check=json.loads(');hi=src.index("    tr=proof['diameter_tree']",lo)
    src=src[:lo]+src[hi:]
    env={**cells.__dict__,'actual_selected':lambda:(K,ts,maps,r['endpoint']),'VERIFIED_ARCHIVE':arc,'AREA_CELLS':name}
    def record(directory,filename,data):
        data.update(physical_world=WORLD,old_certified_untouched_slabs=330)
        if 'remaining_focal' in data:
            data['all_time_thickness_proved']=data['remaining_focal']==0 and data['remaining_pairs']==0
            filename=OUT
        cells.report(directory,filename,data)
    env['report']=record
    exec(compile(src,'three-dimensional-focal-ancestry-of-the-third-physical-torus','exec'),env)
    env['main']()


if __name__=='__main__':main()
