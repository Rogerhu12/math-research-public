"""Handle the three changed-radius intervals and only the 11,412 unresolved focal ancestors of the accepted all-knot torus."""
import inspect
import json
import subprocess
from pathlib import Path

import numpy as np
from flint import arb,ctx
import three_true_anisotropic_slabs as old
import both_marked_rows_on_all_whole_knots as actual
import portable_registered_integer_world as portable
from selected_all_knot_focal_addresses_for_the_accepted_torus import ID,ZIP

REC='directed_geometry_and_four_marked_periods_of_the_actual_accepted_2331_coordinate_physical_torus.json'
PAR='one_recovered_registered_torus_with_its_changed_initial_section_and_all_knot_period_corrections.npz'
OUT='three_remaining_intervals_and_the_two_independent_radius_bounds_for_the_actual_all_knot_torus.json'


def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda name:json.loads((p/name).read_text())
    bound=read('bound_complete_physical_parent.json');src=read(REC);parent=read(actual.OUT)
    if bound['run']!=ID or bound['sha256']!=ZIP or not src['finished'] or src['all_332_certified']:
        raise ArithmeticError('different first all-knot coverage')
    model,view=portable.load(p/PAR);K,ts,mp=model.K,model.ts,model.g['maps']
    proof=parent['endpoint']
    if actual.fit.digest(K)!=src['world'] or src['world']!=parent['world']:
        raise ArithmeticError('different returned physical body')
    if not arb(proof['initial_physical_diameter']).overlaps(arb(src['initial_diameter'])):
        raise ArithmeticError('different initial diameter enclosure')
    groups=[v for v in src['groups'] if v['focal']]
    if any(v['pair'] for v in src['groups']):raise ArithmeticError('an unexplained old double-normal address')
    arrays=[];inputbank={};raw_cap=None
    for g in groups:
        a,b=g['first'],g['stop'];prefix='all-knot-%03d-%03d-'%(a,b)
        cells=np.loadtxt(p/(prefix+'remaining-full-step-focal.txt'),dtype=np.int64,ndmin=2)
        if len(cells)!=g['focal']:raise ArithmeticError('lost focal address')
        cells[:,0]+=a;arrays.append(cells)
        with np.load(p/(prefix+'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')) as z:
            if raw_cap is not None and not np.array_equal(z['raw_cap'],raw_cap):raise ArithmeticError('inconsistent physical diameter')
            raw_cap=z['raw_cap'].copy()
            for key in ('lower','upper','b_boxes','wmin'):
                source=z[key]
                if key not in inputbank:inputbank[key]=np.zeros((len(ts)-1,*source.shape[1:]),source.dtype)
                inputbank[key][a:b]=source
    inputbank['raw_cap']=raw_cap;anc=np.vstack(arrays);ph=np.unique(anc[:,0])
    if len(anc)!=11412 or ph.tolist()!=[0,1,328]:raise ArithmeticError('different accepted remainder')
    # Refining the focal radius changes the almost-diagonal path cutoff. Repeat the pair
    # test in exactly these three intervals with a separate certified lower path radius.
    pcs=inspect.getsource(old.pair_cover)
    if pcs.count('K[:4]')!=1:raise ArithmeticError('unexpected contact driver')
    env=dict(old.__dict__);exec(compile(pcs.replace('K[:4]','K'),'full-actual-world-with-three-distinct-pair-slabs','exec'),env)
    pairs=env['pair_cover'](K,proof,inputbank,ph,o)
    b=old.I(mp['centers'][0].astype(float)/int(mp['denominator']))
    cap,cage=old.radius_of_cage(K[0],b,old.DEN,proof['raw_diameter'])
    rigorous=dict(proof,raw_diameter=str(cap))
    rows=anc[anc[:,0]==0];temp=np.column_stack((rows,np.zeros((len(rows),4),np.int64)))
    lows,highs=old.cube_times(temp);mask=np.zeros(old.NSEG+1,np.int64)
    np.add.at(mask,np.floor(old.NSEG*lows).astype(int),1);np.add.at(mask,np.ceil(old.NSEG*highs).astype(int),-1)
    early,ratios=old.relative_area(K,ts,mp,proof,np.flatnonzero(np.cumsum(mask)[:-1]),cap,o)
    upper=old.refine_area(K,ts,mp,rigorous,[1,328],o)
    params=np.vstack((np.column_stack((np.zeros(len(early),dtype=np.int64),early)),upper))
    np.savetxt('subset-areas.txt',params,fmt='%d');np.savetxt('open-old-addresses.txt',anc,fmt='%d')
    np.savez_compressed(o/'correlated_actual_all_knot_radii_in_the_remaining_three_intervals.npz',
        bins=params,relative=ratios,pairs=pairs,raw_cap=str(cap))
    pre=old.source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=old.edit(pre,'ofstream frem;','extern long long ancestor,part;extern int ancestor_level,part_depth;ofstream frem;')
    pre=old.edit(pre,'if(level>=16||fuel>=3500)','if(level>=16||fuel>=6800)')
    pre=old.edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<phase<<" "<<tile<<" "<<ancestor_level<<" "<<ancestor<<" "<<part_depth<<" "<<part<<" "<<level<<" "<<addr')
    driver=old.edit(old.MAIN,'bins[400][16]','bins[400][256]')
    driver=old.edit(driver,'if(td<4)','int bits=t==0?8:4;if(td<bits)')
    driver=old.edit(driver,'ti>>(td-4)','ti>>(td-bits)')
    Path('actual-remainder.cpp').write_text(pre+driver)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','actual-remainder.cpp','-o','actual-remainder'],check=True)
    raw=o/'world-time-spline-sites.bin';(K.astype('<f8')/old.DEN).tofile(raw)
    try:subprocess.run(['./actual-remainder'],check=True)
    finally:raw.unlink(missing_ok=True)
    counts=np.loadtxt(o/'only-five-true-conformal-focal-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(counts[:,0],ph) or int(counts[:,1].sum())!=len(anc):raise ArithmeticError('incomplete ancestor coverage')
    summary=dict(world=src['world'],initial_diameter=src['initial_diameter'],signed=src['signed'],image=src['image'],
        closed_other_intervals=329,initial_cage=cage,raw_upper=str(cap),from_cells=len(anc),counts=counts.tolist(),
        pair_counts=pairs.tolist(),open_focal=int(counts[:,-1].sum()),open_pairs=int(pairs[:,-1].sum()),
        common_marked_lower=src['common_marked']['arbitrary_registered_common_metric_lower'],held=src['held'])
    summary['all_332_proved']=summary['open_focal']==0 and summary['open_pairs']==0
    actual.fit.report(o,OUT,summary)
    print('the actual all-knot torus after three correlated independent geometry covers',summary,flush=True)


if __name__=='__main__':main()
