"""Restore three observed positions and fit a single bounded control net from cut 68 to the physical polar disk."""
import argparse
import json
import math
import time
import traceback
from fractions import Fraction
from pathlib import Path

import numpy as np

import r938_bound_a_free_Cartesian_control_net_between_two_actual_closed_surface_collars as net
import r938_release_the_whole_Cartesian_bridge_from_the_actual_wide_cut_to_the_extended_positive_disk as direct

cart=direct.cart
old=direct.old


def read_parents(cfg,root,doc):
    previous_cfg=cfg['previous']
    groups,disk=direct.previous(previous_cfg,root,doc)
    oldpin,newpin=previous_cfg['spatial'],cfg['control_parent']
    folder=root/'control_parent';prior=json.loads(old.checked(folder,newpin['summary']).read_bytes())
    if prior['status']!='complete' or prior['state']!=newpin['state'] or prior['final']['files']!=newpin['maps']:
        raise ValueError('Different five-step Cartesian parent')
    old.checked(folder,newpin['state'])
    if prior['selected_seed_definition']!=newpin['seed'] or prior['iterations'][4]['trials'][2]['state']!=newpin['compromise']:
        raise ValueError('Missing measured last-stage compromise or selected trace')
    opt=cfg['design'];model=net.ControlNet(opt)
    if model.a!=previous_cfg['design']['left'] or model.b!=previous_cfg['design']['right']:
        raise ValueError('Different two physical endpoints')
    physical=prior['authenticated_disk_bound']
    if physical['covered_through_arc']<opt['pole_time']-model.b+model.rw or not physical['proves_entire_hard_disk_unclipped']:
        raise ValueError('Bernstein hard disk certificate does not cover the full new open collar')
    Rold=Fraction(previous_cfg['old_D_upper'])/2
    rd=Fraction(physical['upper_radius']);bound=max(Rold,rd,Fraction.from_float(model.R))
    if bound>Fraction.from_float(model.L) or bound>5*Fraction.from_float(model.radius):
        raise ValueError('Centered control hull fails the intended whole radius bound')
    doc['continuous_radius_proof']=dict(left_global=str(Rold),right_disk=str(rd),all_inner_controls=str(Fraction.from_float(model.R)),
        whole_diameter=str(2*bound),required_r=str(Fraction.from_float(model.radius)),disk_covered_through=physical['covered_through_arc'])
    with np.load(old.checked(folder,newpin['seed']),allow_pickle=False) as f:
        decay=int(f['decay']);ks=previous_cfg['design']['trace_mode_cap']
        if f['left']!=model.a or f['right']!=model.b:raise ValueError('Different trace-lift interval')
        # Only the already accepted endpoint polynomial and its saved Fourier coefficients are evaluated.
        lift=cart.Lift.__new__(cart.Lift);lift.a=model.a;lift.b=model.b;lift.width=model.width
        x=net.Polynomial([0.,1.]);lift.h=[10*x**3-15*x**4+6*x**5,model.width*(-4*x**3+7*x**4-3*x**5),
                                        .5*model.width**2*x**(3+decay)*(1-x)**2]
        lift.ks=(np.arange(1,ks+1,2),np.arange(1,ks+1,2),np.arange(0,ks+1,2))
        lift.coeff=[f[f'right_trace_{i}'] for i in range(3)]
        if any(w.shape!=(3,len(k)) for k,w in zip(lift.ks,lift.coeff,strict=True)):
            raise ValueError('Different frozen angular orders')
    oldmodel=cart.DirectField(previous_cfg['design'])
    with np.load(old.checked(folder,newpin['compromise']),allow_pickle=False) as f:c=f['coefficients']
    with np.load(old.checked(folder,newpin['state']),allow_pickle=False) as f:cfinal=f['coefficients']
    fields=[];errors=[]
    for g,member in zip(groups,newpin['maps'],strict=True):
        with np.load(old.checked(folder,member),allow_pickle=False) as f:
            if not np.array_equal(f['t'],g.t) or not np.array_equal(f['material_theta'],g.th):
                raise ValueError('Incorrect original-material registered layout')
            final=np.stack([f[k] for k in cart.FIELDS])
        seed=g.base(lift);Q=g.moved(seed,oldmodel,cfinal)
        errors.append(float(np.max(abs(Q-final))))
        fields.append(g.moved(seed,oldmodel,c))
    if max(errors)>8e-10:raise ValueError('Saved Cartesian final not reproduced by its defining inputs')
    check=direct.assess(groups,[g.base(lift) for g in groups],oldmodel,c,disk,previous_cfg)
    orig=prior['iterations'][4]['trials'][2]['metrics']
    if max(abs(check[k][0]-orig[k][0]) for k in ('k','phase','common','flow','D_sample_lower'))>1e-8:
        raise ValueError('Alternative paid physical state not reproduced')
    doc['previous_final_six_jet_replay_errors']=errors;doc['paid_compromise']=orig
    return groups,disk,model,fields


def seed_data(groups,fields,disk,model,opt):
    rim=net.Rim(groups,model.a,opt['seed_endpoint_modes'])
    ti=[];an=[];oldp=[];comp=[]
    knots=model.a+model.width*np.unique(np.r_[opt['radial_breaks'],np.linspace(0,1,opt['seed_rings'])])
    samples=sorted((float(t),i,j) for i,g in enumerate(groups) for j,t in enumerate(g.t) if model.a<=t<=model.b)
    time=np.array([x[0] for x in samples])
    for t in np.unique(time[[int(np.argmin(abs(time-v))) for v in knots]]):
        _,i,j=max((s for s in samples if t==s[0]),key=lambda s:len(groups[s[1]].u))
        g=groups[i];m=min(len(g.u),opt['seed_angles'])
        a=np.arange(m)*len(g.u)//m
        ti.extend([t]*m);an.extend(g.th[j,a]);oldp.extend(g.P[0,j,a]);comp.extend(fields[i][0,j,a])
    t=np.array(ti);u=np.array(an)
    au=np.arange(opt['seed_angles'])*2*np.pi/opt['seed_angles']
    lj=rim.get(au);rj=np.stack(disk.eval(np.array([model.b]),au,opt['pole_time'],1.))[[0,1,3],0].transpose(1,0,2)
    edge=(np.repeat([model.a,model.b],len(au)),np.tile(au,2),np.concatenate([lj,rj]))
    return t,u,np.array(oldp),np.array(comp),net.cubic_meridians(t,u,model,rim,disk,opt['pole_time']),edge


def merit(v,r):
    return (math.log(max(1.,r*v['k'][0]))+math.log1p(v['phase'][0])+
            .6*math.log1p(2*v['common'][0])+math.log1p(max(0.,.025-v['flow'][0])/.13))


def score(groups,base,model,c,disk,cfg,file=None):
    v=direct.assess(groups,base,model,c,disk,cfg,file)
    v['joint_score']=merit(v,model.radius)
    if v['clipped_position_sites'] or v['raw_radius_max']>model.L+1e-11:
        raise ValueError('Continuous control-hull definition modified an observed position')
    return v


def interest(v,a,b):
    focus={}
    for key in ('k','phase','common','flow'):
        p=v[key][1]
        if p is None or (isinstance(p,list) and isinstance(p[0],str)):continue
        if key=='common':t=p;u=[]
        elif key=='phase':t=p[0];u=p[1:]
        else:_,t,x,_=p;u=[x]
        if a<t<b:focus.setdefault(t,[]).extend(u)
    return focus


def improve(groups,base,model,c,disk,cfg,out,doc,save):
    opt=cfg['design'];v=score(groups,base,model,c,disk,cfg);tried={}
    for step,name in enumerate(opt['stages']):
        if name in tried and np.array_equal(c,tried[name]):
            doc.setdefault('skipped_same_anchor',[]).append([step,name]);save();continue
        tried[name]=c.copy()
        B,t,u,station,des=direct.work(groups,base,model,opt,interest(v,model.a,model.b))
        raw=B+direct.linear_position(des,c,model)
        de,info=cart.compute_step(raw,model,c,station,t,u,des,opt,name)
        change=direct.linear_position(des,de,model)
        sizes=np.linalg.norm(change,axis=-1).max(axis=1)
        alpha=min(1.,opt['max_step_position']/max(sizes[0],1e-14),opt['max_step_tangent']/max(max(sizes[1:3]),1e-14))
        # A control projection is performed once per proposed coefficient point, outside all surface derivatives.
        anchor=old.record(out/f'control-plan-{step}.npz',controls=c,direction=de,alpha=alpha,
            work_t=t,work_angle=u,shared_speed=info.pop('direction_speed_fractions'),p=info.pop('current_ps'),ell=info.pop('current_ls'))
        raw_rows=cart.shape_rows(raw,model);eig=cart.shape(raw)[3];simple=abs(eig[:,1]-eig[:,0])>1e-5
        checks=[]
        for h in (2e-6,1e-6):
            plus=cart.shape_rows(raw+h*alpha*change,model);minus=cart.shape_rows(raw-h*alpha*change,model)
            err=[]
            for (gr,_,kind),(_,zp,_),(_,zm,_) in zip(raw_rows,plus,minus,strict=True):
                p=cart.coefficient_rows(des,gr)@(alpha*de)
                use=simple&(np.minimum(abs(zp),abs(zm))>1e-4) if kind=='curvature' else np.ones(len(t),bool)
                err.append(float(np.max(abs((zp[use]-zm[use])/(2*h)-p[use])/(1+abs(p[use])))) if use.any() else None)
            checks.append([h,err])
        ns=dict(stage=name,tag=step,linear=info,world_six_change=sizes.tolist(),directional_checks=checks,plan=anchor,
                baseline=v,accepted=None,trials=[])
        doc['steps'].append(ns);save();pool=[]
        for j,frac in enumerate(opt['fractions']):
            z,proj=model.project(c+frac*alpha*de)
            state=old.record(out/f'control-trial-{step}-{j}.npz',controls=z)
            rec=dict(fraction=frac,state=state,projected_controls=proj,ball=model.certify(z))
            ns['trials'].append(rec);save()
            try:vv=score(groups,base,model,z,disk,cfg)
            except (np.linalg.LinAlgError,ValueError) as err:rec['failed']=repr(err);save();continue
            rec['metrics']=vv
            if vv['joint_score']<v['joint_score']-2.e-7:pool.append((vv['joint_score'],j,z,vv))
            save()
        if pool:
            _,ns['accepted'],c,v=min(pool,key=lambda p:p[0]);doc['accepted']+=1
        doc['last_completed']=step;save()
    return c


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());opt=cfg['design'];out=a.out;out.mkdir(parents=True,exist_ok=True)
    begin=time.perf_counter_ns();doc=dict(status='entered',old_fits=0,old_PDE=0,old_disk_ODE=0,steps=[],seeds=[],accepted=0)
    def save():
        doc['science_ns']=time.perf_counter_ns()-begin
        f=out/'summary.tmp';f.write_text(json.dumps(doc,default=old.serial,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        groups,disk,model,fields=read_parents(cfg,a.input,doc)
        base=[model.boundary(g,disk,opt['pole_time']) for g in groups]
        t,u,oldp,comp,herm,edge=seed_data(groups,fields,disk,model,opt)
        guide_weight=model.weights(t)[2][0][:,None]
        best=None
        for h,alt in opt['guides']:
            if min(h,alt,1.-h-alt)<-1e-14:raise ValueError('Invalid seed weights')
            target=herm+guide_weight*(alt*(comp-herm)+(1.-h-alt)*(oldp-herm))
            c,info=net.fit_seed(model,t,u,target,opt,edge)
            rec=dict(guide=[h,alt],fit=info,state=old.record(out/f'control-seed-{len(doc["seeds"])}.npz',controls=c))
            doc['seeds'].append(rec);save()
            try:v=score(groups,base,model,c,disk,cfg)
            except (np.linalg.LinAlgError,ValueError) as err:rec['failed']=repr(err);save();continue
            rec['metrics']=v
            if best is None or v['joint_score']<best[0]:best=(v['joint_score'],len(doc['seeds'])-1,c)
            save()
        if best is None:raise ValueError('No regular measured control seed')
        _,doc['selected_seed'],c=best
        c=improve(groups,base,model,c,disk,cfg,out,doc,save)
        doc['state']=old.record(out/'bounded-control-net-of-the-complete-material-sphere.npz',controls=c,
            radial_knots=model.knots,angular_quarter=model.m,left=model.a,right=model.b,collars=[model.lw,model.rw],
            ball=model.R,reach=model.radius)
        doc['final_control_certificate']=model.certify(c);save()
        doc['final']=score(groups,base,model,c,disk,cfg,out)
        doc['scope']='Convex coefficients and exact dyadics bound the continuous spatial radius. The whole metric, principal curvatures and .23 normal support are sampled. True prefix reach is separately certified only to .3005.'
        doc['status']='complete';save()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
