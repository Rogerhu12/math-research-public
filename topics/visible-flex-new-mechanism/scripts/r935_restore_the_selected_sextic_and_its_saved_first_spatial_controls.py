"""Select a new static ellipse on the measured cubic curve, freeze it, and continue both spatial legs."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import FixedInverse
from r935_select_a_signed_fifth_work_by_the_new_sextic_meridian_and_elliptic_tensor import scan
from r935_both_real_legs_and_directed_endpoints_of_a_new_sextic_material import Body,charts,middle
from r935_certify_the_compatible_elliptic_parameter_or_continue_two_real_fourth_order_spatial_paths import system
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate,rates,increment
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,inputs,checkpoint,out):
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
    doc=dict(identity=cfg['identity'],status='loading only saved meridians and first-branch controls',qualified=False,continuous_qualification=False)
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
        old=io(lambda:json.loads(inputs.read_text()))
        if old['fixed_metric_sha256']!=cfg['source']['metric'] or [s['accepted'] for s in old['branches']]!=[4,5,2]:
            raise ValueError('wrong finite H73 parents')
        modes=[tuple(u) for u in old['mode_labels']];size=1+3*len(modes)
        prev=[np.asarray(value([np.asarray(q) for q in branch['power_controls']],1.),dtype=float)[:size]
              for branch in old['branches']]
        saved=io(lambda:json.loads(checkpoint.read_text()))
        if saved['fixed_metric_sha256']!=cfg['checkpoint']['metric'] or len(saved['branches'])!=1:
            raise ValueError('different frozen checkpoint')
        desc=saved['descriptor'];digest=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if digest!=cfg['checkpoint']['metric'] or saved['source_updates']!=[4,5,2]:raise ValueError('wrong source identity')
        model=desc['profile'];axis=np.asarray(desc['axes']);j=saved['selected_index'];mid=saved['middle']
        amp=min((x for x in saved['static_probes'][j]['snapshots'] if 'score' in x),key=lambda x:x['score'])['load']
        field=[{int(k):[Jacobi(x['alpha'],x['co']) for x in values] for k,values in f.items()} for f in saved['selected_polar_fields']]
        doc.update({k:saved[k] for k in ('source','source_cost_ns','source_updates','shape_scans','static_probes','finalists',
                  'mode_labels','descriptor','fixed_metric_sha256','selected_index','selected_polar_fields','middle')})
        first=saved['branches'][0]
        doc.update(earlier_sextic_cost_ns=saved['exclusive_science_ns'],earlier_sextic_costs=saved['costs'],
                   previous_status=saved['status'],previous_exception=saved['exception'],checkpoint=cfg['checkpoint'],
                   branches=[],status='identified the frozen material and previous actual first branch');save()
        print('RESTORED_SEXTIC_FEE_AND_STATE',saved['exclusive_science_ns'],first['accepted'],len(first['steps']),digest,flush=True)
        def metrics(o):
            return [max(v['eta'] for v in o['phases']),max(v['curvature_ratio'] for v in o['phases']),
                    min(v['ball_gap'] for v in o['phases']),o['anchor']['material_ratio_to_observed_D']]
        gs=[pay('complete spherical chart, new fixed tensor and all polar/Cartesian columns',
                lambda g=g:charts(model,axis,modes,field,g)) for g in cfg['grids']]
        def check(p):
            return [pay('true finite full body on both time legs and both design grids',
                        lambda c=c:observe(c,p,cfg['loads'],cfg)) for c in gs[:2]]
        N=gs[0][0].dim
        for label,order in [('five prescribed spatial orders',6),('free XYZ after the primary two equations',3)]:
            if order==6:
                state=dict(first);doc['branches'].append(state);p=[np.asarray(x,dtype=float) for x in state['power_controls']]
                state.update(restored_without_repeating_updates=True,new_optimizer_acceptances=0);save()
            else:
                state=dict(label=label,seeds=[],steps=[],accepted=0);doc['branches'].append(state);best=None
                for h in sorted(set([amp,*cfg['seed_loads'],*[abs(float(v[0])) for v in prev if .015<abs(v[0])<.75]])):
                    p=[np.zeros(N) for _ in range(8)];p[1][0]=h
                    for k in range(2,min(order,6)):p[k][size+9*(k-2):size+9*(k-1)]=h**k*np.eye(3).ravel()
                    # Transfer only the identical scalar Cartesian dictionary of each paid endpoint.
                    # The old polar fields and its old initial surface do not define this new metric.
                    sources=[None] if order==6 else [None,*range(len(prev))]
                    for src in sources:
                        cand=[q.copy() for q in p]
                        if src is not None:cand[order][1:size]+=.75*prev[src][1:]
                        try:oo=check(cand)
                        except (ValueError,np.linalg.LinAlgError) as ex:state['seeds'].append([h,src,repr(ex)]);continue
                        am=min(metrics(o)[3] for o in oo);sc=max(o['score'] for o in oo)+cfg['macro_push']*max(0.,cfg['goal_fraction']-am)
                        state['seeds'].append([h,src,sc,[metrics(o) for o in oo]])
                        if best is None or sc<best[0]:best=(sc,cand,oo,am,src)
                if best is None:state['status']='no regular finite start';save();continue
                loss,p,o,initial_amp,transfer=best
                def merit(oo):
                    am=min(metrics(x)[3] for x in oo)
                    return max(x['score'] for x in oo)+cfg['macro_push']*max(0.,cfg['goal_fraction']-am)+cfg['retention']*max(0.,initial_amp-am)
                state.update(power_controls=p,design=o,loss=loss,source_xyz_index=transfer);save()
                for it in range(cfg['iterations']):
                    jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                    ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(size,N)))
                    eq=[pay('all contact, curvature, metric and two parity rows with this moving initial diameter',
                          lambda c=c:system(c,p,cfg['loads'],cfg,ix,order)) for c in gs[:2]]
                    dr,dx=pay('actual finite spatial and load corrections',lambda:increment(eq,N,ix,cfg));won=False
                    for scale in cfg['scales']:
                        cand=dilate(p,1+scale*dr);cand[order]+=scale*(dx[0]+dx[1]);cand[order+1]-=scale*dx[1]
                        try:oo=check(cand)
                        except (ValueError,np.linalg.LinAlgError) as ex:state['steps'].append([it,scale,repr(ex)]);continue
                        val=merit(oo);state['steps'].append([it,scale,val,dr])
                        if val<loss-1e-9:p,o,loss=cand,oo,val;state['accepted']+=1;won=True;break
                    state.update(power_controls=p,design=o,loss=loss);save()
                    if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            C,B,R=gs[-1];held=pay('independent whole two-leg shell and time nodes',lambda:observe(gs[-1],p,cfg['held_loads'],cfg))
            end=value(p,1.)
            reg=pay('both actual material congruence components',lambda:registration(C.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('directed full initial diameter and both material parities',
                     lambda:endpoint(Body(model,axis,modes,field,p),C,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('real ordered normal balls and curvature using the complete initial diameter upper',
                    lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (C,B)])
            times=pay('whole time Bernstein bounds at each held material label',
                lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (C,B)])
            state.update(held=held,endpoint=cert,at_full_upper=geo,whole_time_at_held_material=times,
                         partial_image_change_certified=bool(mid['first_moment_positive'] and p[1][0]!=0),status='returned')
            save();print('NEW_SEXTIC_RETURN',digest,label,state['accepted'],metrics(held),float(D),float(Q(cert['lower_ratio'])),
                max(x['curvature_ratio'] for a in geo for x in a),min(x['ball_gap'] for a in geo for x in a),
                state['partial_image_change_certified'],doc['exclusive_science_ns'],flush=True)
        doc['status']='completed physical paths on the selected static sextic';save()
        print('FINAL_SEXTIC_RECOVERY_FEE',doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','inputs','checkpoint','output'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();run(json.loads(args.config.read_text()),args.inputs,args.checkpoint,args.output)
