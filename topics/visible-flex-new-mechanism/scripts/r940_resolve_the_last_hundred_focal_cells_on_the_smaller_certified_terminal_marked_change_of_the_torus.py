"""Refine only the one hundred unresolved focal ancestors on the smaller terminal marked-period response."""
import hashlib
import inspect
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from flint import arb

import actual_remaining_successive_cells as cells

ID=48730674208
ZIP='05d3d1a86743e7f5f53d3bd470a34e40259130d3d79a16d6468775384c76cd00'
WORLD='65708479617ff6c984d21fdc041ac69a683afcfe4ba48261c24e0213f0751890'
OUT='continuous_proof_of_the_small_terminal_marked_response_at_the_final_hundred_focal_ancestors.json'


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    manifest=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if manifest['run']!=ID or manifest['sha256']!=ZIP:raise ArithmeticError('different late geometry parent')
    files=[(int(x.stem.split('-')[-1]),x) for x in Path('..').glob('saved-*.zip')]
    arc=max(files,default=(0,Path('..')/'saved.zip'))[1]
    with arc.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=ZIP:raise ArithmeticError('different late address archive')
    with zipfile.ZipFile(arc) as z:
        member={Path(s).name:s for s in z.namelist()}
        rec=json.loads(z.read(member['continuous_geometry_and_directed_markers_for_two_actual_changed_torus_endings.json']))
        arcname='ending_3_'
        previous=rec['trials']['3']
        old=np.loadtxt(io.BytesIO(z.read(member[arcname+'remaining-full-step-focal.txt'])),ndmin=2,dtype=np.int64)
        if (previous['raw_world']!=WORLD or previous['focal_remaining']!=100 or previous['pair_remaining'] or
            previous['focal_local_slabs']!=[1] or old.shape!=(100,4) or
            z.read(member[arcname+'remaining-full-step-doubly-normal.txt']).strip()):
            raise ArithmeticError('different actual endpoint or its unfinished focal cells')
        with np.load(p/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz') as v:
            K=v['integer_world'].copy();ts=v['clock'].copy()
            maps=dict(knots=v['pole_knots'].copy(),centers=v['pole_centers'].copy(),denominator=int(v['pole_denominator']))
        with np.load(io.BytesIO(z.read(member['terminal_integer_nets_and_marked_matrices_for_the_two_actual_torus_endings.npz']))) as v:
            end=v['ending_3']
            if not np.array_equal(end[0],K[327]) or end.shape!=K[327:].shape:raise ArithmeticError('terminal seam')
            K[327:]=end
        with np.load(io.BytesIO(z.read(member[arcname+'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz']))) as v:
            bank={'raw_cap':v['raw_cap'].copy()}
            for field in ('area','counts','lower','upper','b_boxes','wmin'):
                data=v[field];fill=np.zeros((len(ts)-1,*data.shape[1:]),dtype=data.dtype);fill[327:332]=data
                bank[field]=fill
            bank['counts'][:,0]=np.arange(len(ts)-1)
    old[:,0]+=327;ph=np.unique(old[:,0])
    if (list(ph)!=[328] or
        not np.array_equal(np.bincount(old[:,0],minlength=len(ts)-1),bank['counts'][:,5]) or
        hashlib.sha256(K.astype('<i8').tobytes()).hexdigest()!=WORLD):raise ArithmeticError('global clock or original addresses')
    with np.load(p/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz') as v:
        P=v['integer_world'];same=np.array_equal(P[0],K[0]) and np.array_equal(v['pole_centers'][0],maps['centers'][0])
        oldsha=hashlib.sha256(P.astype('<i8').tobytes()).hexdigest()
    if not same or oldsha!='6066425ec406d16f26eb038b8a27889c66fe72b4a1eb0ea14915014b55f04ec4':raise ArithmeticError('initial diameter donor')
    ep=json.loads((p/'a_physical_change_at_the_separated_marked_class_of_the_original_second_torus_spline.json').read_text())['unchanged_endpoint_proof']
    initial=json.loads((p/'prior_true_initial_cage_for_the_second_torus.json').read_text())
    if not arb(initial['raw_cap'])<=arb(ep['raw_diameter']):raise ArithmeticError('different true initial diameter')
    src=inspect.getsource(cells.main)
    i=src.index('    with zipfile.ZipFile(');j=src.index('    ph=np.unique(old[:,0])',i)
    src=src[:i]+'    old,bank=ADDRESSES,BANK\n'+src[j:]
    i=src.index('    check=json.loads(');j=src.index("    tr=proof['diameter_tree']",i)
    src=src[:i]+src[j:]
    i=src.index("    b=I(maps['centers'][0]");j=src.index("    np.savetxt('subset-areas.txt'",i)
    src=src[:i]+"""    cap=INITIAL_CAP;cages='identical directed initial face and pole';ratios=np.empty(0)
    rigorous=dict(proof,raw_diameter=str(cap))
    params=refine_area(K,ts,maps,rigorous,[int(j) for j in ph],o)
"""+src[j:]
    def report(directory,name,r):
        r.update(physical_world=WORLD,phase_indices=ph.tolist(),original_gauge=ep['initial_physical_diameter'],marked_0_terminal=previous['marked_0_terminal'],endpoint=previous['ending'],previous_focal_ancestors=100)
        if 'points' in r:
            witnesses=[x for x in r['points'] if arb(x['radius_ratio_lower'])>1]
            if witnesses:cells.report(directory,OUT,dict(physical_world=WORLD,certified_focal_violation=witnesses,
                all_time_thickness_proved=False,focal_remaining=100,pair_remaining=0))
        if 'remaining_focal' in r:
            r.update(all_time_thickness_proved=r['remaining_focal']==0 and r['remaining_pairs']==0,
                focal_remaining=r['remaining_focal'],pair_remaining=r['remaining_pairs'])
            name=OUT
        cells.report(directory,name,r)
    env={**cells.__dict__,'actual_selected':lambda:(K,ts,maps,ep),'ADDRESSES':old,'BANK':bank,
         'INITIAL_CAP':arb(initial['raw_cap']),'report':report}
    exec(compile(src,'only-the-100-global-late-focal-addresses','exec'),env)
    env['main']()


if __name__=='__main__':main()
