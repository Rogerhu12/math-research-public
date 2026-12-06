"""A compact horizontal normal graph with a complete Cartesian two-jet."""
import numpy as np
from scipy.interpolate import BSpline


def smooth(t):
    x = np.clip(t, 0., 1.)
    return (x**3*(10.+x*(-15.+6.*x)),
            30.*x*x*(1.-x)**2, 60.*x*(1.-x)*(1.-2.*x))


class Graph:
    def __init__(self, center, outward, zrange, tangentrange, depth, n_z=12, n_v=12):
        self.center = np.asarray(center, dtype=float)
        self.e = np.asarray(outward, dtype=float).copy()
        self.e[2] = 0.
        self.e /= np.linalg.norm(self.e)
        self.tangent = np.array([-self.e[1], self.e[0], 0.])
        self.vertical = np.array([0., 0., 1.])
        self.frame = np.array([self.vertical, self.tangent, self.e])
        self.domains = [zrange, tangentrange]
        self.bases = []
        for span, n in zip(self.domains, (n_z, n_v)):
            k = 5
            knots = np.r_[np.full(k, span[0]), np.linspace(*span, n-k+1),
                          np.full(k, span[1])]
            self.bases.append(BSpline(knots, np.eye(n)[:, 3:-3], k, extrapolate=False))
        self.depth = float(depth)
        self.shape = (n_z-6, n_v-6)
        self.size = int(np.prod(self.shape))

    def lipschitz_along_outward(self, co):
        # The in-plane B-splines are nonnegative with sum at most one.
        return 15.*np.max(np.abs(co))/(4.*self.depth)

    def read_basis(self, X):
        X = np.atleast_2d(X)
        z = X[:, 2]
        v = (X-self.center)@self.tangent
        s = (X-self.center)@self.e
        # Flat throughout the central half-thickness; C2 cutoff at full depth.
        t = 2.*(1.-np.abs(s)/self.depth)
        gt, dt, ddt = smooth(t)
        ds = -2.*np.sign(s)/self.depth
        gd = [gt, dt*ds, ddt*ds*ds]
        bz, bv = [[np.nan_to_num(b(x, nu=j)) for j in range(3)]
                  for b, x in zip(self.bases, (z, v))]
        def item(i,j,k):
            return (bz[i][:,:,None]*bv[j][:,None,:]*gd[k][:,None,None]).reshape(len(X),-1)
        b = item(0,0,0)
        db = np.stack((item(1,0,0), item(0,1,0), item(0,0,1)), axis=2)
        d2b = np.empty((len(X),self.size,3,3))
        for a in range(3):
            for c in range(a,3):
                deg = tuple((a==j)+(c==j) for j in range(3))
                d2b[:,:,a,c] = d2b[:,:,c,a] = item(*deg)
        return b, db@self.frame, np.einsum('ai,nmab,bj->nmij',self.frame,d2b,self.frame,
                                            optimize=True)

    def apply(self, W, co):
        result = np.asarray(W).copy()
        co = np.asarray(co).reshape(-1)
        pts = W[0]
        v = (pts-self.center)@self.tangent
        d = (pts-self.center)@self.e
        (z0,z1),(v0,v1) = self.domains
        ids = np.flatnonzero((pts[:,2]>z0)&(pts[:,2]<z1)&(v>v0)&(v<v1)&(abs(d)<self.depth))
        for start in range(0, len(ids), 256):
            sl = ids[start:start+256]
            b,db,d2b = self.read_basis(W[0,sl])
            f = b@co
            g = np.einsum('nmi,m->ni',db,co)
            H = np.einsum('nmij,m->nij',d2b,co)
            result[0,sl] += f[:,None]*self.e
            for i in (1,2):
                result[i,sl] += np.einsum('ni,ni->n',g,W[i,sl])[:,None]*self.e
            for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
                alpha = (np.einsum('ni,ni->n',g,W[k,sl])+
                         np.einsum('ni,nij,nj->n',W[i,sl],H,W[j,sl]))
                result[k,sl] += alpha[:,None]*self.e
        return result


def curvature_rows(field, X, N, principal, kappa):
    """Shape differential in the caller's sign convention II=-N dot D2X."""
    _, grad, hess = field.read_basis(X)
    nu = N@field.e
    gN = np.einsum('nmi,ni->nm',grad,N)
    gV = np.einsum('nmi,ni->nm',grad,principal)
    hVV = np.einsum('ni,nmij,nj->nm',principal,hess,principal)
    return (nu[:,None]*(kappa[:,None]*gN-hVV)
            -2.*(kappa*(principal@field.e))[:,None]*gV)


def ordered_rows(field, X, Y, N, flip_x, flip_y, sign, radius):
    """First variation of 2*s*r*N(X).(Y-X)-|Y-X|^2."""
    d = Y*flip_y-X*flip_x
    f0,grad,_ = field.read_basis(X)
    f1,_,_ = field.read_basis(Y)
    nu = N@field.e
    dsource = d*flip_x
    dt = dsource-np.einsum('ni,ni->n',dsource,N)[:,None]*N
    df = f1-f0
    dn = -nu[:,None]*np.einsum('nmi,ni->nm',grad,dt)
    return 2.*sign[:,None]*radius*(dn+nu[:,None]*df)-2.*(d@field.e)[:,None]*df


def ray_rows(field, X, tangent, eigenvalue):
    """Gram eigenvalue differential. tangent is the world-unit eigenvector."""
    _,grad,_ = field.read_basis(X)
    return 2.*(eigenvalue*(tangent@field.e))[:,None]*np.einsum('nmi,ni->nm',grad,tangent)
