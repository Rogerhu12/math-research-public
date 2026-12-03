"""Source-aligned predictor and fine-equilibrium corrector for loaded q151 finger-contact paths."""
from collections import OrderedDict
import hashlib
import json

import numpy as np
from scipy.optimize import minimize

from contact_F15_30deg_fine_4f20805d import check,raw


class ShellRule:
    """The shell contribution depends on x only. The contact and its gradient are always evaluated at the current controls."""
    def __init__(self,stream,name,keep=16):
        self.stream,self.name,self.keep=stream,name,keep
        self.values=OrderedDict();self.traversals=0;self.hits=0

    def bind_signed(self,x,u,g,details):
        key=raw(x)
        check(g.shape==x.shape and np.isfinite(g).all() and np.isfinite(u),'Invalid signed source shell contribution')
        self.values[key]=(float(u),np.array(g,copy=True),dict(details))

    def __call__(self,x):
        key=raw(x)
        if key in self.values:
            self.hits+=1
            record=self.values.pop(key)
        else:
            self.traversals+=1
            record=self.stream.evaluate(x)
        self.values[key]=record
        if len(self.values)>self.keep:
            self.values.popitem(last=False)
        return record


class LoadedControl:
    def __init__(self,shell,experiment,contact,W,parameters,theta,contract_sha):
        self.shell,self.ex,self.cp,self.W,self.p,self.theta=shell,experiment,contact,W,parameters,theta
        self.soft=parameters.gap=='compliant';self.stiffness=parameters.finger_stiffness if self.soft else None
        check(parameters.gap in ('fixed','compliant') and parameters.end in ('free','sync'),'Unknown loaded fixture')
        self.A=experiment.constraint_rows
        self.row_norms=np.linalg.norm(self.A,axis=1)
        self.rows=self.A/self.row_norms[:,None]
        self.lower_reference=None
        if parameters.end=='sync':
            w,ref=experiment.pose_weights[-1]
            self.lower_reference=float(np.sum(w*(ref[...,0]**2+ref[...,1]**2)))
        check(self.A.shape[1]==W.shape[0] and W.shape[1]==W.shape[0]-len(self.A)
              and max(abs(self.rows@W).ravel())<1.e-7,'Incomplete or different held tangent')
        key=json.dumps(dict(signed_model=contract_sha,theta_radians=float(theta).hex(),W=raw(W),A=raw(self.A),
                  gap=parameters.gap,end=parameters.end,penalty=parameters.penalty,finger_stiffness=self.stiffness),
                  separators=(',',':'),sort_keys=True)
        self.operator_identity=hashlib.sha256(key.encode()).hexdigest()

    def trial(self,x,d,v):
        n=self.W.shape[1]
        return x+self.W@v[:n],d+v[n:] if self.soft else d.copy()

    def read(self,rule,x,d):
        if not self.soft:
            check(np.array_equal(d,np.zeros(2)),'Fixed finger displacement changed')
        u,gs,fields=rule(x)
        ec,gc,gd,mo,stats=self.cp.value(x,self.theta,d,self.p.penalty)
        e_spring=.5*self.stiffness*float(d@d) if self.soft else 0.
        gx=self.W.T@(gs+gc)
        g=np.r_[gx,gd+self.stiffness*d] if self.soft else gx
        C,S=self.shell.natural_observables+self.shell.observables@x
        pose=self.ex.pose_branch(x,self.p.end=='sync')
        lower=0.
        if self.lower_reference is not None:
            lam=np.linalg.lstsq(self.rows.T,gs+gc,rcond=None)[0]/self.row_norms
            lower=float(lam[-1]*self.lower_reference*pose['lower_yaw_correlation']/1000)
        r=dict(fields)
        r.update(source_rule=rule.name,x_sha256=raw(x),d_sha256=raw(d),
              total_potential_J=(u+ec+e_spring)/1000.,contact_J=ec/1000.,finger_J=e_spring/1000.,
              drive_torque_Nm=mo/1000.,upper_drive_torque_Nm=mo/1000.-lower,lower_drive_torque_Nm=lower,finger_N=(-gd).tolist(),finger_travel_mm=d.tolist(),
              finger_area_mm2=[f['active_area_mm2'] for f in stats['fingers']],
              C_over_C0=float(C/self.shell.natural_C),projected_C_mm=float(C),projected_S_mm=float(S),
              amplitude_ratio=float(np.hypot(C,S)/abs(self.shell.natural_C)),
              projected_inf=float(max(abs(g))),projected_l2=float(np.linalg.norm(g)),
              constraint_residual=float(max(abs(self.rows@x))),operator_identity=self.operator_identity,
              **pose)
        return u+ec+e_spring,g,r

    def allowed(self,r):
        return bool(r['proper_pose'] and r['constraint_residual']<1.e-7 and r['projected_inf']<=self.p.gtol)

    def local_matrix(self,predictor,x,d,guard,validated):
        from contact_loaded_tangent_4f20805d import assemble_loaded,validate_loaded
        W=self.W;p=self.p
        hc,cg,active,meta=assemble_loaded(self.cp,x,self.theta,d,p.penalty,W,spring_stiffness=self.stiffness,guard=guard)
        key=meta['active_set_sha256']
        if key not in validated:
            v=validate_loaded(self.cp,x,self.theta,d,p.penalty,W,hc,cg,active,meta,p.hessian_step,
                              spring_stiffness=self.stiffness,guard=guard)
            if not (v['all_probed_HVPs_consistent'] and v['all_probed_active_sets_unchanged']):
                return None,dict(contact_calibrated=False,active_set_sha256=key)
            validated.add(key)
        hs,checks=predictor.stream.tangent(x,W)
        hc[:W.shape[1],:W.shape[1]]+=hs
        return (hc+hc.T)/2,dict(contact_calibrated=True,active_set_sha256=key,
                  direction_shell_tangent_rule=predictor.name,shell_HVP_error=checks)

    def spectrum(self,fine,x,d,guard):
        from time import monotonic
        from contact_loaded_tangent_4f20805d import assemble_loaded,full_loaded_spectrum
        hs,cal=fine.stream.tangent(x,self.W)
        hc,_,_,_=assemble_loaded(self.cp,x,self.theta,d,self.p.penalty,self.W,
                                 spring_stiffness=self.stiffness,guard=guard)
        # Recreate the producer's lowest mode only to share the material geometry pass.
        # The unchanged full-spectrum routine below repeats its own contact/eigen calculation,
        # chooses its own mode and explicitly requests every actual finite-difference point.
        n=self.W.shape[1];full=hc.copy();full[:n,:n]+=hs
        _,V=np.linalg.eigh((full+full.T)/2)
        dx=self.W@V[:n,0];step=self.p.hessian_step
        points=[x]
        for t in (step,step/2):points.extend((x+t*dx,x-t*dx))
        keys=list(dict.fromkeys(raw(v) for v in points))
        xs={raw(v):v for v in points}
        grads={k:np.zeros_like(x) for k in keys}
        start=monotonic()
        from copy import copy
        for i in range(len(fine.stream.schedule)):
            guard();block,ref_area=fine.stream.block(i)
            for k in keys:
                y=block.jets(xs[k]);forms=block.forms_at(y)
                ratio=forms[1]/ref_area
                check(np.isfinite(ratio).all() and ratio.min()>0,'Degenerate shared-pass material field')
                here=copy(block)
                here.jets=lambda _,saved=y:saved
                here.forms_at=lambda _,saved=forms:saved
                energy,g=here.energy_gradient(xs[k])
                check(np.isfinite(energy) and np.isfinite(g).all(),'Nonfinite shared-pass material derivative')
                grads[k]+=g
        ordinary=fine(x)[1];base_error=float(np.linalg.norm(grads[raw(x)]-ordinary))
        check(base_error<=1.e-10+2.e-11*np.linalg.norm(ordinary),
              'Shared material traversal disagrees with the actual saved fine-rule gradient')
        used=set();fallbacks=[]
        def physical(v):
            k=raw(v)
            if k in grads:
                used.add(k)
                return grads[k]
            # A changed numerical eigenvector requires its own actual gradient.
            fallbacks.append(k)
            return fine(v)[1]
        s=full_loaded_spectrum(hs,physical,self.cp,x,self.theta,d,self.p.penalty,self.W,self.p.hessian_step,
                               self.p.gtol,self.ex.pose_branch(x,self.p.end=='sync')['proper_pose'],
                               spring_stiffness=self.stiffness,guard=guard)
        if s['classification']=='inconclusive_active_set_switch_at_probe' and getattr(self,'refine_contact_switch',False):
            from contact_source_switch_bound_4f20805d import refine
            s['same_discrete_field_refinement']=refine(s,self.cp,x,self.theta,d,self.p.penalty,self.W,step,self.p.gtol,guard,full=full)
        s['material_gradient_geometry_sharing']=dict(unique_control_fields=len(keys),
             shared_geometry_traversals=1,matched_requested_fields=len(used),unmatched_requested_fields=fallbacks,
             raw_base_gradient_l2_error=base_error,elapsed_including_full_spectral_check_s=monotonic()-start,
             scope='Each requested x has its own complete nonlinear derivative at all G5x512 points. Only immutable material factors are shared.')
        return s,cal


def relax(control,objective,predictor,x,d,first,save,guard,events):
    """Take preconditioned directions from the mixed rule; accept only on the selected objective and its gradient."""
    if control.allowed(first[2]):
        return x,d,first
    current=first;validated=set();p=control.p
    directions=[predictor]*4+([objective] if objective is not predictor else [])
    skip_mixed=False
    for it,curvature in enumerate(directions):
        if skip_mixed and curvature is predictor: continue
        guard()
        h,report=control.local_matrix(curvature,x,d,guard,validated)
        entry=dict(stage='preconditioned_step',measure=objective.name,index=it,**report)
        events.append(entry)
        if h is None:
            skip_mixed=True;continue
        lam,V=np.linalg.eigh(h)
        floor=max(1.e-7,1.e-8*max(abs(lam)))
        st=-(V@((V.T@current[1])/np.maximum(lam,floor)))
        slope=float(st@current[1])
        if not slope<0 or not np.isfinite(st).all():
            skip_mixed=True;continue
        accepted=False
        for k in range(20):
            alpha=2.**(-k);tx,td=control.trial(x,d,alpha*st)
            try:
                nr=control.read(objective,tx,td)
            except ValueError as exc:
                if str(exc)!='Degenerate or nonfinite fine-rule field':raise
                continue
            if nr[2]['proper_pose'] and nr[2]['constraint_residual']<1.e-7 and nr[0]<=current[0]+1.e-4*alpha*slope:
                x,d,current=tx,td,nr;accepted=True;save(x,d,current[2]);break
        entry.update(accepted=accepted,alpha=alpha,smallest_preconditioner_eigenvalue=float(lam[0]))
        if not accepted:
            skip_mixed=True;continue
        if control.allowed(current[2]):return x,d,current
    for restart in range(p.restarts+1):
        center=x.copy();fingers=d.copy();last={};proper=[x,d,current]
        def fg(v):
            guard();tx,td=control.trial(center,fingers,v)
            value=control.read(objective,tx,td)
            last.update(v=v.copy(),x=tx,d=td,value=value)
            return value[:2]
        def callback(v):
            if 'v' not in last or not np.array_equal(v,last['v']):fg(v)
            row=last['value'][2]
            if row['proper_pose'] and row['constraint_residual']<1.e-7:
                proper[:]=[last['x'].copy(),last['d'].copy(),last['value']];save(*proper[:2],row)
        ans=minimize(fg,np.zeros(len(current[1])),jac=True,method='L-BFGS-B',callback=callback,
              options=dict(maxiter=p.maxiter,maxcor=24,maxls=40,gtol=p.gtol/4,ftol=2.e-15))
        if 'v' not in last or not np.array_equal(ans.x,last['v']):fg(ans.x)
        x,d,current=last['x'],last['d'],last['value']
        events.append(dict(stage='L-BFGS-B',objective=objective.name,iterations=int(ans.nit),message=str(ans.message)))
        if not (current[2]['proper_pose'] and current[2]['constraint_residual']<1.e-7):x,d,current=proper
        save(x,d,current[2])
        if control.allowed(current[2]):break
    return x,d,current


def source_comparison(a,b):
    def fields(obs):
        values={k:obs[k] for k in ('membrane_J','bending_J','shell_J','total_potential_J')}
        e=obs['quadrature_strain_extrema']
        for face in ('middle','exterior','interior'):
            values[face+'_max_abs_strain']=max(abs(e[face+'_min']),abs(e[face+'_max']))
        values['surface_most_compressive_strain']=min(e[k+'_min'] for k in ('exterior','interior'))
        values['surface_most_tensile_strain']=max(e[k+'_max'] for k in ('exterior','interior'))
        return values
    a,b=fields(a),fields(b)
    items={}
    for k,f in b.items():
        delta=abs(a[k]-f)
        items[k]=dict(coarse=a[k],fine=f,absolute_difference=delta,relative_to_fine=delta/abs(f) if f else None)
    return dict(items=items,above_two_percent=[k for k,v in items.items() if v['relative_to_fine'] is not None and v['relative_to_fine']>.02],
                zero_fine_denominator=[k for k,v in items.items() if v['relative_to_fine'] is None])


def candidate(control,predictor,fine,x,d,save,guard,*,initial_fine=None):
    """One candidate's exact fine source check precedes any new predictor relaxation."""
    events=[]
    first=initial_fine if initial_fine is not None else control.read(fine,x,d)
    trace=dict(initial_fine=first[2],predictor_optimized=False,fine_optimized=False,optimizations=events)
    def finish(tx,td,actual):
        mixed=control.read(predictor,tx,td)[2]
        trace['final_fine']=actual
        trace['mixed_same_final_field']=dict(projected_inf=mixed['projected_inf'],projected_l2=mixed['projected_l2'],
               proper_pose=mixed['proper_pose'],stationary=control.allowed(mixed),physics=source_comparison(mixed,actual))
        return tx,td,trace
    if control.allowed(first[2]):
        return finish(x,d,first[2])
    co=control.read(predictor,x,d)
    trace['initial_predictor']=co[2]
    if not control.allowed(co[2]):
        trace['predictor_optimized']=True
        x,d,co=relax(control,predictor,predictor,x,d,co,save,guard,events)
    trace['predictor_candidate']=co[2]
    # A prediction may end before mixed-rule stationarity. It can still be used as a starting point.
    initial_fine=control.read(fine,x,d);trace['blind_fine_after_predictor']=initial_fine[2]
    if not control.allowed(initial_fine[2]):
        trace['fine_optimized']=True
        x,d,initial_fine=relax(control,fine,predictor,x,d,initial_fine,save,guard,events)
    return finish(x,d,initial_fine[2])


def certificate(control,fine,x,d,known,guard):
    """An archived matrix result may be replayed only at the exact same field, control and complete operator."""
    key=(control.operator_identity,raw(x),raw(d))
    if key in known:
        return dict(method='identical signed physical state and operator',previous=known[key])
    spec,cal=control.spectrum(fine,x,d,guard)
    return dict(method='current complete G5x512 material and contact tangent',spectrum=spec,
                shell_HVP_relative=cal,operator_identity=key[0],x_sha256=key[1],d_sha256=key[2])
