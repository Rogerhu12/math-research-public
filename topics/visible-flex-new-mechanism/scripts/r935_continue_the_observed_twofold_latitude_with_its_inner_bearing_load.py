"""Build and alter the actual nonlinear Euclidean horizontal-bearing body on each observed fixed width."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_aspect_ratio_dependence_of_the_whole_quartic_cubic_and_its_polar_fields import full_charts
from r935_the_quartic_cubic_source_and_two_complete_spatial_harmonic_corrections import install
from r935_the_actual_global_nonlinear_horizontal_bearing_field_on_both_poles import clock_margin
from r935_close_the_material_latitude_with_its_actual_vertical_height import error_bound
from r935_the_actual_global_nonlinear_horizontal_bearing_field_on_both_poles import Nonlinear
from r935_a_separate_inner_bearing_load_on_the_actual_large_twofold_body import Tempered,Whole,true_support
from r935_enclose_a_whole_quartic_by_bilinear_meridian_supports_and_true_latitude_offsets import certify
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import system,increment,dilate
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,m,parent,angular,previous,out):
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
    doc=dict(identity=cfg['identity'],order=m,status='restoring the true width-selected material',continuous_qualification=False)
    def save():
        if not stack:
            rem='remaining closed latitude spatial choices'
            costs[rem]=[1,max(0,time.monotonic_ns()-t0-io_ns-sum(a[1] for k,a in costs.items() if k!=rem))]
        doc.update(exclusive_science_ns=time.monotonic_ns()-t0-io_ns,costs=costs)
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    try:
        old=io(lambda:json.loads(parent.read_text()));alternate=io(lambda:json.loads(angular.read_text()))
        sources=cfg['parents'][str(m)];metric=sources['nonlinear']['frozen_metric']
        if (old['order']!=m or old['fixed_metric_sha256']!=metric or alternate['fixed_metric_sha256']!=metric or
            hashlib.sha256(json.dumps(old['model'],sort_keys=True,separators=(',',':')).encode()).hexdigest()!=metric or
            old['model']!=alternate['frozen_descriptor'] or old['calibration']!=alternate['calibration']):
            raise ValueError('inconsistent true source metric and calibration')
        mod=old['calibration'];modes=list(map(tuple,old['mode_labels']));fs=[Chebyshev(c) for c in old['radial_field']['coefficients']]
        third=None if old.get('restored_harmonics') is None else [[Chebyshev(c) for c in v['actual_cartesian_polynomials']] for v in old['restored_harmonics']]
        J=Chebyshev(old['actual_primitive']);cb=old['clock']
        prev=io(lambda:json.loads(previous.read_text()))
        if prev['fixed_metric_sha256']!=metric or prev['exception']!="ValueError('incomplete strict whole-time clock or vertical slope')":
            raise ValueError('unexpected twofold interruption record')
        factor=Q(prev['vertical_slope_factor']);doc['previous_costs']=prev['costs'];doc['previous_cost_ns']=prev['exclusive_science_ns']
        print('RECEIVED_TWO_FOLD_CLOCK_COST',prev['exclusive_science_ns'],prev['exception'],flush=True)
        doc.update(model=old['model'],calibration=mod,mode_labels=modes,radial_field=old['radial_field'],
                   restored_harmonics=old.get('restored_harmonics'),actual_primitive=J.coef.tolist(),clock=cb,middle=old['middle'],
                   fixed_metric_sha256=metric,parents=sources,source_costs_ns=[old['exclusive_science_ns'],alternate['exclusive_science_ns']],
                   vertical_slope_factor=str(factor),order_of_square_root=cfg['sqrt_order'],
                   branches=[],status='continuing independent real parents on the common fixed material')
        tasks=[('nonlinear',r) for r in old['branches'] if 'power_controls' in r]
        tasks.extend(('angle',r) for r in alternate['branches'] if 'power_controls' in r and
                     (cfg.get('all_angle_parents',False) or (m==2 and r['sign']==-1)))
        # Keep both independently observed negative twofold parents as different spatial input records.
        if m==2:tasks.sort(key=lambda v:0 if v[0]=='angle' else 1)
        for bi,(origin,prior) in enumerate(tasks):
            turn=prior['turn'];sign=prior['sign'];orig=list(map(np.asarray,prior['power_controls']));dim=len(orig[0])
            if origin=='nonlinear':
                b0,r0=prior['selected'][2:];previous=[prior['accepted'],0]
            else:b0,r0=0.,False;previous=[prior['spatial_updates'],prior['material_angle_only_updates']]
            row=dict(source=origin,sign=sign,turn=turn,previous_spatial_angle=previous,initial=[],steps=[],accepted_xyz_or_load=0,accepted_latitude_scale=0)
            doc['branches'].append(row);native_charts=[]
            for grid in cfg['grids']:
                def create():
                    c,b,r=full_charts(mod,grid,modes,turn,fs)
                    if third is not None:install(c,third);install(b,third)
                    return c,b,r
                native_charts.append(pay('received fixed-metric columns at new physical labels',create))
            def internal(cur,r):
                a=[v.copy() for v in cur]
                for v in a:v[0]*=r
                return a
            def choose_ratio():
                r=1.
                for _ in range(60):
                    ck=clock_margin(internal(orig,r),cb)
                    if ck['complete'] and error_bound(ck['bernstein_load_max'],factor,cfg['sqrt_order'])['positive']:return r
                    r*=.5
                raise ValueError('no positive finite auxiliary scale')
            ratio=pay('select a strict internal bearing scale for this complete preserved spatial source',choose_ratio)
            row['internal_load_ratio']=ratio
            cache={}
            def charts(i,blend,rm,alpha):
                key=(i,blend,bool(rm),alpha)
                if key not in cache:
                    if len(cache)>24:cache.clear()
                    c,b,r=native_charts[i];n=cfg['sqrt_order']
                    cache[key]=pay('true derivative of the closed horizontal integral on both legs',
                          lambda:(Tempered(c,mod,J,blend,rm,alpha,n,ratio=ratio),Tempered(b,mod,J,blend,rm,alpha,n,ratio=ratio),r))
                return cache[key]
            def margins(cur):
                clock=clock_margin(internal(cur,ratio),cb)
                slope=error_bound(clock['bernstein_load_max'],factor,cfg['sqrt_order'])
                if not clock['complete'] or not slope['positive']:raise ValueError('incomplete strict whole-time clock or vertical slope')
                return clock,slope
            def inspect(cur,bs,rm,alpha,ts,ids):
                margins(cur)
                return [pay('fresh same-material Gram, curved geometry, ordered balls and two rigid alignments',
                            lambda i=i:observe(charts(i,bs,rm,alpha),cur,ts,cfg)) for i in ids]
            def old_baseline(i):
                c,b,rr=native_charts[i]
                if origin=='nonlinear':
                    c,b=Nonlinear(c,mod,J,b0,r0),Nonlinear(b,mod,J,b0,r0)
                return observe((c,b,rr),orig,cfg['loads'],cfg)
            baseline=[pay('unaltered actual source on both new grids without any additional clock',lambda i=i:old_baseline(i)) for i in (0,1)]
            desired=min(cfg['goal_fraction'],min(x['anchor']['material_ratio_to_observed_D'] for x in baseline))
            def merit(ob):
                deficit=max([0.]+[desired-x['anchor']['material_ratio_to_observed_D'] for x in ob])
                return max(x['score'] for x in ob)+.18*np.mean([x['score'] for x in ob])+cfg['amplitude_preservation']*deficit
            row.update(source_on_new_work_labels=baseline,source_amplitude_floor_in_model=desired)
            options=[('retained physical source',b0,r0,alpha,orig) for alpha in cfg['latitude_scales']]
            options.extend(('entire nonlinear source',1.,False,alpha,orig) for alpha in (0.55,1.))
            cmax=float(Q(cb['fixed_ell']))/np.sqrt(float(Q(cb['squared_clock_factor'])))
            for frac in cfg['bare_fractions']:
                q=[np.zeros_like(v) for v in orig];q[1][0]=sign*frac*cmax
                options.append(('zero Cartesian controls',1.,False,1.,q))
            work=[]
            for name,bs,rm,alpha,cur in options:
                try:o=inspect(cur,bs,rm,alpha,cfg['initial_times'],[0])
                except (ValueError,np.linalg.LinAlgError) as ex:row['initial'].append([name,bs,rm,alpha,repr(ex)]);continue
                v=merit(o);s=o[0];row['initial'].append([name,bs,rm,alpha,v,s['anchor']['material_ratio_to_observed_D'],
                          max(x['eta'] for x in s['phases']),max(x['curvature_ratio'] for x in s['phases']),min(x['ball_gap'] for x in s['phases'])])
                work.append((v,len(work),name,bs,rm,alpha,cur))
            best=None
            for _,_,name,bs,rm,alpha,cur in sorted(work,key=lambda o:o[:2])[:cfg['finalists']]:
                try:o=inspect(cur,bs,rm,alpha,cfg['loads'],[0,1])
                except (ValueError,np.linalg.LinAlgError):continue
                v=merit(o)
                if best is None or v<best[0]:best=(v,name,bs,rm,alpha,cur,o)
            if best is None:row.update(status='no regular new field with the full positive clock');save();continue
            loss,name,bs,rm,alpha,p,obs=best
            row.update(first_selected=[name,bs,rm,alpha],power_controls=p,latitude_scale=alpha,auxiliary_blend=bs,remove_auxiliary_second=rm)
            nend=18 if third is not None else 9
            for it in range(cfg['iterations']):
                if (time.monotonic_ns()-t0)/1.e9>cfg['seconds']*(bi+1)/len(tasks)-cfg['reserve']:break
                if it in cfg['scale_iterations']:
                    for da in cfg['adjust_scales']:
                        na=alpha+da
                        if not na or abs(na)>cfg['scale_cap']:continue
                        try:o=inspect(p,bs,rm,na,cfg['loads'],[0,1])
                        except (ValueError,np.linalg.LinAlgError):continue
                        v=merit(o);row['steps'].append(['spatial latitude field',it,na,v])
                        if v<loss-1e-9:alpha,obs,loss=na,o,v;row['accepted_latitude_scale']+=1;break
                jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+d for i in ids for d in range(3)]+list(range(dim-nend,dim)))
                mats=[pay('complete material two-jets and true Cartesian and latitude load columns',lambda i=i:system(charts(i,bs,rm,alpha),p,cfg['loads'],cfg,ix)) for i in (0,1)]
                dr,up=pay('loaded two-leg Cartesian finite correction',lambda:increment(mats,dim,ix,cfg))
                won=False
                for s in cfg['scales']:
                    q=dilate(p,1+s*dr);q[3]+=s*(up[0]+up[1]);q[4]-=s*up[1]
                    try:o=inspect(q,bs,rm,alpha,cfg['loads'],[0,1])
                    except (ValueError,np.linalg.LinAlgError) as ex:row['steps'].append([it,s,repr(ex)]);continue
                    v=merit(o);row['steps'].append(['physical load and XYZ',it,s,dr,v,[x['anchor']['material_ratio_to_observed_D'] for x in o]])
                    if v<loss-1e-9:p,obs,loss=q,o,v;row['accepted_xyz_or_load']+=1;won=True;break
                row.update(power_controls=p,design=obs,latitude_scale=alpha);save()
                if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            H,B,R=charts(2,bs,rm,alpha);end=value(p,1.)
            held=inspect(p,bs,rm,alpha,cfg['held_loads'],[2])[0]
            diag=pay('the prescribed vertical column, actual closed latitude and true pole jets',
                   lambda:[H.diagnostic(value(p,s)[0]) for s in cfg['held_loads']])
            reg=pay('two actual endpoint handednesses',lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            args=(mod,modes,p,fs,third,J,bs,rm,alpha,cfg['sqrt_order'])
            body=pay('rational endpoint harmonics for this controlled physical body',lambda:Whole(*args,ratio=ratio))
            cert=pay('whole directed initial diameter and both material endpoint witnesses',lambda:certify(body,Q(str(turn)),H,reg,cfg))
            support=pay('second-order polar and angular diameter, with all nonlinear displacement paid',lambda:true_support(body,*cfg['support']))
            D=min(Q(cert['diameter_upper']),Q(support['upper']));lower=min(Q(v['lower']) for v in cert['material_witnesses'])
            tau=np.nextafter(float(D/10),np.inf)
            phys=pay('real ordered physical reread for both legs at the new whole-diameter upper',
                    lambda:[[physical(c,value(p,s),tau,cfg) for s in cfg['held_loads']] for c in (H,B)])
            ct,st=margins(p);g=held['phases']
            row.update(held=held,design=obs,latitude_scale=alpha,power_controls=p,pure_latitude_diagnostics=diag,whole_clock=ct,
                       whole_slope_and_polynomial_G_bound=st,directed_endpoint=cert,support=support,directed_D_upper=str(D),
                       directed_material_ratio_lower=str(lower/D),physical_at_upper_diameter=phys,whole_time_metric_certified=False,
                       image_change_first_order_inherited=bool(prior.get('image_change_somewhere',prior.get('strict_image_change_somewhere',False)) and p[1][0]))
            save();print('LATITUDE_PATH',m,origin,sign,row['accepted_xyz_or_load'],row['accepted_latitude_scale'],alpha,
                        held['anchor']['D'],float(D),held['anchor']['material_ratio_to_observed_D'],float(lower/D),max(x['eta'] for x in g),
                        max(x['curvature_ratio'] for side in phys for x in side),min(x['ball_gap'] for side in phys for x in side),
                        max(x['relative_G_peak_for_pure_corrected_curve'] for x in diag),flush=True)
            cache.clear()
        doc.update(status='complete independent returned sources and finite physical branches');save()
        print('LATITUDE_RETURN',m,metric,doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--order',type=int,choices=(2,),required=True)
    for k in ('config','parent','angular','previous','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.order,a.parent,a.angular,a.previous,a.output)
