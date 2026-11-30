"""Actual full Cartesian updates at the unchanged R937 material, starting at all 37 accepted spatial steps."""
import argparse
import io
import json
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from r937_continue_the_five_spatial_repairs_with_clamped_bending_and_positive_gram_cones import (
    restore,Bands,Basis,Chart,Frozen,SpatialDictionary,Coupled,Grid,DualTest,stats,merit,closed,near_peak,geometry_ok,
    strict_geometry,fixed_labels,band_labels,PhysicalSurvey,TerminalObserver,actual_contact_rows,eigen_rows,
    directional_metric_check,proposal,checked,member,CURVATURE,actual_strain_witness,replay_at_phases,save_state,native_json)
from r937_fixed_chart_gram_cones_and_joint_rolling_spectral_planes import Bundle
from r937_clamped_cartesian_shell_and_quartic_steps_on_the_actual_thirty_seven import Increment,CollarBasis,quartic_steps
from r937_massless_boundary_modes_and_actual_cartesian_shape_gradients import weak


def run(a):
    W=restore(a,a.radius_sha);bands=Bands(W,a.parent);B=Basis(15,3);Z=Basis(13,2);M=Frozen()
    with checked(a.current,a.current_sha) as z:
        parent=json.loads(member(z,'summary.json'))
        if (not parent['complete'] or parent.get('error') or parent['actual_spatial_parent']!='peak_fields'
                or parent['base_steps']!=29 or [h['line'] for h in parent['accepted']]!=[.25,.5,.0625]
                or not all(h['shape_changed'] and not h['chart_changed'] and h['tag']=='polar-full' for h in parent['accepted'])):
            raise ValueError('expected the actual three spatial updates after the five repairs')
        with np.load(io.BytesIO(member(z,'current-chart-and-spatial-operand.npz')),allow_pickle=False) as op:
            if not np.array_equal(op['chart_knots'],B.x) or not np.array_equal(op['spatial_knots'],Z.x):raise ValueError('37-step knot mismatch')
            C=Chart(B,op['chart']);oldq=np.vstack((op['two_bands'],op['broad']))
    physical,exact=Coupled(SpatialDictionary(bands,Z),oldq).collapsed()
    S=Increment(physical,exact,CollarBasis())
    dual=DualTest(a.thomson_archive,a.thomson_sha)
    nets=[Grid(S,dual,*v) for v in ((16,29,.13),(22,37,.51),(29,43,.83))]
    old=stats(nets,S,C,M,True)
    if max(abs(x[k]-y[k]) for x,y in zip(old,parent['final_actual'],strict=True) for k in ('eta','rms'))>5.e-9:
        raise ArithmeticError('the restored full Cartesian parent does not reproduce its three true fixed-material readings')
    with checked(a.true_peaks,CURVATURE) as z:h=json.loads(member(z,'summary.json'))
    fixed=[(Q(z['label'][0]),Q(z['label'][1]),np.array([float(Q(w)) for w in z['tangent']]))
           for b in h['radial_bands'] for z in b['localized_real_kappa']['fixed_point_certificate'] if z['reject']]
    labels=fixed_labels(W.parent.base.edges,12,128);ix={v:i for i,v in enumerate(labels)}
    six=[(ix[tuple(map(Q,z['source']))],ix[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.)
         for z in W.radius_already_tested if z['reject']]
    surveys=[PhysicalSurvey(S,labels),PhysicalSurvey(S,band_labels(h,22,111,Q(1,3))),PhysicalSurvey(S,band_labels(h,31,131,Q(2,5)))]
    obsers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
    st=dict(complete=False,base_spatial_steps=37,parent=a.current_sha,fixed_chart=C.q.tolist(),
            frozen_material='original R937 eight-angle target',parent_fixed_material=old,
            parent_real_strict=parent['final_strict'],trials=[],accepted=[],continuous_metric=False,continuous_reach=False)
    def save():
        save_state(a.out/'summary.json',st)
    def operand():
        np.savez(a.out/'current-actual-spatial-operand.npz',original_chart=C.q,retained_spatial=oldq,
                 extra_cartesian=S.q,extra_knots=S.b.x)
    save();operand()
    try:
        obs,swept,r,check=closed(S,C,obsers);dense=[p.dense(S,r) for p in surveys]
        strict=parent['final_strict'];start=time.monotonic()
        for i in range(4):
            rec=dict(iteration=i,before=old,models=[],line_search=[]);st['trials'].append(rec);save()
            metric=[];allcheck=[]
            for grid in nets:
                b,sg=eigen_rows(grid,S,C,M)
                metric.append(Bundle(b.value,b.jac[:,C.q.size:],b.name,b.bound))
                allcheck.extend(directional_metric_check(grid,S,C,M,sg))
            physical_rows=[]
            for j,d in enumerate(dense):
                rows,ck,_=actual_contact_rows(S,d,six if j==0 else [],0);physical_rows.extend(rows);allcheck.extend(ck)
            rec['signed_checks']=allcheck;save()
            if not all(x['passes'] for x in allcheck):raise ArithmeticError('actual spectral or signed-pair direction failed')
            dirs,quartic=quartic_steps(nets,S,C,M,physical_rows);rec['quartic']=quartic;save()
            for mode,trust in (('strain',.0008),('strain',.003),('both',.0012),('geometry',.00065)):
                v,report=proposal(metric+physical_rows,0,trust,trust,mode)
                rec['models'].append(report)
                if v is not None:dirs.append(('spatial-'+mode+'-'+str(trust),v))
            if i==0:
                signals=[];details=[]
                for nr,na,off in ((10,19,.13),(16,27,.41)):
                    data,fe=weak(S,nr,na,off,2,True);pairs=fe.pop('selected');J=fe.pop('jac')
                    np.savez_compressed(a.out/('harmonic-tests-'+str(na)+'.npz'),**fe,selected=pairs,jacobian=J)
                    details.append(data)
                    tests=data['tests'][:len(J)]
                    sg=np.array([x['signed'] for x in tests])
                    signals.append(Bundle(abs(sg),np.sign(sg)[:,None]*J,'fixed_metric',float(np.max(abs(sg)))))
                save_state(a.out/'initial-harmonic-shape-responses.json',details)
                rec['massless_different_boundary_weights']=[x['tests'][:4] for x in details]
                v,info=proposal(signals+physical_rows,0,.001,.001,'strain')
                rec['models'].append(dict(harmonic_shape_only=info))
                if v is not None:dirs.append(('actual-Dirichlet-shape-gradient',v))
            save();fast=stats(nets,S,C,M,False);peak=near_peak(dense);pool=[];seen=set()
            for name,d in dirs:
                for line in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                    ns=S.with_q(S.q+line*d.reshape(S.q.shape))
                    key=ns.q.tobytes()
                    if key in seen:continue
                    seen.add(key);z=stats(nets,ns,C,M,False)
                    if any(v['eta']>u['eta']+.0004 or v['rms']>u['rms']+.0002 for v,u in zip(z,fast,strict=True)):continue
                    ds=[m.dense(ns,r) for m in surveys]
                    if any(x.stats[k]>max(bar,y.stats[k])+.00005 for x,y in zip(ds,dense,strict=True)
                           for k,bar in (('curvature',1.),('ball_defect',0.))):continue
                    score=max(v['eta'] for v in z)+.18*sum(v['rms'] for v in z)+.12*max(0.,near_peak(ds))
                    pool.append((score,name,line,ns))
            done=False
            for _,name,line,ns in sorted(pool,key=lambda x:x[0])[:12]:
                actual=stats(nets,ns,C,M,True)
                log=dict(name=name,line=line,actual=actual);rec['line_search'].append(log);save()
                if any(v['eta']>u['eta']+.0002 or v['rms']>u['rms']+.0001 for v,u in zip(actual,old,strict=True)):continue
                no,nw,nr,ck=closed(ns,C,obsers);log.update(physical=no,swept=nw,signed_inverse=ck)
                if not geometry_ok(no,nw,obs,swept):continue
                ds=[m.dense(ns,nr) for m in surveys];pk=near_peak(ds);log['dense']=[v.stats for v in ds]
                if any(x.stats[k]>max(bar,y.stats[k])+.00005 for x,y in zip(ds,dense,strict=True)
                       for k,bar in (('curvature',1.),('ball_defect',0.))):continue
                if not (merit(actual,old) or pk<peak-5.e-5):continue
                ex=strict_geometry(ns,surveys,ds,six,fixed);log['strict']=ex;save()
                if any(Q(z['tau2_kappa2'][1])>=1 for z in ex['original_twenty']) or any(Q(z['defect'][1])>=0 for z in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                entry=dict(iteration=i,method=name,line=line,old_peak=peak,new_peak=pk,
                           accepted_fixed_metric=[x['eta'] for x in actual],certified_curvature_violation=ex['strict_curvature'],
                           certified_pair_violation=ex['strict_pair'])
                S,old,obs,swept,r,dense,strict=ns,actual,no,nw,nr,ds,ex
                st['accepted'].append(entry);operand();save();done=True;break
            if not done or time.monotonic()-start>3200:break
        _,final=S.collapsed();ends=[]
        for x in old:
            try:ends.append(actual_strain_witness(S,final,C,M,*x['location']))
            except ArithmeticError as e:ends.append(dict(unresolved=str(e)))
        st.update(complete=True,final_actual=old,final_strict=strict,phases=replay_at_phases(S,C,M),directional_metric=ends)
    except Exception as e:
        st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),base_steps=37,accepted=st['accepted'],
                                     final_actual=st.get('final_actual'),selected_metric_witness=st.get('directional_metric')),
                                allow_nan=False,default=native_json,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','current_sha','out'):
        p.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);run(a)
