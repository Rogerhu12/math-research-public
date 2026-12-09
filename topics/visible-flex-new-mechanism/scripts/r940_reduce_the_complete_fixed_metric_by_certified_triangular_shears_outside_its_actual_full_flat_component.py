"""Fit additional global comparison diffeomorphisms on one unchanged world and one unchanged metric."""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from r940_transport_the_actual_outer_world_to_the_enlarged_euclidean_component_before_applying_the_true_developable_pose import Transport
from r940_restore_the_soft_exterior_of_the_whole_enlarged_euclidean_polar_component_and_reduce_its_frozen_tensor import field_columns, delta_field
from r940_local_elliptic_reflection_orbits_for_the_remaining_metric_defect import orbit_columns
from r940_align_two_different_complete_meridian_lengths_at_both_real_arclength_ends import physical_price
from r940_continue_the_complete_flat_cap_world_with_local_periodic_physical_splines_and_the_analytic_full_tensor_derivative import pencil

def price(coords,gram,profile,length):
    y,t=coords[:,0,0],coords[:,1,0]
    v=coords[:,0,1:];u=coords[:,1,1:]
    c=profile(np.clip(y/length,0,1))
    h=v[:,:,None]*v[:,None,:]+c[:,None,None]**2*u[:,:,None]*u[:,None,:]
    ev,vec=pencil(gram,h)
    return np.c_[ev[:,1]-1,1-ev[:,0]],ev,vec

def basis(y,knots):
    n=len(knots)-4
    clipped=np.clip(y,knots[3],knots[-4])
    spl=BSpline(knots,np.eye(n),3)
    return spl(clipped)[:,3:-3],spl(clipped,nu=1)[:,3:-3]

def wave(t,n,angular):
    f=2*np.arange(int(angular),n+int(angular))
    phase=t[:,None]*f
    return (np.sin(phase),np.cos(phase)*f) if angular else (np.cos(phase),-np.sin(phase)*f)

def shear(c,knots,coeffs):
    new=c.copy()
    b,db=basis(c[:,0,0],knots)
    for j in (1,0):
        a=coeffs[j]
        w,dw=wave(new[:,1,0],a.shape[1],j)
        value=np.sum((b@a)*w,axis=1)
        dy=np.sum((db@a)*w,axis=1)
        dt=np.sum((b@a)*dw,axis=1)
        grad=dy[:,None]*new[:,0,1:]+dt[:,None]*new[:,1,1:]
        new[:,j,0]+=value
        new[:,j,1:]+=grad
    return new

def derivative_margin(knots,co):
    full=np.pad(co[0],((3,3),(0,0)))
    d=3*np.diff(full,axis=0)/(knots[4:-1]-knots[1:-4])[:,None]
    f=2*np.arange(1,1+co.shape[2])
    return 1-np.max(np.sum(abs(d),axis=1)),1-np.max(np.sum(abs(co[1])*f,axis=1))

def rows(c,profile,length,gram,knots,nmode):
    values,lam,vec=price(c,gram,profile,length)
    y,t=c[:,0,0],c[:,1,0];C=profile(y/length);Cp=profile(y/length,nu=1)/length
    b,db=basis(y,knots);jac=[]
    for j,i,sgn in ((0,1,-1),(1,0,1)):
        z=vec[:,:,i]
        Y=np.sum(c[:,0,1:]*z,axis=1);T=np.sum(c[:,1,1:]*z,axis=1)
        out=[]
        for direction in (0,1):
            w,dw=wave(t,nmode,direction)
            field=b[:,:,None]*w[:,None,:]
            along=(db*Y[:,None])[:,:,None]*w[:,None,:]+(b*T[:,None])[:,:,None]*dw[:,None,:]
            dh=(2*Y[:,None,None]*along+2*(C*Cp*T**2)[:,None,None]*field if direction==0 else 2*(C*C*T)[:,None,None]*along)
            out.append((sgn*lam[:,i,None,None]*dh).reshape(len(y),-1))
        jac.append(np.concatenate(out,axis=1))
    return jac

def audit(G,bank,A,ck,saved,k,L0,L1,out,parent,cfg):
    wp=np.load(Path(out).parent/cfg['transport_member'])
    corrected=np.load(Path(out).parent/cfg['corrected_member']);A.c=ck['radius_controls']
    profile=BSpline(A.t.kt,ck['radius_controls'],5);seam=.95*L1
    def restore(obj):
        if obj is not G:obj.columns.extend(orbit_columns(obj.s,obj.u,saved))
        t=Transport(obj,A,ck,saved,k,L0,L1,parent)
        w=t.actual(t.outside(float(wp['width'])),float(wp['scale']),float(wp['depth']))
        cols=field_columns(t.s,t.u,t.y,seam,corrected['centers'])
        w+=delta_field(w.shape,cols,corrected['physical_coefficients'])
        v=physical_price(w,t.s,t.u,A,k,ck['comparison'],ck['radius_controls'])
        c=np.stack((np.column_stack(t.y.q[:3]),np.column_stack(t.th.q[:3])),axis=1)
        gram=w[:,1:3]@w[:,1:3].swapaxes(1,2)
        own=price(c,gram,profile,L1)[0]
        if np.max(abs(own-v[:,:2]))>5e-11:raise ArithmeticError('full component implementation mismatch')
        if cfg.get('joint_current_outer'):return c,gram,v,t.flat,w,t
        return c,gram,v,t.flat
    if cfg.get('joint_current_outer'):
        from r940_change_the_whole_soft_annulus_and_its_complete_triangular_registration_after_rechecking_all_focal_feet import solve
        return solve(restore,G,bank,A,k,ck['comparison'],profile,L1,out,cfg)
    grids=[restore(G),restore(bank(245,253,.535)),restore(bank(263,271,.459))]
    c,gram,v,flat=[np.concatenate(x) for x in zip(*grids)]
    if np.max(abs(grids[-1][2].max(0)-cfg['independent_parent']))>3e-10:raise ValueError('true last parent changed')
    v=v[:,:2].copy();keep=[set(),set()];history=[];layers=[];nmode=cfg['angular_modes']
    corners=np.linspace(.012*L1,seam,cfg['radial_spans']+1)
    knots=np.r_[[corners[0]]*3,corners,[corners[-1]]*3]
    nbase=len(knots)-10
    def save():
        np.savez_compressed(out/'full-rank-triangular-comparison-shears-on-the-restored-exterior.npz',knots=knots,layers=np.array(layers),history=np.array(history))
    for it in range(cfg['iterations']):
        group=np.clip((c[:,0,0]*19/L1).astype(int),0,18)*14+np.clip((np.arctan2(abs(np.sin(c[:,1,0])),abs(np.cos(c[:,1,0])))*28/np.pi).astype(int),0,13)
        ix=[]
        for j in range(2):
            order=np.argsort(v[:,j])[::-1]
            first=order[np.unique(group[order],return_index=True)[1]]
            ix.append(np.unique(np.r_[order[:195],first,list(keep[j])]).astype(int))
        sel=np.unique(np.r_[*ix])
        mats=rows(c[sel],profile,L1,gram[sel],knots,nmode)
        jac=np.vstack([m[np.searchsorted(sel,ii)] for m,ii in zip(mats,ix)])
        orig=np.r_[v[ix[0],0],v[ix[1],1]]
        if it==0:
            direction=.009*np.sin(.1+np.arange(2*nbase*nmode)).reshape(2,nbase,nmode);delta=1e-5
            plus=price(shear(c[sel],knots,delta*direction),gram[sel],profile,L1)[0]
            minus=price(shear(c[sel],knots,-delta*direction),gram[sel],profile,L1)[0]
            err=max(np.max(abs((plus-minus)[:,j]/(2*delta)-mats[j]@direction.ravel())) for j in range(2))
            print('FULL_SHEAR_DERIVATIVE',err,flush=True)
            if err>3e-6:raise ArithmeticError('new full tensor derivative failed')
        res=linprog(np.r_[np.zeros(jac.shape[1]),1],A_ub=csr_matrix(np.c_[jac,-np.ones(len(jac))]),b_ub=-orig,
                    bounds=[(-.009,.009)]*(nbase*nmode)+[(-.004,.004)]*(nbase*nmode)+[(0,None)],method='highs-ipm',options={'time_limit':95})
        if not res.success:
            print('SHEAR_PROPOSAL',it,res.message,flush=True);break
        direction=res.x[:-1].reshape(2,nbase,nmode);peak=v.max();ok=False
        for factor in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):
            co=factor*direction;lower=derivative_margin(knots,co)
            if min(lower)<.25:continue
            trial=shear(c,knots,co);new=price(trial,gram,profile,L1)[0]
            for j in range(2):keep[j].update(map(int,np.argpartition(new[:,j],-12)[-12:]))
            if new.max()<peak-1e-8:
                c,v=trial,new;layers.append(co);history.append([factor,*v.max(0),*lower]);save();ok=True
                print('TRUE_OUTER_SHEAR',len(layers),history[-1],flush=True);break
        if not ok:
            missing=sum(len(set(keep[j])-set(map(int,ix[j]))) for j in range(2))
            if not missing:break
    save()
    fresh,gg,geom,flat=restore(bank(281,277,.569))
    for co in layers:fresh=shear(fresh,knots,co)
    q=price(fresh,gg,profile,L1)[0]
    print('NEW_UNCHANGED_WORLD_AND_FROZEN_G',len(layers),q.max(0).tolist(),geom[:,2:].max(0).tolist(),float(abs(q[flat]).max()),flush=True)
