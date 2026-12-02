"""Constrained Newton correction with the exact shell Hessian-vector product.

The original full-lobe affine constraint projection and normalized residual
are retained. A current-state material tangent rescales only the inner linear
solve. All accepted steps decrease the original nonlinear Koiter energy or
resolve a floating-point energy tie with a smaller original residual.
"""
import json
import numpy as np
from scipy.linalg import eigh
from q151_ritz import dot, forms
from ritz_tangent import reference_tangent


class HeldHessian:
    def __init__(self, shell, x, ind):
        self.s, self.ind = shell, ind
        phase, self.amp, _ = shell.phase_fields(x[0])
        self.y = shell.g.y0 + phase + x[1]*self.amp + shell.basis.apply(x[2:])
        a,b,self.n,self.j = forms(self.y)
        self.j = np.maximum(self.j,1.e-18)
        _,self.S=shell.invariant([(v-w)/2 for v,w in zip(a,shell.a)],shell.Cm)
        _,self.B=shell.invariant([v-w for v,w in zip(b,shell.b)],shell.Cb)
        _,p,q,r,s,t=self.y
        B=[v[...,None] for v in self.B]
        self.gn=B[0]*r+2*B[1]*s+B[2]*t
        self.normalpart=dot(self.gn,self.n)
        self.gc=(self.gn-self.normalpart[...,None]*self.n)/self.j[...,None]

    def __call__(self, step):
        shell,ind=self.s,self.ind
        v=np.zeros(shell.size);v[ind]=step
        _,dp,dq,dr,ds,dt=shell.basis.apply(v[2:])+v[1]*self.amp
        _,p,q,r,s,t=self.y
        n,j,gc=self.n,self.j,self.gc
        cross=np.cross(dp,q)+np.cross(p,dq)
        dj=dot(cross,n)
        dn=(cross-dj[...,None]*n)/j[...,None]
        _,D=shell.invariant((dot(p,dp),.5*(dot(dp,q)+dot(p,dq)),dot(q,dq)),shell.Cm)
        _,C=shell.invariant((dot(dn,r)+dot(n,dr),dot(dn,s)+dot(n,ds),dot(dn,t)+dot(n,dt)),shell.Cb)
        S,B,D,C=([item[...,None] for item in group] for group in (self.S,self.B,D,C))
        dgn=C[0]*r+2*C[1]*s+C[2]*t+B[0]*dr+2*B[1]*ds+B[2]*dt
        du=dot(dgn,n)+dot(self.gn,dn)
        dgc=(dgn-du[...,None]*n-self.normalpart[...,None]*dn-dj[...,None]*gc)/j[...,None]
        df=np.stack((D[0]*p+D[1]*q+S[0]*dp+S[1]*dq+np.cross(dq,gc)+np.cross(q,dgc),
                     D[1]*p+D[2]*q+S[1]*dp+S[2]*dq+np.cross(dgc,p)+np.cross(gc,dp),
                     C[0]*n+B[0]*dn,2*(C[1]*n+B[1]*dn),C[2]*n+B[2]*dn))
        return np.r_[0.,np.vdot(df,self.amp[1:]).real,shell.basis.adj(df)][ind]


def audit_held_hessian(shell, x, ind, A, H):
    """Compare the constrained action with consecutive Richardson estimates."""
    seed = 15137
    tolerance = 2.e-5
    anchor = 2.e-4
    zz = np.random.default_rng(seed).normal(size=A.shape[1])
    direction = A @ (zz / np.linalg.norm(zz))
    actual = A.T @ H(direction)
    denom = max(1.e-9, np.linalg.norm(actual))
    records = []
    accepted = None
    last_fd = last_richardson = None
    for factor in (512., 256., 128., 64., 32., 16., 8., 4., 2., 1., .5, .25, .125):
        h = anchor * factor
        plus, minus = x.copy(), x.copy()
        plus[ind] += h * direction
        minus[ind] -= h * direction
        gp, gm = shell.value(plus)[1][ind], shell.value(minus)[1][ind]
        centered = A.T @ ((gp - gm) / (2 * h))
        error = float(np.linalg.norm(centered - actual) / denom)
        record = dict(h=h, centeredRelative=error)
        if last_fd is not None:
            change = centered - last_fd
            estimate = centered + change / 3
            re = float(np.linalg.norm(estimate - actual) / denom)
            record.update(centeredChangeRelative=float(np.linalg.norm(change) / denom),
                          richardsonRelative=re)
            if last_richardson is not None:
                stability = float(np.linalg.norm(estimate - last_richardson) / denom)
                record['richardsonChangeRelative'] = stability
                errors = [records[-1]['richardsonRelative'], re, stability]
                if accepted is None and all(np.isfinite(e) and e <= tolerance for e in errors):
                    accepted = [records[-2]['h'], records[-1]['h'], h]
            last_richardson = estimate
        records.append(record)
        last_fd = centered
    audit = dict(seed=seed, centeredAnchor=anchor, tolerance=tolerance,
                 actionNorm=float(np.linalg.norm(actual)), coefficientDirectionNorm=float(np.linalg.norm(direction)),
                 acceptedStepTriple=accepted, steps=records)
    print('HELD_HESSIAN_FD', json.dumps(audit, allow_nan=True), flush=True)
    if accepted is None:
        raise ArithmeticError('Constrained Hessian failed consecutive Richardson checks; see HELD_HESSIAN_FD')
    anchor_error = next(row['centeredRelative'] for row in records if row['h'] == anchor)
    return anchor_error, audit


def correction(shell, x, wh, tol=1.5e-5):
    ind,A,_=wh
    f,g = shell.value(x)
    initial = float(np.max(abs(A.T@g[ind])))
    trace = []
    fd_error = None
    fd_audit = None
    material_eigs = None
    V = None
    for outer in range(12):
        oldres = float(np.max(abs(A.T@g[ind])))
        if oldres<=tol:
            break
        H = HeldHessian(shell,x,ind)
        if fd_audit is None:
            fd_error, fd_audit = audit_held_hessian(shell, x, ind, A, H)
        if V is None or outer in (4,8):
            GN=reference_tangent(shell,x,ind)
            G=A.T@GN@A
            vals,U=eigh((G+G.T)/2)
            floor=max(1.e-13,1.e-11*np.max(abs(vals)))
            V=A@(U/np.sqrt(np.maximum(vals,floor)))
            material_eigs=[float(vals[0]),float(vals[-1]),float(floor)]
            del GN,G,U
        rhs=-(V.T@g[ind]);r=rhs.copy();p=r.copy();z=np.zeros_like(r)
        rho=r@r
        denom0=np.sqrt(rho)
        early_negative=False
        for it in range(320):
            Hp=V.T@H(V@p)
            curvature=p@Hp
            if curvature<=1.e-13*(p@p):
                early_negative=True
                if not it:z=p.copy()
                break
            alpha=rho/curvature
            z+=alpha*p;r-=alpha*Hp
            rn=r@r
            if np.sqrt(rn)<=max(1.e-11,.001*denom0):
                rho=rn
                break
            p=r+(rn/rho)*p;rho=rn
        d=V@z
        slope=g[ind]@d
        if slope>=0 or not np.isfinite(slope):
            d=V@rhs;slope=g[ind]@d
        accepted=False
        for arm in range(30):
            scale=0.5**arm
            trial=x.copy();trial[ind]+=scale*d
            value,grad=shell.value(trial)
            residual=float(np.max(abs(A.T@grad[ind])))
            if np.isfinite(value) and (value<=f+1.e-4*scale*slope or
                    (value<=f+2.e-14*max(1.,abs(f)) and residual<.8*oldres)):
                x,f,g=trial,value,grad
                accepted=True
                break
        trace.append(dict(outer=outer,previousResidual=oldres,energyNmm=float(f),
                          projectedResidual=float(np.max(abs(A.T@g[ind]))),cgIterations=it+1,
                          cgRelative=float(np.sqrt(rho)/max(1.e-20,denom0)),
                          negativeCurvature=bool(early_negative),stepScale=float(scale),accepted=accepted))
        print('HELD_NEWTON',trace[-1],flush=True)
        if not accepted:
            # A quasi-Newton solve in the rebuilt material coordinates can
            # recover when the local elastic Hessian is indefinite.
            retry,obs=shell._original_held_relax(x,(ind,V,None),140)
            fn,gn=shell.value(retry)
            if fn<=f+1.e-13*max(1.,abs(f)) and (fn<f or np.max(abs(A.T@gn[ind]))<oldres):
                x,f,g=retry,fn,gn;V=None
            else:
                break
    final=float(np.max(abs(A.T@g[ind])))
    obs=shell.value(x,True)
    obs.update(iterations=len(trace),converged=final<=2.e-5,
               message='Analytic Hessian constrained Newton correction',
               whitenedGradInf=final,activeGradInf=float(np.max(abs(g[ind]))),
               newton=dict(initialResidual=initial,finalResidual=final,
                   hessianActionCenteredRelative=fd_error,hessianActionAudit=fd_audit,
                   materialMetricSpectrum=material_eigs,history=trace))
    return x,obs


def polish(control, x, angle):
    shell=control.s
    original=shell.relax
    shell._original_held_relax=original
    shell.relax=lambda start,wh,maxiter,bounds:correction(shell,start,wh)
    try:
        return control.step(x,angle,0,False)
    finally:
        shell.relax=original
        del shell._original_held_relax
