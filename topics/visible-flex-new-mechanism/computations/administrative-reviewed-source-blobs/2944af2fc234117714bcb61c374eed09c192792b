"""Freeze a non-even projective material and fit both conjugate legs with the full two-parity spatial response."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import serialize
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r935_the_two_parities_of_the_forced_projective_meridian import AllParities,constants
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import Body,charts,middle,angular_acceleration
from r935_two_height_diameter_and_normal_ball_enclosures_for_a_projective_elliptic_middle import close_middle
from r935_certify_the_compatible_elliptic_parameter_or_continue_two_real_fourth_order_spatial_paths import system
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate,rates,increment
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,inputs,out):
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
    doc=dict(identity=cfg['identity'],status='restoring the actual H73 Cartesian coefficients before the non-even projective design',qualified=False,continuous_qualification=False)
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
        doc.update(source=cfg['source'],source_cost_ns=old['exclusive_science_ns'],source_updates=[4,5,2],
                   mode_labels=modes,shape_scans=[],static_probes=[],status='reusing the archived b and calibrating new Euclidean forcings');save()
        mother=dict(old['calibration'],a=0.)
        fit=pay('one fixed old-coordinate inversion for both parities on the new design grid',
                lambda:AllParities(mother,cfg['projection']))
        models={}; menu=[]; finalists=[]
        for t in cfg['positive_half_parameters']:
            model=dict(mother,projective_half_parameter=t)
            models[t]=model
            for sig in cfg['means']:
                test=sig/3
                def signed(q,top):
                    return pay('new Euclidean second and higher forcing, conjugated into both old parities',
                          lambda:fit.conjugate_series(model,(sig,q,1.),top,False)[1][top][0])
                w0=signed(0.,3); w1=signed(test,3); co=(w1-w0)/(test*test)
                root=np.sqrt(-w0/co) if co!=0. and -w0/co>0. else None
                qs=[root] if root is not None and root<.85*sig else [0.,.20*sig,.42*sig]
                for q in qs:
                    fifth=signed(q,5); cubic=w0+co*q*q
                    r=dict(t=t,s=sig,q=float(q),third_at_zero=w0,measured_quadratic=co,
                           cubic_fit=cubic,fifth=fifth,alpha=str(constants(t)[0]))
                    menu.append(r); doc['shape_scans'].append(r);save()
            own=[r for r in menu if r['t']==t]
            finalists.append(min(own,key=lambda r:abs(r['fifth'])+cfg['cubic_penalty']*abs(r['cubic_fit'])))
        opts=finalists
        doc['finalists']=opts;save()
        inv=pay('one independent higher-degree full two-parity old-coordinate inverse for the new fields',
                lambda:AllParities(mother,cfg['validation']))
        def metrics(o):
            return [max(y['eta'] for y in o['phases']),max(y['curvature_ratio'] for y in o['phases']),
                    min(y['ball_gap'] for y in o['phases']),o['anchor']['material_ratio_to_observed_D']]
        choices=[]
        for j,row in enumerate(opts):
            model=models[row['t']];axis=1/np.sqrt([row['s']+row['q'],row['s']-row['q'],1.])
            mid=pay('projective and affine transfer of the old certified middle radius and full diameter',
                    lambda:middle(model,axis,old))
            field,work,debt=pay('independent higher-degree third and fifth signed works and all polar fields',
                    lambda:inv.conjugate_series(model,(row['s'],row['q'],1.),5))
            C=pay('new projective tensor and its true metric/curvature/conjugate endpoint charts',
                  lambda:charts(model,axis,modes,field,cfg['grids'][0]))
            snapshots=[]
            for amp in cfg['probe_loads']:
                p=[np.zeros(C[0].dim) for _ in range(8)];p[1][0]=amp
                for k in range(2,6):p[k][size+9*(k-2):size+9*(k-1)]=amp**k*np.eye(3).ravel()
                try:o=pay('new actual three-metric/curvature/contact/material probe',lambda:observe(C,p,cfg['design_loads'],cfg))
                except (ValueError,np.linalg.LinAlgError) as ex:snapshots.append(dict(load=amp,error=repr(ex)));continue
                eta,cur,ball,mat=metrics(o)
                score=(cfg['work_weight']*np.log1p(abs(work[5][0]))+cfg['cubic_penalty']*abs(work[3][0])
                      +o['score']+cfg['macro_push']*max(0.,cfg['goal_fraction']-mat)
                      +cfg['middle_penalty']*max(0.,.1-float(Q(mid['middle_relative_lower']))))
                snapshots.append(dict(load=amp,metrics=[eta,cur,ball,mat],score=score))
                choices.append((score,j,amp,model,axis,field,work,debt,mid))
            doc['static_probes'].append(dict(index=j,work=work,polar_fit=debt,middle=mid,snapshots=snapshots));save()
        if not choices:doc.update(status='no regular finite loaded finalist; all signed design results retained');save();return
        score,j,amp,model,axis,field,work,debt,mid=min(choices,key=lambda u:u[0])
        row=opts[j];desc=dict(profile=model,axes=axis.tolist(),selected_sigma=row['s'],selected_q=row['q'],
            material='g=d(L K_alpha X)^T d(L K_alpha X), old X=(sqrt(b+(1-b)z^2) nx,sqrt(b+(1-b)z^2) ny,z)', projective_half_parameter=row['t'], true_root_and_binary_descriptor_separate=True)
        digest=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        doc.update(descriptor=desc,fixed_metric_sha256=digest,selected_index=j,selected_polar_fields=[serialize(f) for f in field],
                   middle=mid,branches=[],status='one non-even projective metric frozen');save()
        print('NEW_PROJECTIVE_MATERIAL',digest,row,work,mid,flush=True)
        doc['whole_selected_middle']=pay('joint directed full diameter and two signed normal balls on the non-even elliptic middle',
            lambda:close_middle(model,axis,mid,cfg['selected_middle_cells'],Q(cfg['selected_middle_ratio'])))
        save()
        zmid=doc['whole_selected_middle']
        print('DIRECT_NON_EVEN_ELLIPTIC_MIDDLE',zmid['rectangles_assessed'],float(Q(zmid['whole_static_radius_lower'])),
              float(Q(zmid['whole_static_diameter_upper'])),float(Q(zmid['ratio_lower'])),zmid['one_tenth_proved'],flush=True)
        gs=[pay('complete spherical chart, new fixed tensor and all polar/Cartesian columns',
                lambda g=g:charts(model,axis,modes,field,g)) for g in cfg['grids']]
        def jacobi_receipt(c):
            W=c.rotation[:,0,None,:];E=c.L@c.X[:,1:3];JV=c.L@c.V[:,1:3]
            diff=JV-np.cross(W,E)
            v,res=angular_acceleration(c,c.P[:,:,len(modes):len(modes)+3])
            return dict(first_tangent_defect=float(np.max(np.linalg.norm(diff,axis=2))),
                        second_tangent_defect=float(np.max(np.linalg.norm(res,axis=2))),
                        pole_spin_six=c.rotation[-2:],pole_accelerations=v[-2:],
                        pole_second_residuals=res[-2:])
        doc['first_rotation_and_acceleration_on_actual_charts']=pay('both tangent equations for the transported Jacobi rotation and physical second field',
             lambda:[[jacobi_receipt(c) for c in g[:2]] for g in gs]);save()
        def check(p):
            return [pay('true finite full body on both time legs and both design grids',
                        lambda c=c:observe(c,p,cfg['loads'],cfg)) for c in gs[:2]]
        N=gs[0][0].dim
        for label,order in [('five prescribed spatial orders',6),('free XYZ after the primary two equations',3)]:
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
            save();print('NEW_PROJECTIVE_RETURN',digest,label,state['accepted'],metrics(held),float(D),float(Q(cert['lower_ratio'])),
                max(x['curvature_ratio'] for a in geo for x in a),min(x['ball_gap'] for a in geo for x in a),
                state['partial_image_change_certified'],doc['exclusive_science_ns'],flush=True)
        doc['status']='completed physical paths on the selected frozen projective material';save()
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','inputs','output'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();run(json.loads(args.config.read_text()),args.inputs,args.output)
