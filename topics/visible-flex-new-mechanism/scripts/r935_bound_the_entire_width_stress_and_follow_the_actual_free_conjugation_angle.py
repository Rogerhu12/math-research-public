"""Resolve the true root's width polynomial, or continue a returned physical width with an independent angle and shape."""
import argparse
import hashlib
import json
import time
from functools import lru_cache
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_aspect_ratio_dependence_of_the_whole_quartic_cubic_and_its_polar_fields import full_charts
from r935_the_quartic_cubic_source_and_two_complete_spatial_harmonic_corrections import install
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import observe
from r935_joint_continuous_conjugation_angle_load_and_cartesian_steps import system,directions
from r935_direct_all_positive_meridian_widths_at_the_isolated_twofold_ground import run_certificate
from r935_support_direction_diameter_of_a_whole_angular_polynomial_sphere import diameter
from r935_diameters_and_ordered_normal_balls_for_the_whole_scaled_meridian import Body,verify
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,mode,folder,out):
    t0=time.monotonic_ns();io_ns=0;costs={};stack=[]
    def io(fn):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-t
    def pay(name,fn):
        t=time.monotonic_ns();before=io_ns;stack.append(0)
        try:return fn()
        finally:
            dt=time.monotonic_ns()-t-(io_ns-before);inside=stack.pop()
            if stack:stack[-1]+=dt
            a=costs.setdefault(name,[0,0]);a[0]+=1;a[1]+=dt-inside
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(experiment=cfg['identity'],mode=mode,qualified=False,continuous_qualification=False,status='receiving actual scientific fields')
    def save():
        if not stack:
            key='remaining physical branch decisions'
            costs[key]=[1,max(0,time.monotonic_ns()-t0-io_ns-sum(a[1] for k,a in costs.items() if k!=key))]
        doc.update(exclusive_science_ns=time.monotonic_ns()-t0-io_ns,costs=costs)
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    def read(name):return io(lambda:json.loads((folder/(name+'.json')).read_text()))
    try:
        old=read('source');m=old['native_angular_order'];metric=old['fixed_metric_sha256']
        if metric!=cfg['parents'][str(m)]['frozen_metric'] or m!=(2 if mode=='certificate' else int(mode)) or hashlib.sha256(json.dumps(old['model'],sort_keys=True,separators=(',',':')).encode()).hexdigest()!=metric:
            raise ValueError('source width and frozen material do not match')
        doc.update(parent=cfg['parents'][str(m)],source_cost_ns=old['exclusive_science_ns'],frozen_descriptor=old['model'],fixed_metric_sha256=metric)
        if mode=='certificate':
            h59=read('ground');prev=read('unity');doc.update(stages=[],status='exact-root continuum, all positive widths')
            def record(v):
                doc['stages'].append(v);save()
                if 'coefficients' in v:
                    print('WIDTH_POLYNOMIAL',v['radial_bins'],v['coefficients'],v['positive_width_roots'],
                          v['all_positive_widths_excluded'],v.get('unique_positive_squared_width'),v.get('middle_equatorial_curvature_excludes_one_tenth_mid_diameter'),len(v['unresolved']),flush=True)
            final=pay('directed all-width cubic signs and root intervals',lambda:run_certificate(h59,prev,old,cfg['proof'],record))
            doc.update(status='all scheduled sign decisions recorded',final=final);save()
            print('WIDTH_EXACT',final['all_positive_widths_excluded'],final.get('unique_positive_squared_width'),final.get('middle_equatorial_curvature_excludes_one_tenth_mid_diameter'),len(final['unresolved']),doc['exclusive_science_ns'],flush=True)
            return
        mod=old['calibration'];modes=[tuple(x) for x in old['mode_labels']];fs=[Chebyshev(c) for c in old['radial_field']['coefficients']]
        third=None
        if 'restored_harmonics' in old:
            third=[[Chebyshev(c) for c in v['actual_cartesian_polynomials']] for v in old['restored_harmonics']]
        doc.update(calibration=mod,mode_labels=modes,radial_field=old['radial_field'],restored_harmonics=old.get('restored_harmonics'),branches=[],
                   original_cover=old['initial_radius_tests'],status='finite true spatial path and material continuation')
        @lru_cache(maxsize=12)
        def chart(i,turn):
            C,B,R=full_charts(mod,cfg['grids'][i],modes,turn,fs)
            if third is not None:install(C,third);install(B,third)
            return C,B,R
        def score(o):return max(x['score'] for x in o)+.18*np.mean([x['score'] for x in o])
        for branch_index,orig in enumerate(old['branches']):
            if 'power_controls' not in orig:continue
            sign=orig['sign'];p=[np.asarray(c) for c in orig['power_controls']];dim=len(p[0]);t0angle=orig['turn']
            row=dict(sign=sign,parent_updates=orig['accepted'],parent_turn=t0angle,selected_angle_candidates=[],steps=[],spatial_updates=0,
                     material_angle_only_updates=0,strict_image_change_somewhere=orig['strict_image_change_somewhere'])
            doc['branches'].append(row);best=None
            angles=list(dict.fromkeys(float(x)%1 for x in [t0angle,*cfg['escape_angles'],t0angle-1/(12*m),t0angle+1/(12*m)]))
            def observations(p,turn):
                return [pay('fixed actual labels on both real conjugate spatial legs',lambda i=i:observe(chart(i,turn),p,cfg['loads'],cfg)) for i in (0,1)]
            for turn in angles:
                try:obs=observations(p,turn)
                except (ValueError,np.linalg.LinAlgError) as ex:row['selected_angle_candidates'].append([turn,repr(ex)]);continue
                v=score(obs);row['selected_angle_candidates'].append([turn,v,[s['anchor']['material_ratio_to_observed_D'] for s in obs]])
                if best is None or v<best[0]:best=(v,turn,obs)
            if best is None:row['status']='all spatial turns irregular';save();continue
            loss,turn,obs=best
            if turn!=float(t0angle)%1:row['material_angle_only_updates']+=1
            row.update(power_controls=p,turn=turn);save()
            for it in range(cfg['iterations']):
                if (time.monotonic_ns()-t0)/1.e9>cfg['seconds']*(branch_index+1)/len(old['branches'])-cfg['reserve']:break
                jm,km=cfg['levels'][it%len(cfg['levels'])]
                ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+d for i in ids for d in range(3)]+list(range(dim-(18 if third is not None else 9),dim)))
                eq=[pay('coupled fixed-material and comoving geometry rows with the real angular velocity',
                        lambda i=i:system(chart(i,turn),chart(i,turn)[1],p,cfg['loads'],cfg,ix)) for i in (0,1)]
                omega,dr,up=pay('actual joint material-angle, physical-load and full spatial correction',lambda:directions(eq,dim,ix,cfg))
                won=False
                for a in cfg['scales']:
                    nt=float((turn+a*omega/(2*np.pi))%1);new=dilate(p,1+a*dr)
                    new[3]+=a*(up[0]+up[1]);new[4]-=a*up[1]
                    try:o=observations(new,nt)
                    except (ValueError,np.linalg.LinAlgError) as ex:row['steps'].append([it,a,nt,repr(ex)]);continue
                    val=score(o);row['steps'].append([it,a,nt,dr,omega,val,[r['anchor']['material_ratio_to_observed_D'] for r in o]])
                    if val<loss-1.e-9:
                        changed=any(np.any(v!=u) for v,u in zip(new,p));p,turn,loss,obs=new,nt,val,o
                        if changed:row['spatial_updates']+=1
                        else:row['material_angle_only_updates']+=1
                        won=True;break
                row.update(turn=turn,power_controls=p,design=obs);save()
                if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            H,B,R=pay('independent held spherical chart at its final real angle',lambda:chart(2,turn))
            end=value(p,1.);held=pay('held complete physical information at all independent times',
                                    lambda:observe((H,B,R),p,cfg['held_loads'],cfg))
            reg=pay('two-handed fixed material witnesses at these real end labels',
                    lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('rational full initial body and actual rotated endpoint witnesses',
                     lambda:verify(mod,modes,p,fs,Q(str(turn)),H,reg,cfg,third))
            supp=pay('complete end diameter from all directional supports and second-order angular interpolation',
                     lambda:diameter(Body(mod,modes,p,fs,third),*cfg['support']))
            D=min(Q(cert['D_initial_upper']),Q(supp['upper']));tau=np.nextafter(float(D/10),np.inf)
            lower=min(Q(v['lower']) for v in cert['by_handedness'])
            real=pay('held ordered ball gaps and principal curvatures using the common rigorous diameter upper',
                    lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (H,B)])
            polytime=pay('continuous load polynomials on both independent sets of observed material labels',
                    lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (H,B)])
            row.update(held=held,registration=cert,direction_diameter=supp,actual_D_upper=str(D),true_material_ratio_lower=str(lower/D),
                       at_upper_radius=real,whole_time_at_held_material=polytime)
            save();geo=held['phases'];measured=held['anchor']['D']
            print('ANGLE_PATH',m,sign,row['spatial_updates'],row['material_angle_only_updates'],turn,measured,float(D),
                  held['anchor']['material_ratio_to_observed_D'],float(lower/D),max(x['eta'] for x in geo),max(x['curvature_ratio'] for x in geo),
                  min(x['ball_gap'] for x in geo),max(x['curvature_ratio'] for side in real for x in side),
                  min(x['ball_gap'] for side in real for x in side),max(x['finite_labels_whole_time_gram_bound'] for side in polytime for x in side),flush=True)
            chart.cache_clear()
        doc.update(status='both actual registration and physical schedules complete');save()
        print('ANGLE_RETURN',m,metric,doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',required=True,choices=('certificate','2','3'))
    for k in ('config','input','output'):p.add_argument('--'+k,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),v.mode,v.input,v.output)
