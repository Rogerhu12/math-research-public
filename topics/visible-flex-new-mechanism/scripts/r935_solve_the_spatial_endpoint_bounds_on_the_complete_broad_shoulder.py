"""Solve the fixed broad-shoulder annulus with calibrated interior geodesic endpoint pairs and complete material checks."""
import argparse,hashlib,json,time,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import put
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_solve_the_normalized_full_rings_on_the_actual_broad_shoulder import replay,score
from r935_solve_the_same_metric_inside_the_complete_ring_projection import registered_parent,whole_grids,scene,json_ready
from r935_solve_for_the_same_radius_profile_transport_and_held_geometry import full_parent
from r935_radial_transport_of_normalized_physical_latitudes import RadiusTransport
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import Projected,make_projection
from r935_whole_core_sparse_cartesian_spline_differential import Surface
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis
from r935_solve_the_whole_actual_broad_shoulder import observe,FAIL
from r935_wide_turn_physical_restoration_on_the_same_complete_material import compact,improves
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_interior_calibrated_geodesics_and_multiscale_cartesian_rows import spaces,propose,physical_rows,least_squares,angular_registration_invariants
from r935_joint_material_bonds_and_finite_cartesian_curvature_cones import finite_steps
from r935_second_variation_and_finite_steps_of_the_registered_metric import buckle
from r935_exact_line_observations_at_supported_cartesian_shell_sites import contact_rows,profile
from r935_directed_distances_between_two_interior_broad_shoulder_points import bound_pair


def transport_parent(S,file,pin):
    data=file.read_bytes()
    if len(data)!=pin['size'] or hashlib.sha256(data).hexdigest()!=pin['sha256']:
        raise ValueError('incorrect full five-field transport archive')
    with zipfile.ZipFile(file) as z:
        paths=[p for p in z.namelist() if p.split('/')[-1]=='summary.json']
        if len(paths)!=1:raise ValueError('ambiguous transport summary')
        result=json.loads(z.read(paths[0]))
    if result['material']!=S.base.tag() or result['parents'][-1]['scene']!=scene(S):
        raise ValueError('transport source or common metric mismatch')
    for m in result['accepted']:
        if m['parent']!=scene(S):raise ValueError('unregistered true transport parent')
        if m['angle'] or m['scale']:
            tab=make_projection(S,m['settings']);S=Projected(S,tab,m['angle'],m['scale'],m['settings'])
        S=RadiusTransport(S,SupportedBasis(*m['grid']),m['co'],m['origin'],m['centered'])
        if scene(S)!=m['scene']:raise ValueError('changed full five-field state')
    return S,dict(run=pin['run'],status=result.get('status'),accepted=len(result['accepted']),scene=scene(S))


def compare_endpoints(Y,e,coeff):
    f=e['labels'];deg=e['raw']+e['H']@coeff;maxerr=0.
    for i in range(0,len(f),192):
        a,b,c,d=f[i:i+192].T
        chord=Y.orbit(c,d,0.)['six'][:,0]-Y.orbit(a,b,0.)['six'][:,0]
        maxerr=max(maxerr,float(np.max(abs(chord-deg[i:i+192]))))
    if not np.isfinite(maxerr) or maxerr>3e-10:raise ArithmeticError('postregistered chord and true surface positions disagree')
    return maxerr


def solve(cfg,paths):
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    F=Material(book,cfg['panels']);S,h1=restore(F,paths.first,cfg);S,h2=pose_history(S,paths.second,cfg)
    S,h3=replay(S,paths.last,cfg)
    S,guard,h4=registered_parent(S,paths.normalized,cfg['normalized'])
    h4['scene']=scene(S);lineage=[h1,h2,h3,h4]
    if paths.projector:
        S,h5=full_parent(S,paths.projector,cfg['projector']);lineage.append(h5)
        with zipfile.ZipFile(paths.projector) as src:
            files=[n for n in src.namelist() if n.split('/')[-1]=='summary.json']
            previous=json.loads(src.read(files[0]))
        h5['original_calls']=previous['calls'];h5['original_exclusive_nanoseconds']=previous['costs']
        print('restored physical projector cost',sum(previous['calls'].values()),sum(previous['costs'].values()),flush=True)
        for trial in previous['trials']:
            print('original projector decision',{k:trial[k] for k in ('k','it','method','angle','scale','fraction','direction',
                  'eligible','eta','curvature','ball_slack','full_image','error') if k in trial},flush=True)
    if paths.transport:
        S,h6=transport_parent(S,paths.transport,cfg['transport_parent']);lineage.append(h6)
    st=dict(material=F.tag(),lineage=lineage,accepted=[],trials=[],operators=[],stages=[],
            continuous=False,whole_qualification=False)
    st['new_operator_times']={}
    save=lambda:put(out/'summary.json',json_ready(st))
    def timed(name,compute,*a):
        before=sum(book.work.values());start=time.perf_counter_ns()
        try:return compute(*a)
        finally:
            elapsed=time.perf_counter_ns()-start;inner=sum(book.work.values())-before
            stats=st['new_operator_times'].setdefault(name,dict(calls=0,inclusive_ns=0,previously_booked_inner_ns=0))
            stats['calls']+=1;stats['inclusive_ns']+=elapsed;stats['previously_booked_inner_ns']+=inner
    pending=None
    def save_progress():
        if pending is not None:
            best=pending
            st['best_verified_on_two_selection_grids']=dict(source=best[2]['parent'],operation=best[2],metrics=compact(best[3]))
        else:st.pop('best_verified_on_two_selection_grids',None)
        save()
    save()
    try:
        for k,lv in enumerate(cfg['levels']):
            knots=np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B])
            basis=SupportedBasis(knots,lv['angular_modes'],guard)
            full,ph=whole_grids(book,lv,cfg,basis,F,False);quick,cp=whole_grids(book,lv,cfg,basis,F,True)
            rules=lv['bonds']
            for it in range(lv['iterations']):
                work,merit=observe(S,full[:2],ph)
                train,pre=observe(S,quick[:2],cp)
                invariant=[angular_registration_invariants(v) for v in work]
                st.setdefault('latitude_invariants_on_actual_entities',[]).append(dict(level=k,it=it,scene=scene(S),grids=invariant))
                print('invariant angular speed and normal radial spread',k,it,[{a:b for a,b in v.items() if a!='profiles'} for v in invariant],flush=True);save()
                rays=[timed('fitting physical and material chords',spaces,S,basis,a) for a in rules['fitting']]
                verify=timed('independent physical and material chords',spaces,S,basis,rules['holdout'])
                phys,differentials,diameters=timed('physical rows and Cartesian differential',physical_rows,S,train,pre['physical'],basis,rules)
                fitted_invariants=[angular_registration_invariants(v.grid,v.six) for v in differentials]
                st['latitude_invariants_on_actual_entities'][-1]['training_with_true_growth']=fitted_invariants
                print('normal growth of the actual physical latitudes',k,it,[v['normal_growth_of_latitude'] for v in fitted_invariants],flush=True)
                marked=timed('ordered marked partners',contact_rows,S,differentials,diameters,rules['line_contact_sites'])
                candidates,finite_history=timed('finite curvature and metric separation',finite_steps,differentials,diameters,basis,rays,phys,rules)
                st.setdefault('finite_curvature_and_metric_domains',[]).append(dict(level=k,it=it,source=scene(S),domains=finite_history));save()
                print('joint finite Cartesian domain projections',k,it,[(v['target_eta'],v['rho'],v['iterations'][-1]['by_family']) for v in finite_history],flush=True)
                try:
                    born,buckling=timed('full metric Hessian and signed quartics',buckle,differentials,phys,rules['buckling'])
                    candidates=born+candidates
                    st.setdefault('signed_actual_metric_second_variations',[]).append(dict(level=k,it=it,**buckling))
                    print('fixed-weight Cartesian second variation',k,it,[m['value'] for m in buckling['spectrum']],len(born),flush=True)
                except FAIL as ex:
                    st.setdefault('signed_actual_metric_second_variations',[]).append(dict(level=k,it=it,unresolved=str(ex)))
                save()
                candidates+=timed('coupled secant least squares',least_squares,rays,differentials,phys,basis,rules);history=[]
                for constrain in (False,True):
                    add,log=timed('convex material chord separation',propose,rays,basis,rules,phys if constrain else None)
                    history.append(log)
                    if add:candidates.extend((add[0],add[-1]) if len(add)>1 else add)
                committed=dict(level=k,iteration=it,source=scene(S),true_spatial_columns=3*basis.size,
                     physical_and_anchor_rows=phys[0].shape[0],cut_solves=history,independent_chords=verify['initial'])
                st['operators'].append(committed);save()
                print('complete original calibrated endpoint strains',k,it,[e['initial'] for e in rays],verify['initial'],flush=True)
                offers=[];pending=None
                for idx,(co,direction) in enumerate(candidates):
                    factors=list(rules['fractions'])
                    try:
                        path=timed('actual finite spatial lines and marked polynomials',profile,differentials,diameters,marked,basis,co,rules)
                        st.setdefault('actual_marked_line_steps',[]).append(dict(level=k,it=it,candidate=idx,**path))
                        factors=list(dict.fromkeys([path['step'],*factors]))
                    except FAIL as ex:
                        st.setdefault('actual_marked_line_steps',[]).append(dict(level=k,it=it,candidate=idx,unresolved=str(ex)))
                    save()
                    for factor in factors:
                        try:
                            q=factor*co
                            if not np.isfinite(q).all():raise ValueError('nonfinite full Cartesian secant update')
                            Y=Surface(S,basis,q)
                            actual=timed('independent Cartesian chord replay',compare_endpoints,Y,verify,q)
                            chords=[e['measure'](e['raw']+e['H']@q) for e in [*rays,verify]]
                            grids,test=observe(Y,full[:2],ph);ok=bool(improves(test,merit))
                            event=dict(level=k,it=it,choice=idx,method=direction['method'],factor=factor,chords=chords,
                                       finite_spatial_replay=actual,eligible=ok,**compact(test))
                            st['trials'].append(event);save()
                            print('actual multi-scale trial',k,it,idx,factor,event['method'],compact(test),'eligible',ok,flush=True)
                            if ok:
                                op=dict(parent=scene(S),scene=scene(Y),method=direction['method'],grid=basis.name,
                                        coefficients=q.tolist(),direction=direction,factor=factor)
                                value=(score(test),Y,op,test,chords)
                                offers.append(value)
                                if pending is None or value[0]<pending[0]:
                                    pending=value;save_progress()
                                if len(offers)==1:
                                    withheld,ind=observe(Y,[full[2]],np.linspace(0.,np.pi,2*lv['phases']+1).tolist())
                                    st.setdefault('independent_first_trial_after_two_grid_selection',[]).append(
                                        dict(scene=scene(Y),level=k,it=it,metrics=compact(ind),
                                        physical=ind['physical'][0],peaks=boundary_and_sections(Y,withheld[0])))
                                    save_progress()
                        except FAIL as ex:
                            st['trials'].append(dict(level=k,it=it,choice=idx,factor=factor,error=str(ex)))
                save()
                if not offers:break
                _,S,op,merit,chords=min(offers,key=lambda z:z[0]);st['accepted'].append(op);pending=None;save_progress()
                print('accepted full central Cartesian secant improvement',k,it,op['method'],compact(merit),chords[-1],flush=True)
            reports=[]
            for i,o in enumerate(full):
                obs,merit=observe(S,[o],ph if i<2 else np.linspace(0.,np.pi,2*lv['phases']+1).tolist())
                parts=boundary_and_sections(S,obs[0])
                reports.append(dict(metrics=compact(merit),closed=merit['physical'][0],material=parts,
                                    registration_invariants=angular_registration_invariants(obs[0],S.orbit(obs[0].y,obs[0].p,0.)['six'])))
                print('actual independent complete-shell result',k,i,compact(merit),parts['entire'],flush=True)
            st['stages'].append(reports);st['exports']=write_meshes(S,full[-1],[0.,np.pi/2,np.pi],out,snapshot);save()
            end=spaces(S,basis,rules['holdout'])['initial'];checked=[]
            for sign in ('upper','lower'):
                y0,p0,y1,p1=end[sign+'_site'];j,l,r=end[sign+'_calibration']
                try:
                    bound=bound_pair(F,y0,y1,p0,p1,j,(l,r),rules['directed_subdivisions'])
                    checked.append(dict(side=sign,bound=bound,numerical_chord=end[sign+'_actual_chord']))
                except (ValueError,ArithmeticError) as ex:
                    checked.append(dict(side=sign,unresolved=str(ex)))
            st.setdefault('material_certificates_at_independent_peaks',[]).append(checked);save()
            print('directed intrinsic distance at the two held-out chord peaks',k,checked,flush=True)
        st['status']='finite calibrated endpoint and whole physical search completed'
    except (Budget,*FAIL) as ex:
        st['status']=('budget at ' if isinstance(ex,Budget) else 'unresolved ')+str(ex)
        if pending is not None:
            _,S,op,merit,_=pending
            st['accepted'].append(op)
            st['last_two_grid_acceptance_before_stop']=dict(scene=scene(S),metrics=compact(merit))
            pending=None;save_progress()
            print('saved verified two-grid spatial change before termination',op['method'],compact(merit),flush=True)
    finally:
        st['calls']=dict(book.calls);st['costs']=dict(book.work);save();print(st.get('status'),len(st['accepted']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('first','second','last','normalized','config'):p.add_argument('--'+key,required=True,type=Path)
    p.add_argument('--projector',type=Path);p.add_argument('--transport',type=Path);args=p.parse_args()
    solve(json.loads(args.config.read_bytes()),args)
