"""Follow the restored H65 body and certify the ideal cubic-compatible horizontal parameter independently."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_directed_elliptic_threefold_cubic_at_the_true_ground_and_two_anisotropies import test_endpoint
from r935_fourier_cartesian_third_and_fourth_fields_on_the_whole_elliptic_material import solve,charts,Body,endpoint
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate,rates,increment
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def system(ch,p,ts,cfg,ix,power):
    C,B,R=ch;q1=value(p,1.);a,dD,r,J=anchor(C,B,R,q1,cfg,True);ep=rates(p,1.)
    n=1+2*len(ix);M=np.zeros((n,n));b=np.zeros(n)
    if len(r):
        A=np.column_stack((J@ep,J[:,ix],np.zeros((len(r),len(ix)))))
        M+=A.T@A;b-=A.T@r
    tau=.1*a['D'];d0=dD@ep
    for t in ts:
        q=value(p,t);v=rates(p,t)
        for C0 in (C,B):
            _,r,J,h=physical(C0,q,tau,cfg,True)
            A=np.column_stack((J@v+.1*h*d0,t**power*J[:,ix]+.1*h[:,None]*dD[None,ix],t**power*(1-t)*J[:,ix]))
            M+=A.T@A;b-=A.T@r
    return M,b


def run(cfg,source,kind,out):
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
        old=io(lambda:json.loads(source.read_text()))
        desc=old['model'];digest=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if old['fixed_metric_sha256']!=digest or digest!=cfg['parent']['metric'] or old['accepted']!=7:
            raise ValueError('incorrect actual H65 seven-update source')
        doc.update(parent=cfg['parent'],fixed_metric_sha256=digest,source_cost_ns=old['exclusive_science_ns'],
                   recovered_updates=old['accepted'],true_ground_bracket=old['exact_root_and_gaps']['bracket'])
        save()
        if kind=='parameter':
            doc['levels']=[]
            def record(a):doc['levels'].append(a);save()
            def work(q):return pay('outward exact-ground and signed polar cubic at this elliptic parameter',
                                   lambda:test_endpoint(old,q,cfg['directed'],record))
            # Arbitrary endpoint trial W2 fields are allowed: all corrections use the inverse of the true operator.
            neg=work(Q(0));pos=work(Q(1,8));a,bb=map(Q,neg['whole']);c,d=map(Q,pos['whole'])
            if bb<0<c:
                # The root increases both with -C(0) and with decreasing C(q1).
                area=Box.bounds((-bb)/(d-bb),(-a)/(c-a))/64
                doc['positive_root_interval']=area.sqrt().serialized()
            doc.update(two_signs=[neg,pos],true_cubic_root_proved=bool(bb<0<c),status='returned the complete directed cubic sign tests')
            save();print('EXACT_ELLIPTIC_RETURN',neg['sign'],pos['sign'],doc.get('positive_root_interval'),doc['exclusive_science_ns'],flush=True);return
        model=old['calibration'];axis=old['axis'];modes=list(map(tuple,old['mode_labels']));fs={int(k):[Chebyshev(s) for s in v] for k,v in old['mixed_polar_fields'].items()}
        third,r3=pay('all real odd Cartesian meridian equations in the cubic source',lambda:solve(model,axis,fs,cfg['fit']))
        fourth,r4=pay('all real even Cartesian meridian equations from V,W2 and this actual W3',lambda:solve(model,axis,fs,cfg['fit'],third))
        higher=[third,fourth]
        doc.update(model=desc,axis=axis,calibration=model,mode_labels=modes,middle=old['middle'],mixed_polar_fields=old['mixed_polar_fields'],
                   higher_polar_fields=[{str(k):[s.coef.tolist() for s in v] for k,v in u.items()} for u in higher],
                   mode_solves=[r3,r4],branches=[]);save()
        gs=[pay('whole sphere in actual two polar material charts for the retained even and odd orders',
                lambda gr=gr:charts(model,gr,modes,fs,axis,higher)) for gr in cfg['grids']]
        doc['metric_coefficient_checks']=[[j.order_report for j in c[:2]] for c in gs];save()
        original=[np.r_[v,np.zeros(18)] for v in old['power_controls']];N=len(original[0])
        original+= [np.zeros(N) for j in range(7-len(original))]
        def check(p,idx):
            return [pay('real physical replay and diameter on both legs',lambda i=i:observe(gs[i],p,cfg['loads'],cfg)) for i in idx]
        o0=check(original,[0,1]);amp=min(o['anchor']['material_ratio_to_observed_D'] for o in o0)
        def merit(o):
            mv=min(v['anchor']['material_ratio_to_observed_D'] for v in o)
            return max(v['score'] for v in o)+cfg['retention']*max(0,amp-mv)+cfg['macro_push']*max(0,cfg['goal_fraction']-mv)
        for label,order in [('retained seven with free cubic endpoint and middle',3),('whole four prescribed spatial orders and free fifth and sixth',5)]:
            state=dict(branch=label,free_order=order,steps=[],accepted=0,trial_seeds=[]);doc['branches'].append(state)
            p=[x.copy() for x in original]
            if order==5:
                best=None;identity=np.eye(3).ravel()
                for scale in cfg['fork_scales']:
                    h=original[1][0]*scale
                    base=[np.zeros(N) for _ in range(7)]
                    base[1][0]=h
                    for j in (2,3,4):
                        i=N-27+9*(j-2);base[j][i:i+9]=h**j*identity
                    for carry in cfg['endpoint_carries']:
                        candidate=[v.copy() for v in base];candidate[5]+=carry*(value(original,1.)-value(base,1.))
                        try:o=check(candidate,[0,1])
                        except (ValueError,np.linalg.LinAlgError) as ex:state['trial_seeds'].append([scale,carry,repr(ex)]);continue
                        v=merit(o);state['trial_seeds'].append([scale,carry,v])
                        if best is None or v<best[0]:best=(v,candidate,o)
                if best is None:state['status']='no regular full fourth-order finite seed on the design grids';save();continue
                loss,p,o=best
            else:loss=merit(o0);o=o0
            state.update(power_controls=p,initial=o,loss=loss);save()
            for it in range(cfg['iterations']):
                jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(N-27,N)))
                eq=[pay('actual coupled curvature, both normal balls, three Gram rows and two parity gradients',
                       lambda c=c:system(c,p,cfg['loads'],cfg,ix,order)) for c in gs[:2]]
                dr,dx=pay('one entire finite spatial and load step',lambda:increment(eq,N,ix,cfg));won=False
                for scale in cfg['scales']:
                    cand=dilate(p,1+scale*dr);cand[order]+=scale*(dx[0]+dx[1]);cand[order+1]-=scale*dx[1]
                    try:oo=check(cand,[0,1])
                    except (ValueError,np.linalg.LinAlgError) as ex:state['steps'].append([it,scale,repr(ex)]);continue
                    val=merit(oo);state['steps'].append([it,scale,val,dr])
                    if val<loss-1e-9:p,o,loss=cand,oo,val;state['accepted']+=1;won=True;break
                state.update(power_controls=p,design=o,loss=loss);save()
                if not won and it%len(cfg['levels'])==len(cfg['levels'])-1:break
            C,B,R=gs[-1];held=pay('independent full spatial and time grid',lambda:observe(gs[-1],p,cfg['held_loads'],cfg));end=value(p,1.)
            reg=pay('both proper and improper actual endpoint registrations',lambda:registration(C.six(end)[:,0],B.six(end)[:,0],rounds=cfg['rounds']))
            cert=pay('complete sphere diameter and two parity material witnesses of this actual endpoint',
                     lambda:endpoint(Body(model,modes,p,fs,axis,higher),C,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('complete grids of true ordered contact and curvature with whole-initial-diameter upper',
                    lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (C,B)])
            tb=pay('full-time Bernstein residual at each held material point',lambda:[
                [polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (C,B)])
            state.update(held=held,endpoint=cert,at_full_upper=geo,whole_time_at_held_material=tb,
                         image_change_at_small_load=bool(p[1][0] and not np.any(p[1][1:]) and old['positive_image_discrepancy_somewhere']),
                         status='returned the recovered spatial continuation')
            save();print('ELLIPTIC_HIGHER_SPATIAL',label,state['accepted'],held['anchor']['D'],float(D),held['anchor']['material_ratio_to_observed_D'],
                  float(Q(cert['lower_ratio'])),max(x['eta'] for x in held['phases']),max(x['curvature_ratio'] for a in geo for x in a),
                  min(x['ball_gap'] for a in geo for x in a),[r['max_spectral'] for r in C.order_report],doc['exclusive_science_ns'],flush=True)
        doc.update(status='completed both physical branches');save()
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--kind',choices=['parameter','spatial'],required=True)
    for k in ('config','source','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.source,a.kind,a.output)
