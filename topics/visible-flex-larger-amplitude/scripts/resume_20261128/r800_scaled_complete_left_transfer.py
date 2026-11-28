"""Periodic scaled Gauss–Codazzi / Gauss–Weingarten evolution on the R800 meridian.

All six unknowns are divided by epsilon=Lambda-1. The local coordinates are
(radial x, outward head height, radial z). Frame and position are independent
unknowns. The field used by the sphere is differentiated from its position.
"""
from functools import lru_cache

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import BPoly

import r796_spindle_cap_complete_lever as g
from r742_tilted_disk_two_jets import J, gather, trig
from r788_periodic_central_gauss_codazzi import angular, project

LENGTH = g.old.L
STOP = LENGTH - g.LEFT


def scalar(x):
    return float(np.asarray(x).item())


def sinc_half(x):
    # sin(x)/x. On every intended cap |x|<.021, including Lambda=12.
    # Sixth nonconstant even term leaves absolute error <4e-36 there.
    s = x*x
    return 1+s*(-1/6+s*(1/120+s*(-1/5040+s*(1/362880+
               s*(-1/39916800+s/6227020800)))))


def cap_delta(x, z, epsilon, amplitude, order):
    """Cartesian cap displacement divided by epsilon, including both derivatives.

    lambda-1=epsilon*amplitude remains an independent word even when the sum
    1+epsilon*amplitude rounds back to one. Vertical quadrature uses a
    rationalized integrand. The returned jet is finite also at zero amplitude.
    """
    tau = epsilon*amplitude
    lam = 1+tau
    sy = g.root(1-z*z/(g.A*g.A))
    v = g.asin(x/(g.A*sy))
    half = -.5*tau/lam*v
    c, s = trig(v+half)
    sin_v = trig(v)[1]
    sinc = sinc_half(half)
    radius2 = (x*x+z*z)/(g.A*g.A)
    base_height = -radius2/(1+g.root(1-radius2))
    dx = g.A*amplitude*sy*(sin_v-v*c*sinc)
    dh = g.A*amplitude*(base_height+sy*v*s*sinc)
    dz = J(np.zeros_like(z.v))
    nodes, weights = g.rule(order)
    for node, weight in zip(nodes, weights):
        q2 = (node*z/g.A)*(node*z/g.A)
        h = q2/(1-q2)
        integrand = -amplitude*(2+tau)*h/(1+g.root(1-tau*(2+tau)*h))
        dz = dz+weight*integrand
    return gather((dx, dh, z*dz), len(np.atleast_1d(x.v)))


def local_profile(y, order):
    """J-valued r,H for any batch with one meridional region."""
    if np.all(y.v <= LENGTH):
        b = LENGTH-y
        p, d = g.old.smooth_curve(b, LENGTH, g.old.HEAD, g.SM, order)
        r = g.R-d
        h = (g.R*g.R-r*r)/(g.root(g.A*g.A-r*r)+np.sqrt(g.A*g.A-g.R*g.R))
        return r,p+h
    if np.any(y.v < LENGTH):
        raise ValueError("split the batch at the roll-sleeve join")
    xi = y-LENGTH
    r = g.old.radius(xi+g.LEFT)
    return r,-xi


@lru_cache(maxsize=8192)
def metric(y,order):
    r,h = local_profile(J(np.array([y]),a=1.),order)
    r, ry, ryy = (scalar(x) for x in (r.v,r.a,r.aa))
    hy,hyy = scalar(h.a),scalar(h.aa)
    E = ry*ry+hy*hy
    B = r*hy/np.sqrt(E)
    Db = (ry*hyy-hy*ryy)/np.sqrt(E)
    gamma = (ry*ryy+hy*hyy)/E
    return r,ry,hy,E,B,Db,ry/r,r*ry/E,gamma


def original_frame(th,q):
    r,ry,hy,E = q[:4]
    co,si = np.cos(th),np.sin(th)
    radial = np.column_stack((co,np.zeros_like(co),si))
    U = r*np.column_stack((-si,np.zeros_like(co),co))
    axis = np.array([0.,1.,0.])
    V = ry*radial+hy*axis
    normal = (-hy*radial+ry*axis)/np.sqrt(E)
    return U,V,normal


def initial(theta,epsilon,amp,order):
    q = metric(0.,order)
    r,ry,hy,E,B = q[:5]
    U,V,n = original_frame(theta,q)
    angle = J(theta,s=1.)
    radial = J(np.full_like(theta,r),a=1.)
    c,s = trig(angle)
    jet = cap_delta(radial*c,radial*s,epsilon,amp,order)
    f,du,dv = (jet[:,i] for i in range(3))
    dn = (np.cross(du,V)+np.cross(U,dv)+epsilon*np.cross(du,dv))/(r*np.sqrt(E))
    T = (r/g.A*s.v)**2
    tau = epsilon*amp
    # 1-lambda**2*T is formed without rounding tiny tau out of its effect.
    den = (1-T)-tau*(2+tau)*T
    ratio = (1+tau)*np.sqrt((1-T)/den)
    dj = amp*(2+tau)/(den*(1+ratio))
    di = -dj/ratio
    ell = B*(dj*c.v**2+di*(1-(r/g.A)**2)*s.v**2)/(1-T)
    mixed = B*(dj-di)*s.v*c.v/(r*(1-T))
    return np.column_stack((ell,mixed,f,du,dv,dn))


class ScaledTransfer:
    """Fourier Galerkin state; no viscosity, clipping or switch on K."""
    def __init__(self,epsilon,amp,modes,substeps,order,rtol,atol):
        if epsilon<=0 or not 0<=amp<=1 or modes<3 or substeps<2:
            raise ValueError("invalid stretch, phase or grid")
        self.epsilon,self.amp,self.order = float(epsilon),float(amp),int(order)
        self.n,self.pad = 2*modes+1,4*modes+1
        self.theta = 2*np.pi*np.arange(self.pad)/self.pad
        self.freq = np.arange(modes+1)
        self.min_abs_l = np.inf
        self.steps,self.nfev = 0,0
        self.frame_gradient_defect = 0.
        self.scaled_max = np.zeros(14)
        high = 8*modes+1
        state = project(initial(2*np.pi*np.arange(high)/high,epsilon,amp,order),self.n)
        edges = [0.,g.SM,LENGTH-g.SM,LENGTH,LENGTH+.30,STOP]
        partitions = [np.linspace(a,b,substeps+1) for a,b in zip(edges[:-1],edges[1:])]
        knots = np.unique(np.r_[np.concatenate(partitions),LENGTH+.30+
                          g.old.FLARE*np.array([.5-1/np.sqrt(12),.5,.5+1/np.sqrt(12)])])
        values = []
        def record(y,mem):
            rhs = self.rhs(y,mem.ravel()).reshape(self.n,14)
            self.scaled_max = np.maximum(self.scaled_max,np.max(np.abs(mem),axis=0))
            self.frame_gradient_defect = max(self.frame_gradient_defect,
                float(np.max(np.abs(angular(mem[:,2:5])-mem[:,5:8]))))
            values.append([np.fft.rfft(v,axis=0)/self.n
                           for v in (mem[:,2:5],mem[:,8:11],rhs[:,8:11])])
        record(knots[0],state)
        for lo,hi in zip(knots[:-1],knots[1:]):
            sol = solve_ivp(self.rhs,(lo,hi),state.ravel(),method="DOP853",rtol=rtol,
                            atol=atol,max_step=hi-lo)
            self.nfev += sol.nfev
            self.steps += len(sol.t)-1
            if not sol.success or sol.t[-1]!=hi:
                raise ArithmeticError(f"scaled transfer stopped at y={sol.t[-1]}: {sol.message}")
            state = sol.y[:,-1].reshape(self.n,14)
            record(hi,state)
        self.endpoint = state
        poly = BPoly.from_derivatives(knots,values,extrapolate=False)
        self.polys = (poly,poly.derivative(1),poly.derivative(2))

    def rhs(self,y,flat):
        state = project(flat.reshape(self.n,14),self.pad)
        ell,m = state[:,0],state[:,1]
        df,du,dv,dn = np.split(state[:,2:],4,axis=1)
        q = metric(float(y),self.order)
        r,ry,hy,E,B,Db,mu,nu,gamma = q
        U,V,n = original_frame(self.theta,q)
        eps = self.epsilon
        L = B+eps*ell
        self.min_abs_l = min(self.min_abs_l,float(np.min(np.abs(L))))
        if np.any(L==0) or not np.all(np.isfinite(state)):
            raise ArithmeticError(f"singular or nonfinite Gauss state at y={y}")
        nd = (eps*m*m-Db*ell)/L
        N = Db+eps*nd
        axis_n = n+eps*dn
        Ly = angular(m)+mu*ell+nu*nd
        My = angular(nd)+(gamma-mu)*m
        Uy = mu*du+m[:,None]*axis_n
        Vy = gamma*dv+nd[:,None]*n+N[:,None]*dn
        ny = -m[:,None]*(U+eps*du)/(r*r)-(nd[:,None]*V+N[:,None]*dv)/E
        return project(np.column_stack((Ly,My,dv,Uy,Vy,ny)),self.n).ravel()

    def tensor(self,e,y):
        """d_e^i d_y^j of the single interpolated scaled position, i,j<=2."""
        e,y = np.broadcast_arrays(e,y)
        e,y = e.ravel(),y.ravel()
        k = self.freq
        ph = np.exp(1j*e[:,None]*k/g.R)*(2-(k==0))
        arg,inv = np.unique(y,return_inverse=True)
        out = np.empty((3,3,len(e),3))
        for j,poly in enumerate(self.polys):
            coeff = poly(arg)[inv]
            for i in range(3):
                out[i,j] = np.real(np.einsum("nk,nkd->nd",ph*(1j*k/g.R)**i,coeff))
        return out


@lru_cache(maxsize=96)
def transfer(epsilon,amp,modes,substeps,order,rtol,atol):
    return ScaledTransfer(epsilon,amp,modes,substeps,order,rtol,atol)
