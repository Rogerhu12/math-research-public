"""Select measured length-matched space curves and repair their one closed shell on the new frozen metric."""
import argparse
from fractions import Fraction
from pathlib import Path
import hashlib
import json
from zipfile import ZipFile

import numpy as np

from r885_complete_named_scientific_operands import put,sha,raw
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import Material as Previous,B
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material,exact_budget
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis,SpatialSurface
from r935_three_direction_meridional_endpoint_moments_on_the_true_body import MomentSurface
from r935_solve_the_cross_shoulder_splines_and_opposite_image import KINDS,solve_step,merit,grid,row_summary
from r935_fixed_laplacian_and_finite_gram_curvature_measure_rows import evaluate,verify_rows
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import snapshot


GROUPS=KINDS+('laplace','tangent','weak')
FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def source(book,archive,F,basis,options):
    if archive.stat().st_size!=options['size'] or hashlib.sha256(archive.read_bytes()).hexdigest()!=options['sha256']:
        raise ValueError('wrong seven-step spatial source')
    with ZipFile(archive) as z:
        names=[p for p in z.namelist() if p.rsplit('/',1)[-1]=='summary.json']
        if len(names)!=1:raise ValueError('missing complete original spatial parameters')
        old=json.loads(z.read(names[0]))
    prev=Previous(book,96);q=np.asarray(old['q'],float)
    actual=sha(raw(SpatialSurface(prev,basis,q).tag()))
    if (old['material']!=prev.tag() or F.tag()==prev.tag() or len(old['accepted'])!=7 or
        len(old['steps'])!=options['trials'] or old['accepted'][-1]['scene']!=actual or old['checks'][-1]['scene']!=actual or
        raw(old['controls'])!=raw(basis.description)):
        raise ValueError('old spatial source, original metric, or new metric differs')
    costs=[sum(old['calls'].values()),sum(old['costs'].values())]
    if costs!=options['charged']:raise ValueError('original source accounting differs')
    return SpatialSurface(F,basis,q),dict(scene=actual,old_metric=prev.tag(),paid=costs,
        spatial_source=q.tolist(),actual_prior_changes=7,accepted_on_new_metric=0)


def run(cfg,archive,out,*,restore_source=source,make_seed=MomentSurface):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(cfg['seconds'],cfg['cache_mb'])
    F=Material(book,cfg['panels']);basis=WholeBasis(cfg['interior_knots'])
    put(out/'fixed-material.json',dict(material=F.tag(),descriptor=F.desc,
        shared_turn_nodes=F.metric_turn.u.tolist(),shared_turn_position_first_second=F.metric_turn.data.tolist(),
        exact_exposed_tangents='CV*(B-A)*(1,0) and CV*(B-A)*(0,-1)',
        finite_evaluation_roundoff_enclosed=False))
    restored=restore_source(book,archive,F,basis,cfg['actual_parent'])
    if len(restored)==2:
        original,prior=restored
        budget=book.unit('64 exact central material cells and the new rotational comparison',
                         [F.tag()],lambda:exact_budget(F))
    else:
        original,prior,budget=restored
        if budget['material']!=F.tag():raise ValueError('retained target budget belongs to another metric')
    zero=np.zeros(basis.count);S=SpatialSurface(original,basis,zero)
    screen=dict(cfg['extra_rows'],diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])),
                active_per_group=cfg['active_per_group'])
    state=dict(material=F.tag(),descriptor=F.desc,central_target_checks=budget,source=prior,experiment=cfg['identity'],
               trials=[],seeds=[],accepted=[],training=[],checks=[],whole_qualification=False,
               continuous_isometry_or_geometry_certificate=False)
    def save():
        if hasattr(original,'_cauchy_visits'):
            shots=state.setdefault('computed_full_ring_routes',{})
            for key,record in original._cauchy_visits.items():
                if key in shots:continue
                if 'error' in record:shots[key]=record;continue
                shots[key]=record['info'];arrays={k:v for k,v in record.items() if isinstance(v,np.ndarray)}
                np.savez_compressed(out/('whole-cauchy-'+key+'.npz'),**arrays)
        state['calls']=dict(book.calls);state['costs']=dict(book.work);put(out/'summary.json',state)
    print('NEW_ARCLENGTH_RADIUS_MATERIAL',F.tag(),budget,prior['scene'],cfg['identity'],flush=True);save()
    if not all(budget['checks'].values()):
        print('UNRESOLVED_CENTRAL_COMPARISON',budget['checks'],flush=True)
    limit=book.limit;book.limit-=cfg['terminal_reserve']
    def read(X,g,ph,gradient):
        def calc():
            result,rows=evaluate(X,g,ph,screen,derivatives=gradient);M=F.reference(g.y)['M']
            split=np.zeros(3);where=[None,None,None]
            for beta in ph:
                six=X.orbit(g.y[:,None],g.p[None,:],float(beta))['six']
                v,t=six[:,:,1,:],six[:,:,2,:];e=M[:,None,0,0];h=M[:,None,1,1]
                for i,arr in enumerate((np.sum(v*v,axis=-1)/e-1,np.sum(v*t,axis=-1)/np.sqrt(e*h),
                                        np.sum(t*t,axis=-1)/h-1)):
                    m=np.abs(arr);k,j=np.unravel_index(np.argmax(m),m.shape)
                    if m[k,j]>split[i]:
                        split[i]=float(m[k,j]);where[i]=[float(g.y[k]),float(g.p[j]),float(beta),float(arr[k,j])]
            result['three_component_peaks']=split.tolist();result['component_extrema']=where
            return result,rows
        return book.unit('new fixed arclength radius and its actual 3D shell including all three Gram components',
                         [X.tag(),g.id,list(ph),screen,gradient],calc)
    def readings(X,nets,ph,grad=False):return [read(X,g,ph,grad) for g in nets]
    def short(v):return dict(row_summary(v),components=v['three_component_peaks'],locations=v['component_extrema'])
    def okay(v):return v['duplicates']==0 and v['seam']<cfg['seam_limit'] and all(x==2 for x in v['topology'])
    def held():
        g=grid(F,cfg['holdout'],'independent');ph=np.asarray(cfg['holdout_phases'])*np.pi
        row,_=read(S,g,ph,False)
        physical=[]
        for beta in ph:
            full=snapshot(S,g.y,g.p,float(beta),g.order)
            physical.append({k:v for k,v in full.items() if k not in ('complete_six','triangles')})
        state['checks'].append(dict(scene=sha(raw(S.tag())),shape=S.q.tolist(),observations=row,physical=physical))
        print('INDEPENDENT_ACTUAL_ARCLENGTH_SHELL',len(state['accepted']),short(row),flush=True);save()
        return g
    try:
        first=cfg['levels'][0];nets=[grid(F,g,0) for g in first['grids']];ph=np.pi*np.asarray(first['phases'])
        winner=None
        queue=[(None,0.)]+[(opt,a) for opt in cfg['moment_options'] for a in cfg['amplitudes']]
        for option,amount in queue:
            try:
                Y=original if option is None else make_seed(original,option,amount)
                X=SpatialSurface(Y,basis,zero);values=[v[0] for v in readings(X,nets,ph)]
                scores=[merit(v,cfg['merit'],GROUPS) for v in values]
                item=dict(option=option,amplitude=amount,scene=sha(raw(X.tag())),accuracy=None if option is None else Y.report,
                          measurements=[short(v) for v in values],scores=scores)
                if all(okay(v) for v in values) and (winner is None or max(scores)<winner[0]):
                    winner=max(scores),X,item
                    S=X;state['selection']=item
                print(cfg.get('seed_message','TRUE_ENDPOINT_MOMENT_SHAPE'),option,amount,item['measurements'],flush=True)
            except FAIL as exc:
                item=dict(option=option,amplitude=amount,error=repr(exc))
                print(cfg.get('seed_unavailable_message','MOMENT_SHAPE_UNAVAILABLE'),option,amount,repr(exc),flush=True)
            state['seeds'].append(item);save()
        if winner is None:raise ArithmeticError('no complete regular starting world for the new fixed material')
        _,S,state['selection']=winner
        if hasattr(S.parent,'path'):
            v=S.parent.path
            np.savez_compressed(out/'selected-complete-cauchy-trajectory.npz',**{k:t for k,t in v.items() if isinstance(t,np.ndarray)})
        save();held()
        checks=book.unit('two signed independent integral and vector directions on the new target',
                   [S.tag(),nets[0].id,cfg['jacobian_step']],lambda:verify_rows(S,cfg,nets[0]))
        state['signed_derivatives']=checks;save()
        print('REGISTERED_ARCLENGTH_DERIVATIVE_CHECKS',checks,flush=True)
        if max(z['maximum'] for row in checks for z in row['groups'].values())>cfg['jacobian_tolerance']:
            raise ArithmeticError('actual signed directions exceed the Jacobian limit')
        for level,group in enumerate(cfg['levels']):
            nets=[grid(F,g,level) for g in group['grids']];ph=np.pi*np.asarray(group['phases'])
            for it in range(group['iterations']):
                result=readings(S,nets,ph,True);base=[v[0] for v in result];rows=[r for _,field in result for r in field]
                scores=[merit(v,cfg['merit'],GROUPS) for v in base];best=None
                state['training'].append(dict(level=level,it=it,base=base,models=[]));save()
                for j,weights in enumerate(group['objectives']):
                    d,model=book.unit('real spatial restoration on the three-moment source and new target',
                         [S.tag(),level,it,weights,group['trust']],lambda:solve_step(rows,basis.count,weights,group['trust'],cfg['regularize'],GROUPS))
                    state['training'][-1]['models'].append(dict(model=model,d=None if d is None else d.tolist()));save()
                    if d is None or np.max(abs(d))<1e-12:continue
                    for a in group['fractions']:
                        try:
                            X=SpatialSurface(S.parent,basis,S.q+a*d);v=[r[0] for r in readings(X,nets,ph)]
                            sc=[merit(t,cfg['merit'],GROUPS) for t in v]
                            yes=bool(all(okay(t) for t in v) and all(c<b-cfg['minimum_decrease'] for c,b in zip(sc,scores,strict=True)))
                            item=dict(level=level,it=it,model=j,factor=a,scores=sc,eligible=yes,actual=[short(t) for t in v])
                            if yes and (best is None or max(sc)<best[0]):best=max(sc),X,item,v
                            print('TRUE_ARCLENGTH_CARTESIAN_STEP',level,it,j,a,item['actual'],yes,flush=True)
                        except FAIL as exc:item=dict(level=level,it=it,model=j,factor=a,error=repr(exc))
                        state['trials'].append(item);save()
                if best is None:break
                _,S,record,v=best;state['accepted'].append(dict(step=record,q=S.q.tolist(),scene=sha(raw(S.tag())),actual=v));save();held()
        state['status']='complete finite search on the new material'
    except Budget as exc:state['status']='scientific budget exhausted';state['pending']=str(exc)
    except Exception as exc:state['status']='scientific exception';state['error']=repr(exc);raise
    finally:
        book.limit=limit
        try:
            g=held();state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('ARCLENGTH_RADIUS_FINAL',state['status'],len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    cl=argparse.ArgumentParser()
    cl.add_argument('--config',required=True,type=Path);cl.add_argument('--source',required=True,type=Path)
    cl.add_argument('--output',required=True,type=Path)
    args=cl.parse_args();run(json.loads(args.config.read_bytes()),args.source,args.output)
