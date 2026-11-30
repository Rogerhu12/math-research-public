"""Continue the complete broad-shoulder shell with coupled radial transfer, longitude shift and three physical translations."""
import argparse,hashlib,json,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import put
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_solve_the_normalized_full_rings_on_the_actual_broad_shoulder import replay,score,merge_knots
from r935_solve_the_same_metric_inside_the_complete_ring_projection import registered_parent,whole_grids,scene,json_ready
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import Projected,make_projection,target
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis,FinitePose,search,fixed_label_check
from r935_whole_core_sparse_cartesian_spline_differential import Surface
from r935_exact_center_curvature_correction_on_the_actual_shell import Repaired
from r935_compare_both_geometric_derivatives_of_the_finite_projector import trial as projected_trial
from r935_solve_the_whole_actual_broad_shoulder import observe,FAIL
from r935_wide_turn_physical_restoration_on_the_same_complete_material import improves,compact
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_radial_transport_of_normalized_physical_latitudes import RadiusTransport,match_length_clock
from r935_true_physical_rows_for_five_radius_transport_fields import real_rows,full_check,directions,scan_actual_short_pairs,latitude_modes


def full_parent(S,path,req):
    if path.stat().st_size!=req['size'] or hashlib.sha256(path.read_bytes()).hexdigest()!=req['sha256']:
        raise ValueError('wrong projected Cartesian science archive')
    with zipfile.ZipFile(path) as z:
        files=[p for p in z.namelist() if p.split('/')[-1]=='summary.json']
        if len(files)!=1:raise ValueError('missing complete projected Cartesian state')
        state=json.loads(z.read(files[0]))
    if state['material']!=S.base.tag() or state['source'][-1]['active_scene']!=scene(S):
        raise ValueError('inconsistent projected Cartesian source geometry or metric')
    ancestors={scene(S):S}
    for e in state['accepted']:
        m=e['operation'];base=ancestors[m['parent']];method=m['method']
        if method=='source-normal pair correction':Y=Repaired(base,m['patches'])
        else:
            basis=SupportedBasis(*m['grid']);zero=Surface(base,basis,np.zeros((basis.size,3)))
            Z=Projected(zero,make_projection(zero,m['settings']),m['angle'],m['scale'],m['settings'])
            if method=='finite original-derivative projection':Y=Z
            elif method=='projected Cartesian update':Y=projected_trial(Z,basis,np.asarray(m['co']))
            elif method=='fixed-material field after projection':Y=Surface(Z,basis,m['co'])
            else:raise ValueError('unknown accepted projector action')
        if scene(Y)!=e['tag']:raise ValueError('changed restored projector coefficients')
        ancestors[scene(Y)]=Y;S=Y
    debit=None
    if state.get('status')=='completed finite true-projector search' and state['stages']:
        final=state['stages'][-1][-1]['pieces']['entire']
        T=S.orbit(np.array([final['y']]),np.array([final['phi']]),0.)['six'][0,1:3]
        debit=float(np.max(abs(T@T.T-final['actual_Gram'])))
        if not np.isfinite(debit) or debit>5e-10:raise ValueError('changed source terminal material Gram')
    return S,dict(run=req['run'],status=state.get('status'),updates=len(state['accepted']),scene=scene(S),gram_debit=debit)


def transport_debit(Y,grids):
    values=[]
    for g in grids:
        r=target(Y.base,g.y)[0]
        q,_,(t,p,_,_),U,_=Y.state(g.y,g.p)
        exact=np.einsum('nc,nc->n',U[:,2],U[:,2])
        tang=Y.orbit(g.y,g.p,0.)['six'][:,2]/r[:,None];now=np.einsum('nc,nc->n',tang,tang)
        values.append(float(np.max(abs(exact-now))))
    return values


def run(cfg,first,second,last,normalized,projector):
    b=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(parents=True,exist_ok=True)
    F=Material(b,cfg['panels']);S,h0=restore(F,first,cfg);S,h1=pose_history(S,second,cfg);S,h2=replay(S,last,cfg)
    S,protected,h3=registered_parent(S,normalized,cfg['normalized']);h3['scene']=scene(S)
    lineage=[h0,h1,h2,h3]
    if projector is not None:
        S,h4=full_parent(S,projector,cfg['projector']);lineage.append(h4)
    st=dict(material=F.tag(),parents=lineage,accepted=[],trials=[],operators=[],stages=[],
            whole_qualification=False,continuous=False)
    save=lambda:put(out/'summary.json',json_ready(st))
    save();print('complete unchanged material source',lineage[-1],flush=True)
    try:
        for k,lv in enumerate(cfg['levels']):
            knots=np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B]);basis=SupportedBasis(knots,lv['angular_modes'],protected)
            work,ph=whole_grids(b,lv,cfg,basis,F,False);train,tp=whole_grids(b,lv,cfg,basis,F,True)
            grd,base=observe(S,work[:2],ph)
            initial_modes=[latitude_modes(g,True) for g in grd]
            st.setdefault('original_latitude_decomposition',[]).append(dict(stage=k,scene=scene(S),grids=initial_modes))
            print('initial actual angle mean and nonzero modes',k,[{a:b for a,b in z.items() if a!='radii'} for z in initial_modes],flush=True)
            save()
            inspected,points=scan_actual_short_pairs(S,grd,lv['transport']['path_count'])
            st.setdefault('short_material_pairs',[]).append(inspected);save()
            if points:
                for nets,phases in ((work,ph),(train,tp)):
                    for net in nets[:2]:
                        net.y=merge_knots(net.y,[point[0] for point in points]);gap=np.diff(net.y)
                        net.wy=np.r_[gap[0],gap[:-1]+gap[1:],gap[-1]]/2
                        net.id=['intervening measured normal curvature',net.id,net.y.tolist()]
                        phases.extend(float(np.min(np.remainder(point[1]-net.p,2*np.pi))) for point in points)
                    phases[:]=sorted(set(v for v in phases if 0<=v<=np.pi))
                _,base=observe(S,work[:2],ph)
            for it in range(lv['iterations']):
                original=S;fit=dict(lv['fit'],exact_flat=protected);table=None;offers=[]
                for af,sf,match in lv['transport']['shape_projections']:
                    warm=original
                    if af or sf:
                        try:
                            if table is None:table=make_projection(original,fit)
                            warm=Projected(original,table,af,sf,fit)
                        except FAIL as ex:
                            st['trials'].append(dict(k=k,it=it,angle=af,scale=sf,error=str(ex)));continue
                    coef0=np.zeros((basis.radial_count,5));match_report=None
                    try:
                        if match:
                            coef0,match_report=match_length_clock(warm,basis,lv['transport']['match'])
                        W=RadiusTransport(warm,basis,coef0,centered=bool(match))
                        if match:
                            gz,rz=observe(W,work[:2],ph);accepted=bool(improves(rz,base))
                            st['trials'].append(dict(k=k,it=it,method='matched finite circumference',angle=af,scale=sf,
                                eligible=accepted,match=match_report,angular_decomposition=[latitude_modes(g) for g in gz],**compact(rz)))
                            if accepted:
                                event=dict(parent=scene(original),grid=basis.name,settings=fit,angle=af,scale=sf,
                                    co=coef0.tolist(),origin=W.origin.tolist(),centered=True,positive_floor=W.lower,
                                    direction=dict(method='matched finite circumference',match=match_report))
                                offers.append((score(rz),W,rz,event))
                        grids,rr=observe(W,train[:2],tp);model=real_rows(W,grids,rr['physical'],lv['transport'])
                        checks=[full_check(W,grids,model,v,cfg['signed_step']) for v in cfg['directions']]
                    except FAIL as ex:
                        st['operators'].append(dict(k=k,it=it,angle=af,scale=sf,error=str(ex)));save();continue
                    row=dict(k=k,it=it,angle=af,scale=sf,source=scene(original),columns=W.coefficients.size,checks=checks,
                             actual_metric_rows=model[0].shape[0],actual_physics_rows=model[3].shape[0],samples=model[5],
                             matched_length_clock=match_report)
                    st['operators'].append(row);save();print('five-field signed physical comparisons',row,flush=True)
                    if any(not np.isfinite(e['relative']) or e['relative']>cfg['jac_tol'] for c in checks for e in c):continue
                    for direction,meta in directions(W,model,lv['transport']):
                        for fraction in lv['fractions']:
                            try:
                                coef=coef0+fraction*direction;Y=RadiusTransport(warm,basis,coef,centered=bool(match))
                                debit=transport_debit(Y,grids)
                                if not np.isfinite(debit).all() or max(debit)>1e-9:raise ArithmeticError('actual transported circumferential Gram disagrees')
                                gz,rz=observe(Y,work[:2],ph);ok=bool(improves(rz,base))
                                st['trials'].append(dict(k=k,it=it,method=meta['method'],angle=af,scale=sf,fraction=fraction,
                                           eligible=ok,source_circumference_debit=debit,angular_decomposition=[latitude_modes(g) for g in gz],**compact(rz)))
                                if ok:
                                    event=dict(parent=scene(original),grid=basis.name,settings=fit,angle=af,scale=sf,
                                               co=coef.tolist(),origin=Y.origin.tolist(),centered=bool(match),positive_floor=Y.lower,direction=meta,
                                               initial_radius_match=match_report)
                                    offers.append((score(rz),Y,rz,event))
                            except FAIL as ex:
                                st['trials'].append(dict(k=k,it=it,method=meta['method'],fraction=fraction,error=str(ex)))
                    if match:
                        # At fixed h the old four-rate cone is an exact nonlinear finite shape update.
                        # It acts on the matched radius profile at this same material, with no second radial transfer.
                        try:best,rec=search(W,grids,basis,-1,lv['cones'])
                        except FAIL as ex:best,rec=None,dict(error=str(ex))
                        row['finite_four_rate_cones_after_radius_match']=rec
                        if best is not None:
                            change,measured=best
                            for fraction in lv['fractions']:
                                try:
                                    coef=coef0.copy();coef[:,1:]+=fraction*change
                                    Y=RadiusTransport(warm,basis,coef,centered=True)
                                    real=FinitePose(W,basis,-1,fraction*change)
                                    error=fixed_label_check(W,real,grids)
                                    for g in grids:
                                        compared=Y.orbit(g.y,g.p,0.)['six']-real.orbit(g.y,g.p,0.)['six']
                                        error=max(error,float(np.max(abs(compared))))
                                    if not np.isfinite(error) or error>2e-8:raise ArithmeticError('nested finite pose and five-field jets disagree')
                                    gz,rz=observe(Y,work[:2],ph);ok=bool(improves(rz,base))
                                    method='finite four-rate cone on the matched circumference profile'
                                    st['trials'].append(dict(k=k,it=it,method=method,angle=af,scale=sf,
                                         fraction=fraction,nested_debit=error,predicted_full_step=measured,
                                         eligible=ok,angular_decomposition=[latitude_modes(g) for g in gz],**compact(rz)))
                                    if ok:
                                        event=dict(parent=scene(original),grid=basis.name,settings=fit,angle=af,scale=sf,
                                                   co=coef.tolist(),origin=Y.origin.tolist(),centered=True,positive_floor=Y.lower,
                                                   direction=dict(method=method,fraction=fraction),initial_radius_match=match_report)
                                        offers.append((score(rz),Y,rz,event))
                                except FAIL as ex:
                                    st['trials'].append(dict(k=k,it=it,method='matched finite four-rate cone',
                                                            fraction=fraction,error=str(ex)))
                    save()
                if not offers:break
                _,S,base,event=min(offers,key=lambda z:z[0]);event['scene']=scene(S)
                st['accepted'].append(event);save();print('accepted full finite profile transport',event['direction']['method'],compact(base),flush=True)
            reports=[]
            for g,o in enumerate(work):
                gg,z=observe(S,[o],ph if g<2 else np.linspace(0.,np.pi,2*lv['phases']+1).tolist())
                sec=boundary_and_sections(S,gg[0])
                modes=latitude_modes(gg[0],True)
                reports.append(dict(whole=z['physical'][0],finite=compact(z),pieces=sec,angular_decomposition=modes))
                print('independent full material and closed shell',k,g,compact(z),sec['entire'],flush=True)
                print('terminal actual angle mean and nonzero modes',k,g,{a:b for a,b in modes.items() if a!='radii'},flush=True)
            st['stages'].append(reports);st['exports']=write_meshes(S,work[-1],[0.,np.pi/2,np.pi],out,snapshot);save()
        st['status']='complete finite profile-transport search'
    except Budget as ex:st['status']='budget at '+str(ex)
    except FAIL as ex:st['status']='unresolved '+str(ex)
    finally:
        st['calls']=dict(b.calls);st['costs']=dict(b.work);save();print(st.get('status'),len(st['accepted']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('first','second','last','normalized','config'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--projector',type=Path)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.first,a.second,a.last,a.normalized,a.projector)
