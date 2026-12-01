"""Select an oblique fixed threefold material once, then fit its entire two-leg physical path."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F
from r935_the_tilted_threefold_unit_forcing_and_its_rigid_first_channel import stress,mixed,odd_fields
from r935_enclose_the_signed_odd_meridian_channels_at_the_deposited_threefold_ground import odd_gaps
from r935_true_spatial_steps_on_both_antipodal_legs_of_a_tilted_quartic import system,step
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import source_fields
from r935_the_tilted_affine_middle_and_complete_material_antipode import charts,derivatives,midpoint,Body,endpoint,choose,arbitrary_first_moment
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,source,initial,checkpoint,elliptic,out):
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
    doc=dict(identity=cfg['identity'],status='reading actual threefold source',qualified=False,continuous_qualification=False)
    def save():
        if not stack:
            k='remaining nonrotational physical decisions'
            costs[k]=[1,max(0,time.monotonic_ns()-t0-io_ns-sum(v[1] for n,v in costs.items() if n!=k))]
        doc.update(exclusive_science_ns=time.monotonic_ns()-t0-io_ns,costs=costs)
        def wr():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(wr)
    save()
    try:
        old=io(lambda:json.loads(source.read_text()));original=io(lambda:json.loads(initial.read_text()))
        if old['fixed_metric_sha256']!=cfg['parent_metric'] or original['fixed_metric_sha256']!=cfg['original_metric']:
            raise ValueError('mismatched actual source pair')
        model=old['calibration'];m=model['m'];modes=list(map(tuple,old['mode_labels']))
        source_q=next(v for v in old['branches'] if v['sign']==1 and 'power_controls' in v)
        original_q=list(map(np.asarray,source_q['power_controls']));tau=max(Q(v['tau']) for v in original['axisymmetric_midpoint_radius_tests'] if v['whole_initial_reach'])
        doc.update(parent=cfg['parent'],original=cfg['original'],source_cost_ns=old['exclusive_science_ns'],source_updates=source_q['accepted'],
                   original_cost_ns=original['exclusive_science_ns'],original_directed_reach=str(tau),calibration=model,mode_labels=modes)
        saved=io(lambda:json.loads(checkpoint.read_text()))
        if saved.get('calibration')!=model or saved['mode_labels']!=old['mode_labels']:
            raise ValueError('unexpected threefold design checkpoint')
        iso=saved['exact_root_and_gaps'];doc.update(previous=cfg['checkpoint'],previous_cost_ns=saved['exclusive_science_ns'],exact_root=iso,
                                                    static_trials=[],static_finalists=[],steps=[])
        save()
        gaps=pay('new odd Dirichlet tests for both tilt-induced channels over the exact earlier bracket',lambda:odd_gaps(iso,cfg['odd_gaps']))
        doc['signed_odd_gaps']=gaps;save()
        odd,opened=pay('two real signed odd meridian solves and the gauged analytic first-channel double primitive',
                      lambda:odd_fields(model,cfg['secondary']))
        doc['tilt_fields']=opened;save()
        hh,vv=pay('recover unit radial data from the previously computed width-selected finite fields',lambda:source_fields(old,cfg['secondary']))
        diff={r['k']:[Chebyshev(v) for v in r['cartesian_coefficients']] for r in saved['traceless_modes']}
        def cc(s,q,u,t,delta=0):
            fs=mixed(hh,vv,diff,odd,s,q,u,t,m)
            return stress(model,fs,s,q,u,t,cfg['secondary']['check']+delta)
        wide=io(lambda:json.loads(elliptic.read_text()))
        if wide.get('fixed_metric_sha256')!=cfg['elliptic']['metric'] or wide.get('accepted')!=cfg['elliptic']['updates'] or wide['mode_labels']!=old['mode_labels']:
            raise ValueError('unexpected completed elliptic spatial parent')
        elliptic_q=list(map(np.asarray,wide['power_controls']))
        doc.update(elliptic_parent=cfg['elliptic'],elliptic_parent_cost_ns=wide['exclusive_science_ns'],elliptic_previous_failed_cost_ns=wide['previous_cost_ns'])
        print('RECEIVED_ELLIPTIC_7',wide['accepted'],wide['exclusive_science_ns'],wide['previous_cost_ns'],wide['axis'],flush=True)
        def weights():
            ch,cz,unit,ce,ct=[cc(*a)[0] for a in [(1,0,0,0),(0,0,1,0),(1,0,1,0),(0,1,0,0),(0,0,0,1)]]
            return ch,unit-ch-cz,cz,ce,ct
        cubic=pay('five signed cubic components including the xz coefficient',weights)
        doc['five_cubic_coefficients']=cubic
        print('TILT_CHANNELS',gaps['complete'],[(a['k'],a['finite_eigenvalues']) for a in opened],cubic,flush=True);save()
        def score(o):return max(v['score'] for v in o)+.18*np.mean([v['score'] for v in o])
        candidates=set()
        ch,cm,cz,ce,ct=cubic
        for s in cfg['trace_means']:
            for ratio in cfg['horizontal_ratios']:
                q=s*ratio;u=1.;cap=np.sqrt((s+q)*u)
                fr=set(cfg['tilt_fractions'])
                root2=-(ch*s*s+cm*s*u+cz*u*u+ce*q*q)/ct if ct else -1.
                if 0<root2<cap*cap:
                    root=np.sqrt(root2)/cap
                    if root>.015:fr.update([float(root),float(-root)])
                candidates.update((float(s),float(q),float(u),float(cap*x)) for x in fr if 0<abs(x)<1)
        def make(args):
            axis,params=choose(*args)
            fs=mixed(hh,vv,diff,odd,*params,m);mid=midpoint(axis,tau)
            return axis,params,fs,mid
        ranked=[]
        for args in sorted(candidates):
            axis,abc,fs,mid=pay('one real tilted reference and its exact singular-value radius budget',lambda:make(args))
            C=pay('two different material-antipodal charts on a newly proposed geometry',lambda:charts(model,cfg['grids'][0],modes,fs,axis))
            work=pay('fresh complete cosine and sine stresses of this rounded static geometry',lambda:cc(*abc,delta=9))
            for k in cfg['initial_scales']:
                p=dilate(original_q,k)
                # On the previous width the stored Jacobi normalization has horizontal/vertical scale ratio ell.
                p[1][0]*=model['aspect']
                branches=[('transported',p),('forced',p),('returned elliptic spatial coefficients',dilate(elliptic_q,k))]
                for tag,base in branches:
                    cur=[v.copy() for v in base]
                    if tag=='forced':
                        w=np.zeros_like(cur[0]);w[-9:]=np.eye(3).ravel()
                        new=cur[1][0]**2*w;cur[3]+=cur[2]-new;cur[2]=new
                    try:o=pay('actual finite initial physical selection on both antipodal legs',lambda:observe(C,cur,cfg['design_loads'],cfg))
                    except (ValueError,np.linalg.LinAlgError) as ex:doc['static_trials'].append([args,k,tag,repr(ex)]);continue
                    loss=o['score']+cfg['cubic_weight']*np.log1p(np.linalg.norm(work))+cfg['initial_reach_weight']*max(0.,.1-float(Q(mid['middle_relative_lower'])))
                    ranked.append((loss,len(ranked),args,tag,k,cur));doc['static_trials'].append([args,abc,axis,k,tag,loss,work,
                        o['anchor']['material_ratio_to_observed_D'],max(v['eta'] for v in o['phases']),mid['middle_relative_lower']])
            if len(ranked)%20==0:save()
        save()
        if not ranked:doc.update(status='no regular tilted seed in the actual design');save();return
        seen=set();best=None
        for _,_,args,tag,k,cur in sorted(ranked,key=lambda a:a[:2]):
            if args in seen:continue
            seen.add(args)
            axis,abc,fs,mid=make(args)
            cs=[pay('candidate on both independent physical grids',lambda i=i:charts(model,cfg['grids'][i],modes,fs,axis)) for i in (0,1)]
            try:o=[pay('physical prefreeze evaluation on the complete two-leg candidate',lambda c=c:observe(c,cur,cfg['loads'],cfg)) for c in cs]
            except (ValueError,np.linalg.LinAlgError):continue
            loss=score(o);work=cc(*abc,delta=9)
            merit=loss+cfg['cubic_weight']*np.log1p(np.linalg.norm(work))+cfg['initial_reach_weight']*max(0.,.1-float(Q(mid['middle_relative_lower'])))
            doc['static_finalists'].append([args,k,tag,loss,merit,mid])
            if best is None or merit<best[0]:best=(merit,loss,args,tag,k,cur,cs,o)
            if len(seen)>=cfg['finalists']:break
        if best is None:doc.update(status='no regular independent tilted seed');save();return
        _,loss,args,tag,k,p,cs,o=best;axis,abc,fs,mid=make(args);dim=len(p[0])
        desc=dict(b=model['b_hex'],row_upper_x_y_xz_z=[float(t).hex() for t in axis],surface='L X(z,p) everywhere including the antipodal polar disks')
        dg=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        desired=min(cfg['goal_fraction'],min(v['anchor']['material_ratio_to_observed_D'] for v in o))
        def merit(o):
            return score(o)+cfg['preserve_amplitude']*max([0.]+[desired-v['anchor']['material_ratio_to_observed_D'] for v in o])
        doc.update(fixed_metric_sha256=dg,descriptor=desc,axis=axis,P_parameters=abc,selection=[args,k,tag],initial_radius_budget=mid,
                   source_calibration=model,mode_labels=modes,accepted=0,first=o,power_controls=p,loss=merit(o),
                   polar_fields={str(i):[f.coef.tolist() for f in v] for i,v in fs.items()},
                   analytic_columns_observed=[pay('actual joined first and second polar metric coefficients',lambda c=c:derivatives(c[0])) for c in cs])
        print('FROZEN_TILTED_TARGET',dg,abc,axis,mid,[a['second']['peak'] for a in doc['analytic_columns_observed']],flush=True);save()
        loss=merit(o)
        for it in range(cfg['iterations']):
            if (time.monotonic_ns()-t0)/1e9>cfg['seconds']-cfg['reserve']:break
            jm,km=cfg['levels'][it%len(cfg['levels'])];js=[i for i,(j,k,v) in enumerate(modes) if j<=jm and k<=km]
            ix=np.array([0]+[1+3*i+d for i in js for d in range(3)]+list(range(dim-9,dim)))
            ab=[pay('full first, second and cubic true Cartesian columns on the same antipodal material',
                    lambda c=c:system(c,p,cfg,ix)) for c in cs]
            d=pay('one common free three-time-coefficient spatial direction',
                  lambda:step(sum(v[0] for v in ab),sum(v[1] for v in ab),cfg['ridge'],cfg['trust']).reshape(3,-1))
            won=False
            for a in cfg['scales']:
                cur=[v.copy() for v in p]
                for i in range(3):cur[i+1][ix]+=a*d[i]
                try:z=[pay('true finite candidate and its actual diameter-dependent physical and material tests',
                       lambda c=c:observe(c,cur,cfg['loads'],cfg)) for c in cs]
                except (ValueError,np.linalg.LinAlgError) as ex:doc['steps'].append([it,a,repr(ex)]);continue
                v=merit(z);doc['steps'].append([it,a,v,[w['anchor']['material_ratio_to_observed_D'] for w in z]])
                if v<loss-1e-9:p,o,loss=cur,z,v;doc['accepted']+=1;won=True;break
            doc.update(power_controls=p,design=o,loss=loss);save()
            if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
        H,B,R=pay('fresh independent third grid and true polar charts',lambda:charts(model,cfg['grids'][2],modes,fs,axis))
        end=value(p,1.);held=pay('held complete two-leg actual trajectory',lambda:observe((H,B,R),p,cfg['held_loads'],cfg))
        reg=pay('actual endpoint signed registrations',lambda:registration(H.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
        bounds=pay('whole tilted initial diameter and antipodal material witnesses',
               lambda:endpoint(Body(model,modes,p,fs,axis),H,reg,cfg))
        upper=Q(bounds['diameter_upper']);rad=np.nextafter(float(upper/10),np.inf)
        geo=pay('all held loads and both ordered balls on both legs at the full upper diameter',
            lambda:[[physical(c,value(p,t),rad,cfg) for t in cfg['held_loads']] for c in (H,B)])
        timebounds=pay('fixed-label all-time Bernstein Gram tests on two independent legs',
            lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (H,B)])
        moment=pay('both signed components of the third volume derivative of the actual free first speed',
            lambda:arbitrary_first_moment(model,modes,p[1],fs,axis,cfg['moment_cells']))
        doc.update(held=held,whole_time_at_held_material=timebounds,physical_at_upper_diameter=geo,endpoint=bounds,actual_moment=moment,
                   change_of_image_certified=moment['excludes_zero'],continuous_qualification=False,status='completed tilted spatial continuation')
        save();print('TILT_RETURN',dg,doc['accepted'],held['anchor']['D'],float(upper),held['anchor']['material_ratio_to_observed_D'],
            float(Q(bounds['lower_ratio'])),max(v['eta'] for v in held['phases']),max(v['curvature_ratio'] for z in geo for v in z),
            min(v['ball_gap'] for z in geo for v in z),moment,doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','source','original','checkpoint','elliptic','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.source,a.original,a.checkpoint,a.elliptic,a.output)
