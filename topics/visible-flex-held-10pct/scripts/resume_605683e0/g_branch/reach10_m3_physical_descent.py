"""Form a physical-collocation residual descent predictor and retain the original adaptive solve for acceptance."""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import _bvp

import reach10_m3_native_dn as dn
import reach10_m3_fixed_storage as keep


def predict(args,options,field,events,scale,origin):
    import f6curve_domain_newton as domain
    bound,bc,x,y,p=args
    tol=options['tol'];bc_tol=options['bc_tol'];n=len(y);k=len(p)
    def fun(xx,yy,pp):
        return np.concatenate([bound(xx[j:j+16],yy[:,j:j+16],pp) for j in range(0,len(xx),16)],axis=1)
    def raw(xx,yy,pp):
        hh=np.diff(xx)
        c,ym,f,fm=_bvp.collocation_fun(fun,yy,pp,xx,hh)
        spline=_bvp.create_spline(yy,f,xx,hh)
        rms=_bvp.estimate_rms_residuals(fun,spline,xx,hh,pp,1.5*c/hh,fm)
        return c,ym,f,fm,spline,rms
    def save(label,xx,yy,pp,record):
        out=events/label;out.mkdir()
        dst=out/'nodal.npz';np.savez_compressed(dst,x=xx,y=yy,p=pp,pscale=scale)
        dn.dump(out/'return.json',dict(origin=origin,field_sha256=dn.hashfile(dst),nodes=len(xx),
                original_BVP_accepted=False,**record));dn.publish(out)
    _,_,_,_,spline,rms=raw(x,y,p);old=x
    # Choose the actual outer Gauss location of higher original residual on every over-tolerance
    # interval. Preserve every old column exactly. This differs from repeated uniform bisection.
    selected=np.flatnonzero(rms>tol)
    if not len(selected):raise ValueError('The physical seed has no outstanding original RMS cells')
    h=np.diff(x)[selected];mid=x[selected]+.5*h;offset=.5*h*np.sqrt(3/7)
    def deviation(t):
        f=fun(t,spline(t),p)
        return np.sum(((spline(t,1)-f)/(1+abs(f)))**2,axis=0)
    add=np.where(deviation(mid-offset)>deviation(mid+offset),mid-offset,mid+offset)
    x=np.sort(np.r_[x,add]);yp=spline(x);where=np.searchsorted(x,old)
    if not np.array_equal(x[where],old) or len(x)>options['max_nodes']:
        raise ValueError('The new Gauss mesh would lose an original node or exceed the computational budget')
    yp[:,where]=y;y=yp
    save('physical-gauss-initial',x,y,p,dict(original_nodes=len(old),inserted_gauss=len(add),prior_RMS=float(max(rms))))
    settings=dict(options,fun_jac=keep.mapped(options['fun_jac'],8,field))
    undo=keep.install(fun,bc,x,y,p,settings,field,balanced=True)
    accepted=0
    try:
        h=np.diff(x)
        # Use the guarded original col/J factory, retaining the whole physical affine boundary.
        col,jac=_bvp.prepare_sys(n,len(x),k,fun,bc,settings['fun_jac'],settings['bc_jac'],x,h)
        def evaluate(Y,P):
            cr,ym,f,fm=col(Y,P);br=bc(Y[:,0],Y[:,-1],P)
            w=np.max(abs(cr)/(h*(1+abs(fm))))*30/tol
            b=np.max(abs(br))/bc_tol
            return max(float(w),float(b)),(cr,ym,f,fm,br)
        for i in range(3):
            merit,data=evaluate(y,p);cr,ym,f,fm,br=data
            if merit<1:break
            A=jac(y,p,ym,f,fm,br)
            factor=domain.splu(A);res=np.r_[cr.ravel(order='F'),br];direction=factor.solve(res)
            dy=direction[:n*len(x)].reshape((n,len(x)),order='F');dp=direction[n*len(x):]
            trials=[];ret=None
            for back in range(16):
                alpha=2.**(-back);Y=y-alpha*dy;P=p-alpha*dp
                try:new,_=evaluate(Y,P)
                except FloatingPointError as exc:
                    trials.append(dict(alpha=alpha,domain=str(exc)));continue
                trials.append(dict(alpha=alpha,actual_collocation_and_BC_ratio=new))
                if new<(1-.2*alpha)*merit:
                    ret=Y,P,new,alpha;break
            del factor,A
            if ret is None:
                save('physical-no-descent-%02d'%i,x,y,p,dict(original_ratio=merit,trials=trials))
                if accepted==0:raise ArithmeticError('The full balanced direction produced no physical residual decrease')
                break
            y,p,new,alpha=ret;accepted+=1
            _,_,_,_,_,next_rms=raw(x,y,p)
            save('physical-descent-%02d'%i,x,y,p,dict(old_ratio=merit,new_ratio=new,alpha=alpha,
                 original_five_point_RMS=float(next_rms.max()),still_over_tol=int((next_rms>tol).sum()),trials=trials))
    finally:undo()
    return bound,bc,x,y,p
