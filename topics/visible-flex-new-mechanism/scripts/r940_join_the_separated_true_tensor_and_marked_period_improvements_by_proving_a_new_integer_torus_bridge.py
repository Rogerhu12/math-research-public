"""Combine disjoint accepted early and marked-period corrections as a single exact registered torus movie."""
import json
import os
import tempfile
import cover_released_conformal as tube
import conformal_weighted_area as conformal
from pathlib import Path

import numpy as np
from flint import arb,ctx

import localized_confirmed_marked_class_on_original_integer_spline as local
import portable_registered_integer_world as portable
from selected_confirmed_torus_splices import ID,ZIP

saved=local.saved
fit=local.fit
reg=local.reg
THIRD='2d663fd9090eebb530d104d13f718058814d65baf8b46f5d62126d9fa9644af5'
INTERIOR='5a2f9e824e2560f2ffd43a42be74cd800d11b3e899ee62a45e864ff2d598dde6'
OUT='one_actual_torus_with_the_accepted_early_tensor_and_late_marked_period_corrections.json'
PAR='whole_spliced_integer_torus_with_the_selected_material_chart_and_unchanged_endpoint_maps.npz'


def main():
    ctx.prec=186;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    manifest=read('bound_complete_physical_parent.json')
    if manifest['run']!=ID or manifest['sha256']!=ZIP:raise ArithmeticError('different actual splice parent')
    keeping=saved.ID,saved.ZIP
    try:
        saved.ID,saved.ZIP=ID,ZIP;old,ts,g,layers,ref,ep,heldq,held,gt,spots=saved.restore()
    finally:saved.ID,saved.ZIP=keeping
    interior=read(local.OUT);graph=read(saved.knots.OUT);stats=read('third_graph_input_geometry.json')
    if (graph['world_sha']!=THIRD or stats['world']!=THIRD or graph['source']!=saved.WORLD or
        interior['world_sha']!=INTERIOR or interior['source']!=saved.WORLD or graph['target']!=ref.sha):
        raise ArithmeticError('admitted physical worlds or common target differ')
    with np.load(p/'complete_integer_world_clock_and_rational_pole_map_of_the_third_globally_selected_torus.npz') as z:
        Y=z['integer_world'].copy();mp=g['maps']
        if (fit.digest(Y)!=THIRD or not np.array_equal(ts,z['clock']) or not np.array_equal(mp['centers'],z['pole_centers'])
            or not np.array_equal(mp['knots'],z['pole_knots']) or mp['denominator']!=int(z['pole_denominator'])):
            raise ArithmeticError('third world or pole map')
    if not np.array_equal(np.flatnonzero(np.any(Y!=old,axis=(1,2,3))),[1]):
        raise ArithmeticError('early physical support')
    with np.load(p/saved.knots.PAR) as z:
        M=z['material_ticks'].copy();path=z['path'];table=z['full_material_sides']
        per_slab=np.asarray([table[j,a,b] for j,(a,b) in enumerate(zip(path[:-1],path[1:]))])
        if np.max(abs(per_slab.max(axis=0)-np.asarray(graph['material_sides'])))>3e-12:
            raise ArithmeticError('different path or frozen spectral rows')
    if M.shape!=layers[-1].shape:raise ArithmeticError("different material node grid")
    raw_delta=np.any(M!=layers[-1],axis=tuple(range(1,M.ndim)))
    changed_charts=np.flatnonzero(raw_delta)
    first,last=interior['affected_raw_slabs'];end=last+1
    with np.load(p/local.PAR) as z:
        P=z['affected_integer_world'].copy()
        if int(z['selected'])!=interior['selected'] or not np.array_equal(P[[0,-1]],old[[first,end]]):
            raise ArithmeticError('incorrect localized spline')
    if not np.array_equal(Y[first:end+1],old[first:end+1]):raise ArithmeticError('raw world supports meet')
    pure=old.copy();pure[first:end+1]=P
    if fit.digest(pure)!=INTERIOR:raise ArithmeticError('incorrect marked parent')
    coarse=read('coarse_marked_slab_coverage.json');refined=read('localized_marked_slab_coverage.json')
    early=read('third_graph_refined_early_geometry.json')
    if (early['physical_world']!=THIRD or not early['all_time_thickness_proved'] or
        coarse['selected_world']!=INTERIOR or coarse['full_indices']!=list(range(first,end)) or
        coarse['pair_remaining'] or coarse['focal_phases']!=[20,21,22,23] or
        refined['physical_world']!=INTERIOR or refined['focal_remaining']!=7688914 or refined['pair_remaining']):
        raise ArithmeticError('different already covered time intervals')
    sublayers=layers[:-1]+[M];q=fit.unique_rows(np.vstack((heldq,fit.points((49,53),.563),spots[:,1:3])))
    xyz=fit.unique_rows(np.vstack((g['BG'].x,spots[:,1:3],fit.points((45,53),.591),fit.points((61,67),.749))))
    models=saved.Movie(Y,ts,g,sublayers);W=np.linalg.inv(np.linalg.cholesky(ref.at(q)))
    T0=models.jets(0.,q,models.state(0.),1);W0=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    rad=np.nextafter(float((arb(ep['initial_physical_diameter'])/10).upper()),np.inf)
    raw=Y.copy();raw[first:end+1]=P
    current=saved.Movie(raw,ts,g,sublayers)
    def price(model,times):
        score=np.zeros(7)
        for t in times:
            st=model.state(t);T=model.jets(t,q,st,1);G=model.jets(t,xyz,st,2)
            score=np.maximum(score,np.r_[saved.spectral(T,W)[0],saved.spectral(T,W0)[0],saved.shape_rows(G,rad,g['fun'])])
        return score
    # Price each original knot-to-knot return once in the selected full material map.
    candidates=[];base_times=np.unique(np.r_[held,gt,ts,(ts[:-1]+ts[1:])/2])
    prior=read('saved_seven_actual_bridge_prices.json')
    if (prior['early_graph']!=THIRD or prior['local_marked_parent']!=INTERIOR or
        prior['target']!=ref.sha or prior['unresolved_parent_focal']!=refined['focal_remaining'] or
        [r[0] for r in prior['candidate_bridges']]!=list(range(315,322)) or prior['bridge_covers']):
        raise ArithmeticError('different previously priced bridges')
    candidates=[(int(c),np.array(v)) for c,v in prior['candidate_bridges']]
    if any(v.shape!=(7,) or not np.all(np.isfinite(v)) for c,v in candidates):raise ArithmeticError('saved bridge metrics')
    result=dict(whole_world=None,early_graph=THIRD,local_marked_parent=INTERIOR,
        unresolved_parent_focal=refined['focal_remaining'],candidate_bridges=[[int(c),s.tolist()] for c,s in candidates],
        target=ref.sha,initial_diameter=ep['initial_physical_diameter'],signed_motion=[v['lower'] for v in graph['endpoint']['signed']],
        image_motion=ep['image_motion'],marked_0_315=interior['new_marked_range'],
        marked_0_terminal=stats['marked_pairs'][str((0,len(ts)-1))],global_phases=len(ts)-1,bridge_covers=[],finished=False)
    fit.report(o,OUT,result)
    initial_cap=arb(read('prior_true_initial_cage_for_the_second_torus.json')['raw_cap'])
    if not initial_cap<=arb(ep['raw_diameter']):raise ArithmeticError('initial diameter upper')
    upper=max(graph['material_sides']);ranked=sorted(candidates,key=lambda a:
        (max(a[1][:2])>upper,max(a[1][4:])>=1.,max(a[1][4:]),max(a[1][:2]),-a[0]))
    root=Path.cwd();original_report=tube.report;original_area_cpp=conformal.area.CPP
    for c,s in ranked:
        Z=Y.copy();Z[first:c+1]=P[:c-first+1]
        if not np.array_equal(Z[315],pure[315]) or not np.array_equal(Z[[0,-1]],old[[0,-1]]):
            raise ArithmeticError('different period or endpoint')
        if (not np.array_equal(Z[first:c+1],pure[first:c+1]) or not np.array_equal(Z[c+1:],Y[c+1:]) or
            not np.array_equal(Z[:first+1],Y[:first+1]) or any(j+first<c for j in coarse['focal_phases'])):
            raise ArithmeticError('matching raw two-jets on the inherited slabs')
        seen={}
        def report(directory,name,values):
            seen.update(values);original_report(directory,name,values)
        with tempfile.TemporaryDirectory(dir=root) as temp:
            try:
                for header in list(root.glob('*.hpp'))+list(root.glob('*.h')):
                    (Path(temp)/header.name).write_bytes(header.read_bytes())
                os.chdir(temp)
                tube.actual=lambda:(Z[c:c+2],ts[c:c+2],mp,dict(ep,raw_diameter=str(initial_cap)))
                conformal.area.CPP=original_area_cpp
                tube.report=report
                tube.main()
                dest=root/o/f'bridge-{c}';dest.mkdir(exist_ok=True)
                for f in Path('world').iterdir():f.rename(dest/f.name)
            finally:os.chdir(root);tube.report=original_report
        result['bridge_covers'].append(dict(phase=c,focal=seen['focal_remaining'],pairs=seen['pair_remaining']))
        fit.report(o,OUT,result)
        if seen['focal_remaining'] or seen['pair_remaining']:continue
        times=np.unique(np.r_[base_times,ts[first]+(ts[c]-ts[first])*(np.arange(61)+.391)/61])
        prefix=price(current,times[(times>=ts[first])&(times<=ts[c])])
        outside=np.max(per_slab[np.r_[0:first,c+1:len(ts)-1]],axis=0)
        dig=fit.digest(Z);whole=np.maximum.reduce([outside,s[:2],prefix[:2]])
        result.update(whole_world=dig,bridge=c,old_and_graph_slabs=len(ts)-1-(c+1-first),
            previously_certified_marked_slabs=c-first,newly_certified_slabs=1,whole_geometric_proof=True,
            initial_and_terminal_identical=True,early_changed_material_nodes=changed_charts.tolist(),
            held_prefix=prefix.tolist(),held_bridge=s.tolist(),untouched_sides=outside.tolist(),
            measured_whole_sides=whole.tolist(),finite_geometry=max(stats['finite_geometry'],max(s[4:]),max(prefix[4:])),
            finished=True)
        # Persist the verified world before testing the independent loader.
        np.savez_compressed(o/PAR,integer_world=Z,material_ticks=M,clock=ts,pole_knots=mp['knots'],pole_centers=mp['centers'],
            pole_denominator=mp['denominator'],world_sha=dig,target_sha=ref.sha,bridge=c)
        fit.report(o,OUT,result)
        print('new complete closed torus, frozen spectrum and strict marked H',result,flush=True)
        data=portable.pack(g,sublayers,heldq,held,gt,spots,ref.at(heldq),ref.sha)
        target=o/'standalone_registered_integer_world_with_all_material_maps_and_static_target_samples.npz'
        np.savez_compressed(target,integer_world=Z,material_ticks=M,clock=ts,pole_knots=mp['knots'],pole_centers=mp['centers'],
            pole_denominator=mp['denominator'],world_sha=dig,target_sha=ref.sha,bridge=c,**data)
        restored,_=portable.load(target)
        result['portable_two_jet_error']=portable.compare(saved.Movie(Z,ts,g,sublayers),restored)
        fit.report(o,OUT,result);break
    result['finished']=True;fit.report(o,OUT,result)
    print('true closed bridge search result',result,flush=True)


if __name__=='__main__':main()
