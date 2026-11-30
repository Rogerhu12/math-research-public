"""Direct finite restoration on one fixed long-shoulder metric and the complete shallow-capped sphere."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np
from scipy.optimize import linprog

from r885_complete_named_scientific_operands import put,sha,raw
from r935_direct_public_search_on_the_shared_open_wings import PublicRun,Budget,write_meshes
from r935_long_shoulder_and_shallow_cap_material_for_reach_one_tenth import Material
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import snapshot
from r935_spatial_splines_across_the_long_shoulder_and_free_waist import WholeBasis,SpatialSurface
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import evaluate


KINDS=('metric','curvature','ball','macro','diameter')
FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


def original(archive,F,cfg):
    if hashlib.sha256(archive.read_bytes()).hexdigest()!=cfg['original_zip_sha256']:
        raise ValueError('wrong original long-shoulder run')
    with ZipFile(archive) as z:
        def get(name):
            names=[s for s in z.namelist() if s.rsplit('/',1)[-1]==name]
            if len(names)!=1:raise ValueError('missing unique '+name)
            return json.loads(z.read(names[0]))
        s=get('summary.json');intrinsic=get('intrinsic-diameter.json')
    if (s['material']!=F.tag() or intrinsic['material']!=F.tag() or
        s['chosen_source_amplitude']!=0 or s['accepted'] or s['initial_scene']!=cfg['original_scene']):
        raise ValueError('the fixed material or exact zero-displacement parent differs')
    counts=sum(s['calls'].values());cost=sum(s['costs'].values())
    if [counts,cost]!=cfg['original_cost']:raise ValueError('original charged work differs')
    prior=dict(scene=s['initial_scene'],zip_sha256=cfg['original_zip_sha256'],charged=[counts,cost],
               selected_spatial_amplitude=0,accepted=0,original_status=s['status'])
    return prior,intrinsic


def grid(F,row,level):
    n,k,j,offset=row
    base=np.linspace(0.,1.,n+1);inside=(np.arange(n)+j)/n
    cut=F.cuts
    y=np.unique(np.r_[base,inside,cut,(cut[1:]+cut[:-1])/2,0.335,0.58,0.85])
    p=2*np.pi*(np.arange(k)+offset)/k
    return SimpleNamespace(y=y,p=p,id=[level,n,k,j,offset],order=4)


def merit(rows,weights,kinds=KINDS):
    z=np.array([max(0.,r[0]) for r in (rows['peak'][k] for k in kinds)])
    return float(np.dot(weights,z)+.08*np.dot(weights,z*z))


def row_summary(rows):
    extra={k:rows['peak'][k][0] for k in ('laplace','tangent','weak') if k in rows['peak']}
    return dict(**extra,eta=rows['peak']['metric'][0],curvature_ratio=1+rows['peak']['curvature'][0],
                squared_ball_margin=-rows['peak']['ball'][0]*(.1*rows['D'])**2,
                pi_separation=rows['peak']['macro'][1]['distance'],D=rows['D'],seam=rows['seam'],
                collisions=rows['duplicates'])


def solve_step(rows,n,weights,radius,regularize,kinds=KINDS):
    # Five epigraphs keep every signed row. L1 controls favor smooth, small actual displacements.
    m=len(kinds);obj=np.r_[np.zeros(n),weights,np.full(n,regularize/n)]
    matrix=np.zeros((len(rows)+2*n,2*n+m));rhs=np.zeros(len(matrix))
    for i,(key,value,grad) in enumerate(rows):
        matrix[i,:n]=grad;matrix[i,n+kinds.index(key)]=-1.;rhs[i]=-value
    for k in range(n):
        i=len(rows)+2*k
        matrix[i,k]=1.;matrix[i+1,k]=-1.;matrix[i:i+2,n+m+k]=-1.
    bounds=[(-radius,radius)]*n+[(0.,None)]*(m+n)
    lp=linprog(obj,A_ub=matrix,b_ub=rhs,bounds=bounds,method='highs')
    meta=dict(success=bool(lp.success),status=int(lp.status),message=lp.message,rows=len(rows))
    if not lp.success:return None,meta
    meta.update(slacks=lp.x[n:n+m].tolist(),linear_objective=float(lp.fun))
    return lp.x[:n],meta


def run(cfg,archive,out,*,inherited=None,evaluator=evaluate,kinds=KINDS,initial_probe=None):
    out.mkdir(parents=True,exist_ok=True);book=PublicRun(cfg['seconds'],cfg['cache_mb'])
    F=Material(book,cfg['panels']);B=WholeBasis(cfg['interior_knots'])
    if F.tag()[1]!=cfg['material_sha256']:raise ValueError('unexpected frozen material identity')
    if inherited is None:
        prior,intrinsic=original(archive,F,cfg);q=np.zeros(B.count)
    else:
        prior,intrinsic,q=inherited(archive,F,B,cfg)
    rules=dict(active_per_group=cfg['active_per_group'],diameter_upper=float(Fraction(intrinsic['ten_over_rootK_upper'])))
    rules.update(cfg.get('extra_rows',{}))
    S=SpatialSurface(F,B,q)
    # Initial(F,old,0).orbit returns F.orbit literally. The original waist shift times zero is zero.
    # This independent direct branch needs its new grids and Cartesian derivatives, not old G43 archives.
    state=dict(material=F.tag(),descriptor=F.desc,prior=prior,intrinsic=intrinsic,
               controls=B.description,initial_q=q.tolist(),initial_scene=sha(raw(S.tag())),q=q.tolist(),steps=[],operators=[],accepted=[],checks=[],
               whole_qualification=False,continuous_geometry_certified=False)
    def save():
        state['calls']=dict(book.calls);state['costs']=dict(book.work);put(out/'summary.json',state)
    final_limit=book.limit;book.limit-=cfg['terminal_reserve']
    def one(X,g,ph,deriv):
        return book.unit('actual complete finite shell and active Cartesian rows' if deriv else 'actual complete finite shell without derivatives',
                         [X.tag(),g.id,list(ph),rules],lambda:evaluator(X,g,ph,rules,derivatives=deriv))
    def report_hold():
        g=grid(F,cfg['holdout'],'independent');ph=np.pi*np.asarray(cfg['holdout_phases'])
        row,_=one(S,g,ph,False);snapshots=[]
        for b in ph:
            body=snapshot(S,g.y,g.p,float(b),g.order)
            snapshots.append({k:v for k,v in body.items() if k not in ('complete_six','triangles')})
        result=dict(scene=sha(raw(S.tag())),matrix_and_witnesses=row,physical=snapshots)
        state['checks'].append(result);save()
        print('INDEPENDENT_DIRECT_LONG_SHOULDER',len(state['accepted']),row_summary(row),flush=True)
        return g
    save()
    try:
        if initial_probe is not None:
            sg=grid(F,cfg['levels'][0]['grids'][0],'jacobian')
            checks=book.unit('two independent signed checks of the integral and fixed-Laplacian derivatives',
                             [S.tag(),sg.id,rules,cfg['jacobian_step']],lambda:initial_probe(S,cfg,sg))
            state['initial_derivative_checks']=checks;save()
            print('FIXED_METRIC_VECTOR_AND_WEAK_FD',checks,flush=True)
            if max(v['maximum'] for c in checks for v in c['groups'].values())>cfg['jacobian_tolerance']:
                raise ArithmeticError('complete vector-Laplacian or integral derivative verification failed')
        for level,group in enumerate(cfg['levels']):
            train=[grid(F,x,level) for x in group['grids']];ph=np.pi*np.asarray(group['phases'])
            for it in range(group['iterations']):
                values=[one(S,g,ph,True) for g in train]
                base=[x[0] for x in values];allrows=[v for x in values for v in x[1]]
                score0=[merit(x,cfg['merit'],kinds) for x in base]
                event=dict(level=level,it=it,q=q.tolist(),active=len(allrows),base=base,directions=[])
                state['operators'].append(event);save()
                print('ACTUAL_DIRECT_SPATIAL_CENTER',level,it,[row_summary(x) for x in base],flush=True)
                best=None
                for number,weights in enumerate(group['objectives']):
                    d,info=book.unit('bounded whole-bridge spline LP with five physical epigraphs',
                        [S.tag(),[g.id for g in train],list(ph),weights,group['trust'],cfg['regularize']],
                        lambda:solve_step(allrows,B.count,weights,group['trust'],cfg['regularize'],kinds))
                    event['directions'].append(dict(index=number,lp=info,step=None if d is None else d.tolist()));save()
                    if d is None or np.max(abs(d))<1e-12:continue
                    # Fixed-label Cartesian jet replay on an interior and a hard sample; includes both phase signs.
                    yprobe=np.array([0.,.193,.335,.58,.683,.85,1.]);pprobe=np.linspace(.17,5.81,len(yprobe))
                    trial=SpatialSurface(F,B,q+d);debit=[]
                    for beta in (0.,1.37):
                        actual=trial.orbit(yprobe,pprobe,beta)['six']-S.orbit(yprobe,pprobe,beta)['six']
                        linear=np.einsum('nkij,k->nij',B.jets(yprobe,pprobe,beta),d)
                        debit.append(float(np.max(abs(actual-linear))))
                    event['directions'][-1]['cartesian_six_difference']=debit
                    if max(debit)>1e-8:raise ArithmeticError('inconsistent finite registered-space jets')
                    for factor in group['fractions']:
                        trial=SpatialSurface(F,B,q+factor*d)
                        try:
                            actual=[one(trial,g,ph,False)[0] for g in train]
                            scores=[merit(x,cfg['merit'],kinds) for x in actual]
                            ok=(all(x['duplicates']==0 and x['seam']<cfg['seam_limit'] and all(v==2 for v in x['topology']) for x in actual)
                                and all(s<t-cfg['minimum_decrease'] for s,t in zip(scores,score0,strict=True)))
                            item=dict(level=level,it=it,method=number,factor=factor,actual=[row_summary(x) for x in actual],
                                      score=scores,eligible=bool(ok))
                            if ok and (best is None or max(scores)<best[0]):
                                best=max(scores),trial,item,actual
                            print('WHOLE_BRIDGE_DIRECT_FINITE_STEP',level,it,number,factor,item['actual'],ok,flush=True)
                        except FAIL as exc:
                            item=dict(level=level,it=it,method=number,factor=factor,error=repr(exc))
                        state['steps'].append(item);save()
                if best is None:break
                _,S,choice,actual=best;q=S.q.copy()
                state['accepted'].append(dict(step=choice,q=q.tolist(),scene=sha(raw(S.tag())),witnesses=actual))
                state['q']=q.tolist();save();report_hold()
        state['status']='completed finite Cartesian restoration schedule'
    except Budget as exc:
        state['status']='available scientific time exhausted';state['pending_operand']=str(exc)
    except Exception as exc:
        state['status']='unexpected scientific error';state['error']=repr(exc);raise
    finally:
        book.limit=final_limit
        try:
            g=report_hold();state['meshes']=write_meshes(S,g,[0.,np.pi/2,np.pi],out,snapshot)
        except (Budget,*FAIL) as exc:
            state['terminal_exception']=repr(exc)
        save()
        print('DIRECT_LONG_SHOULDER_FINAL',state['status'],len(state['accepted']),len(state['steps']),
              sum(book.calls.values()),sum(book.work.values()),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--config',required=True,type=Path)
    parser.add_argument('--source',required=True,type=Path)
    parser.add_argument('--output',required=True,type=Path)
    args=parser.parse_args();run(json.loads(args.config.read_bytes()),args.source,args.output)
