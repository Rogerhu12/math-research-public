"""Use the saved physical harmonic pair on the actual 41-step state to test both-coordinate flows and Cartesian descent."""
import argparse
import json
import io
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from r937_harmonic_material_flow_and_affine_curvature_steps_from_forty_one_accepted_updates import (
    receive,rolled,space_directions,PARENT,SIZES,DualTest,Frozen,Grid,stats,merit,checked,member,
    CURVATURE,TerminalObserver,PhysicalSurvey,band_labels,fixed_labels,strict_geometry,actual_contact_rows,
    eigen_rows,Bundle,proposal,near_peak,geometry_ok,closed,save_state,native_json,replay_at_phases)
from r937_apply_a_raw_harmonic_flow_to_the_retained_material_registration import (
    RawRead,Maps,compare_on_original_labels,verify,latitude_directions,fixed_latitudes)
from r937_normalized_harmonic_area_moments_and_two_spatial_adjoints import sample,value_and_direction
from r937_two_harmonic_coordinate_fields_for_the_original_eight_angle_material import Alignment
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import pack,pullback

RULE=(16,27,.41)
PAIR_SOURCE='0b4147df5c4b9b19ba914e32e1fc03dfc6805b02c33f3acb6a96864dca81f8a8'
OBSERVATIONS=[(n,k) for n in (1,2,3,4) for k in ('one','first','second')]


def metrics(grid,raw):
    T=grid.Y[:,1:3]+grid.columns@raw.q;h=T@T.swapaxes(1,2)
    e,res=pack(h,grid.P);j=int(np.argmax(e))
    z=dict(eta=float(e[j]),rms=float(np.sqrt(grid.w@(res*res).sum(axis=1))),location=[float(grid.t[j]),float(grid.p[j])])
    if hasattr(grid,'material_r'):z.update(rule=grid.rule,material=[float(grid.material_r[j]),float(grid.material_p[j])])
    return z


def prepare_grids(raw,C,M,dual,base):
    ordinary=[Grid(raw,dual,*spec) for spec in SIZES]
    for g in ordinary:
        g.P=np.concatenate([pullback(C,M,g.t[i:i+192],g.p[i:i+192],actual=True) for i in range(0,len(g.t),192)])
    return ordinary+fixed_latitudes(raw,C,M,base)


def save_pair(path,w):
    np.savez_compressed(path,r=w['r'],theta=w['theta'],constant=w['corrections'][:,0],
                        angle_radians=w['corrections'][:,1],energies=w['energy'],
                        period=2*np.pi,zero_gauge_node=0)


def science(a):
    W,S,C,base,parent,_,_=receive(a);M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    st=dict(complete=False,base_physical_steps=41,branch='two-field and moment branch from shape 41 with its retained 16 by 27 physical trial',
            pair_artifact=15355247114,pair_source_sha256=PAIR_SOURCE,
            parent=PARENT,original_metric='frozen eight angles',actual_rule=RULE,accepted=[],attempts=[],whole_reach=False,
            continuous_exclusion=False)
    def save():save_state(a.out/'summary.json',st)
    def operand(h):
        np.savez_compressed(a.out/'current-shape-and-coordinate-map.npz',original_chart=C.q,retained_spline=base,
                            extra_cartesian=S.q,extra_radial_knots=S.b.x,material_flow_time=h)
    save();operand(0.)
    try:
        # All observations in this job use the same actual physical parent or the explicitly measured accepted child.
        with checked(a.pair_archive,PAIR_SOURCE) as archive:
            document=json.loads(member(archive,'summary.json'))
            if document.get('base_spatial_steps')!=41 or document.get('parent')!=PARENT or not document['complete'] or document.get('error'):
                raise ValueError('wrong physical source of the saved 41-step harmonic trials')
            with np.load(io.BytesIO(member(archive,'actual-41-raw-harmonic.npz')),allow_pickle=False) as f:
                saved={k:f[k].copy() for k in ('r','theta','primal','conjugate','winding')}
        wm=sample(S,*RULE,data=saved)
        st['current_stiffness_residual']=wm['normalized_residual']
        st['harmonic_trial_source']=wm['source']
        save_pair(a.out/'independent-actual41-harmonic-pair.npz',wm)
        obs=[value_and_direction(S,wm,n,k,False)[0] for n,k in OBSERVATIONS]
        st['moments_before']=obs
        ordered=sorted(obs,key=lambda e:-e['absolute_moment'])
        selected=[ordered[0],next(v for v in ordered if v['frequency']!=ordered[0]['frequency'])]
        grads=[]
        for z in selected:
            rec,g=value_and_direction(S,wm,z['frequency'],z['radial_profile'])
            grads.append(g)
        # Check the full two-adjoint derivative. Each perturbed shape solves both physical
        # boundary problems anew; the normalized circle angle uses its same fixed origin.
        tests=[]
        for seed in (9374131,9374137):
            d=np.random.default_rng(seed).normal(size=S.q.shape);d/=np.linalg.norm(d);logs=[]
            analytic=np.array([q@d.ravel() for q in grads])
            for h in (1.e-6,2.5e-7):
                vals=[]
                for sign in (-1,1):
                    moved=S.with_q(S.q+sign*h*d);trial=sample(moved,*RULE)
                    vals.append(np.array([value_and_direction(moved,trial,z['frequency'],z['radial_profile'],False)[0]['squared_objective'] for z in selected]))
                cur=(vals[1]-vals[0])/(2*h)
                logs.append(dict(step=h,actual=cur,analytic=analytic,error=float(np.linalg.norm(cur-analytic)/max(1.e-5,np.linalg.norm(analytic)))))
            tests.append(dict(seed=seed,checks=logs,pass_signed=min(z['error'] for z in logs)<7.e-4))
        st['two_adjoint_checks']=tests;save()
        vel=Alignment(S,C,M,wm)
        np.savez_compressed(a.out/'fixed-double-harmonic-field.npz',coefficients=vel.pair.co,angle_offset=vel.phase,
            radial_knots=vel.pair.spline.t,degree=vel.pair.spline.k,modes=vel.pair.m,
            scalar_solve=wm['corrections'][:,0],angular_solve=wm['corrections'][:,1])
        st['flow_fit']=vel.info
        step0=Maps(vel,0.,1);mapped=RawRead(S,step0);base3=parent['final_actual']
        grids=prepare_grids(mapped,C,M,dual,base3)
        old=[metrics(g,mapped) for g in grids]
        if any(abs(z[k]-v[k])>5.e-9 for z,v in zip(old[:3],base3,strict=True) for k in ('eta','rms')):
            raise ArithmeticError('original 41 mesh readings do not match')
        st['baseline_five_rules']=old
        obsers=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        phys,sweep,r,_=closed(S,C,obsers);accepted_map=step0;amount=0.
        flow_trials=[];st['flow_trials']=flow_trials
        for h in (-.12,-.035,.035,.12):
            row=dict(time=h);flow_trials.append(row)
            try:
                moved,pre=compare_on_original_labels(S,C,M,grids,vel,h,8);row['coarse']=pre
                if not merit(pre,old):continue
                moved,replay=compare_on_original_labels(S,C,M,grids,vel,h,20);row['fine']=replay
                if not merit(replay,old) or max(abs(v[k]-z[k]) for v,z in zip(pre,replay,strict=True) for k in ('eta','rms'))>4.e-6:continue
                check=verify(moved,C,S);row['physical_chain']=check
                if not all(v['passes'] for v in check['actual_composed_inverse_and_harmonic']):continue
                po,sw,rr=rolled(S,C,moved.map,obsers);row['closed_physical']=po
                if not geometry_ok(po,sw,phys,sweep):continue
            except (ArithmeticError,np.linalg.LinAlgError) as ex:
                row['unresolved']=str(ex);continue
            accepted_map=moved.map;amount=h;phys,sweep,r=po,sw,rr;old=replay
            st['accepted'].append(dict(kind='registration',amount=h,physical_shape_changed=False,eta=[z['eta'] for z in old]))
            operand(h);save();break
        mapped=RawRead(S,accepted_map);grids=prepare_grids(mapped,C,M,dual,base3)
        old=[metrics(g,mapped) for g in grids];strict=parent['final_strict']
        with checked(a.true_peaks,CURVATURE) as archive:hist=json.loads(member(archive,'summary.json'))
        fixed=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(k)) for k in v['tangent']]))
               for b in hist['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
        labels=fixed_labels(W.parent.base.edges,12,128);ix={v:j for j,v in enumerate(labels)}
        six=[(ix[tuple(map(Q,z['source']))],ix[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.) for z in W.radius_already_tested if z['reject']]
        surveys=[PhysicalSurvey(S,lab) for lab in (labels,band_labels(hist,22,111,Q(1,3)),band_labels(hist,31,131,Q(2,5)))]
        dense=[sur.dense(S,r) for sur in surveys];basepk=near_peak(dense);obstacles=[];active=[]
        for j,g in enumerate(grids):
            if j<3:
                b,_=eigen_rows(g,mapped,C,M);active.append(Bundle(b.value,b.jac[:,C.q.size:],b.name,b.bound))
            else:
                b,ck=latitude_directions(g,mapped)
                if not all(z['passes'] for z in ck):raise ArithmeticError('true fixed-latitude derivative mismatch')
                active.append(b)
        for j,sur in enumerate(dense):
            bs,ck,_=actual_contact_rows(S,sur,six if j==0 else [],0)
            if not all(z['passes'] for z in ck):raise ArithmeticError('rolling derivative mismatch')
            obstacles+=bs
        offers=[]
        if all(r['pass_signed'] for r in tests):
            for z,g in zip(selected,grads,strict=True):
                val=z['squared_objective'];group=Bundle(np.array([val]),g[None,:],'fixed_metric',val)
                if np.max(abs(g))>0:offers.append(('direct-moment-'+str(z['frequency']),-.002*g/np.max(abs(g))))
                for scale in (.00065,.002):
                    d,log=proposal(active+[group]+obstacles,0,scale,scale,'strain')
                    if d is not None:offers.append(('coupled-moment-'+str(z['frequency'])+'-'+str(scale),d))
        d,log=proposal(active+obstacles,0,.0012,.0012,'both')
        if d is not None:offers.append(('original-gram-and-geometry',d))
        seen=set();pool=[]
        for tag,d in offers:
            for h in (1.,.5,.25,.125,.0625,.03125,.015625):
                candidate=S.with_q(S.q+h*d.reshape(S.q.shape));key=candidate.q.tobytes()
                if key in seen:continue
                seen.add(key);read=[metrics(t,candidate) for t in grids]
                if merit(read,old):pool.append((max(z['eta'] for z in read),tag,h,candidate,read))
        for _,tag,h,ns,read in sorted(pool,key=lambda row:row[0])[:10]:
            row=dict(tag=tag,line=h,metric=read);st['attempts'].append(row);save()
            po,sw,rr=rolled(ns,C,accepted_map,obsers)
            if not geometry_ok(po,sw,phys,sweep):continue
            check=[v.dense(ns,rr) for v in surveys]
            if any(q.stats[k]>max(f,y.stats[k])+.00005 for q,y in zip(check,dense,strict=True) for k,f in (('curvature',1.),('ball_defect',0.))):continue
            ex=strict_geometry(ns,surveys,check,six,fixed);row['directed']=ex;save()
            if any(Q(z['tau2_kappa2'][1])>=1 for z in ex['original_twenty']) or any(Q(z['defect'][1])>=0 for z in ex['original_six']):continue
            if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
            after=sample(ns,*RULE)
            trial_rows=[value_and_direction(ns,after,z['frequency'],z['radial_profile'],False)[0] for z in selected]
            row['actual_moments_after']=trial_rows
            if 'moment' in tag and sum(z['squared_objective'] for z in trial_rows)>=sum(z['squared_objective'] for z in selected):continue
            S,old,strict=ns,read,ex;st['accepted'].append(dict(kind='spatial',tag=tag,scale=h,physical_shape_changed=True,
                previous_peak=basepk,current_peak=near_peak(check),eta=[z['eta'] for z in read]));operand(amount)
            save_pair(a.out/'accepted-child-harmonic-pair.npz',after);save();break
        st.update(complete=True,final_five_rules=old,final_strict=strict,phases=replay_at_phases(RawRead(S,accepted_map),C,M))
    except Exception as ex:
        st['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],
               original=st.get('baseline_five_rules'),final=st.get('final_five_rules'),moments=st.get('moments_before'),
               signed=st.get('two_adjoint_checks')),default=native_json,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','pair_archive','out'):
        p.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);science(a)
