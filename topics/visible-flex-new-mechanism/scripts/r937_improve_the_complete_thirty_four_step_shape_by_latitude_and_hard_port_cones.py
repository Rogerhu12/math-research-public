"""Continue the current R937 physical state without changing its original eight-angle target."""
import argparse
import io
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r937_continue_the_five_spatial_repairs_with_clamped_bending_and_positive_gram_cones import (
    restore,Bands,Basis,Chart,Frozen,SpatialDictionary,Coupled,PhysicalSurvey,DualTest,Grid,stats,merit,checked,member,
    fixed_labels,band_labels,strict_geometry,geometry_ok,near_peak,TerminalObserver,measure,TAU2,CURVATURE,costs,
    save_state,native_json,eigen_rows,actual_contact_rows,proposal,replay_at_phases)
from r937_refined_positive_material_maps_at_the_two_hard_collars import (
    CollarBasis,Refined,signed_coupled,verify_composed_reader,composite_witness)
from r937_finite_registered_latitude_centers_on_the_actual_spatial_iterate import cuts
from r937_equilibrated_spatial_vertex_flows_and_both_hard_normal_strips import PathTable,LEVELS,propose
from r937_fixed_chart_gram_cones_and_joint_rolling_spectral_planes import Bundle


def receive(a,B,Z,bands):
    with checked(a.current,a.current_sha) as f:
        st=json.loads(member(f,'summary.json'))
        if st.get('actual_input_steps')!=29 or not st['complete'] or st.get('error') or len(st['accepted'])!=5:
            raise ValueError('expected the genuine five physical corrections to the common 29-step parent')
        small=np.asarray(st['accepted'][-1]['output_matrix_updates']).reshape(6,3)
        physical,_=bands.with_q(small).collapsed()
        with np.load(io.BytesIO(member(f,'actual-two-band-spatial-operand.npz')),allow_pickle=False) as z:
            if not np.array_equal(z['q'],physical.q) or z['sources'].astype(str).tolist()!=[[str(x) for x in row] for row in physical.sources]:
                raise ValueError('actual 34-step operand and official physical coefficients disagree')
        return st,np.zeros((2,B.size)),np.vstack((small,np.zeros((Z.size,3))))


def closed(surface,chart,observers):
    raw,_=surface.collapsed()
    beta=np.linspace(0.,np.pi,11)
    geom,summary=measure(raw,observers,beta)
    reader=chart.reader(raw)
    checks=verify_composed_reader(reader)
    if not all(q['passed'] for q in checks):raise ArithmeticError('composed inverse second derivative failed '+str(checks))
    moved,swept=measure(reader,observers,beta)
    r=max(np.sqrt(float(TAU2)),max(z['tau'] for z in summary+swept))
    return costs(geom+moved),summary+swept,r,checks


def reduced_proposals(groups,nchart,spatial_count):
    # Do not freeze an inactive coordinate with zero box width inside the LP.
    for kind in ('chart','both'):
        take=np.arange(nchart if kind=='chart' else nchart+spatial_count)
        rows=[Bundle(b.value,b.jac[:,take],b.name,b.bound) for b in groups]
        for radius in (.0008,.004):
            x,info=proposal(rows,nchart,radius,.0014,'strain')
            if x is not None:
                v=np.zeros(nchart+spatial_count);v[take]=x
            else:v=None
            yield kind+'-'+str(radius),v,info


def run(a):
    W=restore(a,a.radius_sha)
    bands=Bands(W,a.parent);B=Basis(15,3);Z=Basis(13,2);M=Frozen()
    parent,inherited,q=receive(a,B,Z,bands)
    base=Chart(B,inherited);fine=CollarBasis()
    C=Refined(base,Chart(fine,np.zeros((2,fine.size))))
    S=Coupled(SpatialDictionary(bands,Z),q)
    dual=DualTest(a.thomson_archive,a.thomson_sha)
    nets=[Grid(S,dual,*v) for v in ((16,29,.13),(22,37,.51),(29,43,.83))]
    old=stats(nets,S,C,M,True)
    with checked(a.true_peaks,CURVATURE) as f:history=json.loads(member(f,'summary.json'))
    fixed=[(Q(z['label'][0]),Q(z['label'][1]),np.array([float(Q(x)) for x in z['tangent']]))
           for b in history['radial_bands'] for z in b['localized_real_kappa']['fixed_point_certificate'] if z['reject']]
    labels=fixed_labels(W.parent.base.edges,12,128);indices={v:j for j,v in enumerate(labels)}
    six=[(indices[tuple(map(Q,e['source']))],indices[tuple(map(Q,e['target']))],e['reflected'],e['sign'],0.)
         for e in W.radius_already_tested if e['reject']]
    surveys=[PhysicalSurvey(S,labels),PhysicalSurvey(S,band_labels(history,22,111,Q(1,3))),PhysicalSurvey(S,band_labels(history,31,131,Q(2,5)))]
    observers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
    state=dict(complete=False,original_material='R937 fixed eight-angle',parent_digest=a.current_sha,
               actual_spatial_steps=34,original_registration='physical branch own identity',parents_spatial=parent['accepted'],initial_actual=old,accepted=[],steps=[],
               continuous_metric=False,continuous_reach=False)
    def save():
        save_state(a.out/'summary.json',state)
    def operand():
        np.savez(a.out/'current-refined-chart-and-spatial-operand.npz',parent_chart=base.q,residual_chart=C.q,
                 two_bands=S.q[:6],broad=S.q[6:],parent_knots=B.x,residual_knots=fine.x,spatial_knots=Z.x)
    save();operand()
    try:
        diag,arrays=cuts(S,C,M,[z['location'] for z in old])
        np.savez_compressed(a.out/'initial-material-latitudes.npz',**arrays)
        save_state(a.out/'initial-latitude-centers.json',diag)
        state['initial_latitude_extrema']=[dict(
            original=max(x['original']['eta'] for x in rows),recentered=max(x['recentered']['eta'] for x in rows),
            minimax_finite_lower=max(x['finite_best_bracket'][0] for x in rows),
            minimax_finite_upper=max(x['finite_best_bracket'][1] for x in rows)) for rows in diag['two_independent_rules']]
        save()
        obs,sweep,r,signed=closed(S,C,observers);dense=[s.dense(S,r) for s in surveys]
        strict=strict_geometry(S,surveys,dense,six,fixed)
        state.update(initial_geometry=obs,initial_strict=strict,initial_registered_second=signed)
        save()
        paths=PathTable(LEVELS,2);started=time.monotonic()
        for it in range(4):
            rec=dict(iteration=it,before=old,models=[],trials=[]);state['steps'].append(rec);save()
            groups=[];checks=[]
            for grid in nets:
                rows,d=eigen_rows(grid,S,C,M);groups.append(rows);checks.extend(signed_coupled(grid,S,C,M,d))
            for i,dd in enumerate(dense):
                rows,local,_=actual_contact_rows(S,dd,six if i==0 else [],C.q.size)
                groups.extend(rows);checks.extend(local)
            rec['signed_checks']=checks;save()
            if not all(x['passes'] for x in checks):raise ArithmeticError('fixed-direction signed validation failed')
            candidates=[]
            for tag,v,meta in reduced_proposals(groups,C.q.size,S.q.size):
                rec['models'].append(dict(model=tag,info=meta))
                if v is not None:candidates.append((tag,v))
            for n in (6,9):
                trial,rep=propose(S,C,paths,n,Q(1,1000000))
                rec.setdefault('vector_flow',[]).append(rep);save()
                for j,step in enumerate(trial):
                    scale=min(1.,.002/max(1.e-14,np.max(abs(step))))
                    v=np.r_[np.zeros(C.q.size),scale*step.ravel()]
                    candidates.append(('hard-port-network-'+str((n,j)),v))
                    if candidates and rec['models'] and candidates[0][0].startswith('chart-'):
                        candidates.append(('joint-graph-chart-'+str((n,j)),v+candidates[0][1]))
            fast=stats(nets,S,C,M,False);pool=[];seen=set();peak=near_peak(dense)
            for tag,v in candidates:
                for line in (1.,.5,.25,.125,.0625,.03125,.015625):
                    try:newC=C.with_q(C.q+line*v[:C.q.size].reshape(C.q.shape))
                    except ArithmeticError:continue
                    if min(newC.floors)<Q(1,100):continue
                    newS=S.with_q(S.q+line*v[C.q.size:].reshape(S.q.shape))
                    key=(newS.q.tobytes(),newC.q.tobytes())
                    if key in seen:continue
                    seen.add(key);guess=stats(nets,newS,newC,M,False)
                    if any(x['eta']>y['eta']+.0005 or x['rms']>y['rms']+.0003 for x,y in zip(guess,fast,strict=True)):continue
                    value=max(z['eta'] for z in guess)+.15*sum(z['rms'] for z in guess)
                    pool.append((value,tag,line,newS,newC))
            success=False
            for _,tag,line,newS,newC in sorted(pool,key=lambda z:z[0])[:10]:
                actual=stats(nets,newS,newC,M,True)
                check=dict(model=tag,line=line,metric=actual);rec['trials'].append(check);save()
                if not merit(actual,old):continue
                nobs,nsweep,nr,nsigned=closed(newS,newC,observers)
                check.update(registered_second=nsigned,observation=nobs,sweep=nsweep)
                if not geometry_ok(nobs,nsweep,obs,sweep):continue
                ds=[v.dense(newS,nr) for v in surveys]
                check['dense']=[v.stats for v in ds]
                if any(z.stats[k]>max(lim,b.stats[k])+.00005 for z,b in zip(ds,dense,strict=True)
                       for k,lim in (('curvature',1.),('ball_defect',0.))):continue
                ex=strict_geometry(newS,surveys,ds,six,fixed);check['strict']=ex;save()
                if any(Q(v['tau2_kappa2'][1])>=1 for v in ex['original_twenty']) or any(Q(v['defect'][1])>=0 for v in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                if strict['strict_curvature'] and max(Q(v['actual_radius_kappa_squared'][1]) for v in ex['curvature'])>max(Q(v['actual_radius_kappa_squared'][1]) for v in strict['curvature'])+Q(1,100000):continue
                step=dict(iteration=it,model=tag,line=line,chart_changed=not np.array_equal(C.q,newC.q),
                          space_changed=not np.array_equal(S.q,newS.q),old_peak=peak,new_peak=near_peak(ds),target_peaks=[z['eta'] for z in actual])
                C,S,old,dense,strict,obs,sweep,r=newC,newS,actual,ds,ex,nobs,nsweep,nr
                state['accepted'].append(step);operand();save();success=True;break
            if not success or time.monotonic()-started>3200:break
        if state['accepted']:
            diag,arrays=cuts(S,C,M,[z['location'] for z in old])
            np.savez_compressed(a.out/'final-material-latitudes.npz',**arrays);save_state(a.out/'final-latitude-centers.json',diag)
        _,exact=S.collapsed()
        witnesses=[]
        for z in old:
            try:witnesses.append(composite_witness(S,exact,C,M,*z['location']))
            except ArithmeticError as e:witnesses.append(dict(unresolved=str(e)))
        state.update(final_actual=old,final_geometry=obs,final_strict=strict,phases=replay_at_phases(S,C,M),
                     strict_metric_witness=witnesses,complete=True)
    except Exception as e:
        state['error']=type(e).__name__+': '+str(e)
        raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],
                                     latitude=state.get('initial_latitude_extrema'),metric=state.get('final_actual')),
                                allow_nan=False,default=native_json,separators=(',',':')),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','current_sha','out'):
        ap.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);run(a)
