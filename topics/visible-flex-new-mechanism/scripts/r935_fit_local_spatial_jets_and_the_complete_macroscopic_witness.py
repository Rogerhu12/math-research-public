"""Repair the measured shell at its actual physical peaks and test the two alternatives for macroscopic motion."""
import argparse
import json
from pathlib import Path
from fractions import Fraction

import numpy as np

from r885_complete_named_scientific_operands import put,raw,sha
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,solve_step,row_summary,merit,KINDS
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import SpatialSurface,WholeBasis
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Mesh
from r935_fixed_laplacian_and_finite_gram_curvature_measure_rows import evaluate,verify_rows
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import snapshot
from r935_common_material_witness_and_both_rolling_ball_center_sets import envelope,extent,fixed_feature
from r935_clamped_cartesian_two_jets_at_actual_curvature_and_witness_partners import Atlas,anchors
from r935_read_the_selected_retuned_moment_or_cauchy_body import selected
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured


BASE=KINDS+('laplace','tangent','weak','inner_diameter')
ALL=BASE+('witness',)
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def measure(surface,g,ph,screen,grad):
    def read():
        v,rows=evaluate(surface,g,ph,screen,derivatives=grad)
        ends=[Mesh(surface,g,b) for b in (0.,np.pi)]
        ref,other=(extent(t,grad) for t in ends)
        best,directed,options=envelope(*ends,ref,other,grad,max_options=2)
        v['peak']['witness']=[best[0],best[2]]
        v['joint_orders']=[dict(residual=z[0],witness=z[2]) for z in directed]
        components=[0.]*3;locations=[None]*3
        M=surface.base.reference(g.y)['M'];a=np.sqrt(M[:,None,0,0,None]);b=np.sqrt(M[:,None,1,1,None])
        for beta in ph:
            Y=surface.orbit(g.y[:,None],g.p[None,:],float(beta))['six']
            A=Y[:,:,1]/a;B=Y[:,:,2]/b
            for j,t in enumerate(((A*A).sum(axis=-1)-1.,(A*B).sum(axis=-1),(B*B).sum(axis=-1)-1.)):
                u,w=np.unravel_index(np.argmax(abs(t)),t.shape);peak=float(abs(t[u,w]))
                if peak>components[j]:
                    components[j]=peak;locations[j]=[float(g.y[u]),float(g.p[w]),float(beta),float(t[u,w])]
        v.update(components=components,locations=locations)
        if grad and best[1] is not None:rows.append(('witness',best[0],best[1]))
        return v,rows,options
    return surface.book.unit('actual retimed full shell and both signed center sets at opposite phases',
                    [surface.tag(),g.id,list(ph),screen,grad],read)


def independent_rows(S,g,ph,cfg,options):
    result=[]
    for seed in (7.,17.):
        d=np.sin(seed*np.arange(1,len(S.q)+1))+np.cos(seed+np.arange(len(S.q))*np.sqrt(3.))
        d/=np.linalg.norm(d);eps=cfg['jacobian_step']
        pairs=[]
        for amount in (eps,-eps):
            Y=SpatialSurface(S.parent,S.basis,S.q+amount*d)
            pairs.append([Mesh(Y,g,b) for b in (0.,np.pi)])
        records=[]
        for v in options:
            for _,gradient,loc in v['cuts']:
                if gradient is None:continue
                analytic=float(gradient@d)
                fd=float((fixed_feature(pairs[0],loc)-fixed_feature(pairs[1],loc))/(2*eps))
                records.append(dict(case=v['case'],partner=loc['partner'],dir=v['direction'],source=v['source'],
                    analytic=analytic,signed_difference=fd,relative=abs(fd-analytic)/max(1.,abs(fd),abs(analytic))))
        result.append(dict(seed=seed,rows=records,max_error=max((z['relative'] for z in records),default=0.)))
    return result


def short(v):
    return dict(row_summary(v),component_magnitudes=v['components'],locations=v['locations'],
                joint_residual=v['peak']['witness'][0],inner_diameter=v['peak']['inner_diameter'][0])


def regular(v,c):
    return v['duplicates']==0 and v['seam']<c['seam_limit'] and all(a==2 for a in v['topology'])


def run(c,baseline,branch,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    original,budget,prior=selected(F,c,baseline,branch)
    B=WholeBasis(c['interior_knots']);S=SpatialSurface(original,B,np.zeros(B.count))
    historical=prior.get('physical',prior.get('previous_independent_peaks'))
    if historical is None:raise ValueError('missing original labeled physical peaks')
    old=prior.get('source',{}).get('previous_independent_peaks')
    histories=[historical]+([old] if old is not None and old!=historical else [])
    def follow(X,gradient):
        result=[book.unit('same measured registered partners on the new Cartesian shape',
                   [X.tag(),h,gradient],lambda:measured(X,h,gradient)) for h in histories]
        return [v for v,_ in result],[t for _,rows in result for t in rows]
    screen=dict(c['extra_rows'],diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])),active_per_group=c['active_per_group'])
    state=dict(material=F.tag(),source=prior,accepted=[],rounds=[],checks=[],trials=[],whole_qualification=False,
               continuous_isometry_or_geometry_certificate=False)
    def scores_on_current(X,values):
        followed,_=follow(X,False)
        out=[]
        for v in values:
            peaks=dict(v['peak'])
            for name in ('metric','curvature','ball'):
                r=max(rec['followed'][name]['row'] for rec in followed)
                if r>peaks[name][0]:peaks[name]=(r,None)
            out.append(merit(dict(peak=peaks),c['merit'],ALL))
        return out
    def save():
        state['calls']=dict(book.calls);state['costs']=dict(book.work);put(out/'summary.json',state)
    def held():
        g=grid(F,c['holdout'],'independent signed-center shell');ph=np.asarray(c['holdout_phases'])*np.pi
        v,_,options=measure(S,g,ph,screen,False)
        physical=[]
        for b in ph:
            rawval=snapshot(S,g.y,g.p,float(b),g.order)
            physical.append({k:x for k,x in rawval.items() if k not in ('complete_six','triangles')})
        state['checks'].append(dict(scene=sha(raw(S.tag())),actual=v,physical=physical,original_partners=follow(S,False)[0]))
        print('INDEPENDENT_ALL_SPATIAL_PARTNERS',len(state['accepted']),short(v),v['joint_orders'],flush=True)
        save();return g
    limit=book.limit;book.limit-=c['terminal_reserve']
    try:
        held()
        for level,rule in enumerate(c['levels']):
            gs=[grid(F,x,level) for x in rule['grids']];ph=np.pi*np.asarray(rule['phases'])
            for it in range(rule['iterations']):
                actual=[measure(S,g,ph,screen,False) for g in gs]
                v0=[z[0] for z in actual]
                locations=anchors(historical,[],[])
                if old is not None:locations.extend(anchors(old,[],[]))
                # The measured donor labels are now explicit training sites. No label from the new holdout selects the fit.
                for v,_,opt in actual:
                    locations+=anchors(v['peak'],v['locations'],opt[:2])
                B=book.unit('center frames and clamped Cartesian two-jet controls on actual registered partners',
                    [S.tag(),locations,c['max_anchors'],rule['half_y'],rule['half_p']],lambda:
                     Atlas(S,c['interior_knots'],locations,c['max_anchors'],rule['half_y'],rule['half_p']))
                Z=SpatialSurface(S,B,np.zeros(B.count))
                training=[measure(Z,g,ph,screen,True) for g in gs]
                base=[v for v,_,_ in training];scores=scores_on_current(Z,base)
                row=dict(level=level,iteration=it,centers=B.records,dimension=B.count,scores=scores,
                         originals=[v['peak'] for v in base],proposals=[])
                state['rounds'].append(row);save()
                checks=book.unit('two centered signed spatial tests of the same active near/far/both-center partners',
                    [Z.tag(),gs[0].id,c['jacobian_step']],lambda:independent_rows(Z,gs[0],ph,c,training[0][2]))
                fixed=book.unit('independent actual weak and Laplacian derivative tests on the new local atlas',
                    [Z.tag(),gs[0].id,c['jacobian_step']],lambda:verify_rows(Z,c,gs[0]))
                err=max(max(w['max_error'] for w in checks),max(a['maximum'] for v in fixed for a in v['groups'].values()))
                row.update(signed_checks=checks,other_checks=fixed,largest_error=err)
                print('SIGNED_TWO_CENTER_AND_PHYSICAL_CHECKS',level,it,err,flush=True);save()
                candidates=[]
                # One finite normal quadratic can set both curvature eigenvalues at its chosen measured source.
                exact=book.unit('finite two-curvature spatial parameters at one true material point',
                    [Z.tag(),0,.1*base[0]['D'],c['curvature_margin']],
                    lambda:B.clip_curvature(0,.1*base[0]['D'],c['curvature_margin']))
                if np.any(exact):candidates.append(('two principal curvatures at the first movable partner',exact))
                joint=book.unit('simultaneous finite registered Gram and principal-curvature spatial parameters',
                    [Z.tag(),.1*base[0]['D'],c['curvature_margin']],
                    lambda:B.prescribed_grams_and_curvatures(.1*base[0]['D'],c['curvature_margin']))
                exact_shape=SpatialSurface(S,B,joint)
                def verify_interpolation():
                    y=np.array([a['y'] for a in B.records]);p=np.array([a['p'] for a in B.records])
                    old=S.orbit(y,p,0.)['six'];new=exact_shape.orbit(y,p,0.)['six']
                    g=new[:,1:3]@new[:,1:3].swapaxes(1,2);n=np.cross(new[:,1],new[:,2]);n/=np.linalg.norm(n,axis=1)[:,None]
                    II=(n[:,None]*new[:,3:]).sum(-1)[:,[0,1,1,2]].reshape(-1,2,2)
                    Li=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(Li@II@Li.swapaxes(1,2))
                    M=F.reference(y)['M'];v=1./(.1*base[0]['D'])*c['curvature_margin']
                    expected=np.clip(np.array([a['principal'] for a in B.records]),-v,v)
                    return dict(position=float(abs(new[:,0]-old[:,0]).max()),metric=float(abs(g-M).max()),
                                principal=float(abs(k-expected).max()),huge_step=float(abs(joint).max()))
                proof=book.unit('finite simultaneous anchored position, all three metric entries, and both curvatures',
                     [exact_shape.tag(),base[0]['D'],c['curvature_margin']],verify_interpolation)
                row['finite_two_jet_interpolation']=proof;save()
                print('ACTUAL_SIMULTANEOUS_VALUE_FIRST_SECOND',level,it,proof,flush=True)
                if max(proof[k] for k in ('position','metric','principal'))<c['interpolation_tolerance']:
                    candidates.append(('all three Gram entries and clipped principal curvatures at every physical anchor',joint))
                if err<=c['jacobian_tolerance']:
                    primary=[r for _,h,_ in training for r in h]+follow(Z,True)[1]
                    for mode,weights in enumerate(rule['objectives']):
                        rows=list(primary)
                        if mode>0:
                            for v,h,opts in training:
                                case='outside' if mode==1 else 'inside'
                                best=next(o for o in opts if o['case']==case)
                                rows.extend(('witness',t,jac) for t,jac,_ in best['cuts'] if jac is not None)
                        step,info=book.unit('restore all Gram and physical rows with one common attainable witness',
                            [Z.tag(),level,it,mode,rule['trust']],lambda:solve_step(rows,B.count,weights,rule['trust'],c['regularize'],ALL))
                        row['proposals'].append(dict(mode=mode,model=info,direction=None if step is None else step.tolist()))
                        if step is not None and np.max(abs(step))>1e-12:candidates.append((mode,step))
                best=None
                for name,delta in candidates:
                    for factor in rule['fractions']:
                        try:
                            X=SpatialSurface(S,B,factor*delta)
                            vals=[measure(X,g,ph,screen,False)[0] for g in gs];sc=scores_on_current(X,vals)
                            good=all(regular(v,c) for v in vals) and all(x<t-c['minimum_decrease'] for x,t in zip(sc,scores,strict=True))
                            rec=dict(level=level,iteration=it,proposal=name,factor=factor,eligible=bool(good),
                                     scores=sc,actual=[short(v) for v in vals],original_partners=follow(X,False)[0])
                            if good and (best is None or max(sc)<best[0]):best=max(sc),X,rec
                            print('ACTUAL_LOCAL_PARTNER_SHELL',level,it,name,factor,rec['actual'],good,flush=True)
                        except FAIL as exc:
                            rec=dict(level=level,iteration=it,proposal=name,factor=factor,error=repr(exc))
                        state['trials'].append(rec);save()
                if best is None:break
                _,S,taken=best
                state['accepted'].append(dict(trial=taken,records=B.records,shape=S.q.tolist(),scene=sha(raw(S.tag()))))
                save();held()
        state['status']='complete finite physical search with two choices of component'
    except Budget as exc:state.update(status='science budget',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=limit
        try:
            g=held();state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('RETIMED_PARTNER_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--config',type=Path,required=True)
    parser.add_argument('--source',type=Path,required=True);parser.add_argument('--branch',type=Path)
    parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    run(json.loads(args.config.read_bytes()),args.source,args.branch,args.output)
