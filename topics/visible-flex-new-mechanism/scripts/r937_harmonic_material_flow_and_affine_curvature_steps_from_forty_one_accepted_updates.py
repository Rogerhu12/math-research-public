"""Continue the actual four Cartesian updates and compare raw harmonic flows on the original frozen R937 material."""
import argparse
import io
import json
import time
from pathlib import Path
from fractions import Fraction as Q

import numpy as np
from r937_continue_the_five_spatial_repairs_with_clamped_bending_and_positive_gram_cones import (
    restore,Bands,Basis,Chart,Frozen,SpatialDictionary,Coupled,Grid,DualTest,stats,merit,near_peak,geometry_ok,closed,
    strict_geometry,directional_metric_check,fixed_labels,band_labels,PhysicalSurvey,TerminalObserver,actual_contact_rows,eigen_rows,proposal,
    checked,member,CURVATURE,actual_strain_witness,replay_at_phases,save_state,native_json,measure,costs,TAU2)
from r937_fixed_chart_gram_cones_and_joint_rolling_spectral_planes import Bundle
from r937_clamped_cartesian_shell_and_quartic_steps_on_the_actual_thirty_seven import Increment,CollarBasis
from r937_massless_boundary_modes_and_actual_cartesian_shape_gradients import weak
from r937_apply_a_raw_harmonic_flow_to_the_retained_material_registration import Maps,RawRead,verify,compare_on_original_labels,fixed_latitudes,latitude_directions
from r937_saved_harmonic_potential_and_clamped_material_flow import from_saved_harmonic
from r937_curvature_cones_and_three_component_metric_on_one_affine_cartesian_space import solve as cone_solve
from r937_finite_rotation_comparisons_in_the_complete_boundary_response import select_response,frozen_trace_jacobians,speed_direction
from r937_global_cartesian_and_retained_peak_columns_at_one_material_state import Registered


PARENT='01efc6b2ee8ba8e35094da1d270a7e10fb1d6559d95b73d1ce818a679d938316'
SIZES=((16,29,.13),(22,37,.51),(29,43,.83))


def receive(a):
    W=restore(a,a.radius_sha);bands=Bands(W,a.parent);B=Basis(15,3);Z=Basis(13,2);extra=CollarBasis()
    with checked(a.current,PARENT) as z:
        parent=json.loads(member(z,'summary.json'))
        if not parent['complete'] or parent.get('error') or parent.get('base_spatial_steps')!=37 or len(parent['accepted'])!=4:
            raise ValueError('expected the complete actual 41-step surface')
        with np.load(io.BytesIO(member(z,'current-actual-spatial-operand.npz')),allow_pickle=False) as op:
            C=Chart(B,op['original_chart']);base_q=op['retained_spatial'].copy();q=op['extra_cartesian'].copy()
            if not np.array_equal(extra.x,op['extra_knots']):raise ValueError('the actual 41-step cubic dictionary changed')
        with np.load(io.BytesIO(member(z,'harmonic-tests-27.npz')),allow_pickle=False) as f:old_u={k:f[k].copy() for k in f.files}
        responses=json.loads(member(z,'initial-harmonic-shape-responses.json'))
    P,E=Coupled(SpatialDictionary(bands,Z),base_q).collapsed()
    return W,Increment(P,E,extra,q),C,base_q,parent,old_u,responses


def rolled(S,C,flow,observers):
    # Raw and actually composed material samples cover the same closed moving image.
    # The two hard stationary disks keep their original material labels in each phase.
    if not flow.amount:return closed(S,C,observers)[:3]
    X,_=S.collapsed();old,sw=measure(X,observers,np.linspace(0.,np.pi,11))
    mapped=RawRead(S,flow);y,s=measure(Registered(mapped,C),observers,np.linspace(0.,np.pi,11))
    rad=max(np.sqrt(float(TAU2)),max(v['tau'] for v in sw+s))
    return costs(old+y),sw+s,rad


def space_directions(groups,physical,S):
    station=[];doc=[]
    for policy,step in (('strain',.0006),('strain',.002),('both',.0012),('geometry',.0007)):
        v,rec=proposal(groups+physical,0,step,step,policy);doc.append(rec)
        if v is not None and np.linalg.norm(v)>1.e-13:station.append((policy+str(step),v))
    for b in groups:
        for i in np.argsort(b.value)[-5:]:
            g=b.jac[i];d=-g/(np.max(abs(g))+1.e-30)*.0007
            if np.linalg.norm(d)>1.e-13:station.append(('actual-generalized-eigenvector',d))
    if not station:return [],None,doc
    U=np.stack([v for _,v in station],axis=1)
    l,s,_=np.linalg.svd(U,full_matrices=False);l=l[:,s>max(1.e-12,s[0]*1.e-8)]
    D=np.column_stack([v*(.0015/np.max(abs(v))) for v in l.T])
    return station,D,doc


def main(a):
    W,S,C,retained,parent,U37,modes37=receive(a);M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    nets=[Grid(S,dual,*spec) for spec in SIZES]
    initial=stats(nets,S,C,M,True)
    if max(abs(b[k]-c[k]) for b,c in zip(initial,parent['final_actual'],strict=True) for k in ('eta','rms'))>5.e-9:
        raise ArithmeticError('restored 41-step surface does not reproduce its parent')
    latitude=fixed_latitudes(S,C,M,initial)
    initial+=[g.report(S) for g in latitude]
    def score(grids,raw,actual):
        if actual:
            ans=stats(grids[:3],raw,C,M,True)
        else:
            from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import pack,pullback
            ans=[]
            for g in grids[:3]:
                if not hasattr(g,'frozen_fast'):
                    g.frozen_fast=pullback(C,M,g.t,g.p,actual=False)
                T=g.Y[:,1:3]+g.columns@raw.q
                eta,res=pack(T@T.swapaxes(1,2),g.frozen_fast)
                ans.append(dict(eta=float(eta.max()),rms=float(np.sqrt(g.w@(res*res).sum(axis=1)))))
        return ans+[g.report(raw) for g in grids[3:]]
    book=dict(complete=False,base_spatial_steps=41,parent=PARENT,old_harmonic_source_steps=37,
              target='original eight angles at the initial R937 world',initial=initial,accepted=[],flow_trials=[],
              space_trials=[],continuous_metric=False,continuous_reach=False)
    def save():save_state(a.out/'summary.json',book)
    def operand(amount,source):
        np.savez(a.out/'current-cartesian-and-phase-map.npz',original_chart=C.q,retained_spline=retained,
                 extra_cartesian=S.q,extra_knots=S.b.x,flow_amount=amount,flow_source=source)
    save();operand(0.,'identity')
    try:
        with checked(a.true_peaks,CURVATURE) as z:hist=json.loads(member(z,'summary.json'))
        fixed=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(k)) for k in v['tangent']]))
               for b in hist['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
        labels=fixed_labels(W.parent.base.edges,12,128);ix={v:j for j,v in enumerate(labels)}
        six=[(ix[tuple(map(Q,z['source']))],ix[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.) for z in W.radius_already_tested if z['reject']]
        surveys=[PhysicalSurvey(S,labels),PhysicalSurvey(S,band_labels(hist,22,111,Q(1,3))),PhysicalSurvey(S,band_labels(hist,31,131,Q(2,5)))]
        observers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        details,U41=weak(S,16,27,.41,2,False)
        newest=select_response(np.asarray(details['energies']),np.asarray(details['reconstruction_gap']),details['trials'])
        prev=modes37[-1]
        book['actual_rotations']={'input37':select_response(np.asarray(prev['energies']),np.asarray(prev['reconstruction_gap']),prev['trials']),
                                  'current41':newest}
        np.savez_compressed(a.out/'actual-41-raw-harmonic.npz',**U41)
        J=[frozen_trace_jacobians(S,16,27,.41,z,U41) for z in newest[:2]+newest[-1:]]
        speed,book['intrinsic_speed_adjoint']=speed_direction(S,16,27,.41,U41,M)
        harmonic=Bundle(np.array([v for v,j in J]),np.stack([j for v,j in J]),'fixed_metric',max(v for v,j in J));save()
        # The new field on 41 is a new scientific solve. The saved field on 37 is an independent proposal.
        candidates=[];velocities={}
        for src,data in (('actual-37',U37),('actual-41',U41)):
            settings=dict(protected=(.0002,.9998),window_ramps=(.005,.005))
            vel,props=from_saved_harmonic(data,radial_degree=8,angular_modes=4,**settings)
            velocities[src]=vel;np.savez(a.out/(src+'-flow.npz'),co=vel.co,r=[vel.left,vel.right],
                                         protected=settings['protected'],ramps=settings['window_ramps'])
            for amount in (-.12,-.035,.035,.12):
                try:_,q=compare_on_original_labels(S,C,M,nets[:1],vel,amount,6)
                except (ArithmeticError,np.linalg.LinAlgError) as err:
                    book['flow_trials'].append(dict(source=src,amount=amount,rejected=str(err)));continue
                info=dict(source=src,amount=amount,fit=props,coarse=q);book['flow_trials'].append(info)
                if q[0]['eta']<=initial[0]['eta']+.001 and q[0]['rms']<=initial[0]['rms']+.0004:
                    candidates.append((q[0]['eta']+.15*q[0]['rms'],src,amount,info))
            save()
        strict=parent['final_strict']
        obs,swept,r,_=closed(S,C,observers);dense=[d.dense(S,r) for d in surveys]
        src='identity';amount=0.;vel=velocities['actual-41'];selected_map=Maps(vel,0,1);old=initial
        for _,name,h,rec in sorted(candidates,key=lambda row:row[0])[:3]:
            V=velocities[name]
            try:
                mapped,read=compare_on_original_labels(S,C,M,nets+latitude,V,h,12)
                if not merit(read,old):continue
                mapped,ref=compare_on_original_labels(S,C,M,nets+latitude,V,h,24)
            except (ArithmeticError,np.linalg.LinAlgError) as err:
                rec['rejected_fine_flow']=str(err);continue
            rec['independent_rk_metric']=ref
            if not merit(ref,old) or max(abs(q[k]-z[k]) for q,z in zip(ref,read,strict=True) for k in ('eta','rms'))>2.e-6:continue
            c=verify(mapped,C,S);rec['actual_registered_second']=c
            if not all(d['passes'] for d in c['actual_composed_inverse_and_harmonic']):continue
            obs2,sw2,r2=rolled(S,C,mapped.map,observers)
            if not geometry_ok(obs2,sw2,obs,swept):continue
            for g in latitude:g.attach(mapped)
            ref=stats([Grid(mapped,dual,*rule) for rule in SIZES],mapped,C,M,True)+[g.report(mapped) for g in latitude]
            if not merit(ref,old):continue
            src,amount,vel,selected_map,old=name,h,V,mapped.map,ref
            obs,swept,r=obs2,sw2,r2;dense=[d.dense(S,r) for d in surveys]
            book['accepted'].append(dict(type='registered-chart',source=src,amount=h,eta=[d['eta'] for d in ref],
                                         space_changed=False));operand(amount,src);save();break
        for it in range(2):
            mapped=RawRead(S,selected_map);grids=[Grid(mapped,dual,*v) for v in SIZES]
            for g in latitude:g.attach(mapped)
            grids=grids+latitude
            current=score(grids,mapped,True)
            if max(abs(v[k]-z[k]) for v,z in zip(current,old,strict=True) for k in ('eta','rms'))>5.e-7:
                raise ArithmeticError('composed raw flow disagrees with direct fixed-material replay')
            fast_cent=score(grids,mapped,False)
            rows=[];physical=[];checks=[]
            for grid in grids:
                if hasattr(grid,'material_r'):
                    vals,sg=latitude_directions(grid,mapped)
                    rows.append(vals);checks.extend(sg)
                else:
                    vals,sg=eigen_rows(grid,mapped,C,M)
                    checks.extend(directional_metric_check(grid,mapped,C,M,sg))
                    rows.append(Bundle(vals.value,vals.jac[:,C.q.size:],vals.name,vals.bound))
            book['last_signed_metric']=checks
            if not all(z['passes'] for z in checks):raise ArithmeticError('signed composed metric variation failed')
            for j,v in enumerate(dense):
                b,ch,_=actual_contact_rows(S,v,six if j==0 else [],0)
                if not all(z['passes'] for z in ch):raise ArithmeticError('actual signed normal-pair variation failed')
                physical.extend(b)
            station,D,history=space_directions(rows,physical,S)
            rec=dict(iteration=it,linear=history,signed_metric=checks,tested=[],finite=[],material_latitude_before=current[3:]);book['space_trials'].append(rec);save()
            if it==0:
                v,rep=proposal([harmonic]+physical,0,.0007,.0007,'strain')
                if v is not None:station.append(('full-rotation-response',v))
                for name,value,g in speed:
                    sb=Bundle(np.array([value]),g[None,:],'fixed_metric',value)
                    v,report=proposal([sb]+rows+physical,0,.001,.001,'both')
                    rec.setdefault('intrinsic_models',[]).append([name,report])
                    if v is not None:station.append(('harmonic-speed-'+name,v))
                    if np.max(abs(g))>0:station.append(('direct-harmonic-speed-'+name,-.0007*g/np.max(abs(g))))
            if D is not None:
                for goal in (.03,.07):
                    candidates,cert=cone_solve(S,C,M,grids,dense,physical,D,goal=goal,max_cuts=12)
                    rec['finite'].append(cert)
                    for v,log,proof in candidates:
                        station.append(('joint-finite-curvature-and-Gram-'+str(goal),v))
                        rec.setdefault('site_envelopes',[]).append(dict(goal=goal,values=proof))
            save();pool=[];seen=set();basepk=near_peak(dense)
            for tag,v in station:
                for line in (1.,.5,.25,.125,.0625,.03125):
                    tp=S.with_q(S.q+line*v.reshape(S.q.shape));key=tp.q.tobytes()
                    if key in seen:continue
                    seen.add(key);z=score(grids,RawRead(tp,selected_map),False)
                    if any(x['eta']>y['eta']+.001 or x['rms']>y['rms']+.0004 for x,y in zip(z,fast_cent,strict=True)):continue
                    pool.append((max(x['eta'] for x in z)+.15*sum(x['rms'] for x in z),tag,line,tp))
            success=False
            for _,tag,line,tp in sorted(pool,key=lambda z:z[0])[:8]:
                moved=RawRead(tp,selected_map);z=score(grids,moved,True)
                row=dict(method=tag,line=line,actual=z);rec['tested'].append(row);save()
                if any(x['eta']>y['eta']*(1.+1.e-6)+1.e-8 for x,y in zip(z[3:],old[3:],strict=True)):continue
                if any(x[k]>y[k]+tol for x,y in zip(z,old,strict=True) for k,tol in (('eta',.0002),('rms',.0001))):continue
                no,sw,rr=rolled(tp,C,selected_map,observers)
                if not geometry_ok(no,sw,obs,swept):continue
                ds=[d.dense(tp,rr) for d in surveys];pk=near_peak(ds)
                if any(x.stats[k]>max(bar,y.stats[k])+.00005 for x,y in zip(ds,dense,strict=True)
                       for k,bar in (('curvature',1.),('ball_defect',0.))):continue
                if not (merit(z,old) or pk<basepk-.00005):continue
                ex=strict_geometry(tp,surveys,ds,six,fixed);row['directed']=ex;save()
                if any(Q(x['tau2_kappa2'][1])>=1 for x in ex['original_twenty']) or any(Q(x['defect'][1])>=0 for x in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                S,old,dense,strict,obs,swept,r=tp,z,ds,ex,no,sw,rr
                book['accepted'].append(dict(type='spatial',tag=tag,line=line,space_changed=True,
                        eta=[d['eta'] for d in old],old_peak=basepk,new_peak=pk));operand(amount,src);save();success=True;break
            if not success:break
        mapped=RawRead(S,selected_map);book.update(final=old,final_strict=strict,
            observed_phases=replay_at_phases(mapped,C,M),continuous_material_flow='reference defined by the ODE; reported samples use finite RK4')
        if amount==0.:
            _,exc=S.collapsed()
            book['directional_metric']=[]
            for z in old:
                try:result=actual_strain_witness(S,exc,C,M,*z['location'])
                except ArithmeticError as err:result=dict(unresolved=str(err))
                book['directional_metric'].append(result)
        book['complete']=True
    except Exception as exc:
        book['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=book['complete'],error=book.get('error'),accepted=book['accepted'],
             actual_final=book.get('final'),flow_source=book.get('accepted',[None])[:1]),
             separators=(',',':'),default=native_json,allow_nan=False),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','out'):
        p.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
