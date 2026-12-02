"""Free natural-A q151 Koiter shell in a reference-area body frame, mm/N/MPa.

Only the six rigid gauges and two material-ring moments are prescribed. The
unrestricted periodic Cartesian spline coefficients are independent on the
two hemispheres. Each additional exact shape has its own coefficient.
"""
from functools import cached_property
from pathlib import Path
from hashlib import sha256
import os
import tempfile

import numpy as np
from scipy import sparse
from scipy.integrate import quad as integrate
from scipy.interpolate import BSpline
from scipy.optimize import brentq
from scipy.sparse.linalg import lsqr, splu
from scipy.special import roots_legendre

from q151_geometry import Q151Geometry
from q151_ritz import DC, D, HALF, L, R, W, cap_slope, cap_speed

E, NU = 1300., .38
# Close the enrichment space under azimuthal reflection. Keep both members
# independent. The full common trial space is independent of control azimuth.
PHASES = (30., 45., 60., 90., -30., -45., -60.)
N_EXTRA = len(PHASES)+4
ORDERS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def _gauss(edges, order):
    z, w = roots_legendre(order)
    a, b = edges[:-1, None], edges[1:, None]
    return ((a+b+(b-a)*z)/2).ravel(), ((b-a)*w/2).ravel()


def _arc(q):
    return integrate(cap_speed, 0., q, epsabs=1e-14)[0]


def _meridian_breaks(n, nodes):
    return np.linspace(-1., 1., n+1) if nodes is None else nodes


def _validated_meridian_nodes(n, nodes):
    if nodes is None:
        return None
    a = np.array(nodes, dtype='<f8', copy=True)
    if (a.shape!=(n+1,) or not np.all(np.isfinite(a)) or a[0]!=-1. or a[-1]!=1.
            or np.any(np.diff(a)<=0.)):
        raise ValueError('meridian_nodes must contain n_meridian+1 strictly increasing finite points from -1 to 1')
    if np.array_equal(a, _meridian_breaks(n, None)):
        return None
    a.flags.writeable = False
    return a


def _nodes_sha256(nodes):
    return sha256(np.asarray(nodes, dtype='<f8').tobytes()).hexdigest()


def _meridians(n, order, geometry, split_source, radial_refine, source_stride, meridian_nodes=None):
    """Split at spline knots, chart seams and optionally all source spans."""
    samples = []
    for side in (1, -1):
        knots = _meridian_breaks(n, meridian_nodes)
        distances = HALF*(1.-knots*side)
        for chart in ('shoulder', 'cap'):
            if chart=='shoulder':
                edges = HALF-distances[(distances>DC) & (distances<HALF)]
                if split_source or source_stride:
                    stride = 1 if split_source else source_stride
                    edges = np.r_[edges, geometry.data['knots'][::stride], geometry.data['lift_width'], .75*L]
                end = L
            else:
                edges = [brentq(lambda r: _arc(r)-v, 0, R) for v in distances
                         if 1e-12<v<DC-1e-12]
                end = R
            edges = np.unique(np.clip(np.r_[0., edges, end], 0., end))
            edges = np.r_[edges[0], edges[1:][np.diff(edges)>1e-12]]
            if radial_refine>1:
                edges = np.r_[np.concatenate([np.linspace(a, b, radial_refine, endpoint=False)
                                               for a, b in zip(edges[:-1], edges[1:])]), edges[-1]]
            q, w = _gauss(edges, order)
            t, tq, tqq = _coordinates(chart, side, q)
            samples.append((side, chart, q, w, t, tq, tqq))
    return samples


def _coordinates(chart, side, q):
    if chart=='shoulder':
        return side*q/HALF, np.full_like(q, side/HALF), np.zeros_like(q)
    if chart!='cap':
        raise ValueError('unknown material chart')
    d = np.array([_arc(v) for v in q])
    speed = cap_speed(q)
    z = q/R
    return (side*(1-d/HALF), -side*speed/HALF,
            -side*cap_slope(q)*W*(30-60*z**2+30*z**4)/(16*R*speed*HALF))


def _phase_scale(mode):
    # A fixed coordinate normalization shared by all phase orders and meshes.
    # It only rescales columns and has no effect on the physical trial space.
    return 1./(1.+(mode/2.)**4)


def _cylindrical(jets, angle, inverse=False):
    c, s = np.cos(angle)[None,:,None], np.sin(angle)[None,:,None]
    if inverse:
        s = -s
    result = jets.copy()
    result[...,0] = c*jets[...,0]+s*jets[...,1]
    result[...,1] = -s*jets[...,0]+c*jets[...,1]
    return result


def _sample(geom, side, chart, q, u, family_order=0):
    def jets(**kwargs):
        return np.stack(geom.jets(chart, q, u, side=side, **kwargs), axis=2)
    natural = jets()
    if not family_order:
        extras = [jets(reference='revolution')-natural]
        extras.extend(jets(alpha=np.deg2rad(angle))-natural for angle in PHASES)
        return natural, np.stack(extras, axis=-1)
    extras = np.empty((*natural.shape,1+family_order))
    extras[...,0] = jets(reference='revolution')-natural
    # In the material cylindrical frame the whole prescribed orbit is an
    # azimuthal shift. Markers stay fixed in material coordinates, so remove
    # them when transforming the moving background and keep them in natural.
    nv = max(256, 8*family_order)
    v = 2*np.pi*np.arange(nv)/nv
    for lo in range(0,len(q),16):
        sl = slice(lo,lo+16)
        raw = np.stack(geom.jets(chart,q[sl],v,side=side,markers=False),axis=2)
        coeff = np.fft.rfft(_cylindrical(raw,v),axis=1)/nv
        for mode in range(2,family_order+1,2):
            phi = np.exp(1j*mode*u)[None,:,None,None]
            component = 2*coeff[:,mode,None,:,:]*phi/_phase_scale(mode)
            extras[sl,...,mode-1] = _cylindrical(component.real,u,inverse=True)
            extras[sl,...,mode] = _cylindrical(component.imag,u,inverse=True)
    return natural, extras


def _geom_data(cache, n, m, order, split_source, radial_refine=1, source_stride=0, family_order=0,
               control_n_angle=None, meridian_nodes=None):
    refinement = '' if (radial_refine, source_stride)==(1, 0) else f'_r{radial_refine}_s{source_stride}'
    if family_order:
        refinement += f'_phase{family_order}'
    if control_n_angle is not None:
        refinement += f'_control{control_n_angle}'
    if meridian_nodes is not None:
        refinement += '_t'+_nodes_sha256(meridian_nodes)
    cp = Path(cache)/f'amplitude_geometry_v3_{n}_{m}_{order}_{int(split_source)}{refinement}.npz'
    if cp.exists():
        with np.load(cp, allow_pickle=False) as f:
            return dict(f)
    geom = Q151Geometry.from_cache(cache)
    rows = _meridians(n, order, geom, split_source, radial_refine, source_stride, meridian_nodes)
    u, wu = _gauss(np.linspace(0., 2*np.pi, m+1), order)
    jets, enrich = zip(*[_sample(geom, side, chart, q, u, family_order) for side, chart, q, *_ in rows])
    # The material equator q=0 is identical across meshes; never clamp it pointwise.
    nu_control = max(256,16*m) if control_n_angle is None else control_n_angle
    au = np.arange(nu_control)*2*np.pi/nu_control
    eq, eqe = _sample(geom, 1, 'shoulder', np.array([0.]), au, family_order)
    out = dict(jets=np.concatenate(jets), enrich=np.concatenate(enrich),
               eq=eq, eqe=eqe, au=au, u=u, wu=wu, height=geom.height)
    for j, key in enumerate(('q', 'w', 't', 'tq', 'tqq'), 2):
        out[key] = np.concatenate([row[j] for row in rows])
    out['side'] = np.concatenate([np.full(len(r[2]), r[0]) for r in rows])
    out['cap'] = np.concatenate([np.full(len(r[2]), r[1]=='cap') for r in rows])
    with tempfile.NamedTemporaryFile(dir=cp.parent, suffix='.npz', delete=False) as tmp:
        tmpname = tmp.name
    try:
        np.savez_compressed(tmpname, **out)
        os.replace(tmpname, cp)
    finally:
        Path(tmpname).unlink(missing_ok=True)
    return out


def _periodic(u, count):
    """Uniform periodic cubic B-splines and two angular derivatives."""
    factor = count/(2*np.pi)
    block = np.floor(u*factor).astype(int)
    t = u*factor-block
    values = [((1-t)**3, 3*t**3-6*t**2+4, -3*t**3+3*t**2+3*t+1, t**3),
              (-3*(1-t)**2, 9*t**2-12*t, -9*t**2+6*t+3, 3*t**2),
              (6*(1-t), 18*t-12, -18*t+6, 6*t)]
    row = np.repeat(np.arange(len(t)), 4)
    col = ((block[:, None]+np.arange(-1, 3)) % count).ravel()
    return [sparse.csr_matrix((np.array(v).T.ravel()*factor**j/6, (row, col)),
                              shape=(len(t), count)) for j, v in enumerate(values)]


def _basis(t, tq, tqq, u, n, m, positions_only=False, meridian_nodes=None):
    # Pole position is angle independent. The first polar derivative has the
    # two analytical first harmonics for a smooth Cartesian gradient. All
    # remaining angular components begin at O(r^2) and have finite bending energy.
    knots = np.r_[[-1.]*3, _meridian_breaks(n, meridian_nodes), [1.]*3]
    spl = BSpline(knots, np.eye(n+3), 3)
    r = [spl(t), spl(t, 1)*tq[:, None],
         spl(t, 2)*tq[:, None]**2+spl(t, 1)*tqq[:, None]]
    harmonics = _periodic(u, m)
    mats = []
    for i, j in ORDERS[:1] if positions_only else ORDERS:
        h = harmonics[j]
        trig = np.c_[np.cos(u+j*np.pi/2), np.sin(u+j*np.pi/2)]
        def pole(first, next_):
            const = np.repeat(r[i][:, first]+r[i][:, next_], len(u)) if j==0 else np.zeros(len(t)*len(u))
            return sparse.csr_matrix(np.column_stack((const, (r[i][:, next_, None, None]*trig).reshape(-1, 2))))
        fields = sparse.hstack((pole(0, 1), sparse.kron(sparse.csr_matrix(r[i][:, 2:-2]), h,
                                                          format='csr'), pole(-1, -2)), format='csr')
        fields.eliminate_zeros()
        mats.append(sparse.kron(fields, sparse.eye(3, format='csr'), format='csr'))
    return mats


def _design(scalar, jets, enrich, length):
    # Exact reference rotations let the six affine body gauges eliminate
    # reference rigid directions even though X_A is not itself a cubic spline.
    mats = []
    for j, b in enumerate(scalar):
        pos = jets[:, :, j, :].reshape(-1, 3)
        rot = np.cross(np.eye(3)[None, :, :], pos[:, None, :]).transpose(0, 2, 1)/length
        extra = np.concatenate((enrich[:, :, j].reshape(len(pos), 3, -1)/length, rot), axis=2)
        mats.append(sparse.hstack((b, sparse.csr_matrix(extra.reshape(3*len(pos), -1))), format='csr'))
    return mats


def _dot(a, b):
    return np.einsum('ij,ij->i', a, b)


class FreeShell:
    """One common shell space for all material azimuths at a size and thickness."""

    meridian_nodes = None

    def __init__(self, cache, size, h_mm, n_meridian, n_angular, quad=4, split_source=False,
                 radial_refine=1, source_stride=0, family_order=0, frame='area_eckart',
                 gauge_n_angle=None, control_n_angle=None, meridian_nodes=None):
        if size not in ('H150', 'D150') or h_mm<=0 or n_meridian<4 or n_angular<6 or quad<3:
            raise ValueError('size, thickness, span counts or quadrature outside supported range')
        if min(radial_refine, source_stride+1)<1 or int(radial_refine)!=radial_refine or int(source_stride)!=source_stride:
            raise ValueError('radial_refine and source_stride require positive and nonnegative integer values respectively')
        if family_order!=int(family_order) or family_order<0 or family_order%2:
            raise ValueError('family_order is zero (legacy) or an even positive phase cutoff')
        if frame not in ('area_eckart','polar_caps'):
            raise ValueError('frame must be area_eckart or polar_caps')
        for nobs in (gauge_n_angle,control_n_angle):
            if nobs is not None and (nobs!=int(nobs) or nobs<5):
                raise ValueError('Angular material-moment sampling must resolve the second harmonic')
        self.meridian_nodes = _validated_meridian_nodes(n_meridian, meridian_nodes)
        self.gauge_n_angle = max(256,8*n_angular) if gauge_n_angle is None else int(gauge_n_angle)
        self.control_n_angle = max(256,16*n_angular) if control_n_angle is None else int(control_n_angle)
        self.frame = frame
        self.family_order = int(family_order)
        self.n_extra = self.family_order+4 if self.family_order else N_EXTRA
        family_name = (f'cyl-even-through-{self.family_order}-v1' if self.family_order else 'sampled-phase-v3')
        self.basis_signature = f'polar-cubic-v1/{n_meridian}x{n_angular}/{family_name}'
        if self.meridian_nodes is not None:
            self.basis_signature += '/t-sha256-'+_nodes_sha256(self.meridian_nodes)
        if self.frame=='polar_caps':
            self.basis_signature += '/polar-caps-v1'
        gauge_sampling = f'cap{self.gauge_n_angle}' if self.frame=='polar_caps' else 'native-area'
        self.control_signature = f'{self.frame}/{gauge_sampling}/ring{self.control_n_angle}'
        self.radial_refine, self.source_stride = int(radial_refine), int(source_stride)
        self.use_tangent_predictor = False
        self._last_hessian = None
        self._fixed_minimum = None
        self.cache = Path(cache)
        self.size, self.h_mm = size, float(h_mm)
        self.n_meridian, self.n_angular = n_meridian, n_angular
        self.quad, self.split_source = quad, split_source
        d = _geom_data(cache, n_meridian, n_angular, quad, split_source,
                       self.radial_refine, self.source_stride, self.family_order,
                       None if control_n_angle is None else self.control_n_angle, self.meridian_nodes)
        scale = 150/(float(d['height']) if size=='H150' else D)
        jets, enrich = d.pop('jets'), d.pop('enrich')
        jets *= scale
        enrich *= scale
        self.integration_u = d['u']
        self.integration_rows = (d['q'],d['side'],d['cap'])
        self.length = scale
        b = _basis(d['t'], d['tq'], d['tqq'], d['u'], n_meridian, n_angular, meridian_nodes=self.meridian_nodes)
        mats = _design(b, jets, enrich, scale)
        del b, enrich
        self.x0 = jets[:, :, 0].reshape(-1, 3)
        self.natural = jets[:, :, 1:].reshape(-1, 5, 3)
        self.n_points = len(self.x0)
        self.labels = {k: np.repeat(d[k], len(d['u'])) for k in ('q', 'cap', 'side')}
        self.labels['u'] = np.tile(d['u'], len(d['q']))
        perm = np.arange(15*self.n_points).reshape(5, self.n_points, 3).transpose(1, 0, 2).ravel()
        stacked = sparse.vstack(mats[1:], format='csr')
        del mats[1:]
        self.J = stacked[perm]
        del stacked, perm
        self.n = self.J.shape[1]
        p, u, r, s, t = self.natural.transpose(1, 0, 2)
        cr = np.cross(p, u)
        jac = np.sqrt(_dot(cr, cr))
        normal = cr/jac[:, None]
        self.orient = np.where(_dot(self.x0, normal)>=0., 1., -1.)
        self.a0 = np.array([_dot(p, p), _dot(u, u), _dot(p, u)]).T.copy()
        self.b0 = np.array([_dot(normal, r), _dot(normal, t), _dot(normal, s)]).T.copy()
        self.w = np.outer(d['w'], d['wu']).ravel()*jac
        self.invdet = 1/jac**2
        a, c, b = self.a0.T
        ai, bi, ci = c*self.invdet, -b*self.invdet, a*self.invdet
        self.ai = np.c_[ai, ci, 2*bi]
        self.K = np.empty((len(a), 3, 3))
        self.K[:, 0, 0], self.K[:, 1, 1] = ai*ai, ci*ci
        self.K[:, 0, 1] = self.K[:, 1, 0] = (1-NU)*bi*bi+NU*ai*ci
        self.K[:, 0, 2] = self.K[:, 2, 0] = 2*ai*bi
        self.K[:, 1, 2] = self.K[:, 2, 1] = 2*ci*bi
        self.K[:, 2, 2] = 2*((1-NU)*ai*ci+(1+NU)*bi*bi)
        self.cm = E*self.h_mm/(2*(1-NU**2))
        self.cb = E*self.h_mm**3/(24*(1-NU**2))
        if self.frame=='polar_caps':
            self._build_polar_frame()
        else:
            weight = self.w/self.w.sum()
            centered = self.x0-weight@self.x0
            rigid = np.tile(np.eye(3), (self.n_points, 1, 1))
            rotations = np.cross(np.eye(3)[None, :, :], centered[:, None, :])/scale
            tests = np.concatenate((rigid, rotations), axis=1)*weight[:, None, None]
            self.G = tests.transpose(1, 0, 2).reshape(6, -1)@mats[0]
            self.gauge_centered = centered
        self.position_basis = mats[0]
        eq, eqe = d['eq']*scale, d['eqe']*scale
        au = d['au']
        br = _basis(np.array([0.]), np.array([1.]), np.array([0.]), au, n_meridian, n_angular, True, self.meridian_nodes)
        ring = _design(br, eq, eqe, scale)[0]
        er = np.c_[np.cos(au), np.sin(au), np.zeros_like(au)]
        harmonics = np.array([np.cos(2*au), np.sin(2*au)])*2/len(au)
        weights = (harmonics[:, :, None]*er).reshape(2, -1)
        self.A = weights@ring
        self.q0 = weights@eq[:, :, 0].ravel()
        self.C0 = float(self.q0[0])
        self.constraints = np.vstack((self.G, self.A))
        self._border = sparse.csc_matrix(self.constraints)
        self._orth_correct = self.constraints.T@np.linalg.inv(self.constraints@self.constraints.T)

    @cached_property
    def geometry(self):
        return Q151Geometry.from_cache(self.cache)

    def _build_polar_frame(self):
        """Two cap means and the cap-averaged first circumferential moment.

        Use fixed chart measure 2 r dr du/(2 pi R^2) independently per cap.
        Ten affine readings supply the six gauges and their rigid-orbit
        derivative. Only the six rows of G enter the equilibrium equations.
        """
        nu = self.gauge_n_angle
        u = 2*np.pi*np.arange(nu)/nu
        q,w = _gauss(np.linspace(0.,R,13),6)
        radial_weights = 2*q*w/(R*R)
        mean0 = np.zeros(10)
        means = np.zeros((10,self.n))
        for side, offset in ((1,0),(-1,3)):
            test = np.zeros((10,nu,3))
            test[offset:offset+3] = np.eye(3)[:,None,:]
            # The four remaining moments average the two cap readings.
            test[6,:,0],test[6,:,1] = -.5*np.sin(u),.5*np.cos(u)
            test[7,:,2],test[8,:,2] = -.5*np.cos(u),-.5*np.sin(u)
            test[9,:,0],test[9,:,1] = .5*np.cos(u),.5*np.sin(u)
            for lo in range(0,len(q),8):
                rr = q[lo:lo+8]
                natural,extra = _sample(self.geometry,side,'cap',rr,u,self.family_order)
                natural *= self.length
                extra *= self.length
                t,tq,tqq = _coordinates('cap',side,rr)
                scalar = _basis(t,tq,tqq,u,self.n_meridian,self.n_angular,True,self.meridian_nodes)
                pos = _design(scalar,natural,extra,self.length)[0]
                weights = (test[:,None]*radial_weights[None,lo:lo+len(rr),None,None]/nu).reshape(10,-1)
                mean0 += weights@natural[:,:,0].reshape(-1)
                means += weights@pos
        self._cap_means0,self._cap_means = mean0,means
        self.G = np.vstack((.5*(means[:3]+means[3:6]),means[:2]-means[3:5],means[6]))

    def polar_frame_record(self, x):
        """Proper branch and actual SE(3)-orbit derivative at this field."""
        obs = self._cap_means0+self._cap_means@x
        midpoint = .5*(obs[:3]+obs[3:6])
        chord = obs[:3]-obs[3:6]
        # Column j of the rotational derivative is e_j cross the point.
        orbit = np.zeros((6,6))
        orbit[:3,:3] = np.eye(3)
        orbit[:3,3:] = np.cross(np.eye(3),midpoint).T/self.length
        orbit[3:5,3:] = np.cross(np.eye(3),chord).T[:2]/self.length
        orbit[5,3:] = obs[7:10]/self.length
        sv = np.linalg.svd(orbit,compute_uv=False)
        rank = int(np.linalg.matrix_rank(orbit))
        return dict(polar_cap_midpoint_mm=midpoint.tolist(),polar_chord_z_mm=float(chord[2]),
                    polar_chord_xy_mm=chord[:2].tolist(),polar_circumferential_mean_mm=float(obs[6]),
                    polar_radial_mean_mm=float(obs[9]),rigid_orbit_rank=rank,
                    rigid_orbit_singular_values=sv.tolist(),
                    frame_proper=bool(chord[2]>0 and obs[9]>0 and rank==6))

    def evaluation_design(self, chart, side, q, u):
        """Physical natural jets [q,u,jet,xyz] and six sparse displacement maps.

        Build once per material-coordinate batch and reuse for every saved
        state of this mesh. Jets are chart derivatives on the requested side.
        """
        q = np.atleast_1d(np.asarray(q, dtype=float))
        u = np.atleast_1d(np.asarray(u, dtype=float))
        natural, extras = _sample(self.geometry, side, chart, q, u, self.family_order)
        natural, extras = self.length*natural, self.length*extras
        t, tq, tqq = _coordinates(chart, side, q)
        scalar = _basis(t, tq, tqq, u, self.n_meridian, self.n_angular,
                        meridian_nodes=getattr(self, 'meridian_nodes', None))
        return natural, _design(scalar, natural, extras, self.length)

    def evaluate_grid(self, x, chart, side, q, u):
        natural, design = self.evaluation_design(chart, side, q, u)
        current = natural.copy()
        for jet, matrix in enumerate(design):
            current[:, :, jet] += (matrix@x).reshape(natural.shape[0], natural.shape[1], 3)
        return natural, current

    def transfer(self, old_model, old_x):
        """Transfer a saved field by oversampled Cartesian position least squares.

        Copy exact global enrichments. Analytic polar first harmonics change
        support on refinement. Re-equilibrate on the destination mesh.
        """
        old_x = np.asarray(old_x)
        if len(old_x)!=old_model.n:
            raise ValueError('Saved state and source basis have different dimensions')
        if self.frame!=old_model.frame:
            raise ValueError('Frame mismatch; re-register the physical field explicitly')
        ratio = self.length/old_model.length
        src = old_x[-old_model.n_extra:]
        if bool(self.family_order)!=bool(old_model.family_order):
            raise ValueError('Sampled-phase and Fourier coefficients require separate initializers')
        if self.family_order<old_model.family_order:
            raise ValueError('Lower phase cutoff would discard saved coefficients')
        extra = np.zeros(self.n_extra)
        extra[:len(src)-3] = src[:-3]
        extra[-3:] = src[-3:]
        old_nodes = getattr(old_model, 'meridian_nodes', None)
        if ((self.n_meridian, self.n_angular)==(old_model.n_meridian, old_model.n_angular)
                and np.array_equal(self.meridian_nodes, old_nodes)):
            return ratio*np.r_[old_x[:-old_model.n_extra],extra]
        n = max(self.n_meridian, old_model.n_meridian)
        m = max(self.n_angular, old_model.n_angular)
        t = np.linspace(-1., 1., 2*n+5)
        if self.meridian_nodes is not None or old_nodes is not None:
            edges = np.union1d(_meridian_breaks(self.n_meridian, self.meridian_nodes),
                               _meridian_breaks(old_model.n_meridian, old_nodes))
            t = np.unique(np.r_[t, edges, .5*(edges[:-1]+edges[1:])])
        u = 2*np.pi*(.125+np.arange(2*m))/(2*m)
        source, dest = [_basis(t, np.ones_like(t), np.zeros_like(t), u,
                               mod.n_meridian, mod.n_angular, True, getattr(mod, 'meridian_nodes', None))[0][::3, ::3]
                        for mod in (old_model, self)]
        values = source@old_x[:-old_model.n_extra].reshape(-1, 3)
        coeff = np.column_stack([lsqr(dest, v, atol=1e-12, btol=1e-12)[0] for v in values.T])
        return ratio*np.r_[coeff.ravel(), extra]

    def seed(self, alpha_deg, fraction):
        x = np.zeros(self.n)
        x[-self.n_extra] = (1-fraction)*self.length
        if self.family_order:
            extra = x[-self.n_extra:]
            for mode in range(2,self.family_order+1,2):
                angle = np.deg2rad(mode*alpha_deg)
                scale = fraction*self.length*_phase_scale(mode)
                extra[mode-1] = scale*(np.cos(angle)-1.)
                extra[mode] = scale*np.sin(angle)
        elif alpha_deg in PHASES:
            x[1-self.n_extra+PHASES.index(alpha_deg)] = fraction*self.length
        return x

    def quadrature_audit(self):
        """Check native integration on the exact admissible 90-degree q151 shape.

        Compare to the published H150/.6-mm original-span G4 result after
        independent membrane/bending thickness and geometric scaling. No
        equilibrium or fixed-clamp case is rerun by this sampling audit.
        """
        h_ratio = self.h_mm/.6
        length_ratio = self.length/60.88067725470119
        reference = (1.4999349947978301e-13*h_ratio*length_ratio**2
                     +.168745121242193*h_ratio**3)
        seeded = self._point(self._jets(self.seed(90., 1.)))[0]/1000
        qm, qb = seeded
        if self.family_order:
            exact = np.zeros(2)
            allq,sides,caps = self.integration_rows
            nt = len(self.integration_u)
            for side in (1,-1):
                for chart in ('shoulder','cap'):
                    rows = np.flatnonzero((sides==side)&(caps==(chart=='cap')))
                    for lo in range(0,len(rows),24):
                        ids = rows[lo:lo+24]
                        raw = np.stack(self.geometry.jets(chart,allq[ids],self.integration_u,
                                       side=side,alpha=np.pi/2),axis=2)*self.length
                        points = slice(ids[0]*nt,(ids[-1]+1)*nt)
                        exact += self._point(raw[:,:,1:].reshape(-1,5,3),points)[0]/1000
            qm, qb = exact
        return dict(sample_U_J=float(qm+qb), sample_Um_J=float(qm), sample_Ub_J=float(qb),
                    seeded_F90_J=float(seeded.sum()),seeded_F90_Um_J=float(seeded[0]),
                    reference_U_J=float(reference), relative_error=float(abs(qm+qb-reference)/reference),
                    sampled_area_mm2=float(self.w.sum()),
                    reference_area_mm2=float(85842.52356074266*length_ratio**2))

    def target(self, alpha_deg, fraction):
        a = 2*np.deg2rad(alpha_deg)
        return np.r_[np.zeros(6), fraction*self.C0*np.array([np.cos(a), np.sin(a)])-self.q0]

    def _point(self, y, rows=slice(None)):
        p, u, r, s, t = y.transpose(1, 0, 2)
        cr = np.cross(p, u)
        jac = np.sqrt(_dot(cr, cr))
        n = cr/jac[:, None]
        strain = .5*(np.array([_dot(p, p), _dot(u, u), _dot(p, u)]).T-self.a0[rows])
        bend = np.array([_dot(n, r), _dot(n, t), _dot(n, s)]).T-self.b0[rows]
        sm = self.cm*self.w[rows, None]*np.einsum('nij,nj->ni', self.K[rows], strain)
        sb = self.cb*self.w[rows, None]*np.einsum('nij,nj->ni', self.K[rows], bend)
        energy = np.array([np.sum(sm*strain), np.sum(sb*bend)])
        sm, sb = 2*sm, 2*sb
        gn = sb[:, :1]*r+sb[:, 1:2]*t+sb[:, 2:]*s
        gc = (gn-_dot(gn, n)[:, None]*n)/jac[:, None]
        fy = np.stack((sm[:, :1]*p+.5*sm[:, 2:]*u+np.cross(u, gc),
                       sm[:, 1:2]*u+.5*sm[:, 2:]*p+np.cross(gc, p),
                       sb[:, :1]*n, sb[:, 2:]*n, sb[:, 1:2]*n), axis=1)
        return energy, fy, strain, bend, jac

    def _jets(self, x):
        return self.natural+(self.J@x).reshape(-1, 5, 3)

    def value(self, x):
        energy, fy, *_ = self._point(self._jets(x))
        return float(energy.sum()), self.J.T@fy.ravel()

    def hessian(self, x):
        """Chain-rule tangent by complex-step derivatives of nodal gradients.

        Assemble in small batches to bound temporary sparse multiplication
        storage as the shell space and quadrature are refined.
        """
        if self.use_tangent_predictor and self._last_hessian is not None:
            old_x, mat = self._last_hessian
            if np.array_equal(old_x, x):
                return mat
        jets = self._jets(x)
        result = sparse.csc_matrix((self.n, self.n))
        for lo in range(0, len(jets), 2048):
            hi = min(lo+2048, len(jets))
            rows = slice(lo, hi)
            y = jets[rows].astype(complex)
            hp = np.empty((len(y), 15, 15))
            for j in range(15):
                y[:, j//3, j%3] += 1e-25j
                g = self._point(y, rows)[1]
                hp[:, :, j] = g.imag.reshape(-1, 15)/1e-25
                y[:, j//3, j%3] -= 1e-25j
            hp = (hp+hp.transpose(0, 2, 1))*.5
            idx = np.arange(len(y))
            block = sparse.bsr_matrix((hp, idx, np.arange(len(y)+1)), shape=(15*len(y),)*2)
            J = self.J[15*lo:15*hi]
            result = result+J.T@(block@J)
        result = ((result+result.T)*.5).tocsc()
        if self.use_tangent_predictor:
            self._last_hessian = (np.asarray(x).copy(), result)
        return result

    def remember_fixed_minimum(self, x):
        """Retain a stationarity- and stability-checked fixed-C endpoint.

        The continuation driver calls this only after its exact tangent test.
        Cache a Jacobian by the entire coefficient vector, never by C or alpha.
        """
        if self.use_tangent_predictor:
            self._fixed_minimum = (np.asarray(x).copy(), self.hessian(x))

    @cached_property
    def reference_hessian(self):
        return self.hessian(np.zeros(self.n))

    def _bordered(self, H):
        return splu(sparse.bmat([[H, self._border.T], [self._border, None]], format='csc'))

    @cached_property
    def _reference_solve(self):
        return self._bordered(self.reference_hessian)

    def _residual(self, gradient):
        # Subtract the large normal reactions first. Direct cancellation in
        # g.T H^(-1) g can mask a small projected residual near equilibrium.
        normal = self._orth_correct.T@gradient
        tangential = gradient-self.constraints.T@normal
        z = self._reference_solve.solve(np.r_[tangential, np.zeros(8)])
        return np.sqrt(max(0., tangential@z[:-8])), z[-8:]+normal

    def _curvature_step(self, x, gradient, H):
        rhs = np.r_[-gradient, np.zeros(8)]
        for mu in (0., .001, .01, .1, 1., 10., 100., 1000.):
            try:
                mat = H if mu==0 else H+mu*self.reference_hessian
                step = self._bordered(mat).solve(rhs)[:-8]
                if gradient@step < -1e-18*np.linalg.norm(gradient)*np.linalg.norm(step):
                    return step
            except RuntimeError:
                continue
        return self._reference_solve.solve(rhs)[:-8]

    def _predict(self, initial, target, baseline, tolerance, maxiter):
        """One tangent predictor and at most three energy-decreasing chord corrections."""
        if not self.use_tangent_predictor or initial is None or self._fixed_minimum is None:
            return baseline, False, 0
        anchor, H = self._fixed_minimum
        if not np.array_equal(anchor, initial):
            return baseline, False, 0
        change = target-self.constraints@anchor
        if np.max(np.abs(change))<=1e-12:
            return baseline, False, 0
        try:
            factor = self._bordered(H)
            x = anchor+factor.solve(np.r_[np.zeros(self.n), change])[:self.n]
        except RuntimeError:
            return baseline, False, 0
        x += self._orth_correct@(target-self.constraints@x)
        f, g = self.value(x)
        if not np.isfinite(f) or f>self.value(baseline)[0]:
            return baseline, False, 0
        residual, _ = self._residual(g)
        count = 0
        for _ in range(min(3, maxiter)):
            if residual<=tolerance:
                break
            direction = factor.solve(np.r_[-g, np.zeros(8)])[:self.n]
            slope = g@direction
            if not np.isfinite(slope) or slope>=0:
                break
            # A full or halved correction is enough to decide whether this
            # old tangent is useful. Fall back to the current exact Hessian.
            for j in range(2):
                step = .5**j
                trial = x+step*direction
                trial += self._orth_correct@(target-self.constraints@trial)
                ft, gt = self.value(trial)
                if not np.isfinite(ft) or ft>f+1e-4*step*slope:
                    continue
                rt, _ = self._residual(gt)
                if rt<=tolerance or rt<.8*residual:
                    x, f, g, residual = trial, ft, gt, rt
                    count += 1
                    break
            else:
                break
        return x, True, count

    def solve(self, alpha_deg, fraction, initial=None, maxiter=90, tolerance=2e-5):
        """Minimize at two prescribed harmonic components, from an available seed."""
        x = self.seed(alpha_deg, fraction) if initial is None else np.asarray(initial).copy()
        target = self.target(alpha_deg, fraction)
        x += self._orth_correct@(target-self.constraints@x)
        x, predicted, chords = self._predict(initial, target, x, tolerance, maxiter)
        exact_limit = maxiter-chords
        final_reason = 'iteration limit'
        for it in range(exact_limit+1):
            f, g = self.value(x)
            residual, _ = self._residual(g)
            if residual<=tolerance or it==exact_limit:
                if residual<=tolerance:
                    final_reason = 'reference-dual residual'
                break
            direction = self._curvature_step(x, g, self.hessian(x))
            slope = g@direction
            for ls in range(30):
                step = 2.**(-ls)
                trial = x+step*direction
                trial += self._orth_correct@(target-self.constraints@trial)
                ft = self.value(trial)[0]
                if np.isfinite(ft) and ft<=f+1e-4*step*slope+1e-13*max(f, 1.):
                    x = trial
                    break
            else:
                final_reason = 'line search'
                break
        rec = self.record(x, alpha_deg, fraction)
        rec.update(iterations=it+chords, exact_newton_iterations=it, tangent_predictor_used=predicted,
                   chord_corrections=chords, converged=bool(rec['projected_gradient_dual_norm']<=tolerance and rec['frame_proper']),
                   termination=final_reason)
        return x, rec

    def record(self, x, alpha_deg, fraction):
        u, fy, strain, bend, jac = self._point(self._jets(x))
        g = self.J.T@fy.ravel()
        residual, multipliers = self._residual(g)
        angle = 2*np.deg2rad(alpha_deg)
        radial = np.array([np.cos(angle), np.sin(angle)])
        angular = np.array([-np.sin(angle), np.cos(angle)])
        obs = self.q0+self.A@x
        c = float(radial@obs)
        def principal(t):
            tr = np.einsum('ij,ij->i', self.ai, t)
            hdiff = np.sqrt(np.maximum(.25*tr**2-self.invdet*(t[:, 0]*t[:, 1]-t[:, 2]**2), 0.))
            return np.stack((.5*tr-hdiff, .5*tr+hdiff), axis=1)
        out = dict(size=self.size, h_mm=self.h_mm, n_meridian=self.n_meridian,
                   n_angular=self.n_angular, quad=self.quad, split_source=self.split_source,
                   family_order=self.family_order,n_extra=self.n_extra,basis_signature=self.basis_signature,frame=self.frame,
                   control_signature=self.control_signature,control_n_angle=self.control_n_angle,
                   gauge_n_angle=(self.gauge_n_angle if self.frame=='polar_caps' else None),
                   radial_refine=self.radial_refine, source_stride=self.source_stride,
                   unknowns=self.n, quadrature_points=self.n_points, alpha_deg=float(alpha_deg),
                   fraction=float(fraction), C_mm=c, S_mm=float(angular@obs), C0_mm=self.C0,
                   U_J=float(u.sum()/1000), Um_J=float(u[0]/1000), Ub_J=float(u[1]/1000),
                   dU_dC_N=float(multipliers[-2:]@radial),
                   torque_Nmm=float(2*c*(multipliers[-2:]@angular)),
                   qx_mm=float(obs[0]), qy_mm=float(obs[1]),
                   dU_dqx_N=float(multipliers[-2]), dU_dqy_N=float(multipliers[-1]),
                   projected_gradient_inf=float(np.max(np.abs(g-self.constraints.T@(self._orth_correct.T@g)))),
                   projected_gradient_dual_norm=float(residual),
                   constraint_inf=float(np.max(np.abs(self.constraints@x-self.target(alpha_deg, fraction)))),
                   min_area_ratio=float(np.min(jac*np.sqrt(self.invdet))))
        if self.frame=='polar_caps':
            out.update(self.polar_frame_record(x))
        else:
            deformed = self.x0+(self.position_basis@x).reshape(-1, 3)
            cov = (self.gauge_centered*(self.w/self.w.sum())[:, None]).T@deformed
            out['gauge_covariance_min_eig_mm2'] = float(np.linalg.eigvalsh((cov+cov.T)/2)[0])
            out['frame_proper'] = out['gauge_covariance_min_eig_mm2']>0
        for label, field in [('mid', strain), ('outer', strain-.5*self.h_mm*self.orient[:, None]*bend),
                             ('inner', strain+.5*self.h_mm*self.orient[:, None]*bend)]:
            ep = principal(field)
            stress = E/(1-NU**2)*(ep+NU*ep[:, ::-1])
            vm = np.sqrt(stress[:, 0]**2-stress[:, 0]*stress[:, 1]+stress[:, 1]**2)
            out[label+'_max_pct'] = float(100*ep.max())
            out[label+'_min_pct'] = float(100*ep.min())
            out[label+'_peak_pct'] = float(100*np.max(np.abs(ep)))
            out[label+'_vm_MPa'] = float(vm.max())
        out['face_peak_pct'] = max(out['inner_peak_pct'], out['outer_peak_pct'])
        out['face_vm_MPa'] = max(out['inner_vm_MPa'], out['outer_vm_MPa'])
        if self.meridian_nodes is not None:
            out['meridian_nodes'] = self.meridian_nodes.tolist()
            out['meridian_nodes_sha256'] = _nodes_sha256(self.meridian_nodes)
        return out
