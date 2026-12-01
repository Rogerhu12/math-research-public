"""Continue the two saved H71 positions and independently bound the unresolved cubic endpoint."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_refit_the_unresolved_elliptic_cubic_endpoint_and_bound_its_response import refined
from r935_whole_regular_meridian_wronskians_from_both_analytic_endpoints import one as wronskian
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import fit_order,charts,Body,serialize
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r935_certify_the_compatible_elliptic_parameter_or_continue_two_real_fourth_order_spatial_paths import system
from r935_a_finite_load_and_cartesian_step_on_both_quartic_legs import dilate,rates,increment
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor,observe
from r935_quartic_spatial_rows_with_an_independent_normal_radius_differential import physical
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value
from r935_global_twofold_stresses_and_higher_spatial_corrections import polynomial_bound
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,source,h71,kind,out):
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
    doc=dict(identity=cfg['identity'],status='reading the retained H71 rows and coefficients',qualified=False,continuous_qualification=False)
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
        arg=io(lambda:json.loads(source.read_text()))
        parent=io(lambda:json.loads(h71.read_text()))
        if parent['fixed_metric_sha256']!=cfg['metric'] or arg['fixed_metric_sha256']!=cfg['metric']:
            raise ValueError('incorrect H71 material')
        doc.update(fixed_metric_sha256=cfg['metric'],sources=cfg['archives'],source_cost_ns=parent['exclusive_science_ns'])
        if kind=='parameter':
            if arg['accepted']!=7:raise ValueError('wrong seven-step signed-ground source')
            neg,pos=parent['two_signs']
            if neg['sign']!=0 or pos['sign']!=1:raise ValueError('wrong actual sign pair')
            print('ORIGINAL_DIRECTED_LOWER',neg['cells'],[float(Q(v)) for v in neg['whole']],
                  [float(Q(v)) for v in neg['uncorrected']],float(Q(neg['absolute_true_field_remainder'])),
                  [[k,float(Q(a['weak_residual_l1_upper'])),float(Q(a['inverse_bound']))] for k,a in neg['channels'].items()],flush=True)
            doc.update(old_lower=neg,retained_positive_endpoint=pos,levels=[],wronskians=[])
            def record(x):doc['levels'].append(x);save()
            def blocks():
                for k in (9,11,13,10,12,14,16,18):
                    res=pay('two analytic meridian ends at this new frequency',lambda:wronskian(Box.bounds(*map(Q,parent['true_ground_bracket'])),k,cfg['wronskian']))
                    doc['wronskians'].append(res);save()
                    print('REGULAR_MERIDIAN',k,res['even_regular_inverse'],flush=True)
            neg=pay('refitted k=6 polar trial and weighted signed lower-endpoint response',lambda:refined(arg,cfg['directed'],record))
            a,b=map(Q,neg['whole']);c,d=map(Q,pos['whole'])
            doc.update(new_lower=neg,true_elliptic_zero=bool(b<0<c))
            if b<0<c:doc['root_interval']=(Box.bounds((-b)/(d-b),(-a)/(c-a))/64).sqrt().serialized()
            save();print('WEIGHTED_SIGN',neg['sign'],pos['sign'],doc.get('root_interval'),flush=True)
            blocks()
            doc.update(status='returned both regular endpoints and new higher channels',
                       conditional_fourth_jet=bool(b<0<c and all(x['even_regular_inverse'] for x in doc['wronskians'])))
            save();print('HIGHER_TRUE_GROUND',doc['conditional_fourth_jet'],doc['exclusive_science_ns'],flush=True);return
        old=parent
        if [a['accepted'] for a in old['branches']]!=[0,6]:raise ValueError('wrong two restored spatial objects')
        model=old['calibration'];axis=np.asarray(old['axis']);modes=list(map(tuple,old['mode_labels']))
        read=lambda d:{int(k):[Chebyshev(s) for s in co] for k,co in d.items()}
        fs=read(old['mixed_polar_fields']);oldhi=[read(o) for o in old['higher_polar_fields']]
        otherfs={k:[p*(-1 if k in (2,4,8) else 1) for p in pp] for k,pp in fs.items()}
        print('ORIGINAL_FOURTH',old['metric_coefficient_checks'][-1][0][-1],
              [(a['k'],a['weighted_residual'],a['peak_angular_coefficient']) for a in old['mode_solves'][1]],flush=True)
        doc.update(model=old['model'],calibration=model,axis=axis,mode_labels=modes,middle=old['middle'],
            recovered_branches=[dict(label=a['branch'],updates=a['accepted'],loss=a['loss']) for a in old['branches']],
            mixed_polar_fields=old['mixed_polar_fields'],old_higher_polar_fields=old['higher_polar_fields'],fit_candidates=[],branches=[])
        save()
        solutions=[]
        for name,ax,start in [('aligned',axis,fs),('quarter phase',axis[[1,0,2]],otherfs)]:
            fields=[start]
            for order in (3,4,5):
                choices=[]
                for deg in cfg['fit']['degrees']:
                    opt={**cfg['fit'],'degree':deg}
                    field,rows,work=pay('whole polar shape fit with the physical mixed and meridian rows',lambda:fit_order(model,ax,fields,opt,order))
                    score=max(v['raw_peak'] for v in rows)
                    choices.append((score,field,deg,work));doc['fit_candidates'].append(dict(phase=name,order=order,degree=deg,modes=rows,signed_work=work))
                score,field,deg,work=min(choices,key=lambda x:x[0]);fields.append(field)
                print('ELLIPTIC_SPATIAL_FIT',name,order,deg,score,work,flush=True);save()
            solutions.append(fields)
        aligned,companion=solutions;improved=aligned[1:]
        doc.update(improved_fields=[serialize(x) for x in improved],quarter_fields=[serialize(x) for x in companion]);save()
        gs=[pay('whole sphere, original and companion spatial two-jets and both material legs',lambda g=g:
                 charts(model,g,modes,fs,axis,oldhi,improved,companion)) for g in cfg['grids']]
        doc['independent_order_matrices']=[[c.first_phase_checks for c in pair[:2]] for pair in gs];save()
        print('WHOLE_POLAR_ORDERS',[[[x['peak'] for x in pp] for pp in c.first_phase_checks] for c in gs[-1][:2]],flush=True)
        originals=[]
        for a in old['branches']:
            op=[np.r_[v,np.zeros(72)] for v in a['power_controls']]
            originals.append(op+[np.zeros_like(op[0]) for i in range(8-len(op))])
        N=len(originals[0][0]);base_dim=N-72
        def check(p,idx):
            return [pay('whole true finite position, moving diameter and both material legs',lambda i=i:observe(gs[i],p,cfg['loads'],cfg)) for i in idx]
        oldobs=[check(p,[0,1]) for p in originals]
        amp=max(min(x['anchor']['material_ratio_to_observed_D'] for x in oo) for oo in oldobs)
        def merit(o):
            mv=min(v['anchor']['material_ratio_to_observed_D'] for v in o)
            return max(v['score'] for v in o)+cfg['retention']*max(0,amp-mv)+cfg['macro_push']*max(0,cfg['goal_fraction']-mv)
        for n,(label,order) in enumerate([('retained H71 spatial path',3),('new aligned field through order five',6),('independent quarter-phase bending through order five',6)]):
            state=dict(branch=label,accepted=0,steps=[],trial_seeds=[]);doc['branches'].append(state)
            best=None;ident=np.eye(3).ravel()
            for src,op in enumerate(originals):
                o=oldobs[src]
                if n==0:
                    val=merit(o)
                    if best is None or val<best[0]:best=(val,op,o,src,None,None)
                    continue
                for scale in cfg['fork_scales']:
                    h=op[1][0]*scale
                    if not h:continue
                    base=[np.zeros(N) for j in range(8)]
                    if n==1:
                        base[1][0]=h
                        for j,i in [(2,base_dim-27),(3,N-72),(4,N-63),(5,N-54)]:base[j][i:i+9]=h**j*ident
                    else:
                        for j in range(1,6):
                            i=N-45+9*(j-1);base[j][i:i+9]=h**j*ident
                    for carry in cfg['endpoint_carries']:
                        cand=[v.copy() for v in base];cand[6]+=carry*(value(op,1.)-value(base,1.))
                        try:oo=check(cand,[0,1])
                        except (ValueError,np.linalg.LinAlgError) as ex:state['trial_seeds'].append([src,scale,carry,repr(ex)]);continue
                        val=merit(oo);state['trial_seeds'].append([src,scale,carry,val])
                        if best is None or val<best[0]:best=(val,cand,oo,src,scale,carry)
            if best is None:state['status']='all finite initial proposals failed regularity';save();continue
            loss,p,o,src,scale,carry=best;p=[v.copy() for v in p]
            state.update(source_branch=src,source_updates=old['branches'][src]['accepted'],seed_scale=scale,endpoint_carry=carry,power_controls=p,initial=o,loss=loss)
            save()
            for it in range(cfg['iterations']):
                jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(N-99,N)))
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
                     lambda:endpoint(Body(model,modes,p,fs,axis,oldhi,improved,companion),C,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('complete grids of true ordered contact and curvature with whole-initial-diameter upper',
                    lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (C,B)])
            tb=pay('full-time Bernstein residual at each held material point',lambda:[
                [polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (C,B)])
            state.update(held=held,endpoint=cert,at_full_upper=geo,whole_time_at_held_material=tb,
                         nonzero_first_pure_phase=bool((n==1 and p[1][0]!=0) or (n==2 and np.linalg.norm(p[1][-45:-36])>0)),
                         status='returned the recovered spatial continuation')
            save();print('ELLIPTIC_HIGHER_SPATIAL',label,state['accepted'],held['anchor']['D'],float(D),held['anchor']['material_ratio_to_observed_D'],
                  float(Q(cert['lower_ratio'])),max(x['eta'] for x in held['phases']),max(x['curvature_ratio'] for a in geo for x in a),
                  min(x['ball_gap'] for a in geo for x in a),[[x['peak'] for x in h] for h in C.first_phase_checks],doc['exclusive_science_ns'],flush=True)
        doc.update(status='completed the retained and two first-phase physical branches');save()
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--kind',choices=['parameter','spatial'],required=True)
    for k in ('config','source','h71','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.source,a.h71,a.kind,a.output)
