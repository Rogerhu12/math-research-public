"""Local free-shell relaxation on a fixed material azimuth ray, including C=0.

The eight-row fixed-(qx,qy) model supplies material/consistent tangents. All
state vectors stay in its body frame. Only scalar stability records leave the
routine. The caller controls continuation step size and initialization.
"""
import numpy as np
from scipy import linalg as la
from scipy.sparse.linalg import splu
from amplitude_stability import _border, _equilibrate, _rows, lowest_mode, stable_tangent


class EqualitySystem:
    def __init__(self,model,rows):
        self.model = model
        self.rows,self.norms = _rows(rows,model.n)
        self.Q = la.orth(self.rows.T)
        self.corrector = self.rows.T@la.inv(self.rows@self.rows.T)
        self.reference = self.factor(model.reference_hessian)

    def factor(self,H):
        K,d = _equilibrate(_border(H,self.rows))
        return splu(K),d

    def tangent_solve(self,factor,r):
        f,d = factor
        rhs = np.r_[r,np.zeros(len(self.rows))]
        return (d*f.solve(d*rhs))[:self.model.n]

    def project(self,g):
        return g-self.Q@(self.Q.T@g)

    def fix(self,x,target):
        return x+self.corrector@(target/self.norms-self.rows@x)

    def residual(self,g):
        r = self.project(g)
        z = self.tangent_solve(self.reference,r)
        return float(np.sqrt(max(0.,r@z))),z

    def direction(self,r,H):
        for mu in (0.,.01,.1,1.,10.,100.,1000.):
            try:
                v = self.tangent_solve(self.factor(H+mu*self.model.reference_hessian),-r)
                if r@v < -1e-16*la.norm(r)*la.norm(v):
                    return v
            except (RuntimeError,ValueError):
                pass
        return self.tangent_solve(self.reference,-r)


def _escape(model,x,mode,eligible=None):
    size = la.norm((model.position_basis@mode).reshape(-1,3),axis=1).max()
    if size<=0:
        return None
    f = model.value(x)[0]
    best,energy = None,f
    for step in (.001,.005,.025,.1,.4,1.):
        for sign in (-1.,1.):
            trial = x+(sign*step/size)*mode
            if eligible is not None and not eligible(trial):
                continue
            ft = model.value(trial)[0]
            if ft < energy-1e-14*max(1.,abs(f)):
                best,energy = trial,ft
    return best


def check_fixed_minimum(model,x,alpha_deg,fraction,*,tolerance=2e-5,max_escapes=4):
    """Follow any verified negative fixed-amplitude mode to a lower stationary point."""
    system = EqualitySystem(model,model.constraints)
    cur,escapes = np.asarray(x).copy(),[]
    for i in range(max_escapes+1):
        rec = model.record(cur,alpha_deg,fraction)
        r,_ = system.residual(model.value(cur)[1])
        rec.update(projected_gradient_dual_norm=r,stable_fixed_C=False,
                   converged=bool(r<=tolerance),escapes=escapes)
        if r>tolerance:
            rec["stability_reason"] = "conditional stationarity unresolved"
            return cur,rec
        H = model.hessian(cur)
        inertia = stable_tangent(H,system.rows,model.reference_hessian)
        rec["section_inertia"] = inertia
        if inertia["negative"]==0:
            rec["stable_fixed_C"] = not inertia["near_zero"]
            rec["stability_reason"] = ("positive computed tangent" if rec["stable_fixed_C"]
                                       else "unresolved null tangent")
            return cur,rec
        lam,mode = lowest_mode(H,system.rows,model.reference_hessian)
        rec["min_dimensionless_tangent"] = lam
        trial = _escape(model,cur,mode)
        if trial is None or i==max_escapes:
            rec["stability_reason"] = "negative tangent; descent unresolved"
            rec["converged"] = False
            return cur,rec
        escapes.append(dict(eigenvalue=lam,before_J=rec["U_J"],trial_J=model.value(trial)[0]/1000))
        cur,_ = model.solve(alpha_deg,fraction,initial=trial,tolerance=tolerance)


class OrientationShell:
    def __init__(self,model):
        self.model = model
        self.full = EqualitySystem(model,model.constraints)

    def solve(self,alpha_deg,initial=None,*,maxiter=90,tolerance=2e-5,stability=True):
        m = self.model
        theta = np.deg2rad(2*alpha_deg)
        e = np.array([np.cos(theta),np.sin(theta)])
        s = np.array([-e[1],e[0]])
        ray = EqualitySystem(m,np.vstack((m.G,s@m.A)))
        rt = np.r_[np.zeros(len(m.G)),-s@m.q0]
        zero = np.r_[np.zeros(len(m.G)),-m.q0]
        cur = m.seed(alpha_deg,1.) if initial is None else np.asarray(initial).copy()
        cur = ray.fix(cur,rt)
        def amplitude(x):
            return float(e@(m.q0+m.A@x))
        active = amplitude(cur)<=1e-10
        if active:
            cur = self.full.fix(cur,zero)
        escapes,reason = [],"iteration limit"
        stable,residual,eigmin,inertia = None,np.inf,None,None
        cgrad = ray.project(e@m.A)
        compliance = float(cgrad@ray.tangent_solve(ray.reference,cgrad))
        if compliance<=0:
            raise ArithmeticError("singular radial control")
        force_tol = tolerance/np.sqrt(compliance)
        for i in range(maxiter+1):
            system = self.full if active else ray
            f,g = m.value(cur)
            r = system.project(g)
            residual,fallback = system.residual(g)
            force = None
            if active:
                eta = la.lstsq(self.full.rows.T,g,check_finite=False)[0]/self.full.norms
                force = float(eta[-2:]@e)
            if residual<=tolerance:
                if active and force < -force_tol:
                    active = False
                    continue
                if stability:
                    # Weak complementarity needs the whole ray tangent. The
                    # critical half-cone contains one sign of every radial mode.
                    critical = ray if active and force<=force_tol else system
                    H = m.hessian(cur)
                    inertia = stable_tangent(H,critical.rows,m.reference_hessian)
                    if inertia["negative"]:
                        eigmin,mode = lowest_mode(H,critical.rows,m.reference_hessian)
                        trial = _escape(m,cur,mode,lambda y:amplitude(y)>=-1e-11)
                        if trial is not None and len(escapes)<4 and i<maxiter:
                            escapes.append(dict(eigenvalue=eigmin,before_J=f/1000,
                                                trial_J=m.value(trial)[0]/1000))
                            cur,active = trial,amplitude(trial)<=1e-10
                            continue
                        stable,reason = False,"negative tangent; descent unresolved"
                        break
                    stable = not inertia["near_zero"]
                    reason = "positive computed critical tangent" if stable else "unresolved critical tangent"
                else:
                    reason = "first-order stationarity"
                break
            if i==maxiter:
                break
            step = system.direction(r,m.hessian(cur))
            dc = float((e@m.A)@step)
            if not active and amplitude(cur)<=1e-10 and dc<=0:
                step,dc = -fallback,float((e@m.A)@(-fallback))
            tmax = 1. if active or dc>=0 else min(1.,max(0.,-amplitude(cur)/dc))
            if tmax<1e-14:
                active,cur = True,self.full.fix(cur,zero)
                continue
            slope = r@step
            for j in range(32):
                t = tmax*2.**(-j)
                trial = system.fix(cur+t*step,zero if active else rt)
                ft = m.value(trial)[0]
                if np.isfinite(ft) and ft<=f+1e-4*t*slope+1e-13*max(1.,abs(f)):
                    cur = trial
                    if not active and amplitude(cur)<=1e-10 and dc<0:
                        cur,active = self.full.fix(cur,zero),True
                    break
            else:
                reason = "line search"
                break
        rec = m.record(cur,alpha_deg,amplitude(cur)/m.C0)
        rec.update(converged=bool(residual<=tolerance and reason in
                    ("positive computed critical tangent","first-order stationarity")),
                   orientation_stable=stable,orientation_termination=reason,
                   orientation_iterations=i,active_zero=bool(active),
                   orientation_dual_residual=residual,boundary_radial_force_tolerance_N=force_tol,
                   critical_tangent_inertia=inertia,escape_eigenvalue=eigmin,orientation_escapes=escapes)
        return cur,rec
