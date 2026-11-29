#!/usr/bin/env python3
"""Projected physical ArcPorts/R349 bridge search with a single frozen metric."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace
import tempfile

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.linalg import LinAlgError

HERE=Path(__file__).resolve().parent
PAYLOAD='eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36'
MANIFEST='385d5799a024f1212e6096d2be7e3835839de1c1f000c78429658749e07e6ccc'
D=(1.84,1.015,-.055,.73)
DYNAMIC=((12,10),(24,14))
FROZEN=((48,22),(96,30))


def module(stem):
    p=HERE/(stem+'.py')
    spec=importlib.util.spec_from_file_location(stem,p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


arc=module('3f95_short_arc_r349')
dynamic=module('3f95_short_dynamic_metric')
geo=module('3f95_short_geometry_projection')
design=arc.design
band=design.band
phase_one_guard=module('3f95_short_arc_phase_one_guard')
mid=(np.arange(181)+.5)*np.pi/(3*181)
OPTIONS=SimpleNamespace(peak_weight=5.,support=-1e4,sw=0.,kw=.17,kappa=8.08)


def canonical(data):
    return json.dumps(data,sort_keys=True,allow_nan=False,separators=(',',':')).encode()


def identity(data):
    return hashlib.sha256(canonical(data)).hexdigest()


def emit(stage,**kw):
    print(json.dumps(dict(stage=stage,**kw),allow_nan=False,separators=(',',':')),flush=True)


def common_grid(port):
    # One literal angular/radial observer for every variable and frozen level.
    knots=np.arange(97)/96
    h=.0001/D[3]
    t=np.unique(np.clip(np.r_[0.,1.,(np.arange(169)+.313)/169,knots,knots-2e-5,knots+2e-5,
                              .5*h,h,1-h,1-.5*h],0.,1.))
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(211)+.379)*np.pi/(3*211),port.u0,port.u0+port.w,port.u0+port.w/2])
    return t,u


def grid_sha(t,u):
    return identity({'t':design.arrsha(t),'u':design.arrsha(u)})


def metric_id(port,space,x,mode):
    # Actual coefficients, donor, geometry, representation and mean rule all enter.
    return identity(dict(mode=mode,physical=D,space=space,coeff=design.arrsha(x),
                         donor=port.payload_sha,manifest=port.manifest_sha,
                         arc_source=arc.hashfile(HERE/'3f95_short_arc_r349.py'),
                         design_source=arc.hashfile(HERE/'3f95_short_long_r262_design.py'),
                         midpoint_angles=design.arrsha(mid),endpoint_anchor_width=.0001 if mode=='frozen' else 0.))


def violation(obs):
    L=geo.LIMITS
    return max(0.,obs['norm']/L['norm']-1,obs['mixed']/L['mixed']-1,
               (L['support']-obs['support'])/L['support'],obs['k']/L['curvature']-1,
               (L['area']-obs['area'])/L['area'])


def compact(obs):
    keys=('gram','norm','mixed','support','k','area')
    return {k:obs[k] for k in keys}


def finite_diagnostic(value):
    """Keep failed QP telemetry expressible in strict JSON without changing physical values."""
    if isinstance(value,dict):return {k:finite_diagnostic(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):return [finite_diagnostic(v) for v in value]
    if isinstance(value,(float,np.floating)) and not np.isfinite(value):
        return 'undefined' if np.isnan(value) else 'positive infinity' if value>0 else 'negative infinity'
    return value


def support_screen(obs):
    """Sampled support history relative to both design guides and the reach radius."""
    w=min(o['support'] for o in obs)
    return dict(minimum_W=w,selected_solver_floor=geo.LIMITS['support'],
                meets_original_solver_floor=bool(w>=.14),sampled_headroom_over_radius=w-.113)


def buffered(prepared):
    # Second-order correction if the exact linear halfspaces repeatedly give
    # a nonlinear wall violation. Nonlinear acceptance always uses geo.LIMITS.
    spare=dict(norm=.00003,mixed=.00005,negative_support=.00007,
               negative_area=.0001,abs_k0=.004,abs_k1=.004)
    result=[]
    for model,rows in prepared:
        adjusted=[]
        for key,val,limit,cov in rows:
            # Endpoint two-jets are immutable in the quintic tangent space.
            ends=np.r_[np.flatnonzero(model.t==0),np.flatnonzero(model.t==1)]
            end_spare=(limit-np.max(val[ends])) if len(ends) else np.inf
            budget=min(spare[key],max(0.,.45*end_spare))
            adjusted.append((key,val,limit-budget,cov))
        result.append((model,adjusted))
    return result


def restoration_halfspaces(prepared,weight=1.):
    """Give currently violated physical limits an interior linear target.

    Every genuine trial still uses the original limits. Positive slack is
    limited by the immutable endpoint jets; no mathematical tolerance changes.
    """
    base=dict(norm=.0003,mixed=.00045,negative_support=.0018,
              negative_area=.0015,abs_k0=.055,abs_k1=.055)
    worst={};endroom={}
    for model,rows in prepared:
        ends=np.flatnonzero((model.t==0)|(model.t==1))
        for name,v,limit,cov in rows:
            worst[name]=max(worst.get(name,-np.inf),float(np.max(v))-limit)
            margin=limit-np.max(v[ends]) if len(ends) else np.inf
            endroom[name]=min(endroom.get(name,np.inf),float(margin))
    result=[]
    for model,rows in prepared:
        changed=[]
        for name,v,limit,cov in rows:
            floor=base[name]
            # Also keep a smaller buffer on nearly tight other quantities.
            gap=worst[name]
            desired=max(floor,.3*gap) if gap>0 else (.25*floor if gap>-.5*floor else 0.)
            reserve=weight*min(desired,max(0.,.45*endroom[name]))
            changed.append((name,v,limit-reserve,cov))
        result.append((model,changed))
    return result


class Stage:
    def __init__(self,ports,cap,space,work,common_xy,frozen):
        self.ports,self.cap,self.space,self.work=ports,cap,space,work
        self.frozen=frozen
        sp,mo=space
        t=np.unique(np.r_[0.,1.,(np.arange(3*sp+3)+.5)/(3*sp+3),np.arange(sp+1)/sp])
        u=mid if frozen is None else np.unique(np.r_[0.,np.pi/3,
            (np.arange(max(65,3*mo+5))+.271)*np.pi/(3*max(65,3*mo+5)),
            ports.u0,ports.u0+ports.w])
        self.train=design.Field(ports,D,t,u,*space)
        tc,uc=common_xy
        self.common=design.Field(ports,D,tc,uc,*space)
        self.common_mean=None
        if frozen is None:
            self.common_mean=design.Field(ports,D,tc,mid,*space)
        else:
            self.fixed=(design.target_frozen(ports,D,t,*frozen),design.target_frozen(ports,D,tc,*frozen))
        self.train_grid=grid_sha(t,u)
        self.common_grid=grid_sha(tc,uc)
        self.work.mkdir()
        self.records=self.work/'steps.jsonl'

    def target(self,x,common):
        if self.frozen is not None:
            return self.fixed[int(common)]
        return design.mean_metric(self.common_mean if common else self.train,x)

    def record(self,step,x,gt,gc,obs,branch,diag):
        coef=design.arrsha(x)
        target=metric_id(self.ports,self.space,x,'variable') if self.frozen is None else metric_id(
            self.ports,*self.frozen,'frozen')
        stored=design.save_field(self.work,'step-%03d'%step,x=x,physical=D,space=self.space,
                                 coeff_sha=coef,target_sha=target,donor_sha=self.ports.payload_sha)
        feasible=all(geo.sample_feasible(o) for o in obs)
        item=dict(space=self.space,step=step,branch=branch,feasible=feasible,field_sha=stored['sha'],
                  coefficient_sha=coef,target_sha=target,training_target_sha=design.arrsha(gt),
                  common_target_sha=design.arrsha(gc),training=compact(obs[0]),common=compact(obs[1]),
                  training_grid=self.train_grid,common_grid=self.common_grid,projection=diag,support_screen=support_screen(obs))
        with self.records.open('ab') as out:
            out.write(canonical(item)+b'\n')
        emit('accepted_field' if step else 'stage_input',**item)
        return item

    def run(self,x,steps,top):
        train,common=self.train,self.common
        gt,gc=self.target(x,False),self.target(x,True)
        obs=(design.observe(train,x,gt,self.cap),design.observe(common,x,gc,self.cap))
        item=self.record(0,x,gt,gc,obs,'input',{})
        input_peak=max(o['gram'] for o in obs)
        best=(input_peak,x.copy(),item) if item['feasible'] else None
        deferred_anchor=None
        recovery_limit=int(os.environ.get('ASTRA_PHASE_I_MAX_STEPS','120'))
        if recovery_limit<1:raise ValueError('Phase-I restoration needs a positive accepted-step budget')
        recovery_steps=0
        nearest=(max(map(violation,obs)),x.copy(),item)
        def failed_recovery(reason,endpoint=None):
            gap,closest,record=nearest
            at=phase_one_guard.worst_field(band,geo,(train,common),closest)
            receipt=dict(reason=reason,space=self.space,accepted_restorations=recovery_steps,
                         restoration_budget=recovery_limit,best_actual_violation=float(gap),
                         closest_field=record['field_sha'],closest_coefficients=record['coefficient_sha'],
                         closest_step=record['step'],worst_criterion=at,
                         true_training=record['training'],true_common=record['common'])
            if endpoint is not None:receipt['immutable_port']=endpoint
            with (self.work/'recovery-witness.json').open('xb') as f:f.write(canonical(receipt)+b'\n')
            emit('actual_phase_one_unresolved',**receipt)
            raise ArithmeticError('No genuinely feasible observed field on both grids: '+reason+' '+str(self.space))
        if best is None:
            end_failure=phase_one_guard.immutable(self,D,band,geo)
            if end_failure is not None:failed_recovery('actual immutable endpoint failed a sampled physical gate',end_failure)
            # The current source at x=0 has exactly the same genuine two
            # port jets. A changing sigma can make the previous shape's
            # correction infeasible even when this raw field is well inside.
            candidates=[];anchor=None
            if np.any(x):
                for factor in (0.,.125,.25,.5,.75,.875):
                    y=factor*x
                    tr,co=self.target(y,False),self.target(y,True)
                    trial=(design.observe(train,y,tr,self.cap),design.observe(common,y,co,self.cap))
                    feasible=all(geo.sample_feasible(o) for o in trial)
                    finite=all(np.isfinite(list(compact(o).values())).all() for o in trial)
                    if not finite:
                        candidates.append(dict(factor=factor,feasible=False,nonfinite=True))
                        continue
                    peak=max(o['gram'] for o in trial)
                    candidates.append(dict(factor=factor,feasible=feasible,gram=peak,
                                           relative_violation=max(map(violation,trial))))
                    if feasible and (anchor is None or peak<anchor[0]):
                        anchor=(peak,factor,y,tr,co,trial)
            if candidates:emit('genuine_source_restoration_tests',space=self.space,trials=candidates)
            if anchor is not None and anchor[0]<=input_peak:
                peak,factor,x,gt,gc,obs=anchor
                item=self.record(1,x,gt,gc,obs,'true_source_anchor_restoration',
                                 dict(source_fraction=factor,unchanged_physical_ports=True))
                nearest=(0.,x.copy(),item);best=(peak,x.copy(),item)
                recovery_steps=1
            elif anchor is not None:
                deferred_anchor=anchor
                emit('actual_source_anchor_deferred',input_peak=input_peak,anchor_peak=anchor[0],
                     source_fraction=anchor[1],reason='first restore the near-metric field locally')
        mu=.002
        accepted=recovery_steps
        failures=[]
        it=recovery_steps
        descent_steps=0
        fallback_reason=None
        while descent_steps<steps:
            if best is None and (recovery_steps>=recovery_limit or fallback_reason is not None):
                if deferred_anchor is None:
                    failed_recovery(fallback_reason or 'actual interior restoration budget exhausted')
                it+=1;accepted+=1;recovery_steps+=1
                peak,factor,x,gt,gc,obs=deferred_anchor
                item=self.record(it,x,gt,gc,obs,'deferred_true_source_fallback',
                                 dict(source_fraction=factor,reason=fallback_reason or 'local budget exhausted',
                                      input_peak=input_peak,fallback_peak=peak))
                nearest=(0.,x.copy(),item);best=(peak,x.copy(),item)
                deferred_anchor=None;fallback_reason=None;mu=.002
                continue
            it+=1
            if it==steps+1:
                emit('same_target_recovery_continues',space=self.space,accepted=accepted,
                     feasible_descent_steps=descent_steps,requested_descent_steps=steps,
                     target_sha=item['target_sha'])
            if self.frozen is None:
                H,grad,w=dynamic.normal_system(band,train,x,gt,OPTIONS)
            else:
                H,grad,w=band.normal_system(train,x,gt,OPTIONS)
            loss=band.objective(train,x,gt,w,OPTIONS)[0]
            sc=1/np.sqrt(np.maximum(H[0],1e-10))
            for j in range(len(H)):
                H[j,:len(x)-j]*=sc[j:]*sc[:len(x)-j]
            diag=H[0].copy()
            physical=geo.prepare(band,[train,common],x)
            restored=not all(geo.sample_feasible(o) for o in obs)
            oldv=max(map(violation,obs))
            got=False
            wall=False
            attempts=[]
            for attempt in range(7):
                if not np.isfinite(mu):
                    attempts.append(dict(reason='nonfinite damping exhausted restoration',mu=finite_diagnostic(mu)))
                    break
                H[0]=diag+mu
                pay_buffer=wall and attempt>=2
                if restored:
                    weight=(1.,.65,.35,.15,.05,.015,0.)[attempt]
                    constraints=restoration_halfspaces(physical,weight)
                    # Phase I minimizes the damped step's norm against true
                    # geometric targets. The Gram gradient returns on feasibility.
                    current_gradient=np.zeros_like(grad)
                else:
                    weight=0.
                    constraints=buffered(physical) if pay_buffer else physical
                    current_gradient=grad
                try:
                    dx,report=geo.project(H,sc,current_gradient,constraints,top=top,tol=1e-7)
                except (LinAlgError,ArithmeticError,ValueError) as error:
                    attempts.append(dict(mu=mu,error=str(error)))
                    mu*=5
                    continue
                info=dict(mu=mu,buffered=pay_buffer,phase_one=restored,
                          recovery_interior_weight=weight,**report)
                attempts.append(info)
                info['direction_status']='dual_converged' if report['optimized'] else 'approximate_dual'
                if not np.isfinite(dx).all():
                    mu*=4
                    continue
                for factor in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                    y=x+factor*dx
                    gy=self.target(y,False)
                    yl=band.objective(train,y,gy,w,OPTIONS)[0]
                    if not restored and (not np.isfinite(yl) or yl>=loss):
                        continue
                    at=design.observe(train,y,gy,self.cap)
                    if not restored and not geo.sample_feasible(at):
                        wall=True
                        continue
                    gyc=self.target(y,True)
                    ac=design.observe(common,y,gyc,self.cap)
                    proposal=(at,ac)
                    if not all(np.isfinite(list(compact(o).values())).all() for o in proposal):
                        continue
                    feasible=all(geo.sample_feasible(o) for o in proposal)
                    if not feasible:
                        wall=True
                    if restored:
                        if not np.isfinite(yl) or (not feasible and max(map(violation,proposal))>=oldv*(.8 if attempt<3 else .99999)):
                            continue
                    elif not feasible:
                        continue
                    x,gt,gc,obs=y,gy,gyc,proposal
                    detail=finite_diagnostic(dict(**info,factor=factor,old_loss=float(loss),new_loss=float(yl)))
                    branch='restore' if restored else 'feasible_descent'
                    item=self.record(it,x,gt,gc,obs,branch,detail)
                    if restored:
                        recovery_steps+=1
                        new_gap=max(map(violation,obs))
                        if new_gap<nearest[0]:nearest=(new_gap,x.copy(),item)
                    union_peak=max(at['gram'],ac['gram'])
                    if feasible and (best is None or union_peak<best[0]):
                        best=(union_peak,x.copy(),item)
                    accepted+=1
                    if not restored:
                        descent_steps+=1
                    mu=max(1e-9,mu*(.7 if factor<.25 else .45))
                    got=True
                    break
                if got:
                    break
                mu*=5
            if not got:
                failures=attempts
                emit('stage_stalled',space=self.space,iteration=it,attempts=finite_diagnostic(attempts))
                if best is None and deferred_anchor is not None:
                    fallback_reason='local feasibility correction stalled'
                    continue
                break
        if best is None:
            failed_recovery('genuine restoration stalled')
        emit('stage_selected',space=self.space,accepted=accepted,feasible_descent_steps=descent_steps,
             requested_feasible_descent_steps=steps,
             selected=best[2],steps_sha=arc.hashfile(self.records),stalled=bool(failures))
        return best[1],best[2]


def seam(ports,space,x,angles):
    field=design.Field(ports,D,np.array([0.,1.]),angles,*space)
    import copy
    raw=copy.copy(ports.raw)
    raw.scale,raw.height=D[1],D[2]
    direct=raw.point(D[0],angles)
    left=ports.left(angles)
    a=[];b=[]
    for key,j,rv in zip(arc.api.KEYS,field.jets(x,arc.api.KEYS),direct):
        v=j.reshape(2,len(angles),3)
        a.append(float(np.linalg.norm(v[0]-left[key[0],key[1]],axis=-1).max()))
        b.append(float(np.linalg.norm(v[1]-rv,axis=-1).max()))
    if max(a+b)>2e-9:
        raise ArithmeticError(('Physical endpoint mismatch',a,b))
    return {'left':a,'right':b}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--manifest',type=Path,required=True)
    p.add_argument('--work',type=Path,required=True)
    p.add_argument('--data',type=Path)
    p.add_argument('--dynamic-steps',type=int,default=80)
    p.add_argument('--frozen-steps',type=int,default=60)
    p.add_argument('--top',type=int,default=3)
    a=p.parse_args()
    if min(a.dynamic_steps,a.frozen_steps,a.top)<1:
        p.error('Positive stage step counts and active quota are required')
    emit('python_fixtures',moving_Gram=dynamic.self_test(),physical_projection=geo.self_test())
    a.work.mkdir(parents=True,exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix='projected-arc-r349-',dir=a.work))
    data=a.data or out/'m12-prefix-data.npz.gz'
    if a.data is None:
        recover=module('2ecf-r262-four-field-reconstruction')
        recover.fetch_blob(recover.PREFIX_BLOB,3112330,recover.PREFIX_SHA,data)
    ports=arc.ArcPorts(a.manifest,data)
    if (ports.manifest_sha,ports.payload_sha)!=(MANIFEST,PAYLOAD):
        raise ValueError(('Expected the frozen physical fine donor',ports.manifest_sha,ports.payload_sha))
    cap=design.cap_bounds(design.retained(ports,[D[0]])[D[0]],D)
    if not cap['complete_retained_proof'] or not cap['cap_norm_gate']:
        raise ValueError('The selected original full R349 cap is required')
    common=common_grid(ports)
    emit('physical_input',physical=D,donor_manifest=MANIFEST,donor_payload=PAYLOAD,
         original_prefix=arc.hashfile(data),retained=cap,bridge_trial_limits=geo.LIMITS,
         common_observer=[len(q) for q in common],common_grid_sha=grid_sha(*common),
         driver=arc.hashfile(Path(__file__)),projection=arc.hashfile(HERE/'3f95_short_geometry_projection.py'),
         dynamic=arc.hashfile(HERE/'3f95_short_dynamic_metric.py'))
    x=None
    rows=[]
    previous=None
    frozen=None
    for phase,spaces,steps in [('variable',DYNAMIC,a.dynamic_steps),('frozen',FROZEN,a.frozen_steps)]:
        for space in spaces:
            if x is None:
                x=np.zeros((space[0]-1)*(3*space[1]+2))
            else:
                x=design.transfer(x,previous,space)
            stage=Stage(ports,cap,space,out/(phase+'-'+str(space[0])),common,frozen)
            x,row=stage.run(x,steps,a.top)
            actual=seam(ports,space,x,common[1])
            emit('physical_two_jets',phase=phase,space=space,field_sha=row['field_sha'],seam=actual)
            rows.append(row)
            previous=space
            del stage
        if phase=='variable':
            frozen=(previous,x.copy())
            tgt=metric_id(ports,*frozen,'frozen')
            g=design.target_frozen(ports,D,common[0],*frozen)
            packet=design.save_field(out,'frozen-target',x=frozen[1],space=previous,physical=D,
                    donor_payload=PAYLOAD,donor_manifest=MANIFEST,target_sha=tgt,
                    t=common[0],g=g,midpoint_angles=181,anchor_width=.0001)
            emit('freeze_once',target_sha=tgt,target_file_sha=packet['sha'],common_target_sha=design.arrsha(g),
                 source_field=rows[-1]['field_sha'],mean_angular_count=len(mid),anchor_width=.0001)
    if rows[2]['target_sha']!=rows[3]['target_sha'] or rows[2]['common_target_sha']!=rows[3]['common_target_sha']:
        raise ArithmeticError('Frozen target or common observer changed at the last level')
    emit('finished',target=rows[-1]['target_sha'],selected=rows,
         physical_scope='Numerical bridge with exact structural endpoint jets and the complete R349 receiving caps; continuous bridge Gram, curvature and global reach remain to certify.')


if __name__=='__main__':
    main()
