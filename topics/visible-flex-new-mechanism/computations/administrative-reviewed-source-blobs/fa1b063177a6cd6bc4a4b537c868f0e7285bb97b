"""Choose a secondary meridian channel, freeze a new static tensor, and continue both spatial legs."""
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
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import FixedInverse
from r935_a_secondary_signed_polar_mode_on_a_new_threefold_static_meridian import scan,eigen_field,eigen
from r935_both_real_legs_and_directed_endpoints_of_a_new_sextic_material import middle
from r935_carry_three_paid_oblique_endpoint_displacements_into_a_different_meridian import Body,Transfer
from r935_certify_the_compatible_elliptic_parameter_or_continue_two_real_fourth_order_spatial_paths import system
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate,rates,increment
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,inputs,out,chooser=scan,validation_factory=None):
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
    doc=dict(identity=cfg['identity'],status='restoring the complete finite oblique sources before selecting a different static meridian',qualified=False,continuous_qualification=False)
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
        if old['exclusive_science_ns']!=cfg['source']['fee_ns'] or old['fixed_metric_sha256']!=cfg['source']['metric'] or [s['accepted'] for s in old['branches']]!=cfg['source']['branch_updates']:
            raise ValueError('wrong finite oblique parents')
        modes=[tuple(u) for u in old['mode_labels']];size=1+3*len(modes)
        prev=[np.asarray(value([np.asarray(q) for q in branch['power_controls']],1.),dtype=float)[:size]
              for branch in old['branches']]
        doc.update(source=cfg['source'],source_cost_ns=old['exclusive_science_ns'],source_updates=cfg['source']['branch_updates'],source_branch_labels=[b['label'] for b in old['branches']],
                   mode_labels=modes,shape_scans=[],static_probes=[],status='calibrating new meridians');save()
        print('PAID_H79_PHASE_RECEIPT',old['rational_tan_half_azimuth'],old['actual_bearing'],
              old['phase_selection'],old['selected_work'],
              [[p['tan_half_azimuth'],p['reduced_self_fifth']] for p in old['phase_trials']],flush=True)
        source=pay('restore complete true features of all three paid sextic endpoint displacements',lambda:Transfer(old))
        models,opts=chooser(cfg,pay,doc['shape_scans'],save);doc['finalists']=opts;save()
        def metrics(o):
            return [max(y['eta'] for y in o['phases']),max(y['curvature_ratio'] for y in o['phases']),
                    min(y['ball_gap'] for y in o['phases']),o['anchor']['material_ratio_to_observed_D']]
        choices=[]
        for j,row in enumerate(opts):
            model=models[tuple(row['key'])];axis=1/np.sqrt([row['s']+row['q'],row['s']-row['q'],1.])
            mid=pay('new octic whole-middle two-variable signed normal-ball cover and rational diameter bound',
                    lambda:middle(model,axis,Q(cfg['circular_radius']),cfg['middle_budget']))
            from numpy.polynomial.legendre import leggauss,Legendre
            def secondary():
                z,w=leggauss(cfg['validation_secondary_nodes'])
                cs=dict(cfg,secondary_degree=cfg['validation_secondary_degree'])
                ev,vec=eigen(model,row['k'],z,w,cs);j0=row['index']
                co=np.zeros(2*len(vec)-1);co[::2]=vec[:,j0]
                if Legendre(co)(0.)<0:co=-co
                return eigen_field(model,row['k'],co,cfg['secondary_cartesian_degree']),float(ev[j0]),co
            secondary_field,second_value,co=pay('independent signed secondary eigenpair and finite regular three-dimensional position',secondary)
            inv=pay('higher radial degree fixed inverse on a static physical finalist',lambda:(FixedInverse(model,cfg['validation']) if validation_factory is None else
                        validation_factory(model,cfg['validation'],row['k'],co,second_value)))
            field,work,debt=pay('independent higher-degree third and fifth signed works and all polar fields',
                    lambda:inv.series((row['s'],row['q'],1.),5))
            field.append(secondary_field)
            C=pay('new octic-profile tensor, both true curvatures, and conjugate spatial endpoints',
                  lambda:source.charts(model,axis,modes,field,cfg['grids'][0]))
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
                if validation_factory is not None:
                    score+=cfg['response_weight']*np.log1p(row['normalized_field_derivatives'][1])
                    score+=cfg['validation_side_penalty']*int(second_value*row['secondary_eigenvalue']<=0)
                snapshots.append(dict(load=amp,metrics=[eta,cur,ball,mat],score=score))
                choices.append((score,j,amp,model,axis,field,work,debt,mid,second_value))
            doc['static_probes'].append(dict(index=j,independent_secondary_eigenvalue=second_value,work=work,polar_fit=debt,middle=mid,snapshots=snapshots))
            if validation_factory is not None:
                doc['static_probes'][-1].update(projection=inv.projection_audit,independent_field_derivatives=inv.derivative_sizes(field),
                    enclosed_finite_field_derivatives=pay('directed full-sphere norms of the actual W2 and W3 Cartesian fields',
                                                         lambda:inv.whole_sizes(axis,field)))
            save()
        if not choices:doc.update(status='no regular finite loaded finalist; all signed design results retained');save();return
        score,j,amp,model,axis,field,work,debt,mid,second_value=min(choices,key=lambda u:u[0])
        row=opts[j];desc=dict(profile=model,axes=axis.tolist(),selected_sigma=row['s'],selected_q=row['q'],
            material='g=d(LX)^T d(LX), X=(sqrt(U) nx,sqrt(U) ny,z), U=b+(1-b)v+a v(1-v)+d v(1-v)(2v-1), v=z^2')
        digest=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        doc.update(descriptor=desc,fixed_metric_sha256=digest,selected_index=j,selected_polar_fields=[serialize(f) for f in field],
                   middle=mid,secondary_record=row,independent_secondary_eigenvalue=second_value,branches=[],status='one distinct static material frozen');save()
        print('SECONDARY_STATIC_MATERIAL',digest,row,work,mid,flush=True)
        gs=[pay('complete spherical chart, new fixed tensor and all polar/Cartesian columns',
                lambda g=g:source.charts(model,axis,modes,field,g)) for g in cfg['grids']]
        def check(p):
            return [pay('true finite full body on both time legs and both design grids',
                        lambda c=c:observe(c,p,cfg['loads'],cfg)) for c in gs[:2]]
        N=gs[0][0].dim
        for label,order in [('five prescribed spatial orders and a free high-order secondary field',6),
                            ('secondary spatial field and unrestricted higher Cartesian response',3)]:
            state=dict(label=label,seeds=[],steps=[],accepted=0);doc['branches'].append(state);best=None
            for h in sorted(set([amp,*cfg['seed_loads'],*[abs(float(v[0])) for v in prev if .015<abs(v[0])<.75]])):
                p=[np.zeros(N) for _ in range(8)];p[1][0]=h
                for k in range(2,min(order,6)):p[k][size+9*(k-2):size+9*(k-1)]=h**k*np.eye(3).ravel()
                # The transfer adds the complete old endpoint displacement at each identical material point.
                sources=[None] if order==6 else [None,*range(len(prev))]
                for src in sources:
                    cand=[q.copy() for q in p]
                    if src is not None:
                        start=N-9*len(prev)+9*src
                        cand[order][start:start+9]=cfg['endpoint_transfer']*np.eye(3).ravel()
                    extra=size+36
                    power=1 if row['k']>=7 else 2
                    # All three true spatial components of the new meridian mode are present.
                    # k=5 may enter the primary third moment after elliptic scaling and starts at load squared.
                    if order==3:
                        sc=cfg['secondary_seed_strength']*h**power
                        sg=-1 if src is not None and src%2 else 1
                        cand[power][extra:extra+9]+=sg*sc*np.eye(3).ravel()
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
                     lambda:endpoint(Body(model,axis,modes,field,p,source),C,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('real ordered normal balls and curvature using the complete initial diameter upper',
                    lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (C,B)])
            times=pay('whole time Bernstein bounds at each held material label',
                lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (C,B)])
            state.update(held=held,endpoint=cert,at_full_upper=geo,whole_time_at_held_material=times,
                         partial_image_change_certified=bool(mid['first_moment_positive'] and p[1][0]!=0),status='returned')
            save();print('SECONDARY_STATIC_RETURN',digest,label,state['accepted'],metrics(held),float(D),float(Q(cert['lower_ratio'])),
                max(x['curvature_ratio'] for a in geo for x in a),min(x['ball_gap'] for a in geo for x in a),
                state['partial_image_change_certified'],doc['exclusive_science_ns'],flush=True)
        if validation_factory is not None and 'directed_l2_counts' in cfg:
            from r935_two_directed_L2_sturm_counts_on_a_new_octic_parameter_rectangle import certify
            try:
                doc['selected_secondary_L2_enclosures']=pay('new signed L2 counts on the selected binary octic and the sampled fifth bracket',
                    lambda:certify(row,model,cfg['directed_l2_counts']))
                print('TRUE_SELECTED_SECONDARY_SPECTRA',doc['selected_secondary_L2_enclosures'],flush=True)
            except (ValueError,ArithmeticError) as exc:
                doc['selected_secondary_L2_enclosures']=dict(proved=False,error=repr(exc))
            save()
        doc['status']='completed the two physical branch attempts on the selected new static material';save()
        print('FINAL_SECONDARY_PROFILE_FEE',doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','inputs','output'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();run(json.loads(args.config.read_text()),args.inputs,args.output)
