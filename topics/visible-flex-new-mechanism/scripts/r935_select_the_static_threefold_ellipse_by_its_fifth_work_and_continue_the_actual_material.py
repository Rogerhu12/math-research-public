"""Select a new static ellipse on the measured cubic curve, freeze it, and continue both spatial legs."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.chebyshev import Chebyshev
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import fit_order,serialize
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint,midpoint
from r935_traceless_horizontal_threefold_forcing_and_its_signed_polar_channels import source_fields,pack
from r935_one_fixed_meridian_inverse_and_the_fifth_order_elliptic_selection_polynomial import FixedInverse,choose
from r935_carry_every_previous_polar_field_into_the_selected_static_ellipse import Body,charts,recover
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import charts as previous_charts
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
    doc=dict(identity=cfg['identity'],status='restoring the three real H72 trajectories before any new static selection',qualified=False,continuous_qualification=False)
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
        old,ell,mer=[io(lambda k=k:json.loads((inputs/(k+'.json')).read_text())) for k in ('spatial','elliptic','meridian')]
        if [x['accepted'] for x in old['branches']]!=[3,9,5] or old['fixed_metric_sha256']!=cfg['metric'] or ell['fixed_metric_sha256']!=cfg['metric']:
            raise ValueError('wrong actual fifth-order spatial parents')
        if mer['fixed_metric_sha256']!=cfg['archives']['meridian']['metric']:raise ValueError('wrong original width-separated meridian fields')
        model=old['calibration'];modes=list(map(tuple,old['mode_labels']))
        cheb=lambda d:{int(k):[Chebyshev(x) for x in rr] for k,rr in d.items()}
        legacy=[cheb(old['mixed_polar_fields']),[cheb(d) for d in old['old_higher_polar_fields']],
                [recover(d) for d in old['improved_fields']],[recover(d) for d in old['quarter_fields']]]
        prev=[[np.array(x) for x in t['power_controls']] for t in old['branches']]
        doc.update(sources=cfg['archives'],previous_metric=cfg['metric'],source_science_ns=old['exclusive_science_ns'],previous_new_counts=[3,9,5],
                   cubic_coefficients=ell['cubic'],calibration=model,mode_labels=modes,static_observations=[]);save()
        hh,vv=pay('recover the horizontal and vertical parts of the deposited second-order solutions',
                  lambda:source_fields(mer,{'polar_degree':cfg['second_order_degree']}))
        diff={r['k']:[Chebyshev(v) for v in r['cartesian_coefficients']] for r in ell['traceless_modes']}
        fixed=pay('one common normalized Fourier-Jacobi inverse for every initial tensor candidate',lambda:FixedInverse(model,cfg['fixed_projection']))
        opts,polys=pay('all new coefficient works and the reduced polynomial on the measured cubic curve',
                         lambda:choose(fixed,hh,vv,diff,ell['cubic'],cfg['selection']))
        doc.update(fifth_polynomial=polys,selected_static_candidates=opts);save()
        print('REDUCED_FIFTH',polys['eliminated'],polys['real_roots'],[(o['s'],o['q'],o['direct_signed'],o['screen']) for o in opts],flush=True)
        trial=[]
        for j,row in enumerate(opts):
            sig,q=row['s'],row['q'];axis=1/np.sqrt(np.array([sig+q,sig-q,1.]))
            mid=midpoint(model,axis,Q(ell['original_directed_reach']))
            ch=pay('actual initial spherical charts with every previously retained Cartesian field',
                   lambda:previous_charts(model,cfg['grids'][0],modes,legacy[0],axis,*legacy[1:]))
            for i,op in enumerate(prev):
                try:obs=pay('true finite material, Gram and ordered physical rows on each new static seed',lambda:observe(ch,op,cfg['design_loads'],cfg))
                except (ValueError,np.linalg.LinAlgError) as ex:doc['static_observations'].append([j,i,repr(ex)]);continue
                material=obs['anchor']['material_ratio_to_observed_D'];eta=max(x['eta'] for x in obs['phases']);cur=max(x['curvature_ratio'] for x in obs['phases'])
                ball=min(x['ball_gap'] for x in obs['phases'])
                rank=cfg['work_weight']*np.log1p(abs(row['direct_signed']))+obs['score']+cfg['macro_push']*max(0.,cfg['goal_fraction']-material)
                trial.append((rank,j,i,mid,axis));doc['static_observations'].append(dict(index=j,parent=i,score=rank,material=material,
                      eta=eta,curvature=cur,signed_ball=ball,whole_middle=mid))
            save()
        if not trial:doc['status']='all selected finite static trials left a singular material chart';save();return
        rank,j,source,mid,axis=min(trial,key=lambda t:t[0]);decision=opts[j];sig,q=decision['s'],decision['q']
        desc=dict(construction='elliptic horizontal transform of the specified binary quartic closed sphere',meridian=model,
                  static_axes=list(axis),selected_sigma=sig,selected_q=q,material_tensor='dX_axis^T dX_axis',half_turn='p plus pi')
        digest=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        doc.update(descriptor=desc,fixed_metric_sha256=digest,axis=axis,middle=mid,selected=decision,selected_parent=source,branches=[])
        save();print('NEW_FROZEN_ELLIPSE',digest,sig,q,mid['middle_relative_lower'],decision['direct_signed'],flush=True)
        actual=[]
        px,py,pz=1/axis**2;s0=(px+py)/2;dq=(px-py)/2
        for ax,qq in ((axis,dq),(axis[[1,0,2]],-dq)):
            field=pack(hh,vv,diff,s0,qq,pz,3);v,w=pay('fresh degree-refined third and fourth fields on the actual selected ellipse',
                lambda ax=ax,field=field:both(fixed.model,ax,field,cfg['validation']))
            f,row,stress=pay('independent complete fifth-order field, two signed work rows and the true quartic forcing',
                lambda:fit_order(model,ax,[field,v,w],cfg['validation'],5))
            actual.append([field,v,w,f]);doc.setdefault('postfreeze_fifth',[]).append(dict(rows=row,work=stress))
        aligned,companion=actual;doc['selected_fields']=[[serialize(x) for x in phase] for phase in actual];save()
        gs=[pay('new fixed material and full two-chart Cartesian family',lambda g=g:charts(model,g,modes,axis,legacy,aligned,companion)) for g in cfg['grids']]
        doc['full_jet_rows']=[[c.selected_order_rows for c in pair[:2]] for pair in gs]
        print('INDEPENDENT_NEW_ELLIPSE',doc['postfreeze_fifth'][0]['work'],doc['postfreeze_fifth'][1]['work'],
            [[x['relative_peak'] for x in z] for z in gs[-1][0].selected_order_rows],flush=True);save()
        originals=[[np.r_[v,np.zeros(72)] for v in poly] for poly in prev]
        N=len(originals[0][0])
        def check(p,idx):
            return [pay('whole physical trial with both material legs on the newly frozen tensor',lambda i=i:observe(gs[i],p,cfg['loads'],cfg)) for i in idx]
        oldobs=[check(p,[0,1]) for p in originals]
        amp=max(min(x['anchor']['material_ratio_to_observed_D'] for x in o) for o in oldobs)
        def merit(o):
            v=min(x['anchor']['material_ratio_to_observed_D'] for x in o)
            return max(x['score'] for x in o)+cfg['retention']*max(0,amp-v)+cfg['macro_push']*max(0,cfg['goal_fraction']-v)
        for n,(label,order) in enumerate([('transferred real controls',3),('new aligned five spatial orders',6),('new independent quarter-phase five orders',6)]):
            state=dict(label=label,accepted=0,steps=[],seeds=[]);doc['branches'].append(state);best=None;ident=np.eye(3).ravel()
            for src,op in enumerate(originals):
                if n==0:
                    loss=merit(oldobs[src])
                    if best is None or loss<best[0]:best=(loss,op,oldobs[src],src,None,None)
                    continue
                # The companion speed can occupy a matrix block in the H72 parent.
                hh0=np.sqrt(op[1][0]**2+np.linalg.norm(op[1][N-72-45:N-72-36])**2/3)
                for ss in cfg['fork_scales']:
                    h=ss*hh0;pp=[np.zeros(N) for _ in range(8)]
                    if n==1:pp[1][0]=h
                    else:pp[1][N-117:N-108]=h*ident
                    for m in range(2,6):
                        idx=N-72+9*(4*(n-1)+m-2);pp[m][idx:idx+9]=h**m*ident
                    for carry in cfg['endpoint_carries']:
                        cand=[x.copy() for x in pp];cand[6]+=carry*(value(op,1.)-value(pp,1.))
                        try:oo=check(cand,[0,1])
                        except (ValueError,np.linalg.LinAlgError) as ex:state['seeds'].append([src,ss,carry,repr(ex)]);continue
                        loss=merit(oo);state['seeds'].append([src,ss,carry,loss])
                        if best is None or loss<best[0]:best=(loss,cand,oo,src,ss,carry)
            if best is None:state['status']='no regular finite start';save();continue
            loss,p,o,src,ss,carry=best;p=[x.copy() for x in p]
            state.update(source_branch=src,seed_scale=ss,endpoint_carry=carry,power_controls=p,design=o,loss=loss);save()
            for it in range(cfg['iterations']):
                jm,km=cfg['levels'][it%len(cfg['levels'])];ids=[i for i,(j,k,t) in enumerate(modes) if j<=jm and k<=km]
                ix=np.array([0]+[1+3*i+a for i in ids for a in range(3)]+list(range(N-171,N)))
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
                     lambda:endpoint(Body(model,modes,p,axis,legacy,aligned,companion),C,reg,cfg))
            D=Q(cert['diameter_upper']);tau=np.nextafter(float(D/10),np.inf)
            geo=pay('complete grids of true ordered contact and curvature with whole-initial-diameter upper',
                    lambda:[[physical(c,value(p,t),tau,cfg) for t in cfg['held_loads']] for c in (C,B)])
            tb=pay('full-time Bernstein residual at each held material point',lambda:[
                [polynomial_bound(c,p,l,r) for l,r in zip(cfg['cuts'][:-1],cfg['cuts'][1:])] for c in (C,B)])
            state.update(held=held,endpoint=cert,at_full_upper=geo,whole_time_at_held_material=tb,
                         nonzero_first_pure_phase=bool((n==1 and p[1][0]!=0) or (n==2 and np.linalg.norm(p[1][-117:-108])>0)),
                         status='returned the recovered spatial continuation')
            save();print('NEW_STATIC_TWO_LEGS',label,state['accepted'],held['anchor']['D'],float(D),held['anchor']['material_ratio_to_observed_D'],
                  float(Q(cert['lower_ratio'])),max(x['eta'] for x in held['phases']),max(x['curvature_ratio'] for a in geo for x in a),
                  min(x['ball_gap'] for a in geo for x in a),[[x['relative_peak'] for x in h] for h in C.selected_order_rows],doc['exclusive_science_ns'],flush=True)
        doc.update(status='completed the retained and two first-phase physical branches');save()
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise



def both(model,axis,field,options):
    v,_,_=fit_order(model,axis,[field],options,3)
    w,_,_=fit_order(model,axis,[field,v],options,4)
    return v,w


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','inputs','output'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.inputs,a.output)
