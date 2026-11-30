"""Correct the radial harmonic area distribution on the independent 42-step R937 surface."""
import argparse
import io
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from r937_harmonic_material_flow_and_affine_curvature_steps_from_forty_one_accepted_updates import (
    receive,PARENT,SIZES,Grid,DualTest,Frozen,checked,member,closed,merit,proposal,Bundle,near_peak,
    TerminalObserver,PhysicalSurvey,fixed_labels,band_labels,CURVATURE,geometry_ok,strict_geometry,
    actual_contact_rows,save_state,native_json)
from r937_apply_a_raw_harmonic_flow_to_the_retained_material_registration import Maps,fixed_latitudes
from r937_fixed_meridian_labels_and_true_cartesian_directions_from_forty_three_physical_updates import Sites,phase_metric,phase_ok
from r937_measure_and_vary_the_radial_distribution_of_harmonic_area import target_measure,distribution,one_adjoint
from r937_true_stripwise_affine_spatial_steps_from_the_independent_harmonic_moment_shape import Dictionary,PortionAffine
from r937_normalized_harmonic_area_moments_and_two_spatial_adjoints import sample

CHILD='09f04ac7624f1763b35a56384678b47a7f4e88c32c54d8feff71583a84b99d59'
RULE=(16,27,.41)


def restore(a):
    W,old,C,retained,doc,_,_=receive(a)
    with checked(a.latest,CHILD) as z:
        last=json.loads(member(z,'summary.json'))
        if not last['complete'] or last.get('error') or last['parent']!=PARENT or last['base_physical_steps']!=41:
            raise ValueError('wrong radial distribution parent')
        if len(last['accepted'])!=1 or not last['accepted'][0]['physical_shape_changed']:
            raise ValueError('expected the independent Cartesian child of 41')
        with np.load(io.BytesIO(member(z,'current-shape-and-coordinate-map.npz')),allow_pickle=False) as f:
            if float(f['material_flow_time']) or not np.array_equal(C.q,f['original_chart']) or not np.array_equal(retained,f['retained_spline']) or not np.array_equal(old.b.x,f['extra_radial_knots']):
                raise ValueError('original fixed coordinate map or spatial basis changed')
            shape=old.with_q(f['extra_cartesian'].copy())
        with np.load(io.BytesIO(member(z,'accepted-child-harmonic-pair.npz')),allow_pickle=False) as f:
            saved=dict(r=f['r'].copy(),theta=f['theta'].copy(),primal=f['constant'][:,None].copy(),
                       conjugate=f['angle_radians'][:,None].copy(),winding=np.array([2*np.pi]))
    dictionary=Dictionary(shape);_,exact=shape.collapsed()
    return W,PortionAffine(dictionary,exact),C,doc,last,saved


def witness_step(groups,g,trust,drop):
    # A single real radial witness is minimized while all generalized Gram
    # peaks and the independently sampled curvature and contact rows remain active.
    A=[];rhs=[];q=len(g);gn=np.linalg.norm(g,np.inf)
    if not gn:return None
    for h in groups:
        metric=h.name=='fixed_metric'
        target=(1.-drop)*h.bound if metric else h.bound+2.e-6
        A.append(h.jac);rhs.append(target-h.value)
    D=np.vstack(A);I=np.eye(q);O=np.zeros_like(D)
    result=linprog(np.r_[g/gn,np.full(q,.0005)],A_ub=np.vstack((np.hstack((D,O)),np.hstack((I,-I)),np.hstack((-I,-I)))),
                   b_ub=np.r_[np.concatenate(rhs),np.zeros(2*q)],bounds=[(-trust,trust)]*q+[(0.,trust)]*q,method='highs')
    return result.x[:q] if result.success else None


def main(a):
    W,S,C,parent,last,saved=restore(a);M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    ice=Maps(None,0.,1)
    oldgrids=[Grid(S,dual,*spec) for spec in SIZES]
    sites=[Sites(g,C,M) for g in oldgrids+fixed_latitudes(S,C,M,parent['final_actual'])]
    state=dict(complete=False,physical_parent_steps=42,parent_sha256=CHILD,accepted=[],iterations=[],continuous_metric=False,
               continuous_reach=False,continuous_distribution_exclusion=False,geometric_family='seven compact affine ambient fields on immutable shape 42')
    def save():save_state(a.out/'summary.json',state)
    def operand():
        np.savez_compressed(a.out/'current-physical-strip-coefficients.npz',q=S.q,origin=np.array(S.g.pivots),
             endpoints=np.array([[str(a),str(b)] for a,b in S.g.intervals]),parent_sha256=CHILD)
    save();operand()
    try:
        data=sample(S,*RULE,data=saved)
        refs=[target_measure(j) for j in (10,16)];ref=refs[-1]
        state['target_quadrature']=[v[2] for v in refs]
        baseline=[x.at(S,C,ice,False).score() for x in sites]
        if any(abs(x[k]-y[k])>5.e-8 for x,y in zip(baseline,last['final_five_rules'],strict=True) for k in ('rms','eta')):
            raise ArithmeticError('independent 42-step mesh or coordinate map mismatch')
        obsers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        physical,sweep,r,_=closed(S,C,obsers);phases=phase_metric(S,C,M,ice)
        with checked(a.true_peaks,CURVATURE) as arc:hist=json.loads(member(arc,'summary.json'))
        fixed=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(k)) for k in v['tangent']]))
               for b in hist['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
        labels=fixed_labels(W.parent.base.edges,12,128);ix={v:j for j,v in enumerate(labels)}
        six=[(ix[tuple(map(Q,z['source']))],ix[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.) for z in W.radius_already_tested if z['reject']]
        surveys=[PhysicalSurvey(S,x) for x in (labels,band_labels(hist,22,111,Q(1,3)),band_labels(hist,31,131,Q(2,5)))]
        dense=[v.dense(S,r) for v in surveys];strict=last['final_strict']
        state['baseline_five']=baseline
        for it in range(3):
            result,fits=distribution(data,ref);other=distribution(data,refs[0],())[0]
            val,witness=fits[0];J,g=one_adjoint(S,data,ref,witness)
            if abs(J-val)>1.e-11:raise ArithmeticError('CDF dual objective differs from direct integration')
            rec=dict(iteration=it,finite_distribution=result,second_target_quadrature=other,
                     selected_witness=val,witness_grid=witness.x,witness_slope=witness.s,
                     normalized_stationarity=data['normalized_residual'],attempts=[])
            state['iterations'].append(rec);save()
            if it==0:state['initial_distribution']=result
            checks=[]
            for seed in (9374207,9374219):
                d=np.random.default_rng(seed+it).normal(size=S.q.shape);d/=np.linalg.norm(d)
                truth=float(g@d.ravel());log=[]
                for h in (1.e-5,2.5e-6):
                    out=[]
                    for sign in (-1,1):
                        ns=S.with_q(S.q+sign*h*d);w=sample(ns,*RULE)
                        out.append(one_adjoint(ns,w,ref,witness,False))
                    v=(out[1]-out[0])/(2*h);log.append((h,v,truth,abs(v-truth)/max(.0001,abs(truth))))
                checks.append(dict(seed=seed,steps=log,passes=min(z[-1] for z in log)<8.e-4))
            rec['signed_witness_directions']=checks;save()
            grids=[x.at(S,C,ice,True) for x in sites];metric=[x.bundle() for x in grids];geom=[]
            for j,dt in enumerate(dense):
                pieces,ch,_=actual_contact_rows(S,dt,six if j==0 else [],0)
                if not all(z['passes'] for z in ch):raise ArithmeticError('strip contact Jacobian did not match its signed probes')
                geom+=pieces
            offers=[]
            for step in (.002,.008,.025,.05):
                if all(z['passes'] for z in checks):
                    for drop in (0.,.001):
                        d=witness_step(metric+geom,g,step,drop)
                        if d is not None:offers.append(('radial-mass-'+str((step,drop)),d))
                for policy in ('strain','both'):
                    d,report=proposal(metric+geom,0,step,step,policy)
                    if d is not None:offers.append((policy+'-'+str(step),d))
            pool=[];seen=set()
            for tag,d in offers:
                for h in (1.,.5,.25,.125,.0625,.03125):
                    dq=h*d.reshape(S.q.shape);key=dq.tobytes()
                    if key in seen:continue
                    seen.add(key);test=[q.score(dq) for q in grids]
                    if not merit(test,baseline):continue
                    projected=float(g@dq.ravel()) if all(z['passes'] for z in checks) else 0.
                    pool.append((max(x['eta'] for x in test)+.15*sum(x['rms'] for x in test)+2*projected,
                                 tag,h,dq,test,projected))
            # Keep actual radial witness proposals as well as the best five-grid offers.
            ordered=sorted(pool,key=lambda z:z[0]);tests=ordered[:7]
            for z in sorted((q for q in pool if q[1].startswith('radial-mass')),key=lambda q:q[-1])[:3]:
                if not any(t is z for t in tests):tests.append(z)
            gained=False
            for _,tag,h,dq,fast,pred in tests:
                ns=S.with_q(S.q+dq);actual=[z.at(ns,C,ice,False).score() for z in sites]
                rec0=dict(tag=tag,scale=h,projection=pred,actual=actual);rec['attempts'].append(rec0);save()
                if max(abs(x[k]-y[k]) for x,y in zip(actual,fast,strict=True) for k in ('rms','eta'))>2.e-8:
                    raise ArithmeticError('ambient affine basis failed true spatial replay')
                if not merit(actual,baseline) or any(z['eta']>v['eta']+.00001 for z,v in zip(actual,baseline,strict=True)):continue
                pp,sw,rad,ch=closed(ns,C,obsers)
                if not geometry_ok(pp,sw,physical,sweep):continue
                ps=phase_metric(ns,C,M,ice)
                if not phase_ok(ps,phases):continue
                ds=[v.dense(ns,rad) for v in surveys]
                if any(x.stats[k]>max(bar,y.stats[k])+.00005 for x,y in zip(ds,dense,strict=True)
                       for k,bar in (('curvature',1.),('ball_defect',0.))):continue
                ex=strict_geometry(ns,surveys,ds,six,fixed);rec0['directed']=ex
                if any(Q(z['tau2_kappa2'][1])>=1 for z in ex['original_twenty']) or any(Q(z['defect'][1])>=0 for z in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                child=sample(ns,*RULE);read=distribution(child,ref,())[0];actualF=one_adjoint(ns,child,ref,witness,False)
                rec0['new_distribution']=read;rec0['same_witness']=actualF;save()
                if read['wasserstein']>=result['wasserstein']-1.e-7:continue
                if tag.startswith('radial-mass') and actualF>=J:continue
                state['accepted'].append(dict(method=tag,scale=h,wasserstein_before=result['wasserstein'],
                    wasserstein_after=read['wasserstein'],metric=actual,old_peak=near_peak(dense),new_peak=near_peak(ds)))
                S,data,baseline,physical,sweep,r,dense,strict,phases=ns,child,actual,pp,sw,rad,ds,ex,ps
                operand();save();gained=True;break
            if not gained:break
        final=distribution(data,ref,())[0]
        state.update(complete=True,final_metric=baseline,final_distribution=final,final_strict=strict,phase_metrics=phases)
        np.savez_compressed(a.out/'solved-harmonic-fields-on-the-outgoing-shape.npz',r=data['r'],theta=data['theta'],
            constant=data['corrections'][:,0],angle_radians=data['corrections'][:,1],energies=data['energy'])
    except Exception as ex:
        state['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        save();print(json.dumps(dict(complete=state['complete'],error=state.get('error'),accepted=state['accepted'],
                 original=state.get('initial_distribution'),final=state.get('final_distribution'),five=state.get('final_metric')),
                 allow_nan=False,default=native_json,separators=(',',':')),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','latest','out'):
        p.add_argument(key,type=str if key.endswith('_sha') else Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
