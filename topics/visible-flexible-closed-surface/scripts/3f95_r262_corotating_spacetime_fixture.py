"""Independently compare the physical co-rotating jets and full bordered inverse."""
import hashlib
import numpy as np

def world_coefficients(c,t,h):
    a=1.5*float(h); co,si=np.cos(a),np.sin(a)
    q=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
    raw=np.einsum('t,trkc->rkc',t,c,optimize=True)
    modes=(raw.shape[1]-1)//2
    cs=raw[:,1:1+modes];sn=raw[:,1+modes:]
    phases=np.arange(1,modes+1)*a
    w=np.empty_like(raw);w[:,0]=raw[:,0]
    w[:,1:1+modes]=cs*np.cos(phases)[None,:,None]-sn*np.sin(phases)[None,:,None]
    w[:,1+modes:]=cs*np.sin(phases)[None,:,None]+sn*np.cos(phases)[None,:,None]
    return w@q.T


def run(C,normal,g,c):
    s=g.s;B=C.B
    rng=np.random.default_rng(202612010537)
    d=rng.normal(size=c.shape)*1e-5
    hlist=g.h.copy(); independent=0.;location=0.;rows=0.;adjoint=0.;metric=0.
    obs=g.evaluate(c,True); phase_error=[]
    for ih,h in enumerate(hlist):
        w=world_coefficients(c,g.T[ih],h)
        wd=world_coefficients(d,g.T[ih],h)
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
    _,kkt=normal.constrained_solve(matrix,op,b,e,active_target)
    if (independent>3e-11 or location>3e-11 or rows>3e-11 or adjoint>3e-8
            or metric>3e-7 or inv>2e-8 or max(mgrad,ograd)>3e-7 or not kkt['constrained']):
        raise ArithmeticError(('co-rotating fixture',independent,location,rows,adjoint,metric,inv,mgrad,ograd,kkt))
    return dict(field=hashlib.sha256(np.ascontiguousarray(c).tobytes()).hexdigest(),
        parent=s.parent.physical,axes=list(g.point_shape),space=list(s.shape),phases=hlist.tolist(),
        per_phase_world_fourier_jet_difference=phase_error,independent_point_data=location,
        six_jet_covector_rows=rows,tangent_adjoint_dot_error=adjoint,metric_true_FD=metric,
        all_O3_FD=ograd,optimization_material_FD=mgrad,
        normal_independent_matvec=hessian,direct_solve_relative_residual=inv,
        forced_material_KKT=kkt,all_meridians_all_angles_all_XYZ=True,certified_continuous=False)
