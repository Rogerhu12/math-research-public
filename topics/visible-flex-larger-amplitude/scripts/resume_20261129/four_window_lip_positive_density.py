"""R858 four true moment windows, reserved arclength, and a direct fixed-trace density differential."""
from functools import lru_cache
import numpy as np

from density_lip_controls import base_angles


LENGTH = .90
RESERVED_RADIUS = .17
WINDOW_ANGLE = .004
BACKGROUND_WINDOW_ANGLE = .020
POSITIVE_FLOOR = .0001
SMOOTH_MARGIN = .001


def clock_turn(t):
    return 1.0 - (1.0-t)**5 * (1.0+5.0*t)


def material_at_turn(phi):
    left, right = 0., 1.
    goal = 2.*phi/np.pi
    for _ in range(55):
        t = .5*(left+right)
        if clock_turn(t) < goal:
            left = t
        else:
            right = t
    return .38*.5*(left+right)


@lru_cache(maxsize=16)
def window_nodes(subdivisions):
    # Both the four physical closure windows and their smoother background
    # have their own nodes in actual turn angle, in addition to the original
    # full transverse grid. They use the same trapezoid weights as the field.
    nodes = [0., .38, .62, 1.]
    for width in (WINDOW_ANGLE,BACKGROUND_WINDOW_ANGLE):
        for local in np.linspace(0.,width,subdivisions+1):
            for phi in (local,.5*np.pi-local):
                s = material_at_turn(phi)
                nodes.extend((s,1.-s))
    return np.unique(np.round(nodes,14))


def quadrature(original_nodes, subdivisions):
    s = np.unique(np.round(np.r_[original_nodes,window_nodes(subdivisions)],14))
    h = np.diff(s)
    w = np.zeros_like(s)
    w[:-1] += h/2.
    w[1:] += h/2.
    return s,w


def continuous_matrix(theta):
    # Uniform polynomial moment identity for B=630*t^4*(1-t)^4 on [0,1].
    val = 1.+0.j
    term = 1.+0.j
    for k in range(1,13):
        term *= (1j*WINDOW_ANGLE/k)*(k+4.)/(k+9.)
        val += term
    C,S,c = val.real,val.imag,np.cos(theta)
    return np.array([[1.,1.,1.,1.],[C,S,-S,-C],[c*S,c*C,c*C,c*S],[S,C,-C,-S]])


def actual_windows(s, w, phi, phis, width):
    distances = (phi,.5*np.pi-phi,phi-.5*np.pi,np.pi-phi)
    where = (s<=.38,s<=.38,s>=.62,s>=.62)
    rows = []
    for distance, allowed in zip(distances,where):
        a = np.clip(distance/width,0.,1.)
        b = np.where(allowed,630.*a**4*(1.-a)**4*abs(phis)/width,0.)
        mass = w@b
        if not np.isfinite(mass) or mass<=0.:
            raise ArithmeticError("actual quadrature missed an original positive window")
        rows.append(b/mass)
    return np.stack(rows,axis=1)


class WindowGeometry:
    def __init__(self, s, w, theta):
        self.s,self.w,self.theta = s,w,theta
        phi,phis,eta,etas = base_angles(s,theta)
        self.T = np.stack((np.cos(phi),np.sin(phi)*np.cos(eta),np.sin(phi)*np.sin(eta)),axis=1)
        self.speed = np.hypot(phis,np.sin(phi)*etas)
        self.axis = np.array([1.,1.,1.,1./np.sin(theta)])
        self.U = np.column_stack((np.ones_like(s),self.T))*self.axis
        self.weighted_U = self.U*w[:,None]
        self.B = actual_windows(s,w,phi,phis,WINDOW_ANGLE)
        self.background_B = actual_windows(s,w,phi,phis,BACKGROUND_WINDOW_ANGLE)
        self.V = self.weighted_U.T@self.B
        self.broad_V = self.weighted_U.T@self.background_B
        self.inverse = np.linalg.solve(self.V,np.eye(4))
        self.broad_inverse = np.linalg.solve(self.broad_V,np.eye(4))
        self.broad_scaled_condition = float(np.linalg.cond(self.broad_V,np.inf))
        self.reserved = RESERVED_RADIUS*self.speed
        self.reserved_trapezoid_moments = self.weighted_U.T@self.reserved
        self.reserved_moments = RESERVED_RADIUS*np.array([np.pi+2.*theta,0.,2.*(np.cos(theta)+np.sin(theta)),0.])
        self.floor_moments = POSITIVE_FLOOR*np.sum(self.weighted_U,axis=0)
        self.scaled_condition = float(np.linalg.cond(self.V,np.inf))
        self.physical_condition = float(np.linalg.cond(self.V/self.axis[:,None],np.inf))
        self.matrix_error = float(np.max(abs(self.V-continuous_matrix(theta))))


@lru_cache(maxsize=20)
def geometry(nodes, weights, theta):
    return WindowGeometry(np.asarray(nodes),np.asarray(weights),theta)


def positive_scale(q,delta):
    y=(q-1.+2.*delta)/delta
    h=np.zeros_like(y)
    hp=np.zeros_like(y)
    yes=y>0.
    inv=1./y[yes]
    e=np.exp(-inv)
    h[yes]=y[yes]*e
    hp[yes]=e*(1.+inv)
    return 1./(1.+delta*np.sum(h,axis=0)),hp


class Density:
    """Fixed true tangent, q right-hand sides, and one measured four-column solve."""
    def __init__(self,s,w,D,theta,log_weight,delta=SMOOTH_MARGIN):
        g=self.geometry=geometry(tuple(s),tuple(w),float(theta))
        self.w=g.w[:,None]
        self.delta=float(delta)
        target=np.column_stack((np.full(len(D),LENGTH),D)).T*g.axis[:,None]
        residual=target-g.reserved_moments[:,None]
        self.alpha=g.inverse@residual
        # Direct, broader positive starting density. Its own four actual
        # sampled moments are solved before fitting, with a positive floor.
        broad=g.broad_inverse@(residual-g.floor_moments[:,None])
        if min(np.min(self.alpha),np.min(broad))<=0.:
            raise ArithmeticError("true four-window target or positive broad initial density lost its margin")
        self.minimum_broad_background_mass=float(np.min(broad))
        baseline=POSITIVE_FLOOR+g.background_B@broad
        self.sigma=baseline*np.exp(log_weight)
        self.D=g.inverse@(g.weighted_U.T@self.sigma)
        self.gamma,hp=positive_scale(self.D/self.alpha,self.delta)
        self.gamma_gradient=-self.gamma[None,:]**2*hp/self.alpha
        self.coefficients=self.alpha-self.gamma[None,:]*self.D
        self.positive_part=self.sigma-g.B@self.D
        self.residual_density=self.gamma[None,:]*self.sigma+g.B@self.coefficients
        self.p=g.reserved[:,None]+self.residual_density
        if np.min(self.coefficients)<=0. or not np.all(np.isfinite(self.p)):
            raise ArithmeticError("nonpositive or nonfinite explicit physical window density")
        # The inherited fixed trace integrates the .17 spherical-arclength
        # reservation analytically in both its length and position primitive.
        mismatch=(g.reserved_moments[:,None]+g.weighted_U.T@self.residual_density-target)/g.axis[:,None]
        self.trapezoid_four_residuals=np.max(abs((g.weighted_U.T@self.p-target)/g.axis[:,None]),axis=1)
        self.four_residuals=np.max(abs(mismatch),axis=1)
        self.error=float(np.max(np.linalg.norm(mismatch[1:,:],axis=0)))
        self.minimum_density_excess=float(np.min(self.p-g.reserved[:,None]))
        self.minimum_singular=float(np.linalg.svd(g.V,compute_uv=False)[-1])
        self.physical_minimum_singular=float(np.linalg.svd(g.V/g.axis[:,None],compute_uv=False)[-1])
        self.minimum_actual_mass=float(np.min(self.coefficients))
        self.remaining_margin=self.alpha.T
        self.lam=np.ones(len(D))
        self.c=self.coefficients.T
        self.recovered_angles=0

    def forward(self,dT,dlog,dspeed):
        # Only the scalar density word varies, the full spherical trace is fixed.
        return self.forward_log(dlog)

    def transpose(self,force):
        log=self.transpose_log(force)
        return np.zeros(force.shape+(3,)),log,np.zeros_like(log)

    def forward_log(self,dlog):
        g=self.geometry
        dsigma=self.sigma*dlog
        dD=g.inverse@(g.weighted_U.T@dsigma)
        dgamma=np.sum(self.gamma_gradient*dD,axis=0)
        return self.gamma[None,:]*(dsigma-g.B@dD)+self.positive_part*dgamma[None,:]

    def transpose_log(self,fp):
        g=self.geometry
        v=-self.gamma[None,:]*(g.B.T@fp)
        v+=self.gamma_gradient*np.sum(fp*self.positive_part,axis=0)
        return self.sigma*(self.gamma[None,:]*fp+g.weighted_U@(g.inverse.T@v))
