"""Reparameterize the actual 44-step shell along normal and orthogonal curves, then vary its physical shape."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import io
import json
import numpy as np
from r937_fixed_meridian_labels_and_true_cartesian_directions_from_forty_three_physical_updates import (
    restore43,Sites,phase_metric,phase_ok,physical,Meridian,map_check,SIZES,Grid,DualTest,Frozen,checked,member,
    merit,TerminalObserver,PhysicalSurvey,fixed_labels,band_labels,CURVATURE,near_peak,geometry_ok,strict_geometry,
    actual_contact_rows,proposal,save_state,native_json)
from r937_apply_a_raw_harmonic_flow_to_the_retained_material_registration import fixed_latitudes
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN
from r937_normal_geodesics_and_jacobi_width_on_the_actual_r937_shape import shoot
from r937_positive_triangular_coordinates_from_full_normal_circles import NormalMap,Chain,fit_normal
from r937_transport_the_interior_angles_orthogonally_on_the_actual_registered_surface import orthogonal_maps
from r937_quadratic_ambient_fields_in_the_two_true_contact_bands_and_bridge import Quadratic,QuadraticDictionary


PARENT44='f50baea74d79cbfdeb28aed422d0f0a3363107f2d12c851d3f969f8d774db3ff'


def receive44(a):
    W,raw,C,base,p41,p43=restore43(a)
    with checked(a.newest,PARENT44) as z:
        parent=json.loads(member(z,'summary.json'))
        if not parent['complete'] or parent.get('error') or parent['base_spatial_steps']!=43 or [q['type'] for q in parent['accepted']]!=['material registration','spatial']:
            raise ValueError('expected one positive meridian registration and one physical update from 43')
        with np.load(io.BytesIO(member(z,'actual-current-registered-shape.npz')),allow_pickle=False) as f:
            if not np.array_equal(raw.b.x,f['extra_knots']) or not np.array_equal(C.q,f['original_chart']) or not np.array_equal(base,f['retained_spline']):
                raise ValueError('the archived 44-step physical shape has different basis or material labels')
            raw=raw.with_q(f['extra_cartesian'].copy());l,r=f['meridian_endpoints']
            reg=Meridian(l,r,f['meridian_knots'],f['meridian_coefficients'])
            if not reg.moving:raise ValueError('the actual accepted meridian map is missing')
    return W,raw,C,reg,p41,parent


def score(rows):return max(z['eta'] for z in rows)+.15*sum(z['rms'] for z in rows)


def serialize(reg):
    if isinstance(reg,Chain):return dict(type='composition',first=serialize(reg.inner),second=serialize(reg.outer))
    if isinstance(reg,NormalMap):return dict(type='two triangular maps',left=reg.left,right=reg.right,knots=reg.knots,radial=reg.rc,angular=reg.ac)
    return dict(type='radial',left=reg.left,right=reg.right,knots=reg.knots,coefficients=reg.co)


def physical_debts(row,base,sw,prior):
    def info(now,old,swept):
        out=[]
        for i,(a,b) in enumerate(zip(now,old,strict=True)):
            m={'curvature':a['k']-max(b['k'],1.)-1.e-6,'ball':min(b['ball'],-1.e-10)-a['ball']}
            if not swept:m['held']=.3*a['D']-a['held']
            for k,x in m.items():
                if not np.isfinite(x) or x>0:out.append(dict(row=i,gate=k,excess=x))
        return sorted(out,key=lambda z:-z['excess'])[:6]
    return dict(shell=info(row,base,False),sweep=info(sw,prior,True))


def main(a):
    W,raw,C,original,p41,parent=receive44(a);M=Frozen();dual=DualTest(a.thomson_archive,a.thomson_sha)
    g=QuadraticDictionary(raw);S=Quadratic(g,raw.collapsed()[1]);warp=original
    basegrids=[Grid(raw,dual,*spec) for spec in SIZES]+fixed_latitudes(raw,C,M,p41['final_actual'])
    sites=[Sites(z,C,M) for z in basegrids];cheap=[Sites(z,C,M,5 if i<3 else 3) for i,z in enumerate(basegrids)]
    st=dict(complete=False,base_physical_steps=44,parent_sha256=PARENT44,accepted=[],candidate_maps=[],
            cartesian_trials=[],continuous_metric=False,continuous_reach=False,source_columns=int(S.q.size))
    def save():save_state(a.out/'summary.json',st)
    def operand():
        save_state(a.out/'current-material-map.json',serialize(warp))
        np.savez_compressed(a.out/'actual-quadratic-spatial-coefficients.npz',q=S.q,pivots=g.pivots,parent=PARENT44)
    read=lambda model,reg,grid:[x.at(model,C,reg,False).score() for x in grid]
    def eligible(new,old):
        return merit(new,old) and all(z['eta']<=v['eta']+1.e-5 for z,v in zip(new,old,strict=True))
    try:
        initial=last=read(raw,warp,sites);cheap0=read(raw,warp,cheap)
        if any(abs(z[k]-v[k])>1.e-7 for z,v in zip(last,parent['final_five'],strict=True) for k in ('rms','eta')):
            raise ArithmeticError('failed to reproduce actual five-grid parent 44')
        st['initial']=initial;phases=phase_metric(raw,C,M,warp)
        obs=[TerminalObserver(8,37,False,W.end),TerminalObserver(10,47,True,W.end)]
        base,sw,radius=physical(raw,C,warp,obs);operand();save()
        normal=[];shear=[]
        for n,panels,off in ((32,58,0.),(49,96,.37)):
            t,p,z,r=shoot(raw,C,M,.10,n,panels,off)
            st.setdefault('normal_coordinates',[]).append(r);save()
            if n==49 and t[-1]>LEFT+.018*SPAN:
                right=LEFT+.14*SPAN
                knots,u,v,fit=fit_normal(t,p,z,warp,right,6)
                for scale in (1.,.65,.38,.19,.09,-.09):
                    try:chart=NormalMap(LEFT,right,knots,u*scale,v*scale)
                    except ValueError as err:
                        st['candidate_maps'].append(dict(source='normal rays',scale=scale,invalid=str(err)));continue
                    normal.append((chart,dict(source='normal rays',scale=scale,fit=fit)))
        for reg,row in orthogonal_maps(raw,C,M,warp):shear.append((reg,row))
        pool=[]
        def assess(candidates):
            top=[]
            for trial,doc in candidates:
                row=dict(**doc,determinant_floor=str(trial.floor));st['candidate_maps'].append(row)
                z=read(raw,trial,cheap);row['coarse_eta']=[c['eta'] for c in z]
                if all(c['eta']<=v['eta']+.035 for c,v in zip(z,cheap0,strict=True)):
                    top.append((score(z),trial,row))
            save()
            for _,trial,row in sorted(top,key=lambda x:x[0])[:3]:
                z=read(raw,trial,sites);row['five']=z
                if eligible(z,last):pool.append((score(z),trial,row,z))
            return sorted(top,key=lambda x:x[0])[:2]
        radials=[]
        for gain in (.18,.38,.65,.90):
            try:nextmap=Meridian(original.left,original.right,original.knots,original.co*(1+gain))
            except ValueError:continue
            radials.append((nextmap,dict(source='extend accepted radial map',gain=gain)))
        if radials:top_r=assess(radials)
        else:top_r=[]
        top_n=assess([(Chain(m,original),row) for m,row in normal])
        top_s=assess([(Chain(m,original),row) for m,row in shear])
        combined=[]
        for _,rmap,rdoc in top_n+top_r:
            for _,smap,sdoc in top_s:
                combined.append((Chain(smap.inner,rmap),dict(source='orthogonal bridge plus waist correction',
                       waist_method=rdoc['source'],bridge_anchor=sdoc['anchor'],bridge_scale=sdoc['scale'])))
        assess(combined)
        for _,candidate,row,z in sorted(pool,key=lambda u:u[0])[:4]:
            checks=map_check(raw,C,candidate);row['directional_checks']=checks
            if not all(q['passed'] for q in checks):continue
            current,ss,rr=physical(raw,C,candidate,obs)
            if not geometry_ok(current,ss,base,sw):row['geometry_rejection']=physical_debts(current,base,ss,sw);continue
            pp=phase_metric(raw,C,M,candidate)
            if not phase_ok(pp,phases):row['phase_rejection']=pp;continue
            warp,last,base,sw,radius,phases=candidate,z,current,ss,rr,pp
            st['accepted'].append(dict(type='registration',method=row['source'],physical_shape_changed=False,five=z));operand();save();break
        with checked(a.true_peaks,CURVATURE) as arc:hist=json.loads(member(arc,'summary.json'))
        fixed=[(Q(v['label'][0]),Q(v['label'][1]),np.array([float(Q(k)) for k in v['tangent']]))
               for b in hist['radial_bands'] for v in b['localized_real_kappa']['fixed_point_certificate'] if v['reject']]
        labels=fixed_labels(W.parent.base.edges,12,128);ix={v:j for j,v in enumerate(labels)}
        six=[(ix[tuple(map(Q,z['source']))],ix[tuple(map(Q,z['target']))],z['reflected'],z['sign'],0.) for z in W.radius_already_tested if z['reject']]
        surveys=[PhysicalSurvey(S,x) for x in (labels,band_labels(hist,22,111,Q(1,3)),band_labels(hist,31,131,Q(2,5)))]
        dense=[v.dense(S,radius) for v in surveys];strict=parent['final_strict']
        for it in range(2):
            gr=[v.at(S,C,warp,True) for v in sites];groups=[v.bundle() for v in gr];gm=[]
            for j,z in enumerate(dense):
                b,ch,_=actual_contact_rows(S,z,six if j==0 else [],0);gm+=b
                if not all(x['passes'] for x in ch):raise ArithmeticError('physical polynomial columns failed their signed checks')
            rec=dict(iteration=it,offers=[],replays=[]);st['cartesian_trials'].append(rec);pool=[];seen=set()
            for step in (.001,.004,.012,.035):
                for policy in ('strain','both'):
                    v,info=proposal(groups+gm,0,step,step,policy)
                    if v is None:continue
                    rec['offers'].append([step,policy])
                    for scale in (1.,.5,.25,.125,.0625,.03125,.015625):
                        delta=v.reshape(S.q.shape)*scale;key=delta.tobytes()
                        if key in seen:continue
                        seen.add(key);z=[h.score(delta) for h in gr]
                        if eligible(z,last):pool.append((score(z),step,policy,scale,delta,z))
            save();gained=False
            for _,step,policy,scale,delta,quick in sorted(pool,key=lambda u:u[0])[:12]:
                ns=S.with_q(S.q+delta);z=read(ns,warp,sites)
                row=dict(step=step,policy=policy,scale=scale,five=z);rec['replays'].append(row);save()
                if max(abs(a[k]-b[k]) for a,b in zip(z,quick,strict=True) for k in ('eta','rms'))>3.e-8:
                    raise ArithmeticError('quadratic Cartesian fields failed exact coefficient-affine replay')
                if not eligible(z,last):row['rejected']='five material grids';continue
                p,s,r=physical(ns,C,warp,obs)
                if not geometry_ok(p,s,base,sw):row['geometry_rejection']=physical_debts(p,base,s,sw);continue
                ps=phase_metric(ns,C,M,warp)
                if not phase_ok(ps,phases):row['phase_rejection']=ps;continue
                ds=[u.dense(ns,r) for u in surveys]
                issues=[dict(survey=j,key=k,before=before.stats[k],after=after.stats[k])
                        for j,(before,after) in enumerate(zip(dense,ds,strict=True)) for k,bar in (('curvature',1.),('ball_defect',0.))
                        if after.stats[k]>max(before.stats[k],bar)+5.e-5]
                if issues:row['dense_rejection']=issues;continue
                ex=strict_geometry(ns,surveys,ds,six,fixed);row['directed']=ex
                if any(Q(a['tau2_kappa2'][1])>=1 for a in ex['original_twenty']) or any(Q(a['defect'][1])>=0 for a in ex['original_six']):continue
                if any(ex[k] and not strict[k] for k in ('strict_curvature','strict_pair')):continue
                st['accepted'].append(dict(type='physical',policy=policy,step=step,scale=scale,five=z,old_peak=near_peak(dense),new_peak=near_peak(ds)))
                S,last,base,sw,radius,phases,strict,dense=ns,z,p,s,r,ps,ex,ds;operand();gained=True;break
            save()
            if not gained:break
        st.update(complete=True,final_five=last,final_strict=strict,final_phase=phases,physical=base,sweeps=sw)
    except Exception as ex:
        st['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        save();print(json.dumps(dict(complete=st['complete'],error=st.get('error'),accepted=st['accepted'],final=st.get('final_five'),
            shooting=st.get('normal_coordinates'),candidate_rejections=[
                [{k:r[k] for k in ('policy','step','scale','geometry_rejection','dense_rejection') if k in r}
                 for r in c['replays']] for c in st['cartesian_trials']]),allow_nan=False,default=native_json,separators=(',',':')),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four',
              'radius_run','radius_sha','true_peaks','parent','thomson_archive','thomson_sha','current','latest','newest','out'):
        parser.add_argument(k,type=str if k.endswith('_sha') else Path)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True);main(a)
