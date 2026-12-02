"""Consistent derivatives of one original-span, fixed-ray radial section.

The scalar third-variation contractions require one extra streaming quadrature
pass. No third-order displacement tensor is assembled.
"""
from types import SimpleNamespace

import numpy as np
from scipy.sparse.linalg import splu

from amplitude_free_spline import FreeShell
from amplitude_native_quadrature import NativeQuadrature
from amplitude_native_tangent import _block_reference
from amplitude_stability import _border, _equilibrate, _rows


def _adjoint(mats,fields):
    return sum(A.T@fields[:,j].ravel() for j,A in enumerate(mats))


def block_derivatives(model,x,v,natural,mats,weights,step):
    """Return g_h, v·H_h v and T[.,v,v] at two centered material increments."""
    ref=_block_reference(natural.reshape(-1,6,3),weights,model)
    h=model.h_mm
    refh=SimpleNamespace(**{**vars(ref),"cm":ref.cm/h,"cb":3*ref.cb/h})
    D=mats[1:]
    y=natural.reshape(-1,6,3)[:,1:]+np.stack([(A@x).reshape(-1,3) for A in D],axis=1)
    yv=np.stack([(A@v).reshape(-1,3) for A in D],axis=1)
    delta=1e-25
    complex_y=y.astype(complex)+1j*delta*yv
    fh=FreeShell._point(refh,complex_y)[1]
    gh=_adjoint(D,fh.real)
    hhvv=float(np.sum(yv*(fh.imag/delta)))
    third=[]
    for step_c in (step,step/2):
        plus=FreeShell._point(ref,complex_y+step_c*yv)[1].imag
        minus=FreeShell._point(ref,complex_y-step_c*yv)[1].imag
        third.append(_adjoint(D,(plus-minus)/(2*step_c*delta)))
    return gh,hhvv,third


def thickness_response(H,B,gh):
    """Solve the differentiated fixed-controls stationarity equation."""
    B,_=_rows(B,H.shape[0])
    K=_border(H,B)
    equilibrated,scale=_equilibrate(K)
    rhs=np.r_[-gh,np.zeros(len(B))]
    z=scale*splu(equilibrated).solve(scale*rhs)
    err=float(np.linalg.norm(K@z-rhs)/max(1e-30,np.linalg.norm(rhs)))
    if not np.all(np.isfinite(z)) or err>5e-5:
        raise ArithmeticError("thickness response failed the bordered residual check")
    return z[:H.shape[0]],err


def reduced_jacobian(model,x,v,H,k,step,order,n_angle,quadrature_config):
    if step<=0 or x.shape!=(model.n,) or v.shape!=x.shape:
        raise ValueError("positive amplitude increment and two displacement coefficient vectors required")
    plan=NativeQuadrature(model.geometry,order,n_angle,quadrature_config)
    gh=np.zeros(model.n)
    tv=[np.zeros(model.n),np.zeros(model.n)]
    hhvv=0.
    for side in (1,-1):
        for chart in ("shoulder","cap"):
            q,w,u,wu=plan.integration(chart,side)
            batch=max(1,2048//len(u))
            for lo in range(0,len(q),batch):
                sl=slice(lo,lo+batch)
                natural,mats=model.evaluation_design(chart,side,q[sl],u)
                g,hvv,t=block_derivatives(model,x,v,natural,mats,np.outer(w[sl],wu).ravel(),step)
                gh+=g
                hhvv+=hvv
                tv[0]+=t[0]
                tv[1]+=t[1]
    xh,err=thickness_response(H,model.constraints,gh)
    fh=float(v@gh)
    jacobians=[np.array([[k,fh],[float(v@t),float(hhvv+xh@t)]]) for t in tv]
    if not all(np.isfinite(j).all() for j in jacobians):
        raise ArithmeticError("nonfinite original-span fold Jacobian")
    return jacobians,dict(steps_mm=[step,step/2],thickness_kkt_relative_residual=err,
            native_quadrature_identity=plan.metadata()["integration_sha256"],
            hessian_partial_thickness_contraction_N_per_mm2=hhvv,
            third_h_response_contraction_N_per_mm2=float(xh@tv[1]),
            jacobian_coarse=jacobians[0].tolist(),jacobian_half=jacobians[1].tolist())
