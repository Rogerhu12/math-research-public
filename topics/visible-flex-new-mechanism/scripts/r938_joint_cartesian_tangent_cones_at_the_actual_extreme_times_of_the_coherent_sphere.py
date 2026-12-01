"""A simultaneous Cartesian step at several true times of the coherent sphere.

The fixed reference lives at geometric time zero. Physical time runs backwards
on the compact-initial branch. The compact end can move in the endpoint pass.
"""
import numpy as np
from scipy.optimize import linprog
from r938_compact_initial_tangent_soc_and_polar_metric_directions import cone_direction

def time_modes(weights, times, ncontrols, terminal, move_compact):
    """Orthonormal combinations of the existing time coefficients at the selected sites."""
    basis=[]
    if move_compact:
        end=np.zeros(ncontrols);end[terminal]=1.
        basis.append(end)
    for t in times:
        w=np.asarray(weights(t),dtype=float).copy()
        if w.shape!=(ncontrols,):raise ValueError('time basis and complete coefficient array disagree')
        w[0]=0.;w[terminal]=0.
        for v in basis:w-=np.dot(w,v)*v
        n=np.linalg.norm(w)
        if n>1.e-8:basis.append(w/n)
        if len(basis)>=4:break
    if not basis:raise ValueError('no changing time coefficient at the selected material states')
    return np.stack(basis,axis=1)

def extrema_times(rows,times,compact):
    """Combine the active physical extrema and the interior of a genuinely observed gap."""
    active=[r for r in rows if r['solver_geometric_time']>0.]
    if not active:raise ValueError('no observed positive geometric time')
    groups=(lambda r:r['operator'],lambda r:r['curvature'][0],
            lambda r:r['balls'][0],lambda r:-np.log(max(1.e-15,r['minimum'][1])))
    out=[1.] if compact else []
    for fn in groups:
        for r in sorted(active,key=fn,reverse=True):
            t=float(r['solver_geometric_time'])
            if (compact or t<1.) and all(abs(t-z)>.018 for z in out):
                out.append(t);break
    for r in sorted(active,key=lambda a:a['merit'],reverse=True):
        t=float(r['solver_geometric_time'])
        for z in times:
            if .025<abs(t-z)<.25:
                w=(t+float(z))/2
                if all(abs(w-h)>.021 for h in out):out.append(w);break
        if len(out)>=7:break
    return out[:7]

def step(meshes,q,weights,times,terminal,move_compact,tau,trust,sweep,control_caps,signed):
    times=list(map(float,times))
    if not times or len(times)!=len(set(times)):raise ValueError('distinct sampled geometric times needed')
    P=time_modes(weights,times,len(q),terminal,move_compact)
    records=[]
    for t in times:
        w=np.asarray(weights(t),dtype=float)
        coef=np.einsum('i,ijk->jk',w,q,optimize=True)
        keep,metric,immersed,bends,pairs=cone_direction(meshes,coef,t,tau,trust,sweep)
        records.append((w@P,keep,metric,immersed,bends,pairs))
    pool=[r[1] for r in records]
    for t in times:
        if signed[t]:
            strength=np.maximum.reduce([np.linalg.norm(g,axis=1) for cost,g in signed[t]])
            pool.append(np.argsort(-strength)[:18])
    union=np.unique(np.concatenate(pool))
    nr=P.shape[1];nu=len(union);base_shape=(nr,nu,3);dim=nr*nu*3
    # Different times have different strains. Each has three local slacks and
    # all the times share a maximum slack for each of the three measurements.
    slack0=dim;peak0=dim+3*len(times);nvar=peak0+3
    measures=np.array([1.3,1.,1.2]);objective=np.zeros(nvar)
    objective[slack0:peak0]=np.tile(.45*measures/len(times),len(times))
    objective[peak0:]=measures
    rows=[];upper=[];seen=set()
    def append(g,u):
        key=(g.tobytes(),np.float64(u).tobytes())
        if key not in seen:rows.append(g);upper.append(float(u));seen.add(key)
    for k in range(len(times)):
        for j in range(3):
            g=np.zeros(nvar);g[slack0+3*k+j]=1.;g[peak0+j]=-1.;append(g,0.)
    for k,t in enumerate(times):
        v=records[k][0]
        for cost,grad in signed[t]:
            row=np.zeros(nvar);row[:dim].reshape(base_shape)[:]=v[:,None,None]*grad[union][None,:,:]
            row[slack0+3*k+2]=-1.;append(row,-cost)
    def separate(x,first):
        large=0.;Z=x[:dim].reshape(base_shape)
        for k,(v,keep,metric,immersed,bends,pairs) in enumerate(records):
            idx=np.searchsorted(union,keep)
            z=np.einsum('r,rij->ij',v,Z[:,idx,:],optimize=True)
            def add(local,const,j=-1):
                # dot(local,z)<=const + current additive slack
                row=np.zeros(nvar);g=row[:dim].reshape(base_shape)
                g[:,idx,:]=v[:,None,None]*local[None,:,:]
                if j>=0:row[slack0+3*k+j]=-1.
                append(row,const)
            for h,b in bends:
                cur=h+b@z;n=np.linalg.norm(cur)
                excess=n-1.-x[slack0+3*k+1];large=max(large,excess)
                if n>0 and (first or excess>3.e-8):
                    a=cur/n;add(b[:,None]*a,1.-h@a,1)
            for h,b,dg in pairs:
                cur=h+b@z;n=np.linalg.norm(cur);gs=dg.reshape(-1,3)
                support=1+np.sum(gs*z)
                excess=n-support-x[slack0+3*k+2];large=max(large,excess,.8-support)
                if n>0 and (first or excess>3.e-8):
                    a=cur/n;add(b[:,None]*a-gs,1.-h@a,2)
                if first or support<.8-3.e-8:add(-gs,.2)
            for base,b,frame in metric:
                cur=base+b@z
                left,sig,right=np.linalg.svd(cur,full_matrices=False)
                excess=sig[0]-1.-x[slack0+3*k];large=max(large,excess)
                if first or excess>3.e-8:
                    a=left[:,0];e=right[0]
                    add((a@b)[:,None]*e,1.-(a@base)@e,0)
                S=cur@frame.T;ev,axes=np.linalg.eigh((S+S.T)/2)
                excess=1.-ev[0]-x[slack0+3*k];large=max(large,excess)
                if first or excess>3.e-8:
                    a=axes[:,0];e=a@frame
                    add(-(a@b)[:,None]*e,(a@base)@e-1.,0)
            for base,b,frame,rho in immersed:
                S=(base+b@z)@frame.T;ev,axes=np.linalg.eigh((S+S.T)/2)
                excess=rho-ev[0];large=max(large,excess)
                if first or excess>3.e-8:
                    a=axes[:,0];e=a@frame
                    add(-(a@b)[:,None]*e,(a@base)@e-rho)
        control=q[:,union]
        coeff=control+np.einsum('ar,rij->aij',P,Z,optimize=True)
        length=np.linalg.norm(coeff,axis=2)
        cap=np.maximum(np.asarray(control_caps)[None,union],np.linalg.norm(control,axis=2))
        excess=length-cap;large=max(large,float(excess.max()))
        sites=np.argwhere((length>0)&((excess>3.e-8)|((excess>-.04)&first)))
        for a,j in sites:
            if np.any(P[a]):
                e=coeff[a,j]/length[a,j]
                row=np.zeros(nvar);row[:dim].reshape(base_shape)[:,j,:]=P[a,:,None]*e
                append(row,cap[a,j]-control[a,j]@e)
        return float(large)
    x=np.zeros(nvar);separate(x,True)
    lim=trust/np.sqrt(3*nr)
    bounds=[(-lim,lim)]*dim+[(0.,None)]*(nvar-dim)
    attempts=[]
    for _ in range(15):
        fit=linprog(objective,A_ub=np.asarray(rows),b_ub=np.asarray(upper),bounds=bounds,method='highs')
        if not fit.success:raise ArithmeticError('multitime principal/contact model did not solve: '+fit.message)
        x=fit.x;gap=separate(x,False);attempts.append(gap)
        if gap<=3.e-8:break
    delta=np.zeros_like(q);delta[:,union,:]=np.einsum('ar,rij->aij',P,x[:dim].reshape(base_shape),optimize=True)
    if np.any(delta[0]) or (not move_compact and np.any(delta[terminal])):
        raise ArithmeticError('the time basis moved a declared fixed endpoint')
    return delta,dict(geometric_times=times,compact_end_free=bool(move_compact),
        selected_space_indices=union.tolist(),time_coefficient_directions=P.tolist(),
        affine_shape_parameter_count=dim,separating_planes=len(rows),largest_remaining_model_excess=attempts,
        time_slacks=x[slack0:peak0].reshape(-1,3).tolist(),shared_maximum_slacks=x[peak0:].tolist(),
        finite_enforced_material_rows=[dict(metric=len(r[2]),immersion=len(r[3]),principal=len(r[4]),ordered_pairs=len(r[5])) for r in records],
        implicit_level_signed_affine_rows=[len(signed[t]) for t in times],continuous_certificate=False)
