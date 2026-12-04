"""Fit a circle-generator potential and a complete embedded world with a flat-Gauss waist."""
import argparse
import json
from math import comb
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.integrate import simpson, solve_ivp
from scipy.fft import dct
from scipy.interpolate import BSpline
from scipy.linalg import qr
from scipy.sparse.linalg import splu

from bbc97128_conformal_radial import Graph
from bbc97128_federer_radial import screen
from bbc97128_polar_conformal import Polar
from bbc97128_weak_cylindrical import SLOTS
from c9e73f4a_conformal_exchange import Model, emit, geometry, transfer


def scalar(x, y):
    return np.sum(x*y, axis=0)


class FlatWaist:
    """Fixed normal (only) acceleration correction with its analytic angular derivatives."""
    def __init__(self, original, width, onset=None):
        self.old, self.width, self.onset = original, width, onset
        extra = [width] if onset is None else [onset/2, onset, 2*onset, width/2, width]
        self.conformal_breaks = np.unique(np.r_[original.conformal_breaks, extra])

    def __getattr__(self, key):
        return getattr(self.old, key)

    def acceleration(self, u):
        if hasattr(self, '_angle') and np.array_equal(self._angle, u):
            return self._accel
        weight = lambda r, j: self.old.at(np.array([0.]), u, r, j)[:, 0]
        s = [weight(1, j) for j in range(3)]
        v = [weight(0, j+1) for j in range(3)]
        ss = [weight(2, j) for j in range(3)]
        normal = [sum(comb(j, k)*np.cross(v[k], s[j-k], axis=0) for k in range(j+1)) for j in range(3)]
        numerator = [-sum(comb(j, k)*scalar(normal[k], ss[j-k]) for k in range(j+1)) for j in range(3)]
        denominator = [sum(comb(j, k)*scalar(normal[k], normal[j-k]) for k in range(j+1)) for j in range(3)]
        quotient = []
        for j in range(3):
            quotient.append((numerator[j]-sum(comb(j, k)*denominator[k]*quotient[j-k] for k in range(1, j+1)))
                            /denominator[0])
        self._angle = u.copy()
        self._accel = [sum(comb(j, k)*quotient[k]*normal[j-k] for k in range(j+1)) for j in range(3)]
        return self._accel

    def kernel(self, t, a):
        tau = np.asarray(t)/self.width
        if self.onset is None:
            de = np.polynomial.polynomial.polyder(np.array([0., 0., .5, -1.5, 1.5, -.5]), a)
            return np.where(tau < 1., self.width**(2-a)*np.polynomial.polynomial.polyval(tau, de), 0.)
        # Acceleration decreases first; recover both position and velocity over a
        # separate, fixed shoulder width, reducing the opposite-signed curvature peak.
        ell = self.onset
        d = np.asarray(t)/ell
        pref = [ell**2*(np.expm1(-d)+d), -ell*np.expm1(-d), np.exp(-d)]
        cut = [1.,0.,0.,-10.,15.,-6.]
        window = lambda n: np.polynomial.polynomial.polyval(tau,np.polynomial.polynomial.polyder(cut,n))/self.width**n
        return np.where(tau < 1., sum(comb(a,j)*pref[j]*window(a-j) for j in range(a+1)),0.)

    def at(self, t, u, a=0, b=0):
        t, u = np.atleast_1d(t), np.atleast_1d(u)
        X = self.old.at(t, u, a, b)
        if np.any(t < self.width):
            X = X + self.kernel(t, a)[None, :, None]*self.acceleration(u)[b][:, None, :]
        return X


class Protected(Graph):
    """The subsequent radial variables vanish with their first two transverse jets at either end."""
    def __init__(self, base, modes, z=None):
        super().__init__(base, modes, inner=base.conformal_breaks)
        self.dim = (self.na-1)*(modes+1)
        self.z = np.zeros(self.dim) if z is None else np.asarray(z)
        if len(self.z) != self.dim:
            raise ValueError('wrong protected graph shape')

    def design(self, t, u, a, b):
        rad = self.sp(t, a)[:, 3:-3]
        k = self.kk
        ang = k**b*np.cos(u[:, None]*k+b*np.pi/2)
        return (rad[:, None, :, None]*ang[None, :, None, :]).reshape(len(t), len(u), self.dim)


class StreamSpace:
    """Cubic-continuous stream on body, quadratic in flat material polar coordinates at cap."""
    def __init__(self, g, modes, factor):
        self.L, self.rho = g.l, g.rho
        self.waist = g.base.old
        ug = np.linspace(0., np.pi/2, 1025)
        speed = np.linalg.norm(self.waist.at([0.],ug,0,1)[:,0],axis=0)
        self.radius = float(2*simpson(speed,x=ug)/np.pi)
        self.length_check = float(abs(self.radius-2*simpson(speed[::2],x=ug[::2])/np.pi))
        xa = self.waist.at([0.],ug,1,0)[0,0]
        self.sign = float(np.sign(xa[0]))
        if np.min(self.sign*xa)<=0 or self.length_check>2e-9:
            raise ValueError('non-orientable waist transverse speed or failed arclength quadrature')
        self.clock_degree = self.waist.k+2*self.waist.modes
        self.k = 2*np.arange(1, modes+1)
        breaks = np.unique(np.r_[np.linspace(0., 1., g.j*factor+1), g.conformal_breaks,
                                 1-g.endcap.width/g.l, 1-g.endcap.width/(4*g.l)])
        self.breaks = breaks[np.r_[True, np.diff(breaks)>1e-11]]
        knots = np.r_[np.zeros(4), self.breaks, np.ones(4)]
        basis = BSpline(knots, np.eye(len(knots)-5), 4)
        def constrained(angular):
            rows = [basis(0.), basis(0., 1), basis(0., 2), basis(1., 1), basis(1., 2)]
            if angular:
                rows.append(basis(1.))
            A = np.array(rows)
            A /= np.max(abs(A), axis=1, keepdims=True)
            _, _, piv = qr(A, mode='economic', pivoting=True)
            pivot = piv[:len(rows)]
            remain = np.setdiff1d(np.arange(A.shape[1]), pivot)
            T = np.eye(A.shape[1])[:, remain]
            T[pivot] = -np.linalg.solve(A[:, pivot], A[:, remain])
            return BSpline(knots, T, 4)
        self.mean, self.angle = constrained(False), constrained(True)
        self.n = self.mean.c.shape[1] + self.angle.c.shape[1]*len(self.k)

    def field(self, t, u, a, b):
        # At the cap h=C-r^2/2, r_t=-L; all u derivatives at the seam vanish.
        p = np.array([0., self.L*self.rho+self.L**2/2, 0., -self.L**2/6])
        basic = np.polynomial.polynomial.polyval(t, np.polynomial.polynomial.polyder(p, a)) if b == 0 else np.zeros(len(t))
        dc = np.ones(len(u)) if b == 0 else np.zeros(len(u))
        ang = self.k**b*np.cos(u[:, None]*self.k + b*np.pi/2)
        free = self.angle(t, a)[:, None, :, None]*ang[None, :, None, :]
        # Exact necessary unit-cap-clock normalization at the retained physical waist:
        # h_t = (waist length/2pi) |X_t|, hence sqrt(det I)/h_t = |X_u|/radius.
        # t(1-t)^3(1+3t) has initial first derivative 1 and vanishing initial second derivative.
        taper = np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder([0.,1.,0.,-6.,8.,-3.],a))
        transverse = self.sign*self.waist.at([0.],u,1,b)[0,0]
        correction = self.radius*transverse - (p[1] if b==0 else 0.)
        particular = basic[:,None] + taper[:,None]*correction[None,:]
        return np.concatenate((particular[:,:,None],
                               self.mean(t, a)[:, None, :]*dc[None, :, None],
                               free.reshape(len(t), len(u), -1)), axis=-1)


def connection(jets):
    _, s, v, ss, sv, vv = jets
    E, F, G = scalar(s, s), scalar(s, v), scalar(v, v)
    det = E*G-F*F
    gs = (G*s-F*v)/det
    gu = (E*v-F*s)/det
    gamma = [(scalar(gs, q), scalar(gu, q)) for q in (ss, sv, vv)]
    return E, F, G, np.sqrt(det), gamma


def strain(conn, hfields):
    E, F, _, area, gamma = conn
    ht, hu, htt, htu, huu = hfields
    # With a coefficient axis or batch axis, scalar arrays must broadcast as trailing columns.
    align = lambda v: v[..., None] if v.ndim < ht.ndim else v
    E, F, area = map(align, (E, F, area))
    hess = [q-align(ct)*ht-align(cu)*hu for q, (ct, cu) in zip((htt, htu, huu), gamma)]
    aa, ab, bb = hess
    f = F/E
    m11 = aa/E
    m12 = (ab-f*aa)/area
    m22 = (bb-2*f*ab+f*f*aa)*E/area**2
    return np.stack((.5*(m11-m22), m12), axis=2)


def stations(space, nang, audit=False):
    breaks = space.breaks
    frac = np.array([0., .23, .5, .77]) if audit else np.array([0., .5])
    t = np.r_[(breaks[:-1,None]+np.diff(breaks)[:,None]*frac).ravel(), 1.]
    u = np.linspace(0., np.pi/2, nang)
    def weights(x):
        return np.r_[np.diff(x)[0], x[2:]-x[:-2], np.diff(x)[-1]]/2
    return t, u, weights(t)[:,None]*weights(u)


def scalar_jets(space, t, u, coeff):
    return [space.field(t, u, a, b)@coeff for a,b in SLOTS[1:]]


def shape_strain(g, t, u, hfields):
    base = [g.base.at(t, u, *s) for s in SLOTS]
    actual = g.world_jets(t, u)
    X, S, V, SS, SV, VV = base
    designs = [g.design(t, u, *s) for s in SLOTS]
    eps = 1.e-22
    cols = []
    h = [a[...,None] for a in hfields]
    ext = lambda x: x[...,None]
    for i in range(0, g.dim, 12):
        f, ft, fu, ftt, ftu, fuu = [a[..., i:i+12] for a in designs]
        d = [ext(X)*f,
             ext(S)*f+ext(X)*ft, ext(V)*f+ext(X)*fu,
             ext(SS)*f+2*ext(S)*ft+ext(X)*ftt,
             ext(SV)*f+ext(S)*fu+ext(V)*ft+ext(X)*ftu,
             ext(VV)*f+2*ext(V)*fu+ext(X)*fuu]
        jets = [ext(x)+1j*eps*dx for x, dx in zip(actual, d)]
        cols.append(np.imag(strain(connection(jets), h))/eps)
    return np.concatenate(cols, axis=-1)


def fit(g, space, nang, with_gradient=False):
    t,u,weight = stations(space, nang)
    rows, weights = [], []
    for i in range(0, len(t), 4):
        tt = t[i:i+4]
        conn = connection(g.world_jets(tt, u))
        hh = [space.field(tt, u, *s) for s in SLOTS[1:]]
        rows.append(sparse.csr_matrix(strain(conn, hh).reshape(-1, space.n+1)))
        weights.append(np.repeat(np.sqrt(conn[3]*weight[i:i+4]).ravel(), 2))
    A = sparse.vstack(rows, format='csr')
    w = np.concatenate(weights)
    B = A.multiply(w[:,None]).tocsc()
    rhs = -B[:,0].toarray().ravel()
    B = B[:,1:]
    scale = np.sqrt(np.asarray(B.power(2).sum(axis=0)).ravel())
    C = B@sparse.diags(1./np.maximum(scale,1e-13))
    fac = splu((C.T@C+1e-13*sparse.eye(space.n)).tocsc())
    coeff = np.r_[1., fac.solve(np.asarray(C.T@rhs))/scale]
    raw = (A@coeff).reshape(len(t),len(u),2)
    if not with_gradient:
        return coeff, raw, None
    J = []
    for i in range(0, len(t), 4):
        tt = t[i:i+4]
        hfields = scalar_jets(space, tt, u, coeff)
        J.append(shape_strain(g, tt, u, hfields).reshape(-1,g.dim))
    J = np.concatenate(J)
    # Joint Gauss--Newton elimination of the free stream increment in its own
    # clamped space. Trials fully refit h, including its geometry-dependent inner product.
    da = -fac.solve(np.asarray(C.T@(w[:,None]*J)))/scale[:,None]
    projected = J + A[:,1:]@da
    return coeff, raw, projected.reshape(len(t),len(u),2,g.dim)


def waist_report(g):
    u = np.linspace(0., np.pi/2, 257)
    X,S,V,SS,SV,VV = g.world_jets(np.array([0.]),u)
    cross = np.cross(V,S,axis=0)
    area = np.linalg.norm(cross,axis=0)
    l,m,n = [scalar(cross,q)/area for q in (SS,SV,VV)]
    K = (l*n-m*m)/area**2
    return dict(K_range=[float(K.min()),float(K.max())], meridional_II=float(abs(l).max()),
                mixed_II=float(abs(m).max()), cardinal_gap=g.material_pair()[0])


def strain_report(g, space, coeff, raw):
    u = np.linspace(0., np.pi/2, 257)
    t = np.array([0.])
    conn = connection(g.world_jets(t,u))
    ht = (space.field(t,u,1,0)@coeff)[0]
    T = float(simpson(conn[3][0]/ht,x=u)) if ht.min()>1e-8 else None
    amp = np.linalg.norm(raw,axis=2)
    return dict(peak=float(amp.max()),rms=float(np.sqrt(np.mean(amp*amp))),quarter_time=T,
                body_ht_lower_estimate=monotone_bound(space,coeff),waist_length_quadrature_discrepancy=space.length_check,
                waist_min_ht=float(ht.min()), sampled_exponent=None if T is None else float(2*T*amp.max()))


def monotone_bound(space, coeff):
    # On each physical knot interval h_t is degree <=4 in t; on the quarter
    # circle it is an even finite Fourier polynomial, including the actual waist jet.
    # Bernstein enclosure in t and a Fourier derivative bound between angular nodes.
    degree = 4
    x = np.arange(5)/4
    B = np.array([[comb(degree,i)*z**i*(1-z)**(degree-i) for i in range(5)] for z in x])
    invert = np.linalg.inv(B)
    for sub, n in ((1,128),(3,256),(6,512)):
        if 2*n<=max(space.clock_degree,space.k[-1]):
            raise ValueError('angular guard does not resolve the finite clock')
        cuts = np.r_[(space.breaks[:-1,None]+np.diff(space.breaks)[:,None]*np.arange(sub)/sub).ravel(),1.]
        u = np.linspace(0,np.pi/2,n+1)
        minimum = np.inf
        for i in range(0,len(cuts)-1,4):
            width = np.diff(cuts)[i:i+4]
            t = (cuts[i:i+len(width),None]+width[:,None]*x).ravel()
            # Stream coefficients are evaluated at fixed shape; no 2D search over a moving world.
            values = (space.field(t,u,1,0)@coeff).reshape(len(width),5,len(u))
            controls = np.einsum('ij,bju->biu',invert,values).reshape(-1,len(u))
            co = dct(controls,type=1,axis=1)/n
            co[:,[0,-1]] *= .5
            slope = abs(co)@(2*np.arange(n+1))
            minimum = min(minimum,float(np.min(controls.min(axis=1)-slope*np.pi/(4*n))))
        if minimum>2e-8:
            return minimum
    return minimum


def eval_strain(g, space, coeff, nang):
    t,u,_ = stations(space,nang,True)
    items = []
    for i in range(0,len(t),4):
        tt=t[i:i+4]
        items.append(strain(connection(g.world_jets(tt,u)),scalar_jets(space,tt,u,coeff)))
    return strain_report(g,space,coeff,np.concatenate(items))


def octagon(raw, J):
    angles = np.arange(8)*np.pi/4
    w = np.column_stack((np.cos(angles),np.sin(angles)))
    val = np.einsum('tuc,ac->tua',raw,w).reshape(-1,8)
    deriv = np.einsum('tucd,ac->tuad',J,w).reshape(-1,8,J.shape[-1])
    return val,deriv


def state_geometry(g):
    rep = geometry(g)
    rep.update(screen(g,rep['D_sample'],True))
    return rep


def merit(report, geo):
    value = report['sampled_exponent']
    if value is None or report['body_ht_lower_estimate']<=1e-8:
        return 100.+report['peak']+max(0.,-report['body_ht_lower_estimate'])
    return (value+.3*report['rms']+.085*max(0.,geo['kD']-10.)
            +.5*max(0.,.200001-geo['delta_over_D'])+1.5*max(0.,-geo['phi_normalized_min']))


def flat_calibration():
    # A pulled-back Euclidean chart, with non-orthogonal coordinate lines.
    t,u=np.meshgrid(np.linspace(.03,.97,7),np.linspace(.02,1.55,11),indexing='ij')
    c,s=np.cos(2*u),np.sin(2*u)
    pack=lambda a,b:np.stack((a,b,np.zeros_like(t)))
    X=pack(t+.03*t*t*c,u+.04*t*s)
    S,V=pack(1+.06*t*c,.04*s),pack(-.06*t*t*s,1+.08*t*c)
    SS,SV,VV=pack(.06*c,np.zeros_like(t)),pack(-.12*t*s,.08*c),pack(-.12*t*t*c,-.16*t*s)
    f=[-scalar(X,S),-scalar(X,V),-scalar(S,S)-scalar(X,SS),
       -scalar(S,V)-scalar(X,SV),-scalar(V,V)-scalar(X,VV)]
    error=float(abs(strain(connection((X,S,V,SS,SV,VV)),f)).max())
    emit('known_flat_generator_pulled_back',error=error)
    if error>2e-13:
        raise ArithmeticError('calibrated flat Killing potential failed')


def fd_check(g, make, space, coeff):
    t,u = np.array([.038,.144,.53,.88]),np.array([.047,.624,1.13])
    h=scalar_jets(space,t,u,coeff)
    J=shape_strain(g,t,u,h)
    rng=np.random.default_rng(6128)
    d=rng.normal(size=g.dim)
    d/=abs(d).max()
    eps=3e-7
    def calc(z):
        obj=make(z)
        return strain(connection(obj.world_jets(t,u)),h)
    analytic=J@d
    fd=(calc(g.z+eps*d)-calc(g.z-eps*d))/(2*eps)
    error=float(np.linalg.norm(fd-analytic)/max(1.,np.linalg.norm(fd)))
    emit('fixed_stream_world_derivative',relative=error)
    if error>1e-5:
        raise ArithmeticError('fixed-stream world derivative mismatch')


def flow_check(g,space,coeff,T):
    if T is None or monotone_bound(space,coeff)<=1e-8:
        return dict(status='positive global body stream speed not established on this fit')
    def data(t,u):
        tt,uu=np.array([np.clip(t,0.,1.)]),np.array([u])
        jets=g.world_jets(tt,uu)
        _,_,_,area,gamma=connection(jets)
        ht,hu,htt,htu,huu=[a.item() for a in scalar_jets(space,tt,uu,coeff)]
        V=np.array([-hu,ht])/area.item()
        da=np.array([gamma[0][0].item()+gamma[1][1].item(),
                     gamma[1][0].item()+gamma[2][1].item()])
        dV=np.array([[-htu,-huu],[htt,htu]])/area.item()-np.outer(V,da)
        tang=np.column_stack((jets[1][:,0,0],jets[2][:,0,0]))
        return V,dV,tang.T@tang
    def ode(_,state):
        v,dv,_=data(*state[:2])
        return np.r_[v,(dv@state[2:].reshape(2,2)).ravel()]
    peak=0.
    for t in [0.,.12,.4,.85]:
        for u in [0.,.36,1.31]:
            init=np.r_[t,u,np.eye(2).ravel()]
            traj=solve_ivp(ode,(0.,T),init,t_eval=np.linspace(0.,T,7),
                           method='DOP853',atol=3e-10,rtol=2e-8)
            if not traj.success:
                return dict(status=traj.message)
            G=data(t,u)[2]
            inverse=np.linalg.inv(np.linalg.cholesky(G))
            for state in traj.y.T:
                Q=state[2:].reshape(2,2)
                delta=Q.T@data(*state[:2])[2]@Q-G
                peak=max(peak,float(abs(np.linalg.eigvalsh(inverse@delta@inverse.T)).max()))
    return dict(status='integrated',seed_count=12,phase_count=7,relative_world_Gram_peak=peak)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('warm',type=Path)
    p.add_argument('out',type=Path)
    p.add_argument('--steps',type=int,default=8)
    p.add_argument('--shape-modes',type=int,default=8)
    p.add_argument('--stream-modes',type=int,default=12)
    p.add_argument('--nang',type=int,default=35)
    p.add_argument('--trust',type=float,default=.0018)
    args=p.parse_args()
    flat_calibration()
    _,original=transfer(args.source,args.warm)
    args.out.mkdir(parents=True,exist_ok=True)
    emit('input_waist',**waist_report(original))
    candidates=[]
    for onset,width in [(.004,.14),(.012,.28),(.025,.42)]:
        base=FlatWaist(original,width,onset)
        make=lambda z,base=base:Protected(base,args.shape_modes,z)
        g=make(None)
        space=StreamSpace(g,args.stream_modes,1)
        coeff,raw,_=fit(g,space,args.nang)
        met=strain_report(g,space,coeff,raw)
        geo=state_geometry(g)
        waist=waist_report(g)
        if max(abs(x) for x in waist['K_range'])>1e-9:
            raise ArithmeticError('pure-normal analytic waist failed to cancel Gaussian curvature')
        emit('complete_corrected_world',onset=onset,width=width,waist=waist,stream=met,geometry=geo)
        candidates.append((merit(met,geo),width,onset,make,g,space,coeff,met,geo))
    _,width,onset,make,g,space,coeff,met,geo=min(candidates,key=lambda rec:rec[0])
    fd_check(g,make,space,coeff)
    save=lambda step,obj,h: (args.out/f'state{step}.json').write_text(json.dumps(dict(
        width=width,onset=onset,shape_modes=args.shape_modes,stream_modes=args.stream_modes,
        shape=obj.z.tolist(),stream=h.tolist(),knots=space.breaks.tolist()),sort_keys=True)+'\n')
    save(0,g,coeff)
    for it in range(args.steps):
        coeff,raw,J=fit(g,space,args.nang,True)
        met=strain_report(g,space,coeff,raw)
        r,jac=octagon(raw,J)
        target=max(9.99,geo['kD']-max(.035,.28*max(0.,geo['kD']-10.)))
        initial=merit(met,geo)
        model=Model(g,r,jac,geo,args.trust,target)
        selected=None
        for rep in range(3):
            model.trust=args.trust*.6**rep
            step,info=model.solve()
            emit('joint_stream_and_world_model',iteration=it,exchange=rep,target=target,**info)
            if step is None:
                if target<geo['kD']:
                    target=geo['kD']+.003
                    model=Model(g,r,jac,geo,model.trust,target)
                    continue
                break
            for alpha in (1.,.5,.25,.125,.0625):
                dz=alpha*step[:g.dim]
                obj=make(g.z+dz)
                hh=geometry(obj)
                if hh['kD']>target+.003:
                    model.exchange(obj,hh,dz)
                if hh['kD']>max(geo['kD']+.09,10.11) or hh['delta_over_D']<.1999:
                    continue
                h,v,_=fit(obj,space,args.nang)
                mr=strain_report(obj,space,h,v)
                if merit(mr,dict(hh,phi_normalized_min=0.))>=initial-1e-7:
                    continue
                hh.update(screen(obj,hh['D_sample'],True))
                val=merit(mr,hh)
                if val<initial-1e-7 and (selected is None or val<selected[0]):
                    selected=(val,obj,h,mr,hh,alpha)
            if selected is not None:
                break
        del model,J,jac
        if selected is None:
            emit('joint_stall',iteration=it,stream=met,geometry=geo)
            break
        _,g,coeff,met,geo,alpha=selected
        save(it+1,g,coeff)
        emit('joint_actual_step',iteration=it+1,fraction=alpha,stream=met,geometry=geo,waist=waist_report(g))
    audit=eval_strain(g,space,coeff,max(67,2*args.nang+1))
    emit('frozen_stream_dense',metric=audit,geometry=state_geometry(g),
         actual_flow=flow_check(g,space,coeff,audit['quarter_time']))
    refined=StreamSpace(g,args.stream_modes+4,2)
    hh,_,_=fit(g,refined,max(49,args.nang+10))
    fine=eval_strain(g,refined,hh,max(73,2*args.nang+3))
    p=Polar(g,42,5)
    p.solve()
    emit('same_world_refitted_generator',metric=fine,polar=p.audit())
    # Both fits represent generators on the same complete embedding. This independent
    # refinement measures the generator discretization, not a fixed-metric immersion family.


if __name__=='__main__':
    main()
