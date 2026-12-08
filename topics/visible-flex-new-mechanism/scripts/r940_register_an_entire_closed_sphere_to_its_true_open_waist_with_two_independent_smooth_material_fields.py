"""Two independent smooth material functions on the complete soft polar hemisphere."""
from dataclasses import dataclass
import numpy as np
from scipy.interpolate import BSpline
from registered_seat import smooth


@dataclass
class MaterialDisk:
    join: float
    spans: int = 13
    harmonic: int = 8
    start: float = .10

    def __post_init__(self):
        edges = np.linspace(self.start, self.join, self.spans + 1)
        knots = np.r_[np.repeat(edges[0], 3), edges, np.repeat(edges[-1], 3)]
        n = len(knots) - 4
        self.radial = BSpline(knots, np.eye(n)[:, 3:-3], 3, extrapolate=False)
        self.rows = n - 6
        self.cols = 2 * self.harmonic + 1
        self.shape = (2, self.rows, self.cols)
        self.coeff = np.zeros(self.shape)

    def bases(self, x, angles):
        active = (self.start < x) & (x < self.join)
        xx = np.clip(x, self.start, self.join)
        radial = self.radial(xx) * active[:, None]
        dr = self.radial(xx, 1) * active[:, None]
        freq = np.arange(1, self.harmonic + 1)
        phase = np.outer(angles, freq)
        angular = np.c_[np.ones(len(angles)), np.cos(phase), np.sin(phase)]
        da = np.c_[np.zeros(len(angles)), -np.sin(phase)*freq, np.cos(phase)*freq]
        return radial, dr, angular, da

    def values(self, x, angles):
        radial, dr, angular, da = self.bases(x, angles)
        def apply(a, c, b):
            return (a @ c) @ b.T
        return [(apply(radial,c,angular), apply(dr,c,angular), apply(radial,c,da)) for c in self.coeff]

    def geometric_scales(self, radius):
        frequencies = np.r_[0, np.arange(1, self.harmonic+1), np.arange(1, self.harmonic+1)]
        w = 1 / np.sqrt(1 + frequencies**2 + (self.spans/(self.join-self.start))**2)
        return np.broadcast_to(w, self.shape).copy() * np.array([1., 1/radius])[:,None,None]


def contact(R, reg, x, starts, chart):
    omega = np.arange(reg.n) * (2*np.pi/reg.n)
    (dl, dlx, dlw), (_, dbx, dbw) = chart.values(x, omega)
    J = np.array([R.W.target_j(t) if t<=R.W.target_length else R.R*R.j(reg.join-t)[0] if t<reg.join else R.R for t in x])[:,None]
    x = x[:,None]
    y = reg.L0-x
    cl, clp = smooth(x, starts[0], reg.join)
    cu, cup = smooth(x, starts[1], reg.join)
    c, s = reg.co, reg.si
    d = reg.L-y/c-x
    e = reg.beta-reg.theta-reg.shift-y*s/(R.R*c)
    ell = x+cl*d+dl
    ex = 1+clp*d+cl*(1/c-1)+dlx
    ew = cl*(reg.Lp-y*s*reg.sip/c**3)+dlw
    bx = cup*e+cu*s/(R.R*c)+dbx
    bw = reg.thetap+cu*(reg.beta_p-reg.thetap-y*reg.sip/(R.R*c**3))+dbw
    end = (x[:,0] == reg.L0)
    ell[end] = reg.L
    if np.min(ex) <= .02 or np.min(bw) <= .02 or np.min(ell)<=0:
        raise ValueError('material radial or angular map lost orientation')
    j = np.column_stack([f(ell[:,i]) for i,f in enumerate(reg.functions)]) * reg.thetap
    jp = np.column_stack([f(ell[:,i],1) for i,f in enumerate(reg.functions)]) * reg.thetap
    if not np.isfinite(j).all() or np.min(j) <= 0:
        raise ValueError('material map reached an untraced or conjugate point')
    k = bx/bw
    P, U = ex-ew*k, ew/(J*bw)
    V, Q = -j*k, j/(J*bw)
    G = np.stack([P*P+V*V, np.sqrt(2)*(P*U+V*Q), U*U+Q*Q],axis=2)
    return G,(y,cl,clp,cu,cup,ell,ew,bw,j,jp,J,k,P,U,V,Q),ex


def material_columns(reg, x, chart, z):
    y,cl,clp,cu,cup,ell,ew,bw,j,jp,J,k,P,U,V,Q=z
    radial,dr,angular,da=chart.bases(x,np.arange(reg.n)*2*np.pi/reg.n)
    def product(a,b):
        return np.einsum('ij,kl->ikjl',a,b).reshape(len(x),reg.n,-1)
    V0=product(radial,angular)
    Vx=product(dr,angular)
    Vw=product(radial,da)
    add=lambda v:v[...,None]
    def gram(dp,du,dv,dq):
        return np.stack([2*(add(P)*dp+add(V)*dv),
                         np.sqrt(2)*(add(P)*du+add(U)*dp+add(Q)*dv+add(V)*dq),
                         2*(add(U)*du+add(Q)*dq)],axis=2)
    dj=add(jp)*V0
    radial_part=gram(Vx-add(k)*Vw,Vw/add(J*bw),-add(k)*dj,dj/add(J*bw))
    dk=(Vx-add(k)*Vw)/add(bw)
    ang_part=gram(-add(ew)*dk,-add(U/bw)*Vw,-add(j)*dk,-add(Q/bw)*Vw)
    return np.concatenate([radial_part,ang_part],axis=-1)


def report(R,reg,x,starts,chart):
    G,z,ex=contact(R,reg,x,starts,chart)
    _,_,_,_,_,ell,ew,bw,j,_,J,_,P,U,V,Q=z
    tr=G[:,:,0]+G[:,:,2]
    det=(P*Q-U*V)**2
    hi=(tr+np.sqrt(np.maximum(0,tr*tr-4*det)))/2
    lo=det/hi
    f=np.maximum(abs(np.log(hi)),abs(np.log(lo)))
    i,k=np.unravel_index(np.argmax(f),f.shape)
    wt=np.gradient(x)[:,None]*J*bw
    return dict(log=float(f[i,k]),rms=float(np.sqrt(np.sum(f*f*wt)/wt.sum())),
                gram=[float(lo.min()),float(hi.max())],peak_station=[float(x[i]),int(k)],
                flat_actual_ray_error=float(f[x>=reg.join].max()) if np.any(x>=reg.join) else None,
                min_radial_derivative=float(ex.min()),min_angular_derivative=float(bw.min()))
