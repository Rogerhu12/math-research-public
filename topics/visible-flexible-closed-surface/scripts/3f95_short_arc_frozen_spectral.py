#!/usr/bin/env python3
"""Refine the nonlinear two-grid spectral Gram maximum of an already frozen bridge.

The target, physical placement, both observers and all actual geometry limits
are those of a surrounding fixed Stage. Each model step uses the true
differentials of both absolute eigenvalues at selected points on both grids.
"""
import json
import os
import numpy as np
from scipy.linalg import cholesky_banded,LinAlgError


def spectral(V,U,g):
    """Both absolute relative eigenvalues and their physical V,U covectors."""
    e=g[:,0,None];w=g[:,1,None]
    q=np.sqrt(e*w)
    E=np.einsum('...k,...k->...',V,V)
    F=np.einsum('...k,...k->...',V,U)
    G=np.einsum('...k,...k->...',U,U)
    M=np.empty((*E.shape,2,2))
    M[...,0,0]=E/e-1.
    M[...,1,1]=G/w-1.
    M[...,0,1]=M[...,1,0]=F/q
    lam,vec=np.linalg.eigh(M)
    result=[]
    for j in range(2):
        y,z=vec[...,0,j],vec[...,1,j]
        signed=2*np.sign(lam[...,j])
        cross=y*z/q
        p=signed[...,None]*((y*y/e)[...,None]*V+cross[...,None]*U)
        b=signed[...,None]*((z*z/w)[...,None]*U+cross[...,None]*V)
        result.append((abs(lam[...,j]),p,b))
    return result


def field_tables(model,x,g):
    V,U=[v.reshape(*model.shape,3) for v in model.jets(x,[(1,0),(0,1)])]
    return spectral(V,U,g)


def velocity(model,key,dx):
    R,A=model.factors[key]
    dr=R@dx.reshape(R.shape[1],A.shape[2])
    return np.einsum('tk,uck->tuc',dr,A,optimize=True)


def linearized_matrix(V,U,g,dV,dU):
    e=g[:,0,None];w=g[:,1,None];root=np.sqrt(e*w)
    dot=lambda a,b:np.einsum('tuc,tuc->tu',a,b)
    current=np.empty((*V.shape[:2],2,2))
    current[...,0,0]=dot(V,V)/e-1.
    current[...,1,1]=dot(U,U)/w-1.
    current[...,0,1]=current[...,1,0]=dot(V,U)/root
    predicted=current.copy()
    predicted[...,0,0]+=2*dot(V,dV)/e
    predicted[...,1,1]+=2*dot(U,dU)/w
    off=(dot(U,dV)+dot(V,dU))/root
    predicted[...,0,1]+=off
    predicted[...,1,0]+=off
    return current,predicted


def polar_columns(V,U,g):
    """Normalized columns A=[v,w] and orthonormal columns of its polar factor."""
    v=V/np.sqrt(g[:,0,None,None]);w=U/np.sqrt(g[:,1,None,None])
    dot=lambda x,y:np.einsum('tuc,tuc->tu',x,y)
    a,b,c=dot(v,v),dot(v,w),dot(w,w)
    det=a*c-b*b
    if np.min(det)<=0:
        raise ValueError('The actual frozen candidate has a singular sampled frame')
    root=np.sqrt(det)
    den=(a+root)*(c+root)-b*b
    f=np.sqrt(a+c+2*root)/den
    iq00=(c+root)*f;iq01=-b*f;iq11=(a+root)*f
    q0=v*iq00[...,None]+w*iq01[...,None]
    q1=v*iq01[...,None]+w*iq11[...,None]
    return v,w,q0,q1


def stretch_separators(geo,model,polar,g,dV,dU,goal,top):
    """Separate the exact upper stretch and a sufficient lower stretch LMI.

    Numerically test every actual nonlinear geometry and Gram inequality once
    the QP proposes a changed field. These rows accelerate the search.
    """
    if not np.isfinite(goal) or goal<0:
        return []
    v,w,q0,q1=polar
    se=np.sqrt(g[:,0,None,None]);sg=np.sqrt(g[:,1,None,None])
    v1=v+dV/se;w1=w+dU/sg
    dot=lambda x,y:np.einsum('tuc,tuc->tu',x,y)
    hi=np.empty((*model.shape,2,2));lo=np.empty_like(hi)
    hi[...,0,0]=dot(v1,v1);hi[...,0,1]=hi[...,1,0]=dot(v1,w1);hi[...,1,1]=dot(w1,w1)
    lo[...,0,0]=dot(q0,v1);lo[...,1,1]=dot(q1,w1)
    lo[...,0,1]=lo[...,1,0]=(dot(q0,w1)+dot(q1,v1))*.5
    hp,hv=np.linalg.eigh(hi)
    limit_hi=np.sqrt(1.+goal)
    plus=np.sqrt(np.maximum(0.,hp[...,1]))-limit_hi
    sides=[('upper',plus,hv[...,1])]
    if goal<1:
        lp,lv=np.linalg.eigh(lo)
        limit_lo=np.sqrt(1.-goal)
        sides.append(('lower',limit_lo-lp[...,0],lv[...,0]))
    result=[]
    for side,excess,vec in sides:
        for i,j in geo.sites(excess,top):
            if excess[i,j]<-.075*goal:
                continue
            y,z=vec[i,j]
            if side=='upper':
                physical=v1[i,j]*y+w1[i,j]*z
                scale=np.linalg.norm(physical)
                if scale<=0:
                    continue
                direction=physical/scale
                bound=limit_hi
            else:
                direction=-(q0[i,j]*y+q1[i,j]*z)
                bound=-limit_lo
            # w^T A q is affine in the true Fourier/spline coefficients.
            # On the lower side, q^T sym(Q0^T A)q >= lo implies |Aq|>=lo.
            dv=direction*y/float(se[i,0,0])
            du=direction*z/float(sg[i,0,0])
            current=float(direction@(v[i,j]*y+w[i,j]*z))
            # A sign reversal of both singular vectors gives the same row.
            stamp=tuple(np.round(np.r_[direction*y,direction*z],10))
            result.append((side,i,j,stamp,dv,du,float(bound-current)))
    return result


def spectral_cuts(geo,models,tables,dx,goals,top,velocities,metrics,polars):
    choices={}
    for grid,(m,rows,g,jet) in enumerate(zip(models,tables,metrics,velocities)):
        goal=goals[grid]
        rv,av=m.factors[1,0]
        ru,au=m.factors[0,1]
        dV,dU=velocity(m,(1,0),dx),velocity(m,(0,1),dx)
        def append(key,i,j,p,b,rhs):
            row=(rv[i,:,None]*(p@av[j])[None,:]+ru[i,:,None]*(b@au[j])[None,:]).ravel()
            choices[key]=(row,float(rhs))
        for k,(val,p,b) in enumerate(rows):
            pred=val+np.einsum('tuc,tuc->tu',p,dV)+np.einsum('tuc,tuc->tu',b,dU)
            for i,j in set(geo.sites(val,top)+geo.sites(pred,top)):
                if max(val[i,j],pred[i,j])>=.85*goal:
                    append(('spectral',grid,k,i,j),i,j,p[i,j],b[i,j],goal-val[i,j])
        for side,i,j,stamp,p,b,rhs in stretch_separators(geo,m,polars[grid],g,dV,dU,goal,top):
            key=('stretch',grid,side,i,j,stamp)
            append(key,i,j,p,b,rhs)
        if not np.any(dx):
            continue
        # The operator-norm ball is the intersection of signed Rayleigh
        # halfspaces. Separate the actual first-order 2x2 matrix at the
        # proposed move. This also handles eigenvector rotation and ties.
        V,U=jet
        current,predicted=linearized_matrix(V,U,g,dV,dU)
        lam,vec=np.linalg.eigh(predicted)
        for k in (0,1):
            for i,j in geo.sites(abs(lam[...,k]),top):
                if abs(lam[i,j,k])<.85*goal:
                    continue
                e,w=g[i]
                y,z=vec[i,j,:,k]
                sign=np.sign(lam[i,j,k])
                yy,yz,zz=sign*y*y,sign*y*z,sign*z*z
                p=2*(yy*V[i,j]/e+yz*U[i,j]/np.sqrt(e*w))
                b=2*(zz*U[i,j]/w+yz*V[i,j]/np.sqrt(e*w))
                M=current[i,j]
                val=yy*M[0,0]+2*yz*M[0,1]+zz*M[1,1]
                # Projectors are invariant under the arbitrary sign of vec.
                key=('rayleigh',grid,i,j,round(yy,12),round(yz,12),round(zz,12))
                append(key,i,j,p,b,goal-val)
    return choices


def actual_row_check(proj,stage,x):
    """Evaluate the assembled active coefficient rows on a true independent field probe."""
    design=proj.design
    shape=stage.space
    direction=np.cos((np.arange(len(x))+.41)*1.162377)
    evidence=[]
    for grid,(model,g) in enumerate(zip((stage.train,stage.common),stage.fixed)):
        tab=field_tables(model,x,g)
        spread=abs(tab[0][0]-tab[1][0])
        for branch in (0,1):
            val,p,q=tab[branch]
            ok=(spread>3e-6)&(val>1e-6)
            if not ok.any():
                # At tiny Gram defects use the independent synthetic test as
                # a branch derivative check. A near-double zero has no unique
                # active absolute-eigenvalue gradient.
                continue
            i,j=np.unravel_index(np.argmax(np.where(ok,val,-np.inf)),val.shape)
            rv,av=model.factors[1,0]
            ru,au=model.factors[0,1]
            row=(rv[i,:,None]*(p[i,j]@av[j])[None,:]+ru[i,:,None]*(q[i,j]@au[j])[None,:]).ravel()
            speed=max(1.,np.linalg.norm((rv[i]@direction.reshape(rv.shape[1],av.shape[2]))@av[j].T),
                          np.linalg.norm((ru[i]@direction.reshape(ru.shape[1],au.shape[2]))@au[j].T))
            h=min(8e-6,.015*float(min(spread[i,j],val[i,j])))/speed
            site=design.Field(stage.ports,proj.D,model.t[i:i+1],model.u[j:j+1],*shape)
            values=[]
            for alpha in (-2.,-1.,1.,2.):
                # Compute the frozen eigenvalues by the independent closed
                # 2x2 formula at the original physical (t,u), with literal g.
                V,U=[z[0] for z in site.jets(x+alpha*h*direction,[(1,0),(0,1)])]
                E=V@V/g[i,0]-1.
                G=U@U/g[i,1]-1.
                F=(V@U)/np.sqrt(g[i,0]*g[i,1])
                half=(E+G)/2
                rad=np.hypot((E-G)/2,F)
                values.append(abs(half+(1 if branch else -1)*rad))
            fd=(8*(values[2]-values[1])-(values[3]-values[0]))/(12*h)
            analytic=float(row@direction)
            error=abs(fd-analytic)/max(1.,abs(analytic))
            evidence.append(dict(grid=grid,branch=branch,t=float(model.t[i]),u=float(model.u[j]),
                                 perturbation=float(h),analytic=analytic,finite_difference=float(fd),relative_error=float(error)))
            if error>2e-5:
                raise ArithmeticError(('Actual spectral coefficient row disagrees with physical field',evidence[-1]))
    return evidence


def refine(proj,stage,x,steps,top):
    if stage.frozen is None or steps<1 or top<1:
        raise ValueError('Require a fixed target and positive search counts')
    geo,band,design=proj.geo,proj.band,proj.design
    models=(stage.train,stage.common)
    gt,gc=stage.fixed
    obs=tuple(design.observe(m,x,g,stage.cap) for m,g in zip(models,(gt,gc)))
    row=stage.record(0,x,gt,gc,obs,'fixed_peak_input',{})
    if not row['feasible']:
        raise ValueError('Take a feasible frozen field before beginning minimax descent')
    proj.emit('fixed_spectral_physical_rows',target=row['target_sha'],physical=actual_row_check(proj,stage,x))
    ray_search=os.environ.get('ASTRA_FIXED_STRETCH_LINE','0')=='1'
    ray=proj.module('3f95_short_arc_stretch_line') if ray_search else None
    if ray:
        proj.emit('fixed_spectral_ray_fixture',**ray.self_test())
    damping=.002
    for it in range(1,steps+1):
        old=max(o['gram'] for o in obs)
        H,_,_=band.normal_system(stage.train,x,gt,proj.OPTIONS)
        sc=1/np.sqrt(np.maximum(H[0],1e-10))
        for k in range(len(H)):
            H[k,:len(x)-k]*=sc[k:]*sc[:len(x)-k]
        diag=H[0].copy()
        zero=np.zeros_like(x)
        velocities=[tuple(z.reshape(*m.shape,3) for z in m.jets(x,[(1,0),(0,1)])) for m in models]
        tables=[spectral(v,u,g) for (v,u),g in zip(velocities,(gt,gc))]
        polars=[polar_columns(v,u,g) for (v,u),g in zip(velocities,(gt,gc))]
        table_peak=max(v.max() for rows in tables for v,_,_ in rows)
        if abs(old-table_peak)>max(2e-13,2e-12*old):
            raise ArithmeticError(('Independent two-sided Gram spectrum differs',old,table_peak))
        geometry=geo.prepare(band,models,x)
        accepted=False
        attempts=[]
        for attempt,rate in enumerate((.075,.035,.015,.006,.002,.0006,.00015)):
            goal=(1-rate)*old
            goals=(goal,min(goal,(1-.25*rate)*obs[1]['gram']))
            H[0]=diag+damping
            # A trial tangent to an exactly active curvature wall may cross
            # it quadratically. Alternate the existing inward guide, capped
            # by immutable endpoint slack, without changing any nonlinear gate.
            use_reserve=attempt in (1,3,5)
            geometry_rows=proj.buffered(geometry) if use_reserve else geometry
            try:
                chol=cholesky_banded(H,lower=True,check_finite=False)
                pool={}
                dx=zero
                for exchange in range(3):
                    A,b,sites=geo.cuts(geometry_rows,dx,top)
                    for r,rhs,site in zip(A,b,sites):
                        pool[('geometry',*site)]=(r,rhs)
                    pool.update(spectral_cuts(geo,models,tables,dx,goals,top,velocities,(gt,gc),polars))
                    A=np.stack([v[0] for v in pool.values()])
                    b=np.asarray([v[1] for v in pool.values()])
                    dx,rep=geo.linear_projection(chol,sc,zero,A,b,y0=zero,tol=1e-7)
            except (ArithmeticError,ValueError,LinAlgError) as error:
                attempts.append(dict(rate=rate,error=str(error)))
                damping=min(1e5,damping*3)
                continue
            detail=dict(goal=float(goal),common_goal=float(goals[1]),rate=rate,mu=damping,cuts=len(pool),inner_geometry_guide=use_reserve,**rep)
            attempts.append(detail)
            if not np.isfinite(dx).all():
                damping=min(1e5,damping*3);continue
            alphas=(1.,.5,.25,.125,.0625,.03125,.015625,.0078125)
            if ray:
                alphas,evidence=ray.proposals(models,x,dx,(gt,gc),[o['gram'] for o in obs])
                detail['ray']=evidence
            for alpha in alphas:
                y=x+alpha*dx
                trial=[]
                for m,g in zip(models,(gt,gc)):
                    o=design.observe(m,y,g,stage.cap)
                    if not geo.sample_feasible(o) or not np.isfinite(o['gram']) or o['gram']>=old:
                        break
                    trial.append(o)
                if len(trial)!=2 or trial[1]['gram']>=obs[1]['gram']:
                    continue
                x=y;obs=tuple(trial)
                row=stage.record(it,x,gt,gc,obs,'fixed_spectral_descent',
                                 dict(**detail,alpha=alpha,old_union_peak=old,
                                      new_union_peak=max(o['gram'] for o in obs)))
                damping=max(1e-8,damping*(1.1 if alpha<.25 else .7))
                accepted=True
                break
            if accepted:
                break
            damping=min(1e5,damping*2.5)
        if not accepted:
            proj.emit('fixed_spectral_stall',space=stage.space,step=it,attempts=attempts,
                      exact_target=row['target_sha'],common_target=row['common_target_sha'])
            break
    proj.emit('fixed_spectral_selected',selected=row,steps_sha=proj.arc.hashfile(stage.records))
    radial_test=int(os.environ.get('ASTRA_FIXED_INTRINSIC_BALLS','0'))
    if radial_test:
        disk=proj.module('3f95_short_arc_intrinsic_test_disks')
        proj.emit('fixed_intrinsic_disk_fixture',**disk.self_test())
        proj.emit('fixed_intrinsic_disk_comparison',target=row['target_sha'],
                  common_target=row['common_target_sha'],**disk.stage_diagnostic(proj,stage,radial_test))
    frame_steps=int(os.environ.get('ASTRA_FIXED_FRAME_STEPS','0'))
    if frame_steps<0:
        raise ValueError('ASTRA_FIXED_FRAME_STEPS must be nonnegative')
    if frame_steps:
        frame=proj.module('3f95_short_arc_frame_projection')
        proj.emit('fixed_frame_fixture',**frame.self_test())
        x,row=frame.refine(proj,stage,x,frame_steps,top)
    hotspot_n=int(os.environ.get('ASTRA_FIXED_HOTSPOT_SPECTRUM','0'))
    if hotspot_n:
        hot=proj.module('3f95_short_arc_hotspot_spectrum')
        proj.emit('fixed_hotspot_angular_fixture',**hot.self_test())
        actual=hot.diagnose(proj,stage,x,hotspot_n)
        proj.emit('fixed_hotspot_angular_spectrum',target=row['target_sha'],
                  common_target=row['common_target_sha'],field_sha=row['field_sha'],**actual)
    propagation_steps=int(os.environ.get('ASTRA_FIXED_PROPAGATION_STEPS','0'))
    if propagation_steps<0:
        raise ValueError('ASTRA_FIXED_PROPAGATION_STEPS must be nonnegative')
    if propagation_steps:
        lift=proj.module('3f95_short_arc_propagating_lift')
        # The extended field also has six non-spline coordinates. Its own
        # receipt stores both components; this API returns pure spline fields.
        lift.refine(proj,stage,x,propagation_steps,top,stage.work/'same-g-propagating-lift')
    invariant_modes=int(os.environ.get('ASTRA_FIXED_MATERIAL_ENERGY_MODES','0'))
    if invariant_modes:
        invariant=proj.module('3f95_r262_material_energy_invariants')
        proj.emit('fixed_material_energy_fixture',**invariant.self_test())
        proj.emit('fixed_material_energy_invariants',target=row['target_sha'],
                  common_target=row['common_target_sha'],field_sha=row['field_sha'],
                  **invariant.stage_diagnostic(proj,stage,x,invariant_modes))
    angular_steps=int(os.environ.get('ASTRA_FIXED_MATERIAL_ANGULAR_STEPS','0'))
    if angular_steps<0:
        raise ValueError('ASTRA_FIXED_MATERIAL_ANGULAR_STEPS must be nonnegative')
    if angular_steps:
        material=proj.module('3f95_short_arc_material_angular_map')
        material.refine(proj,stage,x,angular_steps,stage.work/'same-g-angular-material')
    full_steps=int(os.environ.get('ASTRA_FIXED_MATERIAL_FULL_STEPS','0'))
    if full_steps<0:
        raise ValueError('ASTRA_FIXED_MATERIAL_FULL_STEPS must be nonnegative')
    if full_steps:
        material=proj.module('3f95_short_arc_material_full_map')
        material.refine(proj,stage,x,full_steps,stage.work/'same-g-2D-material')
    return x,row


def self_test():
    rng=np.random.default_rng(262350)
    V=rng.normal(size=(4,7,3))+.2
    U=rng.normal(size=(4,7,3))-.14
    g=.62+rng.random((4,2))
    dV=rng.normal(size=V.shape)
    dU=rng.normal(size=U.shape)
    direct=spectral(V,U,g)
    err=[]
    h=3e-5
    output=[[a[0] for a in spectral(V+step*dV,U+step*dU,g)] for step in (-2*h,-h,h,2*h)]
    for j,(val,p,b) in enumerate(direct):
        fd=(8*(output[2][j]-output[1][j])-(output[3][j]-output[0][j]))/(12*h)
        real=np.einsum('tuc,tuc->tu',p,dV)+np.einsum('tuc,tuc->tu',b,dU)
        err.append(float(np.max(abs(real-fd))/max(1.,np.max(abs(real)))))
    if max(err)>2e-8:
        raise ArithmeticError(('Frozen spectral covector test failed',err))
    a=np.sqrt(1.02)
    V0=np.array([[[a,0.,0.]]]);U0=np.array([[[0.,a,0.]]])
    d=np.array([[[0.,.015/a,0.]]])
    A,B=linearized_matrix(V0,U0,np.ones((1,2)),d,0*d)
    eig,vec=np.linalg.eigh(B[0,0])
    q=vec[:,1]
    cut=float(q@A[0,0]@q+q@(B[0,0]-A[0,0])@q)
    if abs(cut-.035)>2e-15 or abs(eig[1]-cut)>2e-15:
        raise ArithmeticError(('Repeated-eigenvalue separation failed',cut,eig[1]))
    class One:
        shape=(1,1)
        @staticmethod
        def sites(a,k):
            return [(0,0)]
    eu=np.array([[[1.,0.,0.]]]);ev=np.array([[[0.,1.,0.]]])
    normal_step=np.array([[[0.,0.,.2]]]);g0=np.ones((1,2))
    cuts=stretch_separators(One,One,polar_columns(eu,ev,g0),g0,normal_step,0*normal_step,.01,1)
    upper=next(v for v in cuts if v[0]=='upper')
    dv,du,rhs=upper[-3:]
    violation=float(dv@normal_step[0,0]-rhs)
    expected=np.sqrt(1.04)-np.sqrt(1.01)
    if abs(violation-expected)>1e-14 or violation<=0:
        raise ArithmeticError(('Exact upper stretch did not see the normal step',violation,expected))
    coarse=stretch_separators(One,One,polar_columns(eu,ev,g0),g0,10*normal_step,0*normal_step,2.5,1)
    coarse_expected=np.sqrt(5.)-np.sqrt(3.5)
    if len(coarse)!=1 or coarse[0][0]!='upper':
        raise ArithmeticError('A large Gram tolerance has only an upper stretch constraint')
    dv,_,rhs=coarse[0][-3:]
    if abs(float(dv@(10*normal_step[0,0])-rhs)-coarse_expected)>1e-14:
        raise ArithmeticError('Incorrect one-sided large-defect bound')
    return dict(two_signed_branch_jacobian_relative=err,repeated_eigenvalue_rotated_cut=cut,
                orthogonal_trial_exact_stretch_violation=violation)


if __name__=='__main__':
    print(json.dumps(self_test(),allow_nan=False))
