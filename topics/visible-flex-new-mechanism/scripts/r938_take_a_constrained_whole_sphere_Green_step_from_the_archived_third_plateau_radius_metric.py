"""A new whole-sphere shape step from the genuinely saved third feasible Green field.

The outer material metric, donor poses and both donor shapes are fixed. All
forty-eight changed coordinates modify only the scalar radius on the bridge.
Every trial has new data. The archived baseline is checked by a matrix-vector
product and is never resolved.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

import r938_measure_the_global_Green_uniformization_of_four_frozen_plateau_radius_metrics as green
import r938_differentiate_a_saved_whole_Green_field_in_clamped_radius_directions as linear

base=green.base


def geometry(mat,x,u):
    return base.Chart(mat.D,x,u,mat.cfg).review(mat.z)


def geometry_rows(mat,ids,x,u):
    r=1-(mat.tl+mat.L*x)/mat.total
    f=base.Chart(mat.D,x,u,mat.cfg).fields(mat.z)
    w,wt,wu,wtt,wtu,wuu=[linear.variation(mat,r,u,ids,i,j) for i,j in green.base_orders]
    p,v=f['p'][...,None],f['v'][...,None]
    root=np.sqrt(f['s2']);rr=mat.cfg['rho']
    ds=(w-f['wt'][...,None]*wt-f['wu'][...,None]*wu/p**2)/root[...,None]
    aa=-wtt;bb=-(wtu-v*wu/p)/p;cc=-wuu/p**2-v*wt/p
    shape=np.empty(f['w'].shape+(2,2));shape[:,:,0,0]=f['a11'];shape[:,:,1,1]=f['a22']
    shape[:,:,0,1]=shape[:,:,1,0]=f['a12']
    eigen,vectors=np.linalg.eigh(shape)
    rows=[-ds,2*w]
    bounds=[root-mat.cfg['minimum_support'],mat.cfg['origin_radius']**2-2*f['w']]
    for j,sg in ((0,-1.),(1,1.)):
        a=vectors[:,:,0,j,None];b=vectors[:,:,1,j,None]
        dlam=a*a*aa+2*a*b*bb+b*b*cc
        rows.append(sg*rr*dlam-ds);bounds.append(root-sg*rr*eigen[:,:,j])
    # Eigenspace subgradients are finite search cuts. All nonlinear trials
    # subsequently use both actual eigenvalues over a separate angular grid.
    norm=np.maximum(1,np.maximum.reduce([abs(aa).max(axis=(0,1)),abs(bb).max(axis=(0,1)),abs(cc).max(axis=(0,1))]))
    return list(zip(rows,bounds,strict=True)),1/norm


def design_step(mat,rad,reg,qr,qu,q0,full_cfg,report,checkpoint):
    op=linear.FixedGreen(mat,rad,reg);n=mat.cfg['radial_modes']*mat.cfg['cosine_modes']
    ids=np.arange(n);allj=[];allh=[]
    for block in np.array_split(ids,6):
        qq,dq,dH=op.factor_response(qr,qu,block)
        allj.append(dq);allh.append(dH)
    Q=np.concatenate(allj,axis=-1);H=np.concatenate(allh,axis=-1)
    base_error=np.max(abs(qq-q0))
    report.update(new_forced_systems=n,recovered_linear_relative_residual=op.saved_residual,
                  old_field_and_q_difference=base_error)
    checkpoint(J=Q,green_response=H,controls=mat.z,radius_nodes=rad,read_r=qr,read_u=qu,
               reference_q=qq,archived_q=q0,reference_linear_residual=op.saved_residual)
    if base_error>3e-9:raise ValueError('stored complete q inconsistent with original controls')
    xx=np.linspace(0,1,full_cfg['geometry_search_rings'])
    uu=(np.arange(full_cfg['geometry_search_angles'])+.17)*np.pi/full_cfg['geometry_search_angles']
    constraints,scale=geometry_rows(mat,ids,xx,uu)
    # Thin the least active inequalities within each radial strip, leaving
    # important axial and radial extremes present. The updated LP is separated
    # against ALL original geometry and q rows before any trial is run.
    V=Q.reshape(-1,n)*scale
    f=qq.ravel();gg=np.vstack([a.reshape(-1,n) for a,_ in constraints])*scale
    bb=np.concatenate([b.ravel() for _,b in constraints])
    if min(bb)<-1e-7:raise ValueError('baseline geometry failed at search nodes')
    geom_use=np.unique(np.argsort(bb,kind='stable')[:full_cfg['seed_rows']])
    mr=full_cfg['seed_rows']
    quse=np.unique(np.r_[np.arange(0,len(f),max(1,len(f)//mr)),np.argsort(-abs(f),kind='stable')[:mr]])
    trust=full_cfg['trust'];history=[]
    for it in range(full_cfg['max_separations']):
        qv=V[quse];v=np.vstack([qv,-qv,gg[geom_use]])
        rhs=np.r_[-f[quse],f[quse],bb[geom_use]]
        # Unit weight for sup(log scale), weak tie-break for weighted RMS.
        A=np.column_stack([v,np.r_[-np.ones(2*len(quse)),np.zeros(len(geom_use))]])
        weight=np.broadcast_to(mat.material(qr,qu)['p'],qq.shape) * np.gradient(qr)[:,None]
        weight=weight.ravel()/weight.sum()
        grad=(weight*f)@V/max(1e-6,np.sqrt(np.sum(weight*f*f)))
        lp=linprog(np.r_[.10*grad,1.],A_ub=A,b_ub=rhs,bounds=[(-trust,trust)]*n+[(0,None)],method='highs')
        if not lp.success:raise ArithmeticError('restricted shape LP: '+str(lp.message))
        y=lp.x[:-1];tt=lp.x[-1];qrerr=abs(f+V@y)-tt;gv=gg@y-bb
        history.append(dict(iteration=it,objective=lp.fun,predicted_full_sup=np.max(abs(f+V@y)),
                            max_missing_q=qrerr.max(),max_missing_geometry=gv.max(),
                            q_rows=len(quse),geometry_rows=len(geom_use)))
        if max(qrerr.max(),gv.max())<2e-7:break
        def add(old,viol):
            ranked=np.argsort(-viol,kind='stable')[:full_cfg['add_rows']]
            return np.union1d(old,ranked[viol[ranked]>1e-7])
        old_count=len(quse)+len(geom_use)
        quse=add(quse,qrerr);geom_use=add(geom_use,gv)
        if old_count==len(quse)+len(geom_use):break
    dz=scale*y
    report.update(recovered_linear_relative_residual=op.saved_residual,old_field_and_q_difference=base_error,
                  new_forced_systems=n,full_generated_rows=len(f)*2+len(bb),master=history,
                  base_sup=float(np.max(abs(qq))),predicted_sup=float(np.max(abs(qq+Q@dz))),
                  max_abs_change_per_scalar=abs(dz).max(),jacobian_weighted_rms=np.sqrt(np.mean(Q**2,axis=(0,1))))
    return dz,Q@dz,H@dz,Q,H,scale


def q_read(mat,nr,nu,qr,qu,out):
    r,G,info=green.green_solve(mat,nr,nu)
    h=green.trig_spline(r,G,0.,(2,1.))(qr,qu)
    fac,*_=green.ang_metric(mat.material(qr,qu),mat.total,qr,h)
    if fac.min()<=0:raise ArithmeticError('nonpositive derivative factor')
    q=.5*np.log(fac)
    state=base.archive(out/'new-complete-field.npz',r=r,regular_G=G,controls=mat.z,read_r=qr,read_u=qu,q=q)
    return r,G,q,dict(system=info,q_range=[q.min(),q.max()],max_abs_q=np.max(abs(q)),field=state)


def main():
    ap=argparse.ArgumentParser()
    for field in ('config','prior-config','prior-return','prior-fields','green-return','coarse','fine',
                  'shoulder','disk','out'):
        ap.add_argument('--'+field,required=True,type=Path)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());o.out.mkdir(parents=True,exist_ok=True)
    t=time.perf_counter_ns()
    rep=dict(status='started',old_Green_solves=0,old_radius_fits=0,old_donor_solves=0,selected=cfg['candidate'],trials=[])
    def save():
        rep['science_ns']=time.perf_counter_ns()-t
        (o.out/'summary.json').write_text(json.dumps(base.clean(rep),allow_nan=False,separators=(',',':')),encoding='utf-8')
    try:
        for name in ('coarse','fine','green_return'):
            if base.digest(getattr(o,name))!=cfg[name+'_sha256']:raise ValueError(name+' identity')
        original,states=green.parents(o,cfg)
        prior=json.loads(o.green_return.read_bytes())
        if prior['source_sha256']!=cfg['green_source_sha256']:raise ValueError('Green source/parent mismatch')
        rec=next(c for c in prior['candidates'] if c['name']==cfg['candidate'])
        z=next(z for name,z,_ in states if name==cfg['candidate'])
        D=base.Donors(o,original);mat=green.Complete(D,z.copy(),original)
        data=[]
        for name,path in (('coarse',o.coarse),('fine',o.fine)):
            with np.load(path) as arc:
                raw=tuple(arc[k].copy() for k in ('r_nodes','green_regular_nodes','read_r','read_u','q','controls'))
            if not np.array_equal(raw[-1],z):raise ValueError('wrong stored scalar field')
            lvl=rec['levels'][len(data)]
            if lvl['physical']['field']['sha256']!=base.digest(path):raise ValueError('wrong stored Green layout')
            data.append(raw[:-1])
        rep['input']=dict(controls=z,green_return=cfg['green_return_sha256'],coarse=cfg['coarse_sha256'],fine=cfg['fine_sha256'])
        rep['linearization']={};save()
        rc,Gc,qr,qu,qc=data[0];rf,Gf,rhf,uhf,qhf=data[1]
        def store_forced(**fields):
            rep['derivative_archive']=base.archive(o.out/'radius-q-response.npz',**fields)
            save()
        dz,pred,Hpred,J,HJ,scale=design_step(mat,rc,Gc,qr,qu,qc,cfg,rep['linearization'],store_forced)
        rep['direction_archive']=base.archive(o.out/'selected-radius-direction.npz',scale=scale,step=dz,
            predicted_q_change=pred,predicted_G_change=Hpred,controls=z)
        save()
        if np.max(abs(dz))<1e-13:
            rep['status']='no nonzero linear direction in this feasible span';save();return
        # An independent centered physical secant tests the same fixed-metric
        # direction and the same pole/waist boundary derivatives.
        cs=[];eta=cfg['check_step']
        for k,h in enumerate((eta,-eta)):
            loc=o.out/f'secant-{k}';loc.mkdir(exist_ok=True);mat.z=z.copy();mat.z[:len(dz)]+=h*dz
            _,hh,qq,rr=q_read(mat,*cfg['coarse_layout'],qr,qu,loc)
            cs.append((hh,qq));rep.setdefault('secant_fields',[]).append(rr);save()
        qfd=(cs[0][1]-cs[1][1])/(2*eta);Hfd=(cs[0][0]-cs[1][0])/(2*eta)
        rep['centered_actual_direction_check']=dict(q_relative_l2=np.linalg.norm(qfd-pred)/max(np.linalg.norm(qfd),1e-25),
            green_relative_l2=np.linalg.norm(Hfd-Hpred)/max(np.linalg.norm(Hfd),1e-25),q_max_error=np.max(abs(qfd-pred)))
        save()
        hx=np.unique(np.r_[0,(np.arange(143)+.41)/143,1]);hu=(np.arange(321)+.37)*np.pi/321
        eligible=[]
        for k,h in enumerate(cfg['step_fractions']):
            mat.z=z.copy();mat.z[:len(dz)]+=h*dz
            loc=o.out/f'trial-{k}';loc.mkdir(exist_ok=True)
            geom=geometry(mat,hx,hu)
            row=dict(fraction=h,held_scalar_geometry=geom);rep['trials'].append(row)
            if min(geom[k0] for k0 in ('support_squared_slack','radius_squared_slack','curvature_squared_slack'))<=0:
                row['status']='new scalar geometry failed';save();continue
            _,_,qq,row['new_coarse']=q_read(mat,*cfg['coarse_layout'],qr,qu,loc)
            sup=np.max(abs(qq));rms=np.sqrt(np.mean(qq**2))
            if sup<np.max(abs(qc)):eligible.append((sup,rms,k,h))
            row.update(status='new coarse response',coarse_sup=sup,coarse_rms=rms);save()
        # Only a genuinely different winning coarse field gets a new fine
        # solve. Two recorded linear state grids stay frozen for comparison.
        if eligible:
            _,_,k,h=min(eligible);mat.z=z.copy();mat.z[:len(dz)]+=h*dz
            loc=o.out/'new-fine';loc.mkdir(exist_ok=True)
            rf1,G1,qq,rr=q_read(mat,*cfg['fine_layout'],rhf,uhf,loc)
            rep['held_candidate']=dict(fraction=h,step_index=k,controls=mat.z,new_fine=rr,
                baseline_fine_sup=np.max(abs(qhf)),improved_fine_sup=np.max(abs(qq))<np.max(abs(qhf)))
            save()
            rep['held_candidate']['physical']=green.physical(mat,rf1,G1,cfg['fine_layout'][1],cfg,loc)
        rep['status']='completed one fixed-metric whole-field shape model and independent new physical trials'
        rep['scope']='Only new trial shapes and their linear responses are solved. Pointwise scalar spectral cuts and finite physical fields are numerical. Any curvature or phase errors after the true-donor correction remain part of the result.'
        save();print('ACTUAL_GREEN_RADIUS_STEP',json.dumps(base.clean(rep),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as e:
        rep['status']='failed after recorded whole-state work';rep['error']=type(e).__name__+': '+str(e)
        save();raise


if __name__=='__main__':
    main()
