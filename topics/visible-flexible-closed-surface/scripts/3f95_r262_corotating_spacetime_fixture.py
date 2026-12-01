"""Independently compare the physical co-rotating jets and full bordered inverse."""
import hashlib
import numpy as np

def world_coefficients(c,t,h,rate):
    a=rate*float(h); co,si=np.cos(a),np.sin(a)
    q=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
    raw=np.einsum('t,trkc->rkc',t,c,optimize=True)
    modes=(raw.shape[1]-1)//2
    cs=raw[:,1:1+modes];sn=raw[:,1+modes:]
    phases=np.arange(1,modes+1)*a
    w=np.empty_like(raw);w[:,0]=raw[:,0]
    w[:,1:1+modes]=cs*np.cos(phases)[None,:,None]-sn*np.sin(phases)[None,:,None]
    w[:,1+modes:]=cs*np.sin(phases)[None,:,None]+sn*np.cos(phases)[None,:,None]
    return w@q.T



def nested_actual(C,space,c):
    import sys
    from pathlib import Path
    shoulder=Path(sys.argv[sys.argv.index('--shoulder')+1])
    parent=Path(sys.argv[sys.argv.index('--parent')+1])
    B=C.B; history=[];mark_signal=[]
    rate=float(getattr(space,'basis_rotation_rate',1.5))
    def table(s,coef,j,x,u,h):
        w=world_coefficients(coef,s.time([h])[0],h,rate)
        radial=s.factors(j,np.asarray([x]))
        raw=s.parent.six(j,[x],np.asarray([u]),h)
        six=np.stack(raw,axis=-2).reshape(6,3).copy()
        for k,(a,b) in enumerate(B.JET):
            A=B.angular(np.array([u]),s.modes,b)
            six[k]+=np.einsum('r,k,rkc->c',radial[a][0],A[0],w,optimize=True)
        return six
    for j,angles in ((1,2*np.pi*np.arange(3)/3),(4,[0.])):
        x=np.array([(1.12-1.0103)/.12 if j==1 else (1.0103-1)/.12])
        for a in angles:
            u=np.array([a+.0007])
            if hasattr(space.parent,'mark'):
                mark=float(space.parent.mark(j,x,u)[0,0,0,2])
            else:
                if not hasattr(space.parent,'collar'):
                    raise ValueError('missing actual marker evaluator')
                r=(space.parent.rf-space.parent.flat*x) if j==1 else (1+space.parent.flat*x)
                marked=space.parent.collar.six(r,u,0.,j==1,True)[0]
                bare=space.parent.collar.six(r,u,0.,j==1,False)[0]
                mark=float(np.linalg.norm(marked-bare))
            if mark<=1e-13:
                raise ValueError('outside the chosen physical mark')
            for h in (0.,.37*space.time_endpoint,space.time_endpoint):
                point=space.points(c,j,x,u,h)[0,0]
                base=space.parent.six(j,x,u,h)[0][0,0]
                mark_signal.append(float(np.linalg.norm(point-base)))
    for nr,k,degree in ((24,5,3),(48,7,4)):
        fine=type(space)(shoulder,parent,nr,k,degree)
        new,transfer=C.R.P.prolong(c,nr,k,degree)
        if fine.identity()!=space.identity():raise ValueError('different corotating physical basis identity')
        samples=[];witness=0.
        for j in range(6):
            x=.163+.0931*j;u=.097+.726*j
            for h in (0.,.263*space.time_endpoint,.719*space.time_endpoint,space.time_endpoint):
                a=table(space,c,j,x,u,h);b=table(fine,new,j,x,u,h)
                samples.append(float(np.max(abs(a-b))))
        for j in range(6):
            x=.163+.0931*j;u=.097+.726*j;h=.719*space.time_endpoint
            radial=fine.factors(j,np.array([x]))[0][0,1::2]
            witness=max(witness,float(np.max(abs(radial*fine.time([h])[0,-1]
                                                  *np.cos(k*(u-rate*h))))))
        if max(samples)>3e-11 or witness<1e-5 or min(mark_signal)<=1e-10:
            raise ArithmeticError(('nested co-rotating transfer or lost active column',samples,witness,mark_signal))
        history.append(dict(shape=list(new.shape),maximum_complete_sixjet_difference=max(samples),
            exact_whole_C0_transfer_upper=transfer['C0_transfer_error_upper'],
            new_time_angular_and_radial_column_response=witness,sites=len(samples)))
        space,c=fine,new
    return dict(transfers=history,physical_marker_neighborhood_correction_norms=mark_signal)

def run(C,normal,g,c,check_nesting=True):
    s=g.s;B=C.B
    rate=float(getattr(s,'basis_rotation_rate',1.5))
    if rate!=1.5 and float(s.identity()['basis_rotation_rate'])!=rate:
        raise ValueError('basis rate missing from physical archive identity')
    rng=np.random.default_rng(202612010537)
    d=rng.normal(size=c.shape)*1e-5
    hlist=g.h.copy(); independent=0.;location=0.;rows=0.;adjoint=0.;metric=0.
    obs=g.evaluate(c,True); phase_error=[]
    for ih,h in enumerate(hlist):
        w=world_coefficients(c,g.T[ih],h,rate)
        wd=world_coefficients(d,g.T[ih],h,rate)
        original=[B.angular(g.u,s.modes,b) for b in range(3)]
        ep=0.;rsite=ih*7%len(g.labels);usite=ih*9%len(g.u)
        at=(ih,rsite,usite)
        six=C.actual_six(g,c,at)
        for k,(a,b) in enumerate(B.JET):
            ref=np.einsum('xr,uk,rkc->xuc',g.R[a],original[b],w,optimize=True)
            direction=np.einsum('r,k,rkc->c',g.R[a][rsite],original[b][usite],wd,optimize=True)
            with g.slice(ih,need_base=False):
                ep=max(ep,float(np.max(abs(g.apply(c,k)[0]-ref))))
            location=max(location,float(np.max(abs(six[k]-g.base[ih,rsite,usite,k]-ref[rsite,usite]))))
            ray=rng.normal(size=3)
            row=C.coefficient_row(g,at,[(k,ray)])
            rows=max(rows,abs((row@d.ravel()).item()-ray@direction))
        phase_error.append(ep);independent=max(independent,ep)
    test=rng.normal(size=(*g.point_shape,3))
    Jd=g.tangent(d,obs[2],obs[3])
    adjoint=abs(float(np.sum(test*Jd)-np.sum(d*g.tangent_adjoint(test,obs[2],obs[3]))))
    eps=2e-5
    p=g.evaluate(c+eps*d,True)[1].copy()
    m=g.evaluate(c-eps*d,True)[1].copy()
    metric=float(np.max(abs((p-m)/(2*eps)-Jd)))
    # evaluate(details=True) creates a new inode each time, preserving obs maps.
    weights,scale=normal.P.weights_and_scale([g],[obs],.003,15.)
    op=normal.P.normal_operator([g],[obs],weights,scale,.003)
    matrix=normal.CompleteNormal([g],[obs],weights,scale,.003)
    hessian=matrix.verify(op);matrix.factor()
    b=rng.normal(size=c.size)
    x=matrix(b); inv=float(np.linalg.norm(op(x)-b)/np.linalg.norm(b))
    value,grad=s.optimization_material(c,True)
    o3,grad_o3=s.registration(c,True)
    mgrad=abs((s.optimization_material(c+eps*d)[0]-s.optimization_material(c-eps*d)[0])/(2*eps)
               -float(np.sum(d*grad)))
    ograd=abs((s.registration(c+eps*d)[0]-s.registration(c-eps*d)[0])/(2*eps)
              -float(np.sum(d*grad_o3)))
    e=(grad*scale[...,None]).ravel()
    active_target=float(e@x)+.0001
    answer,kkt=normal.constrained_solve(matrix,op,b,e,active_target)
    reference_result=None
    if hasattr(matrix,'reference'):
        alternate,reference_kkt=normal.constrained_solve(matrix.reference,op,b,e,active_target)
        difference=float(np.linalg.norm(answer-alternate)/np.linalg.norm(alternate))
        multiplier_difference=abs(kkt['material_multiplier']-reference_kkt['material_multiplier'])
        if not reference_kkt['constrained'] or difference>3e-8 or multiplier_difference>3e-8*max(1.,abs(kkt['material_multiplier'])):
            raise ArithmeticError(('per-phase/grouped physical material KKT',difference,multiplier_difference))
        reference_result=dict(KKT=reference_kkt,field_direction_difference=difference,
                              multiplier_difference=multiplier_difference)
    if (independent>3e-11 or location>3e-11 or rows>3e-11 or adjoint>3e-8
            or metric>3e-7 or inv>2e-8 or max(mgrad,ograd)>3e-7 or not kkt['constrained']):
        raise ArithmeticError(('co-rotating fixture',independent,location,rows,adjoint,metric,inv,mgrad,ograd,kkt))
    return dict(field=hashlib.sha256(np.ascontiguousarray(c).tobytes()).hexdigest(),
        parent=s.parent.physical,basis_rotation_rate=rate,correction_frame=s.identity()['correction_frame'],axes=list(g.point_shape),space=list(s.shape),phases=hlist.tolist(),
        per_phase_world_fourier_jet_difference=phase_error,independent_point_data=location,
        six_jet_covector_rows=rows,tangent_adjoint_dot_error=adjoint,metric_true_FD=metric,
        all_O3_FD=ograd,optimization_material_FD=mgrad,
        normal_independent_matvec=hessian,direct_solve_relative_residual=inv,
        forced_material_KKT=kkt,per_phase_reference_material_KKT=reference_result,nested_actual=nested_actual(C,s,c) if check_nesting else None,all_meridians_all_angles_all_XYZ=True,certified_continuous=False)
