"""Recover the accepted all-knot world without re-solving it, check marked energies and cover its true geometry."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import both_marked_rows_on_all_whole_knots as step
import conformal_weighted_area as conformal
import cover_released_conformal as tube
import directed_energy_pairs as periods
import four_true_torus_periods as four
import portable_registered_integer_world as portable
from selected_all_knot_periods_and_tensor_physical_step import ID,ZIP

OUT='directed_geometry_and_four_marked_periods_of_the_actual_accepted_2331_coordinate_physical_torus.json'
PAR='one_recovered_registered_torus_with_its_changed_initial_section_and_all_knot_period_corrections.npz'
BASE='2d663fd9090eebb530d104d13f718058814d65baf8b46f5d62126d9fa9644af5'
WORLD='af2cb7b35a4c6e1248c703380ee6893bb69bd8c51d40544bde5f8dda821ebdc8'


def main():
    ctx.prec=190;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    read=lambda name:json.loads((p/name).read_text())
    bound=read('bound_complete_physical_parent.json');rec=read(step.OUT);choice=rec['trials'][rec['selected']]
    if bound['run']!=ID or bound['sha256']!=ZIP or not rec['finished'] or rec['source']!=BASE or rec['world']!=WORLD:
        raise ArithmeticError('wrong all-knot physical step')
    step.ID,step.ZIP=ID,ZIP
    K,ts,g,layers,ref,old,spots,q,held,gt,D,V,base=step.restore(p)
    if step.fit.digest(K)!=BASE or ref.sha!=rec['target']:raise ArithmeticError('different true parent')
    with np.load(p/step.PAR,allow_pickle=False) as data:
        Y=data['raw_world'].copy();m=data['added_material'].copy()
        if not np.array_equal(data['knots'],ts) or step.fit.digest(Y)!=WORLD:raise ArithmeticError('wrong returned controls')
        Y1,m1=step.world(K,D,V,data['coefficients'][choice['model']],choice['gain'])
        if not np.array_equal(Y1,Y) or not np.array_equal(m1,m):raise ArithmeticError('saved positive world/material step changed')
    detmin=step.fit.det_margin(m,g['locks'].radius)
    if np.min(detmin)<=0:raise ArithmeticError('new material map lost positivity')
    ep=rec['endpoint'];ds=arb(ep['initial_physical_diameter']);marks=[arb(z['lower']) for z in ep['signed']]
    if min(marks)<=arb(3)/10 or not arb(ep['image_motion'])>0:raise ArithmeticError('endpoint witness')
    oldD=arb(old['physical_s0'][0])*(arb(int(old['diameter_tree']['sq'])).sqrt()/2**24-2*arb(float(old['diameter_tree']['rounding'])))
    changed=np.any(K!=Y,axis=tuple(range(1,K.ndim)))
    reuse=bool(ds<=oldD.lower())
    ids=np.flatnonzero(changed[:-1]|changed[1:]) if reuse else np.arange(len(ts)-1,dtype=int)
    body=portable.pack(g,layers+[m],q,held,gt,spots,ref.at(q),ref.sha)
    np.savez_compressed(out/PAR,integer_world=Y,clock=ts,world_sha=WORLD,pole_knots=g['maps']['knots'],
        pole_centers=g['maps']['centers'],pole_denominator=g['maps']['denominator'],**body)
    recovered,view=portable.load(out/PAR)
    orig=portable.saved.Movie(Y,ts,g,layers+[m]);err=portable.compare(orig,recovered)
    S=dict(source=BASE,world=WORLD,reference=ref.sha,initial_diameter=str(ds),old_initial_lower=str(oldD.lower()),
           reused_unchanged=bool(reuse),new_positive_material_margins=np.asarray(detmin).tolist(),
           changed_knots=np.flatnonzero(changed).tolist(),checked_slabs=ids.tolist(),identical_and_certified=len(ts)-1-len(ids),
           signed=list(map(str,marks)),image=ep['image_motion'],held=choice['held_sides'],portable_jet_error=err,
           groups=[],finished=False)
    def save():step.fit.report(out,OUT,S)
    save()
    indices=[0,164,315,327,332];mat,work=periods.integrate([Y[k] for k in indices],out)
    S['marked_indices']=indices;S['marked_measures']=[list(map(str,v)) for v in mat];S['period_cells']=work
    S['common_marked']=four.simultaneous(mat);save()
    cpp=conformal.area.CPP
    blocks=np.split(ids,np.flatnonzero(np.diff(ids)>1)+1) if len(ids) else []
    for connected in blocks:
        for j in range(0,len(connected),36):
            block=connected[j:j+36];a,b=int(block[0]),int(block[-1]+1)
            conformal.area.CPP=cpp
            tube.actual=lambda:(Y[a:b+1],ts[a:b+1],g['maps'],ep)
            def capture(directory,name,result):
                group=dict(first=a,stop=b,focal=result['focal_remaining'],pair=result['pair_remaining'],
                           focal_slabs=[a+y for y in result['focal_phases']],pair_slabs=[a+y for y in result['pair_phases']],
                           counts=result['separated_and_focal_counts'])
                for name in ('remaining-full-step-focal.txt','remaining-full-step-doubly-normal.txt',
                        'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz',
                        'continuous-new-full-step-slab-counts.txt'):
                    f=out/name
                    if not f.exists():raise ArithmeticError('incomplete native coverage archive')
                    f.replace(out/('all-knot-%03d-%03d-'%(a,b)+name))
                S['groups'].append(group);save()
                print('new all-knot physical slab coverage',group,flush=True)
            tube.report=capture;tube.main()
    S['finished']=True
    S['all_332_certified']=all(a['focal']==0 and a['pair']==0 for a in S['groups'])
    save();print('actual accepted all-knot closed torus with independent time-slab coverage',
        {k:S[k] for k in ('world','initial_diameter','signed','image','held','common_marked','all_332_certified')},flush=True)


if __name__=='__main__':main()
