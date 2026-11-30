"""Fit the entire noncircular waist, its arclength origin and the bridge on one fixed retimed metric."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from r885_complete_named_scientific_operands import raw,sha,put
from r935_six_fifths_arclength_radius_and_the_shallow_hard_ports import Material
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit,solve_step,row_summary,KINDS
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis
from r935_read_the_measured_local_witness_and_gram_spatial_controls import recover
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import Surface,odd_width_seed
from r935_complete_sphere_geometry_with_the_released_isometric_cylinder import Mesh,evaluate
from r935_follow_the_actual_marked_extrema_and_ball_partners import measured


GROUPS=KINDS+('laplace','tangent','weak','inner_diameter','witness')
FAIL=(ValueError,ArithmeticError,np.linalg.LinAlgError)


def verify(S,g,c):
    out=[]
    for seed in (5.,13.):
        j=np.arange(1,len(S.q)+1);direction=np.cos(seed*j)+np.sin(j*np.sqrt(5.)+seed)
        direction/=np.linalg.norm(direction)
        eps=c['jacobian_step']
        signs=[Surface(S.parent,S.bulk.breaks,S.modes,S.limit,S.q+v*eps*direction) for v in (1,-1)]
        for phase in (.0,1.27):
            base=Mesh(S,g,phase);high,low=[Mesh(shape,g,phase) for shape in signs]
            ids=np.unique(np.r_[np.linspace(0,len(base.Y)-1,47,dtype=int),
                               np.flatnonzero(base.waist)[::max(1,base.np//3)],base.upper[::max(1,len(base.upper)//31)]])
            df=np.einsum('nkij,k->nij',base.columns(ids),direction)
            fd=(high.Y[ids]-low.Y[ids])/(2*eps)
            errs=abs(fd-df)/np.maximum(1.,np.maximum(abs(df),abs(fd)))
            out.append(dict(seed=seed,phase=phase,step=eps,labels=len(ids),absolute=abs(fd-df).max(axis=(0,2)).tolist(),
                relative=errs.max(axis=(0,2)).tolist(),measured_open_waist_gram=[high.open_metric_error,low.open_metric_error]))
    return out


def run(c,archives,out):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(c['seconds'],c['cache_mb']);F=Material(book,c['panels'])
    parent,budget,prior=recover(F,c,*archives)
    hard=(prior['original_observations']['peak'],prior['previous']['physical'],prior['previous']['source']['previous_independent_peaks'])
    breaks=c['interior_knots'];modes=c['support_modes'];n=WholeBasis(breaks).count+1+2*len(modes)
    S=Surface(parent,breaks,modes,c['extension_ends'][0],np.zeros(n))
    screen=dict(c['extra_rows'],active_per_group=c['active_per_group'],diameter_upper=float(Fraction(budget['ten_over_rootK_upper'])))
    state=dict(material=F.tag(),source=prior,choices=[],rounds=[],accepted=[],trials=[],checks=[],
               continuous_isometry_or_geometry_certificate=False,whole_qualification=False)
    def save():
        state.update(q=S.q.tolist(),extension=S.limit,calls=dict(book.calls),costs=dict(book.work));put(out/'summary.json',state)
    def read(X,g,ph,jac=False,all_physical=False):
        key=[X.tag(),g.id,list(ph),screen,jac,all_physical]
        return book.unit('whole released waist and all shell constraints under fixed arclength labels',key,
             lambda:evaluate(X,g,ph,dict(screen,physical_each_phase=all_physical),jac))
    def history(X,jac=False):
        a=[book.unit('actual inherited witness and signed normal partner with the varied cylinder',
               [X.tag(),h,jac],lambda:measured(X,h,jac,mesh_type=Mesh)) for h in hard]
        return [v for v,r in a],[k for v,r in a for k in r]
    def score(X,values):
        former,_=history(X)
        out=[]
        for v in values:
            peaks=dict(v['peak'])
            ratio=v['whole_waist_curvature']['max_curvature_ratio']-1.
            if ratio>peaks['curvature'][0]:peaks['curvature']=(ratio,None)
            for k in ('metric','curvature','ball'):
                val=max(f['followed'][k]['row'] for f in former)
                if val>peaks[k][0]:peaks[k]=(val,None)
            out.append(merit(dict(peak=peaks),c['merit'],GROUPS))
        return out
    def regular(v):
        return (v['seam']<c['seam_limit'] and v['max_open_waist_gram']<c['seam_limit']
                and v['duplicates']==0 and all(m==2 for m in v['topology']))
    def compact(v):
        values=row_summary(v)
        best=values.pop('pi_separation')
        actual_pi=next(t.get('distance',0.) for t in v['complete_rotating_phase_comparison']['all_observed'] if t['beta']==np.pi)
        return dict(values,components=v['components'],locations=v['locations'],
            sampled_joint=v['peak']['witness'][0],measured_open_waist_gram=v['max_open_waist_gram'],
            whole_waist_curvature_ratio=v['whole_waist_curvature']['max_curvature_ratio'],
            actual_macro_phase=v['peak']['macro'][1]['comparison_phase'],best_phase_separation=best,pi_separation=actual_pi)
    def held():
        g=grid(F,c['holdout'],'independent complete nonrigid cylinder');ph=np.pi*np.asarray(c['holdout_phases'])
        v,_=read(S,g,ph,all_physical=True);olds,_=history(S)
        state['checks'].append(dict(scene=sha(raw(S.tag())),observation=v,old_physical_partners=olds,waist_certificate=S.port_summary()))
        print('HELD_WAIST_AND_ENTIRE_SHELL',len(state['accepted']),compact(v),flush=True);save();return g
    def choose_waist(S,nets,ph):
        base=[read(S,g,ph)[0] for g in nets];best=max(score(S,base));selected=S
        state['choices'].append(dict(choice='actual center before the odd-support trials',actual=[compact(v) for v in base],waist_certificate=S.port_summary()))
        for axis in c['width_axes']:
            d,m=book.unit('odd support trial retaining all planar widths at a fixed material radius',
                  [S.tag(),axis,max(v['D'] for v in base),c['width_trust']],lambda:odd_width_seed(modes,S.port,axis,
                       .1*max(v['D'] for v in base),c['width_trust']))
            if d is None:
                state['choices'].append(dict(axis=axis,unavailable=m));continue
            for port_end in c['extension_ends']:
                for amount in c['width_fractions']:
                    q=S.q.copy();q[S.bulk.count:]+=amount*d
                    Y=Surface(parent,breaks,modes,port_end,q)
                    try:
                        vals=[read(Y,g,ph)[0] for g in nets];ss=score(Y,vals)
                        eligibility=all(regular(v) for v in vals) and all(x<t for x,t in zip(ss,score(S,base),strict=True))
                        data=dict(axis=axis,end=port_end,amount=amount,model=m,q=q.tolist(),eligibility=bool(eligibility),
                                  scores=ss,actual=[compact(v) for v in vals],waist_certificate=Y.port_summary())
                        if eligibility and max(ss)<best:best=max(ss);selected=Y
                        print('ODD_WIDTH_COMPLETE_WAIST',axis,port_end,amount,data['actual'],eligibility,flush=True)
                    except FAIL as exc:data=dict(axis=axis,end=port_end,amount=amount,error=repr(exc))
                    state['choices'].append(data);save()
        chosen=dict(q=selected.q.tolist(),end=selected.limit,scene=sha(raw(selected.tag())),waist_certificate=selected.port_summary())
        state['selected_waist_seed']=chosen
        if sha(raw(selected.tag()))!=sha(raw(S.tag())):
            state['accepted'].append(dict(q=selected.q.tolist(),end=selected.limit,step='whole constant-width odd support seed',scene=chosen['scene']))
        return selected
    limit=book.limit;book.limit-=c['terminal_reserve']
    try:
        held()
        for level,rule in enumerate(c['levels']):
            gs=[grid(F,v,level) for v in rule['grids']];ph=np.pi*np.asarray(rule['phases'])
            for it in range(rule['iterations']):
                if (level or it) and not state.get('selected_waist_seed'):
                    S=choose_waist(S,gs,ph);save();held()
                signed=book.unit('two true full-body signed Cartesian-and-waist derivative tests',
                         [S.tag(),gs[0].id,c['jacobian_step']],lambda:verify(S,gs[0],c))
                e=max(max(v['relative']) for v in signed)
                row=dict(level=level,it=it,signed=signed,max_error=e,models=[]);state['rounds'].append(row);save()
                print('FULL_WAIST_TWO_JET_SIGNED_CHECK',level,it,e,flush=True)
                training=[read(S,g,ph,e<=c['jacobian_tolerance']) for g in gs];base=[v for v,r in training]
                if e>c['jacobian_tolerance']:break
                rows=[item for _,rr in training for item in rr]+history(S,True)[1];baseline=score(S,base);best_step=None
                for j,weights in enumerate(rule['objectives']):
                    d,model=book.unit('coupled waist shape, angular registration and bridge Cartesian actual step',
                      [S.tag(),level,it,j,weights,rule['trust']],lambda:solve_step(rows,n,weights,rule['trust'],c['regularize'],GROUPS))
                    row['models'].append(dict(model=model,d=None if d is None else d.tolist()))
                    if d is None or max(abs(d))<=1e-13:continue
                    for amount in rule['fractions']:
                        try:
                            Y=Surface(parent,breaks,modes,S.limit,S.q+amount*d)
                            vals=[read(Y,g,ph)[0] for g in gs];ss=score(Y,vals)
                            ok=all(regular(v) for v in vals) and all(x<t-c['minimum_decrease'] for x,t in zip(ss,baseline,strict=True))
                            rec=dict(level=level,it=it,model=j,factor=amount,scores=ss,eligible=bool(ok),actual=[compact(v) for v in vals])
                            if ok and (best_step is None or max(ss)<best_step[0]):best_step=max(ss),Y,rec
                            print('TRUE_WAIST_AND_BRIDGE_STEP',level,it,j,amount,rec['actual'],ok,flush=True)
                        except FAIL as exc:rec=dict(level=level,it=it,model=j,factor=amount,error=repr(exc))
                        state['trials'].append(rec);save()
                if best_step is None:break
                _,S,rec=best_step;state['accepted'].append(dict(q=S.q.tolist(),end=S.limit,step=rec,scene=sha(raw(S.tag()))))
                save();held()
        state['status']='complete finite noncircular waist and bridge search'
    except Budget as exc:state.update(status='science budget',pending=str(exc))
    except Exception as exc:state.update(status='scientific exception',error=repr(exc));raise
    finally:
        book.limit=limit
        try:
            g=held()
            def snapshot_used(X,y,p,b,order):
                C=Mesh(X,g,b);return dict(complete_six=C.Y,triangles=C.faces)
            state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot_used)
        except (Budget,*FAIL) as exc:state['terminal_error']=repr(exc)
        save();print('FREE_OPEN_WAIST_FINAL',state.get('status'),len(state['accepted']),len(state['trials']),
                     sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for flag in ('config','source','moments','spatial','output'):parser.add_argument('--'+flag,type=Path,required=True)
    a=parser.parse_args();run(json.loads(a.config.read_bytes()),[a.source,a.moments,a.spatial],a.output)
