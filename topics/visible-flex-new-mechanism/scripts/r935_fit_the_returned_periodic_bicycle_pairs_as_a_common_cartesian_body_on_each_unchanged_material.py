"""Choose the real middle once, fit the saved shape, and continue nonlinear exact-speed closed latitudes."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


from r935_two_closed_bicycle_lengths_on_the_actual_finite_latitudes import build
from r935_material_six_jets_of_the_compact_bicycle_displacements import charts
from r935_enclose_the_actual_cartesian_bicycle_displacement_and_registered_endpoints import DressedEndpoint
from r935_recover_the_returned_body_and_continue_the_whole_quartic_spin_coefficients import reduced_system,observed,choose_step
from r935_directed_fourier_positions_and_complete_diameter_of_the_spinning_latitudes import end_certificate,circular_first_moment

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
        conf=cfg['modes'][mode];src=conf['source'];old=io(lambda:json.loads(parent.read_text()))
        descriptor=old['descriptor']
        digest=hashlib.sha256(json.dumps(descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if digest!=src['metric'] or old['fixed_metric_sha256']!=digest:
            raise ValueError('wrong frozen material')
        branches=old['branches']
        if [b['accepted'] for b in branches]!=src['branch_updates']:
            raise ValueError('wrong physical branches')
        model=old['meridian_model'];stages=list(map(tuple,old['stages']));deg=old['degree']
        rad=old['radial_degree'];ph=old['phase_degree'];turn=Q(old['turn'])
        doc.update(descriptor=descriptor,fixed_metric_sha256=digest,meridian_model=model,stages=stages,
                   degree=deg,radial_degree=rad,phase_degree=ph,turn=str(turn),parent=src,
                   restored_source_cost_ns=old['exclusive_science_ns'],branches=[])
        save()
        for index,prior in enumerate(branches):
            p0=[np.asarray(z,dtype=float) for z in prior['power_controls']];before=len(p0[0])
            state=dict(parent_label=prior['label'],restored_branch_updates=prior['accepted'],
                       parent_time_coefficients=p0,parent_held=prior['held'],parent_directed=prior['directed_endpoint'],
                       accepted=0,steps=[],finite_seeds=[],status='recovering predictor')
            doc['branches'].append(state);save()
            fields,audit=pay('two finite closed bicycle transports on each true parent spatial ring',
                lambda:build(model,stages,deg,rad,ph,p0,cfg))
            extra=3*len(fields);states=[np.r_[q,np.zeros(extra)] for q in p0]
            state.update(fields=fields,generator_audit=audit,power_controls=states,
                         status='loaded parent and fitted common C2 Cartesian predictors');save()
            grids=[pay('reconstruct this phase chart and its compact Cartesian fields',
                  lambda g=g:charts(model,g,stages,deg,rad,ph,states[0],turn,fields)) for g in cfg['grids']]
            def obs(p,indices,ts):
                return [pay('new real material metric and complete finite physical constraints',
                            lambda i=i:observed(grids[i],p,ts,cfg)) for i in indices]
            # The design grids, load list, physical-row and O(3) options are identical to the
            # completed parent run. At zero new field the very same endpoint positions occur.
            base_obs=prior['design'] if prior.get('design') is not None else prior['initial']
            if len(base_obs)!=2:raise ValueError('parent design read omitted')
            amp=min(x['anchor']['material_ratio_to_observed_D'] for x in base_obs)
            def metrics(o):
                return [max(x['eta'] for a in o for x in a['phases']),
                        max(x['curvature_ratio'] for a in o for x in a['phases']),
                        min(x['ball_gap'] for a in o for x in a['phases']),
                        min(a['anchor']['material_ratio_to_observed_D'] for a in o)]
            def merit(o):
                eta,k,ball,am=metrics(o)
                return max(a['score'] for a in o)+cfg['gram_weight']*eta+conf['physical_weight']*(max(0.,k-1)+max(0.,-ball))+cfg['retention']*max(0.,amp-am)+cfg['macro_push']*max(0.,cfg['goal_fraction']-am)
            best=merit(base_obs);o=base_obs;p=[q.copy() for q in states]
            state['initial_metrics']=metrics(o)
            for j,f in enumerate(fields):
                for a in cfg['seed_scales']:
                    cand=[q.copy() for q in states];start=before+3*j
                    cand[2][start:start+3]+=a*f['scale']
                    try:v=obs(cand,[0,1],cfg['loads'])
                    except (ValueError,np.linalg.LinAlgError) as ex:
                        state['finite_seeds'].append([j,a,repr(ex)]);continue
                    score=merit(v);state['finite_seeds'].append([j,a,score,metrics(v)])
                    if score<best-1e-9:p,o,best=cand,v,score;state['selected_seed']=[j,a]
            if 'selected_seed' in state:state['accepted']=1
            state.update(power_controls=p,design=o,merit=best,status='continuing the actual finite spatial predictors');save()
            for it in range(cfg['iterations']):
                if (time.monotonic_ns()-t0)/1e9>(index+1)*(cfg['seconds']-cfg['reserve'])/len(branches):break
                stride=cfg['old_strides'][it%len(cfg['old_strides'])]
                ids=np.r_[np.arange(it%stride,before,stride),np.arange(before,before+extra)].astype(int)
                n=len(ids)
                mats=[pay('two true endpoints, all physical tangents and the actual fixed tensor',
                      lambda g=g:reduced_system(g,p,cfg['loads'],cfg,ids)) for g in grids[:2]]
                A=sum(v[0] for v in mats);b=sum(v[1] for v in mats)
                step=pay('simultaneous second and third time-coefficient physical update',
                         lambda:choose_step(A[n:,n:],b[n:],cfg['ridge'],cfg['trust']).reshape(2,-1))
                for scale in cfg['scales']:
                    cand=[q.copy() for q in p]
                    for j in range(2):cand[j+2][ids]+=scale*step[j]
                    try:v=obs(cand,[0,1],cfg['loads'])
                    except (ValueError,np.linalg.LinAlgError) as ex:
                        state['steps'].append([it,scale,repr(ex)]);continue
                    score=merit(v);state['steps'].append([it,scale,score,metrics(v)])
                    if score<best-1e-9:p,o,best=cand,v,score;state['accepted']+=1;break
                state.update(power_controls=p,design=o,merit=best);save()
            C,B,R=grids[2];held=obs(p,[2],cfg['held_loads'])[0]
            end=value(p,1)
            reg=pay('two material alignment parities on the actual conjugate spatial endpoints',
                    lambda:registration(C.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('support of this full fitted Fourier position and its labeled two-parity witnesses',
                lambda:end_certificate(DressedEndpoint(model,stages,deg,rad,ph,p,fields,before),turn,C,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('independent ordered balls and both curvatures using the whole initial diameter upper',
                    lambda:[[physical(ch,value(p,t),tau,cfg) for t in cfg['held_loads']] for ch in (C,B)])
            oldG=pay('remeasure the angular tangent of the true finite spatial interpolation',
                 lambda:max(ch.pure_G(value(p,t)) for ch in (C,B) for t in cfg['held_loads']))
            state.update(held=held,directed_endpoint=cert,at_full_upper=geo,finite_G_error=oldG,
                         parent_first_moment=prior['actual_first_moment'],
                         partial_image_change_certified=prior['partial_image_change_certified'],
                         first_velocity_is_same_as_parent=True,whole_reach_enclosed=False,whole_Gram_enclosed=False,
                         status='measured on an independent space-time grid with all three metric rows')
            save()
            print('BICYCLE_RETURN',mode,prior['label'],prior['accepted'],state['accepted'],metrics([held]),float(D),
                float(Q(cert['material_ratio_lower'])),max(x['curvature_ratio'] for a in geo for x in a),
                min(x['ball_gap'] for a in geo for x in a),oldG,doc['exclusive_science_ns'],flush=True)
        doc['status']='returned both actual physical branches';save()
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=('2','new3'),required=True)
    for k in ('config','parent','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.mode,a.parent,a.output)
