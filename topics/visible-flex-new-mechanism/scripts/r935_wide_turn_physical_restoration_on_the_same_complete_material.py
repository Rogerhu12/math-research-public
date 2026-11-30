"""Solve on the same M+ with longer physical turns, full marked-body distance, and an infeasible restoration branch."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import raw,sha,put
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import Shell,snapshot
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface
from r935_a_flat_full_return_and_bounded_curvature_short_rotational_material import Curved,ID,JUNCTION
from r935_whole_shell_search_on_the_bounded_flat_return_material import geometry_passes,linear_system,jac_check
from r935_solve_the_actual_radial_peak_on_the_flat_wing_material import replay,fitted,new_schedule
from r935_actual_complete_flat_wing_and_hard_matched_spatial_profiles import ExplicitWing
from r935_positive_two_coordinate_spline_changes_on_the_same_material import Registered,check_chart,material_step
from r935_full_log_metric_and_ordered_contact_spline_derivatives import check_log,check_contacts,better
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import geometric
from r935_curvature_controlled_actual_turn_on_the_unchanged_flat_material import RoundedWing
from r935_actual_whole_image_witness_and_signed_restoration_columns import repair_directions,hold_fd

FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def restored(F,data,latest,cfg):
    S=replay(F,data['history'],cfg)
    if not latest:return S,'original public seven operations'
    if latest['fixed']!=data['fixed'] or latest['material_descriptor']!=data['material_descriptor']:
        raise ValueError('different parent material')
    seed=latest.get('start')
    if isinstance(seed,list):
        w,a,h=seed;S=ExplicitWing(F,w,a,cfg['vertical_panels'],h)
    elif seed=='actual unchanged registered shell':
        S=Shell(F,[],[])
    elif seed not in (None,'actual_parent'):
        raise ValueError('unregistered prior wing state')
    for h in latest.get('history',[]):
        basis=Basis(*h['partition'])
        if h['kind']=='Cartesian':S=Surface(S,basis,h['coeff'])
        elif h['kind']=='two-coordinate spline':S=Registered(S,basis,h['coeff'])
        else:raise ValueError('unregistered previous physical operation')
    return S,'complete actual previous physical state'


def read(S,nets,angles):
    grids,r,l=fitted(S,nets,angles);p=geometric(S,nets,angles)
    return grids,dict(gram=r,log=l,physical=p)


def metrics(q):
    violation=max(max(z['max_violation'],z['max_seam']) for z in q['physical'])
    if any(z['unidentified_vertex_coincidences'] for z in q['physical']):violation=max(violation,1.)
    return np.array([violation,max(z['objective'] for z in q['log']),
                     max(z['max_log'] for z in q['log']),max(z['eta'] for z in q['gram'])])


def improves(q,p):
    a,b=metrics(q),metrics(p)
    if not np.isfinite(a).all():return False
    if geometry_passes(p['physical']):
        return geometry_passes(q['physical']) and better(q['gram'],q['log'],p['gram'],p['log'])
    if geometry_passes(q['physical']):return True
    # This track can move across inadmissible physical shapes; they never replace
    # the separately retained feasible incumbent until all physical gates pass.
    return ((a[0]<b[0]-1.e-7 and a[1]<b[1]*1.035+1.e-5 and a[2]<=b[2]+.08)
        or (a[0]<=b[0]+1.e-7 and a[1]<b[1]-.00001 and a[2]<=b[2]+.01))


def compact(q):
    return dict(eta=[z['eta'] for z in q['gram']],p6=[z['log_p6'] for z in q['log']],
        max_log=[z['max_log'] for z in q['log']],peak=[z['location'] for z in q['gram']],
        full_image=[(z['whole_body_hold_lower'],z['hold_required']) for z in q['physical']],
        diameter=[z['phases'][0]['diameter'] for z in q['physical']],
        max_violation=[z['max_violation'] for z in q['physical']],
        curvature=[max(p['curvature_radius_product'] for p in z['phases']) for z in q['physical']],
        ball_slack=[min(v['squared_clearance'] for p in z['phases'] for v in p['both_ordered_balls']) for z in q['physical']])


def run(cfg,prior,latest):
    out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    b=PublicRun(cfg['seconds'],cfg['cache_mb']);desc=prior['material_descriptor']
    if desc['identity']!=ID or sha(raw(desc))!=cfg['fixed_hash'] or prior['fixed']!=cfg['fixed_hash']:
        raise ValueError('frozen material is not the actual public descriptor')
    F=Curved(b,desc);previous,previous_name=restored(F,prior,latest,cfg)
    seed=Shell(F,[],[]);safe=seed;active=None
    st=dict(fixed=prior['fixed'],descriptor=desc,actual_parent=previous_name,previous_step_count=len((latest or {}).get('history',[])),
            warm=[],stages=[],operators=[],updates=[],continuous_certificate=False,qualified=False)
    available=Q(desc['bridge_plateau'])-Q(desc['return_at_bridge'])
    st['meridian_for_the_exact_original_axisymmetric_shoulder']=dict(
        radial_gain=str(available),required_reach_lower='141/2000',
        excludes_this_narrow_shoulder=bool(available<Q(141,2000)),excludes_the_fixed_material=False)
    print('specific full-amplitude narrow meridian',st['meridian_for_the_exact_original_axisymmetric_shoulder'],flush=True)
    save=lambda:put(out/'summary.json',st)
    try:
        configurations=[]
        for width,ell,shift,clock in cfg['warm_physical']:
            try:configurations.append(RoundedWing(F,width,1.,ell,cfg['vertical_panels'],shift,clock))
            except FAIL as ex:st['warm'].append(dict(parameters=[width,ell,shift,clock],error=str(ex)))
        cuts={float(JUNCTION),*[float(a) for g in configurations for a in g.extra_y if 0<a<1]}
        partitions={0.,1.}
        for level,lev in enumerate(cfg['levels']):
            partitions.update(lev['radial_knots']);partitions.update(np.linspace(0.,1.,lev['radial_intervals']+1))
            partitions.update(1.-s for s in cfg['rim_distances'][level])
            for a in cuts:
                if min(abs(a-k) for k in partitions)>.0008:partitions.add(a)
            basis=Basis(sorted(partitions),lev['angular_modes'])
            class Mark:pass
            mark=Mark();mark.extra_y=sorted(cuts)
            nets=[new_schedule(b,lev,cfg,basis,F,mark,k) for k in range(3)]
            angles=np.linspace(0.,np.pi,lev['phases']).tolist()
            # Recheck the feasible track if refinement exposes a former mesh-only pass.
            _,base=read(safe,nets[:2],angles)
            if not geometry_passes(base['physical']):
                safe=seed;_,base=read(safe,nets[:2],angles)
            if level==0:
                pool=[(seed,base,'original zero-control shell')]
                for name,cand in [(previous_name,previous)]+[(g.desc,g) for g in configurations]:
                    try:
                        _,q=read(cand,nets[:2],angles);row=compact(q)
                        st['warm'].append(dict(parameters=name,**row));save()
                        print('real complete shoulder',name,row,flush=True)
                        pool.append((cand,q,name))
                        if geometry_passes(q['physical']) and improves(q,base):safe,base=cand,q
                    except FAIL as ex:st['warm'].append(dict(parameters=name,error=str(ex)));save()
                genuine=[v for v in pool if isinstance(v[0],RoundedWing)]
                # Begin physical restoration at a complete rounded return even when
                # its geometry still fails. The physically valid baseline remains separate.
                if genuine:
                    active,_,selected=min(genuine,key=lambda x:metrics(x[1])[1]+.5*metrics(x[1])[2]+3*np.log1p(metrics(x[1])[0]))
                else:active=safe;selected='feasible incumbent'
                st['selected_initial_restoration']=selected
            tracks=[('restoration',active),('feasible',safe)]
            for name,shape in tracks:
                for it in range(lev['iterations']):
                    grids,old=read(shape,nets[:2],angles);diffs=linear_system(grids,shape,basis)
                    fd=jac_check(grids,diffs,shape,basis,cfg['directions'],cfg['signed_step'])
                    log=check_log(grids,diffs,basis,shape,cfg['directions'][:1],cfg['signed_step'])
                    hs=hold_fd(shape,grids,basis,old['physical'],cfg['directions'][0],cfg['signed_step'])
                    ct=check_contacts(shape,grids,basis,lev['pairs_per_sign'],lev['contact_band'],cfg['directions'][0],cfg['signed_step'])
                    op=dict(track=name,level=level,iteration=it,gram=fd,log=log,whole_image=hs,contacts=ct)
                    st['operators'].append(op);save()
                    if not np.isfinite([*fd,*log,hs,ct['relative']]).all() or max(*fd,*log,hs,ct['relative'])>cfg['jac_tol']:
                        print('measured directional failure',op,flush=True);break
                    advances=False
                    ds,systems=repair_directions(shape,grids,diffs,old['physical'],basis,lev)
                    op['physical_systems']=systems
                    for frac in cfg['restoration_fractions']:
                        for j,step in enumerate(ds):
                            co=frac*step
                            try:
                                trial=Surface(shape,basis,co);_,q=read(trial,nets[:2],angles)
                                accept=improves(q,old)
                                if name=='feasible':accept=accept and geometry_passes(q['physical'])
                                st['updates'].append(dict(track=name,level=level,it=it,weights=j,fraction=frac,
                                                          accepted=accept,**compact(q)))
                                if accept:
                                    shape=trial;st['updates'][-1].update(partition=basis.name,coeff=co.tolist())
                                    print('actual signed physical step',name,level,it,compact(q),flush=True)
                                    advances=True;break
                            except FAIL as ex:st['updates'].append(dict(track=name,level=level,it=it,weights=j,fraction=frac,error=str(ex)))
                        if advances:break
                    if not advances:
                        cj=check_chart(shape,grids,diffs,basis,cfg['directions'][1],cfg['signed_step'])
                        op['two_coordinate_signed']=cj
                        if np.isfinite(cj).all() and max(cj)<=cfg['jac_tol']:
                            for _,cand,record,co in material_step(shape,diffs,basis,nets[:2],angles,lev,old['gram'],old['log']):
                                if not record['within_metric_acceptance']:continue
                                _,q=read(cand,nets[:2],angles)
                                if improves(q,old) and (name!='feasible' or geometry_passes(q['physical'])):
                                    st['updates'].append(dict(track=name,level=level,it=it,accepted=True,kind='positive material map',
                                        partition=basis.name,coeff=co.tolist(),**compact(q)));shape=cand;advances=True;break
                    save()
                    if not advances:break
                _,q=read(shape,nets[:2],angles)
                if name=='restoration':active=shape
                if geometry_passes(q['physical']) and improves(q,base):safe,base=shape,q
            stage=dict(level=level,holdout_used_for_selection=False)
            for name,shape in (('restoration',active),('feasible',safe)):
                records=[]
                for k,o in enumerate(nets):
                    phases=angles if k<2 else np.linspace(0.,np.pi,2*lev['phases']+1).tolist()
                    g,q=read(shape,[o],phases);records.append(q)
                    np.savez_compressed(out/(name+'-%d-%d.npz'%(level,k)),y=g[0].y,phi=g[0].p,
                        actual=g[0].actual@g[0].actual.swapaxes(1,2),target=g[0].L@g[0].L.swapaxes(1,2))
                    print('independent signed physical result',name,level,k,compact(q),flush=True)
                stage[name]=records
            st['stages'].append(stage);st['meshes']=write_meshes(safe,nets[2],angles,out,snapshot);save()
        st['status']='finite schedule completed on original Mplus'
    except Budget as ex:st['status']='real public wall limit at '+str(ex)
    except FAIL as ex:st['status']='unresolved '+str(ex)
    finally:
        st['costs']=dict(b.work);st['calls']=dict(b.calls);save()
        print(st.get('status','unexpected termination'),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--config',type=Path,required=True);p.add_argument('--old-config',type=Path,required=True)
    p.add_argument('--parent',type=Path,required=True);p.add_argument('--previous',type=Path)
    a=p.parse_args();cfg=json.loads(a.old_config.read_bytes());new=json.loads(a.config.read_bytes())
    level_options=new.pop('level_overrides')
    for lev,extra in zip(cfg['levels'],level_options,strict=True):lev.update(extra)
    cfg.update(new)
    run(cfg,json.loads(a.parent.read_bytes()),json.loads(a.previous.read_bytes()) if a.previous and a.previous.is_file() else None)
