"""Continue the real normalized shell with all finite-projector shape columns on the same target."""
import argparse,hashlib,json,zipfile
from pathlib import Path
import numpy as np
from r885_complete_named_scientific_operands import put,sha,raw as canonical_json
from r935_actual_broad_shoulder_and_shared_closed_material import Material,A,B
from r935_continue_the_actual_broad_shoulder_with_full_latitude_motion import restore,boundary_and_sections
from r935_continue_the_broad_shoulder_with_curvature_and_image_restoration import pose_history
from r935_solve_the_normalized_full_rings_on_the_actual_broad_shoulder import replay,score,merge_knots
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import Projected,RestoreFlat,make_projection
from r935_finite_metric_cones_for_whole_latitudes import FinitePose,SupportedBasis
from r935_exact_center_curvature_correction_on_the_actual_shell import Repaired
from r935_whole_core_sparse_cartesian_spline_differential import Basis,Surface
from r935_adjacent_material_pair_and_source_normal_restoration import proposals as repair
from r935_projected_shape_columns_for_all_gram_curvature_and_contact_rows import assembly,finite_directions
from r935_spectral_supports_for_the_projected_cartesian_step import spectral_step,finite_material_polar_steps
from r935_compare_both_geometric_derivatives_of_the_finite_projector import check,trial
from r935_solve_the_whole_actual_broad_shoulder import observer,observe,FAIL
from r935_whole_shell_search_on_the_bounded_flat_return_material import geometry_passes
from r935_wide_turn_physical_restoration_on_the_same_complete_material import improves,compact
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_postregistered_shell_and_clamped_spatial_jets import snapshot


def json_ready(value):
    if isinstance(value,np.generic):return value.item()
    if isinstance(value,np.ndarray):return json_ready(value.tolist())
    if isinstance(value,dict):return {k:json_ready(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):return [json_ready(v) for v in value]
    return value


def scene(S):return sha(canonical_json(S.tag()))


def registered_parent(S,path,req):
    if path.stat().st_size!=req['size'] or hashlib.sha256(path.read_bytes()).hexdigest()!=req['sha256']:
        raise ValueError('wrong complete normalized solver archive')
    with zipfile.ZipFile(path) as z:
        name=[n for n in z.namelist() if n.split('/')[-1]=='summary.json']
        if len(name)!=1:raise ValueError('unidentified physical state file')
        state=json.loads(z.read(name[0]))
    if state['material']!=S.base.tag() or state['parent'][2]['run']!=req['previous_run']:
        raise ValueError('different frozen broad material or different 38-operation input')
    for t in state['trials']:
        if 'angle' not in t and 'scale' not in t and t.get('method')!='coupled circumference correction and finite pose':continue
        p=t.get('projection',{})
        print('saved normalized parent trial',dict(k=t.get('k'),method=t.get('method'),angle=t.get('angle',p.get('angle')),
              scale=t.get('scale',p.get('scale')),restore_start=t.get('start',p.get('start')),axis=t.get('axis'),
              finite_geometry=t.get('finite_geometry'),eligible=t.get('eligible'),eta=t.get('eta'),curvature=t.get('curvature'),
              ordered_ball=t.get('ball_slack'),separated_images=t.get('full_image'),error=t.get('error')),flush=True)
    scenes={scene(S):S}
    def projected(history,m):
        if m.get('start') is not None:history=RestoreFlat(history,m['start'])
        tab=make_projection(history,m['settings'])
        return Projected(history,tab,m['angle'],m['scale'],m['settings'])
    for k in state['accepted']:
        m=k['operation'];prev=scenes[m['parent_scene']];typ=m['method']
        if typ=='restore actual fixed flat return':S=RestoreFlat(prev,m['start'])
        elif typ=='full-ring registered and scaled actual physical projection':S=projected(prev,m)
        elif typ=='finite cone pose':S=FinitePose(prev,SupportedBasis(*m['grid']),m['axis'],m['coef'])
        elif typ=='coupled circumference correction and finite pose':
            S=FinitePose(projected(prev,m['projection']),SupportedBasis(*m['grid']),m['axis'],m['coef'])
        elif typ in ('periodic Cartesian field','project a changed whole surface'):
            S=Surface(prev,SupportedBasis(*m['grid']),m['coef'])
            if typ=='project a changed whole surface':S=projected(S,m)
        else:raise ValueError('unknown accepted actual physical update')
        key=scene(S)
        if key!=k['scene']:raise ValueError('restored exact coefficient or projected chart differs')
        scenes[key]=S
    debit=None
    if state.get('status')=='completed finite retraction and full real Cartesian search' and state['stages']:
        e=state['stages'][-1][-1]['pieces']['entire'];t=S.orbit(np.array([e['y']]),np.array([e['phi']]),0.)['six'][0,1:3]
        debit=float(np.max(abs(t@t.T-e['actual_Gram'])))
        if not np.isfinite(debit) or debit>5e-10:raise ArithmeticError('parent terminal held-out Gram mismatch')
    return S,bool(state.get('fixed_complete_return',False)),dict(run=req['run'],status=state['status'],
             saved_updates=len(state['accepted']),active_scene=scene(S),original_gram_debit=debit)


def whole_grids(book,level,cfg,bas,F,quick):
    grids=[observer(book,level,cfg,bas,F,n) for n in range(3)]
    old=cfg['previous_grid'];oldbasis=Basis(np.unique(np.r_[np.linspace(0.,1.,old['radial_intervals']+1),A,B]),old['angular_modes'])
    prior=[observer(book,old,cfg,oldbasis,F,n) for n in (0,1)]
    ph=list(np.linspace(0.,np.pi,level['phases']))
    if not quick:
        grids[0]=prior[0];ph+=list(np.linspace(0.,np.pi,old['phases']))
        for prev in prior:ph+=list(np.remainder(np.asarray(cfg['named_curvature_p'])-prev.p[0],2*np.pi))
        last=cfg['last_grid']
        bk=Basis(np.unique(np.r_[np.linspace(0.,1.,last['radial_intervals']+1),A,B]),last['angular_modes'])
        recent=[observer(book,last,cfg,bk,F,n) for n in (0,1)]
        grids[0].y=merge_knots(grids[0].y,recent[0].y)
        ph+=list(np.linspace(0.,np.pi,last['phases']))
        for oldnet in (grids[0],recent[1]):
            ph+=[float(np.min(np.remainder(p-oldnet.p,2*np.pi))) for p in cfg['previous_projection_angles']]
    named_y=cfg['curvature_sites_y']
    for o in grids[:2]:
        o.y=merge_knots(o.y,named_y);h=np.diff(o.y);o.wy=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
        o.id=['full-projector Cartesian solver',o.id,o.y.tolist()]
        if not quick:ph+=[float(np.min(np.remainder(v-o.p,2*np.pi))) for v in cfg['curvature_sites_p']]
    return grids,sorted(set(b for b in ph if 0<=b<=np.pi))


def run(cfg,first,second,last,proj):
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(cfg['output']);out.mkdir(exist_ok=True,parents=True)
    F=Material(book,cfg['panels']);S,h1=restore(F,first,cfg);S,h2=pose_history(S,second,cfg);S,h3=replay(S,last,cfg)
    S,exact,h4=registered_parent(S,proj,cfg['normalized'])
    st=dict(material=F.tag(),source=[h1,h2,h3,h4],accepted=[],trials=[],operators=[],stages=[],
            whole_qualification=False,continuous=False)
    save=lambda:put(out/'summary.json',json_ready(st))
    print('replayed actual complete normalized shell',h4,flush=True);save()
    try:
        for k,lv in enumerate(cfg['levels']):
            knots=np.unique(np.r_[np.linspace(0.,1.,lv['radial_intervals']+1),A,B])
            bas=SupportedBasis(knots,lv['angular_modes'],exact)
            validation,all_ph=whole_grids(book,lv,cfg,bas,F,False)
            training,train_ph=whole_grids(book,lv,cfg,bas,F,True)
            gr,base=observe(S,validation[:2],all_ph)
            def choose(items):
                nonlocal S,gr,base
                if not items:return False
                _,S,gr,base,op=min(items,key=lambda z:z[0]);st['accepted'].append(dict(k=k,operation=op,tag=scene(S)))
                save();print('accepted normalized physical correction',op['method'],compact(base),flush=True);return True
            repairs=[]
            for candidate,patches,record in repair(S,gr,lv['repair'],B if exact else 1.):
                gg,rr=observe(candidate,validation[:2],all_ph);ok=improves(rr,base)
                st['trials'].append(dict(k=k,method='source-normal pair correction',eligible=ok,record=record,**compact(rr)))
                if ok:repairs.append((score(rr),candidate,gg,rr,dict(method='source-normal pair correction',
                                           parent=scene(S),patches=patches)))
            choose(repairs)
            for it in range(lv['iterations']):
                rawbase=Surface(S,bas,np.zeros((bas.size,3)))
                settings=dict(lv['fit'],exact_flat=exact);tab=make_projection(rawbase,settings)
                initial=[]
                for af,sf in lv['normalizations']:
                    try:W=Projected(rawbase,tab,af,sf,settings)
                    except FAIL as ex:
                        st['trials'].append(dict(k=k,it=it,angle=af,scale=sf,error=str(ex)));continue
                    gg,rr=observe(W,training[:2],train_ph)
                    initial.append((score(rr),W,gg,rr))
                if not initial:break
                _,W,gg,rr=min(initial,key=lambda v:v[0]);opts=[]
                meta0=dict(parent=scene(S),method='finite original-derivative projection',grid=bas.name,settings=settings,
                           angle=W.angle,scale=W.scale)
                g0,z0=observe(W,validation[:2],all_ph);base_good=improves(z0,base)
                st['trials'].append(dict(k=k,it=it,method=meta0['method'],eligible=base_good,**compact(z0)))
                if base_good:opts.append((score(z0),W,g0,z0,meta0))
                J,r,details=assembly(W,bas,gg,rr['physical'],lv)
                proofs=[check(W,bas,gg,J,details,s,cfg['signed_step']) for s in cfg['directions']]
                op=dict(k=k,it=it,matrices=[dict(shape=list(a.shape),nonzero=a.nnz) for a in J],checks=proofs,
                        grid=bas.name,normalization=[W.angle,W.scale],diameter_pairs=details['diameter_pairs'],
                        true_contacts=details['contact'],true_holds=details['hold'],active_curvature_counts=[len(v) for v in details['curved_nodes']],
                        column_norms=[np.sqrt(np.asarray(a.multiply(a).sum(axis=0))).ravel().tolist() for a in J])
                st['operators'].append(op);save()
                print('actual projector Jacobians',op['matrices'],proofs,flush=True)
                maxerr=max(v['relative'] for a in proofs for v in a['blocks'])
                if not all(np.isfinite([v['relative'],v['max_debit']]).all() for a in proofs for v in a['blocks']) or maxerr>cfg['jac_tol']:
                    choose(opts);print('failed signed projector check',maxerr,flush=True);break
                finite,op['post_polar']=finite_material_polar_steps(W,bas,gg,lv['post_polar'])
                for method,direction,check_debit in finite:
                    for fraction in lv['fractions']:
                        coef=fraction*direction
                        Y=Surface(W,bas,coef)
                        try:
                            gy,zy=observe(Y,validation[:2],all_ph);ok=improves(zy,base)
                            st['trials'].append(dict(k=k,it=it,method=method,fraction=fraction,eligible=ok,
                                              finite_geometry=geometry_passes(zy['physical']),**compact(zy)))
                            if ok:opts.append((score(zy),Y,gy,zy,dict(meta0,method='fixed-material field after projection',
                                                  direction_method=method,co=coef.tolist(),full_scale_check=check_debit)))
                        except FAIL as ex:st['trials'].append(dict(k=k,it=it,method=method,fraction=fraction,error=str(ex)))
                cand=finite_directions(J,r,bas,lv,W);lp,rec=spectral_step(J,r,bas,gg,details,lv)
                op['spectral_cuts']=rec
                if lp is not None:cand.insert(0,(lp,dict(method='spectral supports')))
                for j,(co,how) in enumerate(cand):
                    for f in lv['fractions']:
                        q=f*co
                        try:
                            Y=trial(W,bas,q);gy,zy=observe(Y,validation[:2],all_ph);ok=improves(zy,base)
                            st['trials'].append(dict(k=k,it=it,method='projected Cartesian update',direction=j,scale=f,
                                          eligible=ok,finite_geometry=geometry_passes(zy['physical']),**compact(zy)))
                            if ok:opts.append((score(zy),Y,gy,zy,dict(meta0,method='projected Cartesian update',co=q.tolist(),
                                                               direction=j,factor=f,operator=how)))
                        except FAIL as ex:st['trials'].append(dict(k=k,it=it,direction=j,scale=f,error=str(ex)))
                if not choose(opts):break
            stage=[]
            for n,o in enumerate(validation):
                gg,rr=observe(S,[o],all_ph if n<2 else np.linspace(0.,np.pi,2*lv['phases']+1).tolist())
                parts=boundary_and_sections(S,gg[0])
                stage.append(dict(metrics=compact(rr),pieces=parts,whole=rr['physical'][0]));print('finite independent full check',
                                         k,n,compact(rr),parts['entire'],flush=True)
            st['stages'].append(stage);st['exports']=write_meshes(S,validation[-1],[0.,np.pi/2,np.pi],out,snapshot);save()
        st['status']='completed finite true-projector search'
    except Budget as ex:st['status']='budget at '+str(ex)
    except FAIL as ex:st['status']='unresolved '+str(ex)
    finally:
        st['costs']=dict(book.work);st['calls']=dict(book.calls);save();print(st.get('status'),len(st['accepted']),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('first','second','last','proj','config'):p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_bytes()),a.first,a.second,a.last,a.proj)
