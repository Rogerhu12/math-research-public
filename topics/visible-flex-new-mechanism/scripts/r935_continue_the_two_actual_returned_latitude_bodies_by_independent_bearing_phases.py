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


from r935_independent_bearings_and_a_globally_regular_zero_mean_latitude import charts
from r935_directed_bearing_phases_and_their_exact_closed_spherical_primitive import BearingPosed
from r935_first_spatial_moment_of_the_pose_corrected_sixfold_middle import proof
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
        conf=cfg['modes'][mode];old=io(lambda:json.loads(parent.read_text()))
        fixed=old['descriptor'];digest=hashlib.sha256(json.dumps(fixed,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if old['fixed_metric_sha256']!=digest or digest!=conf['source']['metric'] or old['accepted']!=conf['source']['accepted']:
            raise ValueError('source physical state mismatch')
        model=old['meridian_model'];stages=list(map(tuple,old['stages']));deg=old['degree'];rad=old['radial_degree'];ph=cfg['phase_degree'];turn=Q(old['turn'])
        orig=list(map(np.asarray,old['power_controls']))
        p=[np.r_[q,np.zeros(len(stages)*(ph+1))] for q in orig];mid=p[0]
        phase0=len(orig[0]);nspin=1+(len(stages)+1)*(deg+1);N=len(mid)
        doc.update(parent=conf['source'],source_updates=old['accepted'],source_cost_ns=old['exclusive_science_ns'],
                   meridian_model=model,stages=stages,degree=deg,radial_degree=rad,phase_degree=ph,turn=str(turn),descriptor=fixed,
                   fixed_metric_sha256=digest,power_controls=p,middle=mid,accepted=0,steps=[],status='recovered actual H70 body and all its pose controls');save()
        grids=[pay('actual complete sphere charts at fixed tensor',lambda g=g:charts(model,g,stages,deg,rad,ph,mid,turn)) for g in cfg['grids']]
        def observations(p,indices,ts):
            return [pay('real three Gram rows and all physical gates on both legs',lambda j=j:observed(grids[j],p,ts,cfg)) for j in indices]
        o=observations(p,[0,1],cfg['loads']);amp=min(a['anchor']['material_ratio_to_observed_D'] for a in o)
        def score(o):
            e=max(z['eta'] for a in o for z in a['phases'])
            cur=max(z['curvature_ratio'] for a in o for z in a['phases'])
            ball=min(z['ball_gap'] for a in o for z in a['phases'])
            m=min(a['anchor']['material_ratio_to_observed_D'] for a in o)
            return max(a['score'] for a in o)+cfg['retention']*max(0.,amp-m)+cfg['macro_push']*max(0.,cfg['goal_fraction']-m)+conf['physical_weight']*(max(0.,cur-1.)+max(0.,-ball))+cfg['gram_weight']*e
        before=score(o);doc.update(initial=o,initial_merit=before)
        seedlist=[];states=[];doc['branches']=states;doc['phase_seeds']=[];base=[v.copy() for v in p]
        for direction in cfg['initial_phase_profiles']:
            for scale in cfg['phase_scales']:
                cand=[v.copy() for v in base]
                for stage,(w,v) in enumerate(direction):
                    k=phase0+stage*(ph+1)
                    cand[1][k:k+2]+=scale*np.array([w,v])
                    cand[2][k:k+2]+=scale*.38*np.array([v,-w])
                try:oo=observations(cand,[0,1],cfg['loads'])
                except (ValueError,np.linalg.LinAlgError) as ex:doc['phase_seeds'].append([direction,scale,repr(ex)]);continue
                loss=score(oo);doc['phase_seeds'].append([direction,scale,loss]);seedlist.append((loss,cand,oo,direction,scale))
        options=[('restored position',before,base,o,None,0)]
        if seedlist:options.append(('finite independent bearings',*min(seedlist,key=lambda x:x[0])))
        for branch_index,(label,best,p,o,ini,scale0) in enumerate(options):
            state=dict(label=label,selected_seed=ini,seed_scale=scale0,accepted=0,steps=[],power_controls=p,initial=o)
            states.append(state);save()
            for it in range(cfg['iterations']):
                if (time.monotonic_ns()-t0)/1e9>(branch_index+1)*(cfg['seconds']-cfg['reserve'])/len(options):break
                spin,pose,bear=cfg['levels'][it%len(cfg['levels'])]
                ids=np.array(([0] if spin>=0 else [])+[j for j in range(1,nspin) if (j-1)%(deg+1)<=spin]+
                             [j for j in range(nspin,phase0) if (j-nspin)%rad<pose]+[j for j in range(phase0,N) if (j-phase0)%(ph+1)<=bear],dtype=int)
                mats=[pay('finite physical three Gram, radius, contact and O3 derivative rows for spin and poses',
                          lambda g=g:reduced_system(g,p,cfg['loads'],cfg,ids)) for g in grids[:2]]
                step=pay('simultaneous pose and spin increments at three independent orders',lambda:choose_step(
                    sum(x[0] for x in mats),sum(x[1] for x in mats),cfg['ridge'],cfg['trust']).reshape(3,-1))
                for scale in cfg['scales']:
                    cand=[x.copy() for x in p]
                    for j in range(3):cand[j+1][ids]+=scale*step[j]
                    try:ot=observations(cand,[0,1],cfg['loads'])
                    except (ValueError,np.linalg.LinAlgError) as ex:state['steps'].append([it,scale,repr(ex)]);continue
                    merit=score(ot);state['steps'].append([it,scale,merit])
                    if merit<best-1e-9:p,o,best=cand,ot,merit;state['accepted']+=1;break
                state.update(power_controls=p,design=o,merit=best);save()
            C,B,R=grids[2];end=value(p,1.);held=observations(p,[2],cfg['held_loads'])[0]
            reg=pay('both O3 components on actual endpoints',lambda:registration(C.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('whole bilinear support and directed material endpoints',lambda:end_certificate(BearingPosed(model,stages,deg,rad,ph,p),turn,C,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('independent physical field and partner lookup using directed diameter upper',
                    lambda:[[physical(ch,value(p,t),tau,cfg) for t in cfg['held_loads']] for ch in (C,B)])
            regression=pay('actual angular Gram over both legs',lambda:max(ch.pure_G(value(p,t)) for ch in (C,B) for t in cfg['held_loads']))
            state.update(held=held,directed_endpoint=cert,at_full_upper=geo,finite_G_error=regression,
                       complete_closed_material_G_exact=True,whole_E_F_enclosed=False,whole_reach_enclosed=False);save()
            if is_new:mom=pay('directed third central moment at actual sixfold middle',lambda:proof(model,stages,deg,mid[:nspin],p[1][:nspin],cfg['moment_cells']))
            else:mom=pay('directed twofold tensor splitting at circular middle',lambda:circular_first_moment(model,stages,deg,p[1][:nspin],cfg['moment_cells']))
            state.update(actual_first_moment=mom,partial_image_change_certified=mom['excludes_zero'],status='completed the actual two physical continuations');save()
            print('PHASE_CLOSED_RETURN',mode,label,digest,state['accepted'],held['anchor']['D'],float(D),held['anchor']['material_ratio_to_observed_D'],
                  float(Q(cert['material_ratio_lower'])),max(x['eta'] for x in held['phases']),max(x['curvature_ratio'] for a in geo for x in a),
                  min(x['ball_gap'] for a in geo for x in a),regression,mom,doc['exclusive_science_ns'],flush=True)
        doc.update(status='returned the actual retained and independent finite-bearing trajectories');save()
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=('2','new3'),required=True)
    for k in ('config','parent','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.mode,a.parent,a.output)
