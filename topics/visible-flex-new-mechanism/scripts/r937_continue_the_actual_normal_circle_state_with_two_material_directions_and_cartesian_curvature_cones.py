"""Continue the actual normal-circle spatial state with a simultaneous two-coordinate and physical correction."""
import argparse
import io
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r937_normal_circle_shooting_and_spatial_quadratics_after_the_actual_meridian_registration import (
    receive44,PARENT44,score,serialize,physical_debts,physical,phase_metric,phase_ok,Grid,
    SIZES,Sites,Frozen,DualTest,fixed_latitudes,checked,member,merit,PhysicalSurvey,strict_geometry,
    CURVATURE,TerminalObserver,fixed_labels,band_labels,actual_contact_rows,map_check,near_peak,geometry_ok,
    save_state,native_json,Chain,Meridian,NormalMap,QuadraticDictionary,Quadratic)
from r937_full_registered_two_component_material_inverse import MaterialBasis,FullInverse
from r937_principal_curvature_cones_inside_every_actual_quadratic_support import ShellCorners
from r937_joint_spatial_and_full_material_frame_on_the_frozen_eight_angle_metric import Mesh,solve
from r937_directed_variation_of_the_original_eight_angle_material_frame import envelope,actual_update_box
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT

def restore_map(doc):
    how=doc['type']
    if how=='composition':return Chain(restore_map(doc['first']),restore_map(doc['second']))
    if how=='two triangular maps':
        return NormalMap(doc['left'],doc['right'],np.array(doc['knots']),np.array(doc['radial']),np.array(doc['angular']))
    if how=='radial':
        return Meridian(doc['left'],doc['right'],np.array(doc['knots']),np.array(doc['coefficients']))
    if how=='full inverse':return FullInverse(MaterialBasis(doc['frequency']),np.array(doc['coefficients']))
    raise ValueError('unrecognized material-coordinate checkpoint')

def write_map(obj):
    if isinstance(obj,FullInverse):
        return dict(type='full inverse',frequency=int(obj.basis.k.max()),coefficients=obj.co,contraction=str(obj.lip))
    if isinstance(obj,Chain):return dict(type='composition',first=write_map(obj.inner),second=write_map(obj.outer))
    return serialize(obj)

def restore(a):
    W,raw,C,old,p41,_=receive44(a);fields=QuadraticDictionary(raw);S=Quadratic(fields,raw.collapsed()[1])
    with checked(a.normal_parent,a.normal_sha) as z:
        parent=json.loads(member(z,'summary.json'))
        if not parent['complete'] or parent.get('error') or parent['parent_sha256']!=PARENT44 or parent['base_physical_steps']!=44:
            raise ValueError('not the actual 44-step normal-circle continuation')
        with np.load(io.BytesIO(member(z,'actual-quadratic-spatial-coefficients.npz')),allow_pickle=False) as f:
            if str(f['parent'])!=PARENT44 or not np.array_equal(f['pivots'],fields.pivots) or f['q'].shape!=S.q.shape:
                raise ValueError('quadratic physical basis mismatch')
            S=S.with_q(f['q'].copy())
        reg=restore_map(json.loads(member(z,'current-material-map.json')))
    return W,raw,S,C,p41,parent,reg

def read(grid,shape,C,warp):return [q.at(shape,C,warp,False).score() for q in grid]

def accept_metric(now,old):
    return merit(now,old) and all(np.isfinite([x['rms'],x['eta']]).all() and x['eta']<=y['eta']+1.e-5
                                  for x,y in zip(now,old,strict=True))

def target_cells(grids,step,update):
    # These true-coefficient enclosures concern only the reported points. The trust
    # radius here is derived from the value of the returned actual finite update.
    ans=[]
    for q in grids:
        x=np.r_[step.ravel(),update.co.ravel()]
        record=q.actual(x,update);t,p=record['raw'];r=Q.from_float(float(t))
        # The sampled rule selects t. The true trust box covers all angles on
        # that latitude and uses every nonzero binary coefficient of the map.
        if LEFT<r<RIGHT:
            rad,jb=actual_update_box(r,update)
            out=envelope(r,rad,jb,2)
            ans.append(dict(t=str(r),angle=float(p),radial_trust=str(rad),normalized_jet_trust=str(jb),
                            original_target_frame={k:(str(v) if isinstance(v,Q) else v) for k,v in out.items()}))
    return ans

def main(a):
    W,raw,S,C,p41,parent,warp=restore(a)
    n=44+sum(z['type']=='physical' for z in parent['accepted'])
    M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    nodes=[Grid(raw,dual,*q) for q in SIZES]+fixed_latitudes(raw,C,M,p41['final_actual'])
    sites=[Sites(v,C,M) for v in nodes];thin=[Sites(v,C,M,4 if i<3 else 3) for i,v in enumerate(nodes)]
    obs=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
    basis=MaterialBasis(3);st=dict(complete=False,parent=a.normal_sha,base_physical_steps=n,
        inherited_registrations=sum(z['type']=='registration' for z in parent['accepted']),
        accepted=[],iterations=[],frozen_eight_angle_target=True,continuous_metric=False,continuous_reach=False)
    def save():save_state(a.out/'summary.json',st)
    def checkpoint():
        np.savez_compressed(a.out/'current-quadratic-Cartesian.npz',q=S.q,pivots=S.g.pivots,physical_parent=a.normal_sha)
        save_state(a.out/'current-full-material-map.json',write_map(warp))
    try:
        prior=read(sites,S,C,warp)
        if any(abs(x[k]-y[k])>1.e-7 for x,y in zip(prior,parent['final_five'],strict=True) for k in ('eta','rms')):
            raise ArithmeticError('incoming registered five-grid shape mismatch')
        base,sw,rd=physical(S,C,warp,obs);phases=phase_metric(S,C,M,warp)
        with checked(a.true_peaks,CURVATURE) as z:hist=json.loads(member(z,'summary.json'))
        fixed=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(i)) for i in v['tangent']]))
               for r in hist['radial_bands'] for v in r['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
        L=fixed_labels(W.parent.base.edges,12,128);ix={x:i for i,x in enumerate(L)}
        pairs=[(ix[tuple(map(Q,z['source']))],ix[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.) for z in W.radius_already_tested if z['reject']]
        surveys=[PhysicalSurvey(S,v) for v in (L,band_labels(hist,22,111,Q(1,3)),band_labels(hist,31,131,Q(2,5)))]
        dense=[v.dense(S,rd) for v in surveys];strict=parent['final_strict'];st['initial']=prior;checkpoint();save()
        for it in range(2):
            blocks=[s.at(S,C,warp,True) for s in sites];model=[Mesh(v,M,basis) for v in blocks]
            geom=[];rec=dict(physical_and_material_trials=[],programs=[]);st['iterations'].append(rec)
            for j,cur in enumerate(dense):
                v,ck,_=actual_contact_rows(S,cur,pairs if j==0 else [],0);geom+=v
                if not all(x['passes'] for x in ck):raise ArithmeticError('incoming actual physical contact derivative mismatch')
            corners=ShellCorners(S,obs,rd)
            pool=[]
            for tr,ang,ratio in ((.003,.045,.97),(.012,.085,.92),(.035,.17,.81)):
                offers,history=solve(model,basis,geom,corners,tr,ang,ratio,14)
                rec['programs'].append(dict(trust=tr,material=ang,ratio=ratio,cuts=history,offers=len(offers)));save()
                for step,reg,info in offers:
                    q=S.with_q(S.q+step);full=Chain(reg,warp)
                    cr=read(thin,q,C,full)
                    pool.append((score(cr),step,reg,full,dict(**info,physical_trust=tr,material_trust=ang,target_fraction=ratio)))
            changed=False
            for _,step,reg,full,info in sorted(pool,key=lambda v:v[0])[:10]:
                ns=S.with_q(S.q+step);rr=read(sites,ns,C,full)
                row=dict(**info,five=rr);rec['physical_and_material_trials'].append(row);save()
                if not accept_metric(rr,prior):row['rejected']='five actual fixed material grids';continue
                signed=map_check(ns,C,full);row['signed_complete_chart']=signed
                if not all(x['passed'] for x in signed):row['rejected']='true material two-jet';continue
                p,sp,r=physical(ns,C,full,obs);ph=phase_metric(ns,C,M,full)
                if not geometry_ok(p,sp,base,sw):row['physical_rejection']=physical_debts(p,base,sp,sw);continue
                if not phase_ok(ph,phases):row['phase_rejection']=ph;continue
                ds=[v.dense(ns,r) for v in surveys]
                bad=[(j,k,z.stats[k],y.stats[k]) for j,(z,y) in enumerate(zip(ds,dense,strict=True))
                     for k,b in (('curvature',1.),('ball_defect',0.)) if z.stats[k]>max(b,y.stats[k])+5.e-5]
                if bad:row['dense_rejection']=bad;continue
                ex=strict_geometry(ns,surveys,ds,pairs,fixed);row['directed']=ex
                if any(Q(i['tau2_kappa2'][1])>=1 for i in ex['original_twenty']) or any(Q(i['defect'][1])>=0 for i in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                delta_shape=bool(np.any(step));delta_map=bool(np.any(reg.co))
                row['local_target_envelopes']=target_cells(model,step,reg)
                st['accepted'].append(dict(type='joint' if delta_shape and delta_map else ('spatial' if delta_shape else 'registration'),
                    physical_shape_changed=delta_shape,material_coordinates_changed=delta_map,five=rr,old_peak=near_peak(dense),
                    new_peak=near_peak(ds),spatial_norm=float(np.linalg.norm(step)),material_norm=float(np.linalg.norm(reg.co))))
                S,warp,prior,base,sw,rd,phases,dense,strict=ns,full,rr,p,sp,r,ph,ds,ex;checkpoint();save();changed=True;break
            if not changed:break
        st.update(complete=True,final_five=prior,final_strict=strict,final_phase=phases)
    except Exception as exc:
        st['error']=type(exc).__name__+': '+str(exc);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],final=st.get('final_five'),
            trials=[[{k:v for k,v in row.items() if k in ('rejected','physical_rejection','dense_rejection','phase_rejection','line',
                     'physical_trust','material_trust','target_fraction')} for row in rec['physical_and_material_trials']]
                   for rec in st['iterations']]),allow_nan=False,default=native_json,separators=(',',':')),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','latest','newest','normal_parent','normal_sha','out'):
        parser.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
