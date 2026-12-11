"""Refine exactly the four late focal address sets of the marked-period improvement."""
import hashlib
import inspect
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from flint import arb

import actual_remaining_successive_cells as cells

ID=48729586773
ZIP='ed35cb0ba9bb5a9adf98aca78803457728e5ed9d6308656184fb1e14edf7dc74'
WORLD='5a2f9e824e2560f2ffd43a42be74cd800d11b3e899ee62a45e864ff2d598dde6'
OUT='refined_continuous_curvature_and_contact_tests_of_the_late_marked_period_torus.json'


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
        rec=json.loads(z.read(member['continuous_geometry_of_only_the_changed_integer_torus_slabs_with_certified_original_complement.json']))
        old=np.loadtxt(io.BytesIO(z.read(member['remaining-full-step-focal.txt'])),ndmin=2,dtype=np.int64)
        if (rec['selected_world']!=WORLD or rec['focal_remaining']!=22242 or rec['pair_remaining']!=0 or
            rec['full_indices']!=list(range(302,327)) or old.shape!=(22242,4) or
            z.read(member['remaining-full-step-doubly-normal.txt']).strip()):
            raise ArithmeticError('wrong residual incidence')
        with np.load(io.BytesIO(z.read(member['full_integer_world_and_pole_map_after_the_local_marked_phase_response.npz']))) as v:
            K=v['integer_world'].copy();ts=v['clock'].copy();maps=dict(knots=v['pole_knots'].copy(),centers=v['pole_centers'].copy(),denominator=int(v['pole_denominator']))
        with np.load(io.BytesIO(z.read(member['slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz']))) as v:
            bank={'raw_cap':v['raw_cap'].copy()}
            for field in ('area','counts','lower','upper','b_boxes','wmin'):
                data=v[field];fill=np.zeros((len(ts)-1,*data.shape[1:]),dtype=data.dtype);fill[302:327]=data
                bank[field]=fill
            bank['counts'][:,0]=np.arange(len(ts)-1)
    old[:,0]+=302;ph=np.unique(old[:,0])
    if (list(ph)!=[322,323,324,325] or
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
        r.update(physical_world=WORLD,phase_indices=ph.tolist(),original_gauge=ep['initial_physical_diameter'])
        if 'points' in r:
            witnesses=[x for x in r['points'] if arb(x['radius_ratio_lower'])>1]
            if witnesses:cells.report(directory,OUT,dict(physical_world=WORLD,certified_focal_violation=witnesses,
                all_time_thickness_proved=False,focal_remaining=22242,pair_remaining=0))
        if 'remaining_focal' in r:
            r.update(all_time_thickness_proved=r['remaining_focal']==0 and r['remaining_pairs']==0,
                focal_remaining=r['remaining_focal'],pair_remaining=r['remaining_pairs'])
            name=OUT
        cells.report(directory,name,r)
    env={**cells.__dict__,'actual_selected':lambda:(K,ts,maps,ep),'ADDRESSES':old,'BANK':bank,
         'INITIAL_CAP':arb(initial['raw_cap']),'report':report}
    exec(compile(src,'only-the-22242-global-late-focal-addresses','exec'),env)
    env['main']()


if __name__=='__main__':main()
