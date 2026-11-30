"""Continue the measured retimed surface with exact finite position moments and differentiated direction fields."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from r885_complete_named_scientific_operands import put,raw,sha
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material,LENGTH,WAIST
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis,SpatialSurface
from r935_three_direction_meridional_endpoint_moments_on_the_true_body import MomentSurface
from r935_solve_the_retimed_annulus_and_three_moment_spatial_shell import source as recover_spatial_seed
from r935_implicit_spatial_direction_and_speed_changes_with_two_true_rims import DirectionFamily,Surface
from r935_solve_the_cross_shoulder_splines_and_opposite_image import KINDS,solve_step,merit,grid,row_summary
from r935_fixed_laplacian_and_finite_gram_curvature_measure_rows import evaluate,verify_rows
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import snapshot


GROUPS=KINDS+('laplace','tangent','weak','inner_diameter')
FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def recover(archive,F,cfg):
    donor=cfg['actual_parent']
    if donor.get('source_family')=='seven spatial changes before retiming':
        S,prior=recover_spatial_seed(F.book,archive,F,WholeBasis(cfg['interior_knots']),donor)
        # Only the active solver needs this one scale; the 64-cell central budget belongs to the other public job.
        x=.25;f=x**3*(10+x*(-15+6*x));fpp=60*x*(1-x)*(1-2*x)
        delta=F.r1-WAIST;K=delta*fpp/(LENGTH**2*(WAIST+delta*f))
        if not K>0:raise ValueError('missing intrinsic scale at one quarter arclength')
        guide=dict(ten_over_rootK_upper=str(10/np.sqrt(K)),finite_diameter_guide=True)
        return S,guide,dict(prior,new_metric=F.tag(),source_family=donor['source_family'],accepted_on_new_branch=0)
    if archive.stat().st_size!=donor['size'] or hashlib.sha256(archive.read_bytes()).hexdigest()!=donor['sha256']:
        raise ValueError('different measured retimed spatial source')
    with ZipFile(archive) as z:
        def one(name):
            items=[p for p in z.namelist() if p.rsplit('/',1)[-1]==name]
            if len(items)!=1:raise ValueError('expected one '+name)
            return json.loads(z.read(items[0]))
        state=one('summary.json');fixed=one('fixed-material.json')
    if fixed['material']!=F.tag() or state['material']!=F.tag() or F.tag()[1]!=donor['material']:
        raise ValueError('frozen arclength-radius material changed')
    if (fixed['shared_turn_nodes']!=F.metric_turn.u.tolist() or
            fixed['shared_turn_position_first_second']!=F.metric_turn.data.tolist()):
        raise ValueError('different shared hard turn')
    B=WholeBasis(cfg['interior_knots']);parent=SpatialSurface(F,B,state['source']['spatial_source'])
    opt=state['selection']
    if opt['option'] is not None:parent=MomentSurface(parent,opt['option'],opt['amplitude'])
    last=state['checks'][-1];S=SpatialSurface(parent,B,last['shape']);scene=sha(raw(S.tag()))
    if (last['scene']!=scene or len(state['accepted'])!=donor['accepts'] or
        len(state['trials'])!=donor['trials'] or
        [sum(state['calls'].values()),sum(state['costs'].values())]!=donor['charged']):
        raise ValueError('last actual spatial parameters or measured history differs')
    return S,state['central_target_checks'],dict(scene=scene,prior_accepted=len(state['accepted']),
        prior_charged=[sum(state['calls'].values()),sum(state['costs'].values())],source_shape=last['shape'],
        seed_choice=[opt['option'],opt['amplitude']],previous_three_component_peaks=last['observations']['three_component_peaks'],
        previous_independent_peaks=last['observations']['peak'])


def check(X,g,cfg):
    family=X.family
    y=np.array([0.,.028,.112,.278,.419,.57,.588,.729,.819,.85,.96,1.])
    p=np.linspace(.05,6.05,len(y))
    result=[]
    for seed in (5.,13.):
        d=np.cos(seed+np.arange(len(X.q))*np.sqrt(2.))+np.sin(seed*np.arange(len(X.q)))
        d/=np.linalg.norm(d);eps=cfg['jacobian_step'];a=Surface(family,X.q+eps*d);b=Surface(family,X.q-eps*d)
        for phase in (0.,1.18):
            an=np.einsum('nkij,k->nij',X.basis.jets(y,p,phase),d)
            fd=(a.orbit(y,p,phase)['six']-b.orbit(y,p,phase)['six'])/(2*eps)
            de=np.max(np.abs(an-fd),axis=(0,2));scale=np.maximum(1.,np.max(np.abs(an),axis=(0,2)))
            result.append(dict(seed=seed,phase=phase,step=eps,absolute_six=de.tolist(),relative_six=(de/scale).tolist()))
    vr=verify_rows(X,cfg,g,rebuild=lambda q:Surface(family,q))
    mx=max(max(max(z['relative_six']) for z in result),max(v['maximum'] for z in vr for v in z['groups'].values()))
    return dict(complete_six=result,independent_integral_and_mean_rows=vr,maximum=mx,
                exact_newton_linearized_closure=X.controls(True)[1]['linearized_endpoint_balance'])


def run(c,archive,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    parent,budget,source=recover(archive,F,c)
    if 'previous_independent_peaks' in source:
        peaks=source['previous_independent_peaks']
        print('PAID_PARENT_PHYSICAL_LABELS',source['scene'],{k:peaks[k] for k in ('metric','curvature','ball','macro')},flush=True)
    family=DirectionFamily(parent,c['moment_mesh']);q=np.zeros(family.count);S=Surface(family,q)
    screen=dict(c['extra_rows'],diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])),active_per_group=c['active_per_group'])
    state=dict(material=F.tag(),descriptor=F.desc,parent=source,field_labels=family.names,moment_mesh=family.mesh,
               trials=[],accepted=[],checks=[],models=[],whole_qualification=False,
               continuous_isometry_or_geometry_certificate=False,remaining_input=dict(goal_reach_over_D=.1,tolerance=1e-6))
    def save():
        state.update(q=S.q.tolist(),calls=dict(book.calls),costs=dict(book.work));put(out/'summary.json',state)
    def read(X,g,phases,grad):
        def calc():
            vals,rows=evaluate(X,g,phases,screen,derivatives=grad)
            M=F.reference(g.y)['M'];m=np.sqrt(M[:,0,0,None]);r=np.sqrt(M[:,1,1,None]);peaks=[0.]*3;loc=[None]*3
            for beta in phases:
                jet=X.orbit(g.y[:,None],g.p[None,:],float(beta))['six']
                T=jet[:,:,1]/m[...,None];V=jet[:,:,2]/r[...,None]
                for idx,rawval in enumerate(((T*T).sum(axis=-1)-1,(T*V).sum(axis=-1),(V*V).sum(axis=-1)-1)):
                    a,b=np.unravel_index(np.argmax(abs(rawval)),rawval.shape);val=float(rawval[a,b])
                    if abs(val)>peaks[idx]:
                        peaks[idx]=abs(val);loc[idx]=[float(g.y[a]),float(g.p[b]),float(beta),val]
            vals['component_peaks']=peaks;vals['component_locations']=loc
            return vals,rows
        return book.unit('every physical and three component metric row on this exact moment manifold',
                      [X.tag(),g.id,list(phases),screen,grad],calc)
    def small(v):
        return dict(row_summary(v),inner_center_diameter_defect=v['peak']['inner_diameter'][0],three_Gram=v['component_peaks'],locations=v['component_locations'])
    def okay(v):return v['duplicates']==0 and v['seam']<c['seam_limit'] and all(a==2 for a in v['topology'])
    def held():
        g=grid(F,c['holdout'],'independent new moment field');ps=np.asarray(c['holdout_phases'])*np.pi
        row,_=read(S,g,ps,False);full=[]
        for beta in ps:
            v=snapshot(S,g.y,g.p,float(beta),g.order)
            full.append({k:x for k,x in v.items() if k not in ('complete_six','triangles')})
        state['checks'].append(dict(scene=sha(raw(S.tag())),observations=row,physical=full))
        print('HELD_OUT_MOMENT_MANIFOLD',len(state['accepted']),small(row),flush=True);save();return g
    limit=book.limit;book.limit-=c['terminal_reserve']
    try:
        _,ini=S.controls();state['initial_closure']=ini;held()
        for level,options in enumerate(c['levels']):
            grids=[grid(F,x,level) for x in options['grids']];ph=np.pi*np.asarray(options['phases'])
            for it in range(options['iterations']):
                chk=book.unit('two independent full meridional and angular derivative checks',
                    [S.tag(),grids[0].id,c['jacobian_step']],lambda:check(S,grids[0],c))
                state['models'].append(dict(level=level,it=it,derivatives=chk,proposals=[]));save()
                ok=chk['maximum']<=c['jacobian_tolerance']
                print('TRUE_DIFFERENTIATED_ENDPOINT_ROOT',level,it,chk['maximum'],ok,flush=True)
                actual=[read(S,g,ph,ok) for g in grids];v0=[a for a,_ in actual]
                targets=[merit(a,c['merit'],GROUPS) for a in v0];rows=[r for a,h in actual for r in h]
                best=None
                proposals=[]
                if ok:
                    for j,weights in enumerate(options['objectives']):
                        d,model=book.unit('bounded physical step constrained by three endpoint integrals',
                          [S.tag(),level,it,weights,options['trust']],lambda:solve_step(rows,len(S.q),weights,options['trust'],c['regularize'],GROUPS))
                        if d is not None and np.max(abs(d))>1e-12:proposals.append((['linearized',j],d))
                        state['models'][-1]['proposals'].append(dict(model=model,direction=None if d is None else d.tolist()))
                d=np.array([options['trust'] if isinstance(t,list) and t[0]=='speed' and t[-1]=='constant' else 0.
                            for t in family.names],float)
                proposals.append((['direct finite reduction of meridional speed defect'],d))
                for name,d in proposals:
                    for h in options['fractions']:
                        try:
                            Y=Surface(family,S.q+h*d);close=Y.controls()[1]
                            vals=[read(Y,g,ph,False)[0] for g in grids];scores=[merit(v,c['merit'],GROUPS) for v in vals]
                            eligible=all(okay(v) for v in vals) and all(x<t-c['minimum_decrease'] for x,t in zip(scores,targets,strict=True))
                            row=dict(level=level,it=it,step=name,factor=h,eligible=bool(eligible),
                                     scores=scores,center=targets,true_values=[small(v) for v in vals],
                                     closure={k:v for k,v in close.items() if k!='roots'})
                            if eligible and (best is None or max(scores)<best[0]):best=max(scores),Y,row
                            print('ACTUAL_CLOSED_THREE_MOMENT_STEP',level,it,name,h,row['true_values'],eligible,flush=True)
                        except FAIL as exc:
                            row=dict(level=level,it=it,step=name,factor=h,unavailable=repr(exc))
                            print('UNAVAILABLE_MOMENT_CONTROLS',row,flush=True)
                        state['trials'].append(row);save()
                if best is None:break
                _,S,accepted=best;state['accepted'].append(dict(q=S.q.tolist(),step=accepted,scene=sha(raw(S.tag()))));save();held()
        state['status']='complete finite moment manifold search'
    except Budget as exc:state.update(status='scientific budget exhausted',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=limit
        try:
            g=held();state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
            control,info=S.controls();state['terminal_closure']=info
            np.savez_compressed(out/'shared-physical-position-controls.npz',angular_radial_position_jet=control,q=S.q)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('IMPLICIT_MOMENT_MANIFOLD_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--source',type=Path,required=True);parser.add_argument('--output',type=Path,required=True)
    a=parser.parse_args();run(json.loads(a.config.read_bytes()),a.source,a.output)
