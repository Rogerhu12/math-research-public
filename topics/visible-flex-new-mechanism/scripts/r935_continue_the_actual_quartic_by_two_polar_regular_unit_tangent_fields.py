"""Choose the real middle once, fit the saved shape, and continue nonlinear exact-speed closed latitudes."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_aspect_ratio_dependence_of_the_whole_quartic_cubic_and_its_polar_fields import full_charts
from r935_the_quartic_cubic_source_and_two_complete_spatial_harmonic_corrections import install
from r935_the_actual_global_nonlinear_horizontal_bearing_field_on_both_poles import Nonlinear
from r935_close_the_material_latitude_with_its_actual_vertical_height import Latitude
from r935_the_two_polar_regular_unit_tangent_generators_on_a_closed_quartic import Spins
from r935_recover_the_returned_body_and_continue_the_whole_quartic_spin_coefficients import transfer,reduced_system,observed,polar_target,choose_step
from r935_directed_fourier_positions_and_complete_diameter_of_the_spinning_latitudes import Body,end_certificate,circular_first_moment
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,mode,parent,out):
    m=int(mode[-1]);is_new=mode.startswith("new")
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
    doc=dict(identity=cfg['identity'],order=m,mode=mode,status='recovering the observed source and its real time coefficients',continuous_qualification=False)
    def save():
        if not stack:
            rem='remaining spatial selection and pose decisions'
            costs[rem]=[1,max(0,time.monotonic_ns()-t0-io_ns-sum(a[1] for k,a in costs.items() if k!=rem))]
        doc.update(exclusive_science_ns=time.monotonic_ns()-t0-io_ns,costs=costs)
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        io(write)
    save()
    try:
        conf=cfg['modes'][mode];old=io(lambda:json.loads(parent.read_text()))
        kind=conf['kind'];old_id=conf['source']['metric']
        desc=old['frozen_descriptor'] if kind=='angle' else old['model']
        if old['fixed_metric_sha256']!=old_id or hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()!=old_id:
            raise ValueError('the source body and material are not the specified observed parent')
        prior=next(r for r in old['branches'] if r['sign']==conf['sign'] and 'power_controls' in r and (kind!='closed' or r['source']==conf['origin']))
        model=old['calibration'];modes=list(map(tuple,old['mode_labels']));fs=[Chebyshev(c) for c in old['radial_field']['coefficients']]
        third=None if old.get('restored_harmonics') is None else [[Chebyshev(c) for c in v['actual_cartesian_polynomials']] for v in old['restored_harmonics']]
        original=list(map(np.asarray,prior['power_controls']));saved_turn=prior['turn']
        turn=Q(1,2*m) if is_new else Q(str(saved_turn));stages=list(map(tuple,cfg['stages']));deg=cfg['degree']
        source=conf['source'];doc.update(parent=source,source_cost_ns=old['exclusive_science_ns'],source_mode=kind,source_turn=saved_turn,
                    parent_sign=prior['sign'],source_receipt=prior.get('first_selected',prior.get('selected')),historical_updates=({k:prior[k] for k in ['accepted','spatial_updates','material_angle_only_updates','accepted_xyz_or_load','accepted_latitude_scale'] if k in prior}),saved_source_metric=old_id,
                    angular_order=m,meridian_model=model,stages=stages,degree=deg,turn=str(turn),records=[],steps=[])
        def build(grid):
            raw=full_charts(model,grid,modes,float(turn),fs);c,b,rot=raw
            if third is not None:install(c,third);install(b,third)
            if kind=='closed':
                target=Latitude(c,model,Chebyshev(old['actual_primitive']),prior['auxiliary_blend'],
                                prior['remove_auxiliary_second'],prior['latitude_scale'],old['order_of_square_root'])
            elif kind=='nonlinear':
                bs,rm=prior['selected'][2:];target=Nonlinear(c,model,Chebyshev(old['actual_primitive']),bs,rm)
            else:target=c
            return (Spins(c,model,stages,deg),Spins(b,model,stages,deg),rot),target
        grids=[pay('construct common angular primitives and the actual saved source on each material grid',lambda g=g:build(g)) for g in cfg['grids']]
        N=grids[0][0][0].qdim
        def choose_middle(d):
            mid=np.zeros(N)
            if d:
                ix=stages.index((2,'r'));mid[1+ix*(deg+1)+1]=d
                for ch,_ in grids:
                    for C in ch[:2]:polar_target(C,mid)
            return mid
        def observations(p,indices,loads):
            return [pay('fresh complete finite two-leg shape, all three Grams, two O3 components and radius gates',
                     lambda g=grids[i][0]:observed(g,p,loads,cfg)) for i in indices]
        def score(o):return max(x['score'] for x in o)+.2*sum(x['score'] for x in o)/len(o)
        best=None
        for d in conf['middle_options']:
            mid=choose_middle(d)
            seeds,fits=pay('fit the real previous spatial source with all free first and higher meridian controls',
                 lambda:transfer(grids[0][0][0],mid,grids[0][1],original,cfg))
            bare=[mid.copy(),np.zeros(N),np.zeros(N),np.zeros(N)];bare[1][0]=value(original,1.)[0]
            for factor in cfg['bare_load_scales']:
                s=[a.copy() for a in bare];s[1]*=factor;seeds.append(s)
            for i,p in enumerate(seeds):
                try:o=observations(p,[0],cfg['initial_times'])
                except (ValueError,np.linalg.LinAlgError) as ex:doc['records'].append([d,i,repr(ex)]);continue
                v=score(o);obs=o[0];doc['records'].append(dict(middle=d,seed=i,fit=fits,loss=v,
                    gram=max(x['eta'] for x in obs['phases']),material=obs['anchor']['material_ratio_to_observed_D'],
                    curvature=max(x['curvature_ratio'] for x in obs['phases']),ball=min(x['ball_gap'] for x in obs['phases'])))
                if best is None or v<best[0]:best=(v,d,i,p)
        if best is None:doc.update(status='no regular spatial seed on the observed design grids');save();return
        _,d,idx,p=best;mid=choose_middle(d)
        profile=dict(source_descriptor=desc,stages=stages,degree=deg,middle_controls=mid.tolist(),
                     metric_definition='full real induced tensor of the periodic zero-mean primitive and its free axial mean')
        digest=hashlib.sha256(json.dumps(profile,sort_keys=True,separators=(',',':')).encode()).hexdigest() if is_new else old_id
        o=observations(p,[0,1],cfg['loads']);loss=score(o)
        desired=min(cfg['goal_fraction'],min(x['anchor']['material_ratio_to_observed_D'] for x in o))
        def full_score(o):
            return score(o)+cfg['preserve_amplitude']*max([0.]+[desired-x['anchor']['material_ratio_to_observed_D'] for x in o])
        doc.update(fixed_metric_sha256=digest,descriptor=profile if is_new else desc,selected_middle=d,selected_seed=idx,
                   middle=mid,power_controls=p,first_measured=o,accepted=0,free_first_speed=True,status='one frozen real metric and both physical legs')
        loss=full_score(o);save()
        for it in range(cfg['iterations']):
            if (time.monotonic_ns()-t0)/1e9>cfg['seconds']-cfg['reserve']:break
            jmax=cfg['levels'][it%len(cfg['levels'])]
            ids=np.array([0]+[j for j in range(1,N) if (j-1)%(deg+1)<=jmax])
            mats=[pay('true complex-step derivatives of both polar jets, Gram, active curvature, ordered balls and each diameter',
                      lambda ch=grids[i][0]:reduced_system(ch,p,cfg['loads'],cfg,ids)) for i in range(2)]
            A=sum(x[0] for x in mats);b=sum(x[1] for x in mats)
            step=pay('one simultaneous first, second and cubic load increment',
                      lambda:choose_step(A,b,cfg['ridge'],cfg['trust']).reshape(3,-1))
            won=False
            for a in cfg['scales']:
                cand=[x.copy() for x in p]
                for j in range(3):cand[j+1][ids]+=a*step[j]
                try:ot=observations(cand,[0,1],cfg['loads'])
                except (ValueError,np.linalg.LinAlgError) as ex:doc['steps'].append([it,a,repr(ex)]);continue
                merit=full_score(ot);doc['steps'].append([it,a,merit,[v['anchor']['material_ratio_to_observed_D'] for v in ot]])
                if merit<loss-1e-9:p,o,loss=cand,ot,merit;doc['accepted']+=1;won=True;break
            doc.update(power_controls=p,design=o,loss=loss);save()
            if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
        C,B,R=grids[2][0];end=value(p,1.);held=observations(p,[2],cfg['held_loads'])[0]
        regression=pay('held actual angular Gram and polar material jets',lambda:[
                 [float(t),C.pure_G(value(p,t)),B.pure_G(value(p,t)),C.six(value(p,t))[C.poles].tolist()] for t in cfg['held_loads']])
        reg=pay('two spatially aligned actual labeled endpoints',lambda:registration(C.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
        body=pay('complete true finite angle positions of this endpoint',lambda:Body(model,stages,deg,p))
        cert=pay('whole-sphere radial and bearing diameter and both parity material bounds',lambda:end_certificate(body,turn,C,reg,cfg))
        D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
        geo=pay('all independent times and both ordered material normal balls at the full diameter upper',
                lambda:[[physical(ch,value(p,t),tau,cfg) for t in cfg['held_loads']] for ch in (C,B)])
        mom=pay('signed real first speed moment on the circular middle',lambda:circular_first_moment(model,stages,deg,p[1],cfg['moment_cells'])) if not is_new else None
        doc.update(held=held,angular_and_poles=regression,directed_endpoint=cert,at_full_upper=geo,actual_first_moment=mom,
                   partial_image_change_certified=bool(mom is not None and mom['excludes_zero']),
                   complete_closed_material_G_exact=True,whole_E_F_enclosed=False,whole_reach_enclosed=False,
                   status='completed this finite exact-latitude continuation');save()
        gg=held['phases'];print('SPIN_RETURN',mode,digest,d,doc['accepted'],held['anchor']['D'],float(D),
                 held['anchor']['material_ratio_to_observed_D'],float(Q(cert['material_ratio_lower'])),max(x['eta'] for x in gg),
                 max(x['curvature_ratio'] for side in geo for x in side),min(x['ball_gap'] for side in geo for x in side),
                 max(max(r[1],r[2]) for r in regression),mom,doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=('2','3','new3'),required=True)
    for k in ('config','parent','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.mode,a.parent,a.output)
