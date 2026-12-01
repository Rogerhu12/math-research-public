"""Restore the frozen sextic, select a general first phase, and continue its two actual legs."""
import argparse
from math import tan
from r935_the_two_darboux_stress_integrals_for_the_fifth_gram_work import reduced
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r935_both_meridian_quadratures_and_the_signed_fifth_work_at_every_first_phase import Phases,phase_selection,payload
from r935_oblique_threefold_cartesian_positions_and_directed_endpoint_coefficients import Body,charts,bearing
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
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
    doc=dict(identity=cfg['identity'],status='recovering the two measured branches of one already frozen sextic',qualified=False,continuous_qualification=False)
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
        desc=old['descriptor'];digest=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        parents=old['branches'];updates=[x['accepted'] for x in parents]
        if digest!=cfg['source']['metric'] or digest!=old['fixed_metric_sha256'] or updates!=cfg['source']['branch_updates']:
            raise ValueError(('unexpected sextic or branches',digest,updates))
        model=desc['profile'];axis=np.asarray(desc['axes']);s=desc['selected_sigma'];q=desc['selected_q']
        modes=[tuple(u) for u in old['mode_labels']]
        oldfield=[{int(k):[Jacobi(x['alpha'],x['co']) for x in fs] for k,fs in d.items()}
                  for d in old['selected_polar_fields']]
        powers=[[np.array(x,dtype=float) for x in b['power_controls']] for b in parents]
        N0=len(powers[0][0]);nmode=1+3*len(modes)
        doc.update(fixed_metric_sha256=digest,descriptor=desc,source=cfg['source'],source_cost_ns=old['exclusive_science_ns'],
                   source_updates=updates,source_formal_fields=old['selected_polar_fields'],mode_labels=modes,
                   middle=old['middle'],phase_trials=[],branches=[]);save()
        op=pay('build one fixed two-quadrature Galerkin inverse',lambda:Phases(model,cfg['validation']))
        angles,analysis=pay('three canonical phases plus two independently solved verification phases',
                            lambda:phase_selection(op,s,q))
        doc['phase_selection']=analysis;save()
        pairs=[Q(round(tan(float(a)/6)*(1<<28)),1<<28) for a in angles]
        # Keep an off-axis candidate even when the scalar minimum is attained on an axis.
        unique=list(dict.fromkeys(b for b in pairs if b and abs(float(b))<.30))
        if not unique:raise ValueError('phase selection produced no nonzero angle')
        def metrics(o):
            return [max(v['eta'] for v in o['phases']),max(v['curvature_ratio'] for v in o['phases']),
                    min(v['ball_gap'] for v in o['phases']),o['anchor']['material_ratio_to_observed_D']]
        def prescription(base,N,h,carry):
            p=[np.zeros(N) for _ in base]
            for k in range(1,6):p[k][N0+9*(k-1):N0+9*k]=h**k*np.eye(3).ravel()
            if carry:
                old_end=np.r_[value(base,1.),np.zeros(N-N0)]
                p[6]+=carry*(old_end-value(p,1.))
            return p
        choices=[]
        for bearing_q in unique:
            c,d=map(float,bearing(bearing_q))
            ff,work,debt=pay('meridian fields at one actual rational azimuth',
                             lambda:op.actual(s,q,c,d))
            physical_integrals=[pay('self fifth work from W2 and W3 alone on an independent integration mesh',
                                    lambda m=m:reduced(model,axis,(c,d),ff,*m)) for m in cfg['reduced_grids']]
            G=pay('full true spherical first-phase probe geometry',lambda:charts(model,axis,modes,oldfield,ff,cfg['grids'][0],bearing_q))
            snaps=[]
            for h in cfg['phase_probe_loads']:
                p=prescription(powers[0],G[0].dim,h,0)
                try:o=pay('actual fifth-field, two-leg finite probe',lambda:observe(G,p,cfg['design_loads'],cfg))
                except (ValueError,np.linalg.LinAlgError) as ex:snaps.append([h,repr(ex)]);continue
                eta,cur,ball,am=metrics(o)
                score=o['score']+cfg['macro_push']*max(0.,cfg['goal_fraction']-am)+cfg['work_weight']*np.log1p(np.linalg.norm(work[5]))
                snaps.append([h,score,eta,cur,ball,am]);choices.append((score,str(bearing_q),h,ff,work,debt))
            doc['phase_trials'].append(dict(tan_half_azimuth=str(bearing_q),works=work,residuals=debt,reduced_self_fifth=physical_integrals,snapshots=snaps));save()
        if not choices:
            doc.update(status='no regular finite oblique probe; both source controls preserved',parents=powers);save();return
        _,az,h0,fields,work,debt=min(choices,key=lambda u:u[0]);az=Q(az)
        doc.update(rational_tan_half_azimuth=str(az),actual_bearing=[str(a) for a in bearing(az)],
                   selected_oblique_fields=[payload(f) for f in fields],selected_work=work,
                   source_control_dimensions=N0);save()
        Gs=[pay('both polar charts with all inherited and new Cartesian coefficient fields',
                lambda g=g:charts(model,axis,modes,oldfield,fields,g,az)) for g in cfg['grids']]
        N=Gs[0][0].dim
        def check(p):
            return [pay('two physical legs at every decision load for this grid',lambda g=g:observe(g,p,cfg['loads'],cfg)) for g in Gs[:2]]
        for source,kind,order in [(0,'restored with oblique higher orders',3),(1,'restored with oblique higher orders',3),
                                  (1,'prescribed oblique first five orders',6)]:
            prev=powers[source];P=[np.r_[v,np.zeros(N-N0)] for v in prev]
            OO=check(P);floor=min(metrics(x)[3] for x in OO)
            def merit(oo):
                am=min(metrics(x)[3] for x in oo)
                return max(x['score'] for x in oo)+cfg['macro_push']*max(0.,cfg['goal_fraction']-am)+cfg['retention']*max(0.,floor-am)
            st=dict(source_branch=source,source_updates=updates[source],label=kind,seeds=[],steps=[],accepted=0,
                    source_controls=prev);doc['branches'].append(st);save()
            if order==3:
                p,o,best=P,OO,merit(OO);st['first_velocity']='inherited'
            else:
                candidates=[]
                for h in sorted(set([h0,abs(float(prev[1][0])),*cfg['phase_probe_loads']])):
                    if h<1e-8:continue
                    for carry in cfg['endpoint_carries']:
                        pp=prescription(prev,N,h,carry)
                        try:obs=check(pp)
                        except (ValueError,np.linalg.LinAlgError) as ex:st['seeds'].append([h,carry,repr(ex)]);continue
                        v=merit(obs);st['seeds'].append([h,carry,v,[metrics(x) for x in obs]])
                        candidates.append((v,pp,obs,h,carry))
                if not candidates:st.update(status='no regular prescribed seed');save();continue
                best,p,o,h,carry=min(candidates,key=lambda t:t[0]);st.update(first_velocity='single selected oblique field',
                    seed_load=h,endpoint_carry=carry,standalone_new_seed=True)
            st.update(power_controls=p,design=o,merit=best);save()
            for it in range(cfg['iterations']):
                jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(nmode,N)),dtype=int)
                eq=[pay('all actual displacement, tangential, curvature and ball derivatives with both end motions',
                        lambda g=g:system(g,p,cfg['loads'],cfg,ix,order)) for g in Gs[:2]]
                dr,dx=pay('load and full-space normal-equation update',lambda:increment(eq,N,ix,cfg));win=False
                for scale in cfg['scales']:
                    pp=dilate(p,1+scale*dr);pp[order]+=scale*(dx[0]+dx[1]);pp[order+1]-=scale*dx[1]
                    try:obs=check(pp)
                    except (ValueError,np.linalg.LinAlgError) as ex:st['steps'].append([it,scale,repr(ex)]);continue
                    v=merit(obs);st['steps'].append([it,scale,v,dr])
                    if v<best-1e-9:p,o,best=pp,obs,v;st['accepted']+=1;win=True;break
                st.update(power_controls=p,design=o,merit=best);save()
                if not win and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            C,B,R=Gs[-1];held=pay('independent true two-leg space-time measurements',lambda:observe(Gs[-1],p,cfg['held_loads'],cfg))
            v=value(p,1.);reg=pay('two orthogonal registration parities at the two actual endpoints',
                                   lambda:registration(C.six(v)[:,0],B.six(v)[:,0],rounds=cfg['rounds']))
            cert=pay('complete initial diameter and both material displacement lower bounds',
                     lambda:endpoint(Body(model,axis,modes,oldfield,fields,p,az),C,reg,cfg))
            tau=np.nextafter(float(Q(cert['diameter_upper'])/10),np.inf)
            geo=pay('physical ordered balls and curvature using the complete diameter bound',
                    lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (C,B)])
            env=pay('continuous polynomial time bounds on the separate held material labels',
                    lambda:[[polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (C,B)])
            first_ok=bool(old['middle']['first_moment_positive'] and (p[1][0]!=0 if order==3 else p[1][N0]!=0))
            st.update(held=held,endpoint=cert,at_full_upper=geo,whole_time_at_held_material=env,
                      partial_image_change_certified=first_ok,status='returned',continuous_qualification=False);save()
            print('OBLIQUE_SEXTIC_RETURN',source,kind,st['accepted'],metrics(held),float(Q(cert['diameter_upper'])),
                  float(Q(cert['lower_ratio'])),max(x['curvature_ratio'] for a in geo for x in a),
                  min(x['ball_gap'] for a in geo for x in a),first_ok,doc['exclusive_science_ns'],flush=True)
        doc['status']='all three actual paths returned on the retained sextic';save()
        print('FINAL_OBLIQUE_SEXTIC_FEE',doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','inputs','output'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();run(json.loads(args.config.read_text()),args.inputs,args.output)
