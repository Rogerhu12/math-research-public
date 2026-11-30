"""Resume the measured broad shell and solve using finite full-ring normalization and convex rate cuts."""
import argparse,hashlib,json,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import put,sha,raw
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_move_the_complete_ungripped_cylinder_on_the_same_material import WaistTranslation,hard_paths
from r935_exact_center_curvature_correction_on_the_actual_shell import Repaired
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface
from r935_solve_the_whole_actual_broad_shoulder import observe,observer,FAIL
from r935_closed_latitude_curvature_and_all_cartesian_columns import candidates,check,body
from r935_public_all_coefficients_periodic_spatial_solve import linear_system,jac_check
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot
from r935_whole_shell_search_on_the_bounded_flat_return_material import geometry_passes
from r935_wide_turn_physical_restoration_on_the_same_complete_material import improves,compact,metrics
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import RestoreFlat,Projected,make_projection
from r935_finite_metric_cones_for_whole_latitudes import SupportedBasis,FinitePose,search,fixed_label_check


def replay(S,path,cfg):
    art=cfg['latest']
    if path.stat().st_size!=art['size'] or hashlib.sha256(path.read_bytes()).hexdigest()!=art['sha256']:
        raise ValueError('incorrect whole curvature and motion return')
    with zipfile.ZipFile(path) as z:
        names=[a for a in z.namelist() if a.split('/')[-1]=='summary.json']
        if len(names)!=1:raise ValueError('missing original solver summary')
        st=json.loads(z.read(names[0]))
    if st['material']!=S.base.tag() or st['second']['run']!=cfg['pose']['run']:
        raise ValueError('wrong registered surface or frozen metric')
    for a in st['accepted']:
        if a.get('kind')=='waist':S=WaistTranslation(S,a['xy'],*a['window'])
        elif a.get('kind')=='exact curvature repair':S=Repaired(S,a['fields'])
        else:S=Surface(S,Basis(*a['grid']),a['q'])
    debit=None
    if st.get('status')=='complete finite original material and both registered phases' and st['levels']:
        e=st['levels'][-1][-1]['parts']['entire']
        T=S.orbit(np.array([e['y']]),np.array([e['phi']]),0.)['six'][0,1:3]
        debit=float(np.max(abs(T@T.T-e['actual_Gram'])))
        if not np.isfinite(debit) or debit>3e-10:raise ArithmeticError('restored final material Gram disagrees')
    return S,dict(run=art['run'],archive=art['id'],status=st['status'],inherited=len(st['accepted']),
                  operations=[a.get('kind','Cartesian') for a in st['accepted']],gram_debit=debit,
                  last_contact_indices=[[dict(phase_index=i,**b) for i,p in enumerate(v['physical']['phases'])
                    for b in p['both_ordered_balls'] if b['squared_clearance']<0] for v in st['levels'][-1]] if st['levels'] else [])


def score(row):
    m=metrics(row)
    return (not geometry_passes(row['physical']),8*m[0]+m[1]+.3*m[2],m[3])


def assess(old,new):
    return bool(improves(new,old))


def merge_knots(primary,other):
    nodes=list(primary)
    for value in other:
        if all(abs(value-z)>8e-15 for z in nodes):nodes.append(value)
    return np.asarray(sorted(nodes))


def finite_table_row(tab):
    return dict(radial_knots=tab['knots'].tolist(),angular_modes=tab['modes'],raw_speed_min=tab['raw_speed_min'],
                orientation_floor=tab['lower'],original_mean_lengths=tab['mean_lengths'],
                hard_data_before_override=tab['real_hard_fit_debit'],
                conversion_and_roundoff_certified=tab['conversion_and_roundoff_certified'])


def run(cfg,first,second,last):
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(exist_ok=True,parents=True)
    F=Material(book,cfg['panels']);S,h1=restore(F,first,cfg);S,h2=pose_history(S,second,cfg);S,h3=replay(S,last,cfg)
    st=dict(material=F.tag(),parent=[h1,h2,h3],accepted=[],trials=[],steps=[],tables=[],stages=[],
            fixed_complete_return=False,whole_qualification=False,continuous=False)
    save=lambda:put(out/'summary.json',st)
    print('physical source replay',h3,flush=True);save()
    exact=False
    try:
        for k,lv in enumerate(cfg['levels']):
            knots=np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B])
            full=Basis(knots,lv['angular_modes']);nets=[observer(book,lv,cfg,full,F,j) for j in range(3)]
            # Retain every material point and phase of the former signed-ball failure. Added radial points
            # retain the old shell rings, old angular labels and the stationary disk's triangulation order.
            pv=cfg['previous_grid'];bp=Basis(np.unique(np.r_[np.linspace(0.,1.,pv['radial_intervals']+1),A,B]),pv['angular_modes'])
            prior_work=observer(book,pv,cfg,bp,F,0);prior_check=observer(book,pv,cfg,bp,F,1)
            extra=nets[0].y
            nets[0]=prior_work;nets[0].y=merge_knots(nets[0].y,extra)
            named_y=cfg['curvature_sites_y'];named_p=cfg['curvature_sites_p']
            ph=list(np.linspace(0.,np.pi,lv['phases']))+list(np.linspace(0.,np.pi,pv['phases']))
            for old in (prior_work,prior_check):
                ph+=list(np.remainder(np.asarray(cfg['named_curvature_p'])-old.p[0],2*np.pi))
            for o in nets[:2]:
                o.y=merge_knots(o.y,named_y);h=np.diff(o.y);o.wy=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
                ph+=[float(np.min(np.remainder(v-o.p,2*np.pi))) for v in named_p]
                o.id=['actual projected shell and previous extrema',o.id,o.y.tolist()]
            ph=sorted(set(b for b in ph if 0<=b<=np.pi))
            gr,active=observe(S,nets[:2],ph)
            def record(candidate,meta,offers,keep_flat):
                meta=dict(meta)
                meta.setdefault('parent_scene',sha(raw(S.tag())))
                try:
                    gg,row=observe(candidate,nets[:2],ph);accept=assess(active,row)
                    report=dict(k=k,**meta,eligible=accept,finite_geometry=geometry_passes(row['physical']),**compact(row))
                    if accept:offers.append((score(row),candidate,gg,row,meta,keep_flat))
                except FAIL as ex:report=dict(k=k,**meta,error=str(ex))
                st['trials'].append(report)
            def choose(offers):
                nonlocal S,gr,active,exact
                if not offers:return False
                _,S,gr,active,meta,exact=min(offers,key=lambda o:o[0])
                st['accepted'].append(dict(k=k,operation=meta,exact_flat=exact,scene=sha(raw(S.tag()))))
                st['fixed_complete_return']=exact
                print('accepted complete fixed-material shell',meta['method'],compact(active),flush=True);save()
                return True
            warm=[];full_branches=[]
            fields=[(S,None,exact)]
            if not exact and k==0:fields.extend((RestoreFlat(S,v),v,True) for v in lv['restore_start'])
            for shell,start,kept in fields:
                if start is not None:record(shell,dict(method='restore actual fixed flat return',start=start),warm,True)
                settings=dict(lv['fit'],exact_flat=kept)
                try:tab=make_projection(shell,settings)
                except FAIL as ex:
                    st['tables'].append(dict(k=k,restore_start=start,error=str(ex)));continue
                st['tables'].append(dict(k=k,restore_start=start,**finite_table_row(tab)))
                for ang,scale in lv['projection_fractions']:
                    try:P=Projected(shell,tab,ang,scale,settings)
                    except FAIL as ex:
                        st['trials'].append(dict(k=k,start=start,angle=ang,scale=scale,error=str(ex)));continue
                    meta=dict(parent_scene=sha(raw(S.tag())),method='full-ring registered and scaled actual physical projection',start=start,
                              angle=ang,scale=scale,settings=settings)
                    if ang==1. and scale==1.:
                        try:
                            gg,zp=observe(P,nets[:2],ph);ok=assess(active,zp)
                            st['trials'].append(dict(k=k,**meta,eligible=ok,**compact(zp)))
                            if ok:warm.append((score(zp),P,gg,zp,meta,kept))
                            full_branches.append((score(zp),P,gg,zp,meta,kept))
                        except FAIL as ex:st['trials'].append(dict(k=k,**meta,error=str(ex)))
                    else:record(P,meta,warm,kept)
                save()
            choose(warm)
            if full_branches:
                # A full per-ring correction can lower G while initially worsening E or a contact.
                # Pay its coupled finite pose on the same world before discarding the branch.
                _,P,gg,zp,pmeta,keep=min(full_branches,key=lambda z:z[0])
                if P.tag()!=S.tag():
                    pb=SupportedBasis(knots,lv['angular_modes'],keep);alts=[]
                    for axis in lv['branch_axes']:
                        val,row=search(P,gg,pb,axis,lv['cones']);st['steps'].append(dict(k=k,branch=pmeta,**row))
                        if val is None:continue
                        for frac in lv['pose_fractions']:
                            q=frac*val[0];W=FinitePose(P,pb,axis,q)
                            err=fixed_label_check(P,W,gg)
                            if np.isfinite(err) and err<2e-8:
                                record(W,dict(method='coupled circumference correction and finite pose',
                                        parent_scene=pmeta['parent_scene'],projection=pmeta,axis=axis,grid=pb.name,coef=q.tolist(),
                                        sampled_eta_at_full_scale=val[1],identity_debit=err),alts,keep)
                    choose(alts);save()
            for iteration in range(lv['iterations']):
                bas=SupportedBasis(knots,lv['angular_modes'],exact);pose=[]
                for axis in lv['axes']:
                    val,report=search(S,gr,bas,axis,lv['cones']);st['steps'].append(dict(k=k,iteration=iteration,**report))
                    if val is None:continue
                    co,eta=val
                    for fraction in lv['pose_fractions']:
                        q=co*fraction;W=FinitePose(S,bas,axis,q);err=fixed_label_check(S,W,gr)
                        if not np.isfinite(err) or err>2e-8:
                            st['trials'].append(dict(k=k,method='finite pose full Gram identity',axis=axis,error=err));continue
                        record(W,dict(method='finite cone pose',axis=axis,grid=bas.name,coef=q.tolist(),
                                      sampled_eta_at_full_scale=eta,identity_debit=err),pose,exact)
                acted=choose(pose);save()
                # These all-coefficient Cartesian directions address radial metric errors beyond ring motions.
                # Partial and complete normalizations of each real trial are observed independently.
                ds=linear_system(gr,S,bas)
                fd=list(jac_check(gr,ds,S,bas,cfg['directions'][:1],cfg['signed_step']))
                fd+=list(check(S,gr,ds,bas,cfg['directions'][1],cfg['signed_step']))
                st['steps'].append(dict(k=k,iteration=iteration,actual_spatial_checks=fd));save()
                if not np.isfinite(fd).all() or max(fd)>cfg['jac_tol']:
                    print('full raw Cartesian signed check failed',fd,flush=True);break
                mode=candidates(S,gr,ds,bas,active['physical'],lv)
                raw_offers=[];offers=[]
                for j,(v,_info) in enumerate(mode):
                    for frac in lv['spatial_fractions']:
                        q=frac*v;W=Surface(S,bas,q)
                        meta=dict(parent_scene=sha(raw(S.tag())),method='periodic Cartesian field',grid=bas.name,coef=q.tolist(),direction=j,fraction=frac)
                        try:
                            gg,rr=observe(W,nets[:2],ph);ok=assess(active,rr)
                            st['trials'].append(dict(k=k,method=meta['method'],direction=j,fraction=frac,eligible=ok,**compact(rr)))
                            if ok:offers.append((score(rr),W,gg,rr,meta,exact))
                            raw_offers.append((score(rr),W,meta))
                        except FAIL as ex:st['trials'].append(dict(k=k,direction=j,fraction=frac,error=str(ex)))
                for _,W,meta in sorted(raw_offers,key=lambda v:v[0])[:lv['reproject_shapes']]:
                    settings=dict(lv['fit'],exact_flat=exact)
                    try:tab=make_projection(W,settings)
                    except FAIL as ex:
                        st['tables'].append(dict(k=k,direction=meta['direction'],error=str(ex)));continue
                    st['tables'].append(dict(k=k,iteration=iteration,direction=meta['direction'],
                                             fraction=meta['fraction'],**finite_table_row(tab)))
                    for ang,scale in lv['spatial_projection']:
                        try:P=Projected(W,tab,ang,scale,settings)
                        except FAIL as ex:
                            st['trials'].append(dict(k=k,direction=meta['direction'],angle=ang,scale=scale,error=str(ex)));continue
                        record(P,dict(meta,method='project a changed whole surface',angle=ang,scale=scale,settings=settings),
                               offers,exact)
                if not choose(offers) and not acted:break
            level=[]
            for j,net in enumerate(nets):
                gg,zz=observe(S,[net],ph if j<2 else np.linspace(0.,np.pi,2*lv['phases']+1).tolist());g=gg[0]
                pieces=boundary_and_sections(S,g);info=body(S.orbit(g.y,g.p,0.)['six'],g,F)['stats']
                level.append(dict(metrics=compact(zz),true_physical=zz['physical'][0],pieces=pieces,curvature=info))
                print('all physical Gram and opposite-phase separation',k,j,compact(zz),pieces['entire'],flush=True)
            st['stages'].append(level)
            st['exports']=write_meshes(S,nets[-1],[0.,np.pi/2,np.pi],out,snapshot);save()
        st['status']='completed finite retraction and full real Cartesian search'
    except Budget as ex:st['status']='budget reached at '+str(ex)
    except FAIL as ex:st['status']='unresolved '+str(ex)
    finally:
        st['costs']=dict(book.work);st['calls']=dict(book.calls);save();print(st.get('status'),len(st['accepted']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--first',type=Path,required=True);p.add_argument('--second',type=Path,required=True)
    p.add_argument('--last',type=Path,required=True);p.add_argument('--config',type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.first,a.second,a.last)
