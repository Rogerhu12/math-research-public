"""Cover only changed physical time slabs of the globally selected third torus graph and price its true marked classes."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import finite_physical_knot_graph as graph
import cover_released_conformal as tube
import conformal_weighted_area as conformal
import directed_energy_pairs as directed
from selected_current_harmonic_movie import ID,ZIP

fit=graph.fit
ORIGINAL='6066425ec406d16f26eb038b8a27889c66fe72b4a1eb0ea14915014b55f04ec4'
OUT='the_exact_changed_slabs_and_marked_energies_of_the_third_selected_integer_torus_and_its_unchanged_complement.json'
RAW='complete_integer_world_clock_and_rational_pole_map_of_the_third_globally_selected_torus.npz'


def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    incoming=json.loads((p/'bound_complete_physical_parent.json').read_text())
    if incoming['run']!=ID or incoming['sha256']!=ZIP:raise ArithmeticError('different returned world graph')
    actual=json.loads((p/graph.OUT).read_text())
    if not actual['finished'] or not actual['selected'] or actual['source']!=ORIGINAL:
        raise ArithmeticError('unchanged or unfinished graph')
    graph.ID,graph.ZIP=ID,ZIP
    K,ts,g,layers,ref,_,proj,_=graph.recover()
    with np.load(p/graph.PAR) as z:
        Y=proj.world(K,z['selected_ticks']);M=z['material_ticks']
        if fit.digest(Y)!=actual['world_sha'] or min(min(fit.det_margin(M[j:j+2],g['locks'].radius)) for j in range(len(ts)-1))<=0:
            raise ArithmeticError('different selected world or nonpositive material layer')
    with np.load(p/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz') as old:
        P=old['integer_world'];maps=g['maps']
        if (fit.digest(P)!=ORIGINAL or not np.array_equal(ts,old['clock']) or not np.array_equal(maps['knots'],old['pole_knots'])
            or not np.array_equal(maps['centers'],old['pole_centers']) or maps['denominator']!=int(old['pole_denominator'])):
            raise ArithmeticError('different all-time proof donor')
    delta=np.any(Y!=P,axis=(1,2,3));which=np.flatnonzero(delta[:-1]|delta[1:])
    sections=np.flatnonzero(delta);ep=actual['endpoint']
    report=dict(world=actual['world_sha'],parent=ORIGINAL,full_indices=which.tolist(),changed_knots=sections.tolist(),
        actual_initial_net_equal=bool(not delta[0]),actual_terminal_net_equal=bool(not delta[-1]),endpoint=ep,
        frozen_target=ref.sha,peak=actual['peak'],sides=actual['material_sides'],finite_graph_lower=actual['finite_graph_lower'],
        finite_geometry=actual['full_geometry_peak'],all_geometry_sections={},finished=False)
    def save():fit.report(o,OUT,report)
    save()
    np.savez_compressed(o/RAW,integer_world=Y,clock=ts,pole_knots=maps['knots'],pole_centers=maps['centers'],
        pole_denominator=maps['denominator'],world_sha=actual['world_sha'],changed_knots=sections)
    prior=json.loads((p/'directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json').read_text())
    if prior['world']!=ORIGINAL:raise ArithmeticError('different marked matrix donor')
    cache={fit.digest(P[int(j)]):[arb(v) for v in row] for j,row in zip(prior['knots'],prior['matrices'])}
    phase=[0,315,len(ts)-1];missing={fit.digest(Y[j]):Y[j] for j in phase if fit.digest(Y[j]) not in cache}
    if missing:
        mats,n=directed.integrate(list(missing.values()),o);cache.update(zip(missing,mats))
    else:n=[]
    hf={j:cache[fit.digest(Y[j])] for j in phase}
    bounds={}
    for idx,j in enumerate(phase):
        for i in phase[:idx]:
            l,u=directed.distance(hf[i],hf[j]);sq=l*l
            bounds[str((i,j))]=dict(lower=str(l),upper=str(u),any_common_lower=str(((l-1)/(l+1)).lower()),
                fixed_first_lower=str(((sq-1)/(sq+1)).lower()))
    report.update(marked_enclosures={str(j):list(map(str,hf[j])) for j in phase},
        inherited_marked_knots=[j for j in phase if fit.digest(Y[j]) not in missing],
        new_marked_quadrature_work=n,marked_pairs=bounds)
    save();print('third actual integer graph before interval coverage',
        {k:report[k] for k in ('world','changed_knots','full_indices','peak','sides','finite_geometry','marked_pairs')},flush=True)
    if delta[0]:raise ArithmeticError('initial net changed; old area-normalized tube gauge needs its own bound')
    if not len(which):raise ArithmeticError('no changed physical slab')
    groups=np.split(which,np.flatnonzero(np.diff(which)>1)+1)
    original_src=conformal.area.CPP;report_fn=tube.report
    for a in groups:
        first,last=int(a[0]),int(a[-1])
        tube.actual=lambda:(Y[first:last+2],ts[first:last+2],maps,ep)
        conformal.area.CPP=original_src
        def add(directory,name,metrics):
            key=str((first,last));report['all_geometry_sections'][key]=metrics
            report_fn(directory,'third_torus_coverage_'+str(first)+'_'+str(last)+'.json',metrics)
            save()
        tube.report=add;tube.main()
        tag=str(first)+'_'+str(last)
        for name in ('slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz',
                     'continuous-new-full-step-slab-counts.txt'):
            path=o/name
            if path.exists():path.rename(o/('third_graph_'+tag+'_'+name))
    report['focal_remaining']=sum(v['focal_remaining'] for v in report['all_geometry_sections'].values())
    report['remote_remaining']=sum(v['pair_remaining'] for v in report['all_geometry_sections'].values())
    report['unchanged_certified_slabs']=len(ts)-1-len(which)
    report['all_time_thickness_proved']=report['focal_remaining']==0 and report['remote_remaining']==0
    report['finished']=True;save()
    print('true geometric complement and changed whole-time slabs of the third world',
        {k:report[k] for k in ('world','unchanged_certified_slabs','focal_remaining','remote_remaining','all_time_thickness_proved')},flush=True)


if __name__=='__main__':main()
