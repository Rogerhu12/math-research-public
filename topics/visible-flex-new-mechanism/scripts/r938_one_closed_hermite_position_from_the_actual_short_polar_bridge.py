"""Join the returned physical bridge to one disk at a fixed width, retaining its true waist.

The stored binary Fourier coefficients and radial knots define the finite map.
The waist and the disk have their original continuous material definitions.
All grid readings below are numerical. No radius of an embedded sphere is inferred.
"""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path

import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import CubicSpline
from scipy.spatial.distance import cdist

import r938_the_mild_physical_outlet_and_full_spindle_disk_with_matched_mixed_bridge as parent
import r938_compact_true_axial_rims_for_the_new_polar_material as geo


WIDTH = .45
O = np.array([[0., 0., -1.], [0., 1., 0.], [1., 0., 0.]])
REFLECT = np.array([1., 1., -1.])
RIGHT = [Polynomial([0, 0, 0, 10, -15, 6]),
         Polynomial([0, 0, 0, -4, 7, -3]),
         Polynomial([0, 0, 0, .5, -1, .5])]
BASIS = [[(-1)**j * p(Polynomial([1, -1])) for j, p in enumerate(RIGHT)], RIGHT]
BASIS_DER = [[[item.deriv(k) for item in side] for side in BASIS] for k in range(3)]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checked_npz(directory, meta):
    if Path(meta["name"]).name != meta["name"]:
        raise ValueError("Nonlocal return member")
    path = directory / meta["name"]
    if path.stat().st_size != meta["bytes"] or digest(path) != meta["sha256"]:
        raise ValueError("Returned state identity failed at " + meta["name"])
    with np.load(path, allow_pickle=False) as f:
        return {k: f[k] for k in f.files}


def true_waist(u, order):
    # General arclength angles. Integral of the tangent is fixed by central
    # symmetry, giving the zero-mean centering of the archived physical waist.
    u = np.mod(u, 2*np.pi)
    knots = [0., np.pi, 2*np.pi]
    for j in range(3):
        for sign in (-1, 1):
            for edge in (-1, 0, 1):
                knots.append((j*np.pi+sign*parent.lower.SWITCH+edge*parent.lower.EPS) % (2*np.pi))
    t = np.unique(np.r_[knots, u])
    nodes, weights = np.polynomial.legendre.leggauss(order)
    half = np.diff(t)/2
    arg = ((t[1:]+t[:-1])[:, None]/2 + half[:, None]*nodes).ravel()
    _, theta = parent.lower.initial_waist(arg, order)
    tangent = np.stack((-np.sin(theta), np.cos(theta)), axis=-1).reshape(len(half), order, 2)
    integral = np.vstack((np.zeros(2), np.cumsum(half[:, None]*(tangent*weights[None, :, None]).sum(axis=1), axis=0)))
    center = integral[np.searchsorted(t, np.pi)]/2
    xy = integral[np.searchsorted(t, u)]-center
    ka, theta = parent.lower.initial_waist(u, order)
    point = np.column_stack((xy, np.full(len(u), parent.lower.WAIST_HALF)))
    first = np.column_stack((-np.sin(theta), np.cos(theta), np.zeros(len(u))))
    second = np.column_stack((-ka*np.cos(theta), -ka*np.sin(theta), np.zeros(len(u))))
    return np.array([point, first, second]), float(np.linalg.norm(integral[-1]))


class Jet:
    """Univariate values, first and second ordinary derivatives."""
    def __init__(self, v, d=0., h=0.):
        self.v, self.d, self.h = v, d, h

    @staticmethod
    def lift(a):
        return a if isinstance(a, Jet) else Jet(a)

    def __add__(self, b):
        b = self.lift(b)
        return Jet(self.v+b.v, self.d+b.d, self.h+b.h)

    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.v, -self.d, -self.h)

    def __sub__(self, b):
        return self + -self.lift(b)

    def __rsub__(self, b):
        return self.lift(b) + -self

    def __mul__(self, b):
        b = self.lift(b)
        return Jet(self.v*b.v, self.d*b.v+self.v*b.d, self.h*b.v+2*self.d*b.d+self.v*b.h)

    __rmul__ = __mul__

    def power(self, a):
        return Jet(self.v**a, a*self.v**(a-1)*self.d,
                   a*self.v**(a-1)*self.h+a*(a-1)*self.v**(a-2)*self.d**2)


def disk_jets(r, u, sigma, pole):
    # Rows are t-jet order, columns are u-jet order. Every call uses one O,H.
    X, frame, shape = parent.spindle(r, u, sigma, True)
    X = X@O.T + np.array([0., 0., pole-1/np.sqrt(1+sigma)])
    frame = O@frame
    e, T, N = (frame[:, :, j] for j in range(3))
    p, v = np.sin(r), -np.cos(r)
    c = Jet(np.cos(u), -np.sin(u), -np.cos(u))
    s = Jet(np.sin(u), np.cos(u), -np.sin(u))
    a = 1-p*p*c*c
    la = (1 + sigma*a.power(-1)).power(.5)
    d = la.power(-1)-la
    g = -s*a.power(-.5)
    h = v*c*a.power(-.5)
    l, m, n = la+d*g*g, d*g*h, la+d*h*h
    def col(x): return np.asarray(x)[:, None]
    eu = -v*T+p*col(l.v)*N
    Tu = v*e+p*col(m.v)*N
    Nu = -p*(col(l.v)*e+col(m.v)*T)
    Nuu = -p*(col(l.d)*e+col(l.v)*eu+col(m.d)*T+col(m.v)*Tu)
    Tuu = v*eu+p*(col(m.d)*N+col(m.v)*Nu)
    ans = np.array([[X, p*e, p*eu], [T, Tu, Tuu],
                    [col(n.v)*N, col(n.d)*N+col(n.v)*Nu,
                     col(n.h)*N+2*col(n.d)*Nu+col(n.v)*Nuu]])
    if np.max(abs(shape-np.stack((l.v, m.v, n.v), axis=1)))>2e-12:
        raise ArithmeticError("The analytic disk shape derivatives use a different frame")
    return ans, N


class Raw:
    def __init__(self, positions, single, x, material):
        self.A = float(material["A"])
        self.B = self.A+float(material["W"])
        self.R = float(material["R"])
        self.sigma, self.pole = x[-2:]
        self.profile = geo.Profile(material)
        mask = positions["t"] <= self.B+1e-12
        self.t = positions["t"][mask].copy()
        self.t[-1] = self.B
        self.u = positions["u"]
        n = len(self.u)
        if n%4 or np.max(abs(self.u-2*np.pi*np.arange(n)/n))>2e-13:
            raise ValueError("A uniform physical quarter-shift angular grid is required")
        if self.t[0] != 0. or np.any(np.diff(self.t)<=0) or not (self.B-WIDTH>self.A>0.):
            raise ValueError("Bad inlet or radial knots")
        X = positions["X"][mask]
        frame = positions["frames"][mask]
        if np.max(abs(X[-1]-single["bridge_at_rim_X"]))>1e-12:
            raise ValueError("These open and single-disk checkpoints have different bridge rims")
        t1 = frame[:, :, 3:6].copy()
        t2 = CubicSpline(self.t, t1, axis=0)(self.t, 1)
        t1[0] = np.array([0., 0., 1.])
        t2[0] = 0.
        # At B the transmitted coefficient n is exactly the matched polar trace.
        # This defines the endpoint second jet for the finite representative.
        ncap = parent.spindle(self.R, self.u, self.sigma)[:, 2]
        t2[-1] = ncap[:, None]*frame[-1, :, 6:9]
        samples = np.array([X-X[0], t1, t2])
        self.coeff = np.fft.rfft(samples, axis=2)/n
        self.coeff[:, :, 1:-1] *= 2
        self.coeff[:, :, 0] = self.coeff[:, :, 0].real
        self.coeff[:, :, -1] = self.coeff[:, :, -1].real
        # Exact waist two-jet for the binary-defined continuum representative.
        self.coeff[:, 0] = 0.
        self.coeff[1, 0, 0, 2] = 1.
        z, _ = disk_jets(self.R, self.u, self.sigma, self.pole)
        if np.max(abs(z[0, 0]-single["single_disk_X"][0]))>8e-12:
            raise ValueError("The archive has a different absolute disk pose")

    def evaluated(self, u, waist):
        k = np.arange(self.coeff.shape[2])
        angles = np.exp(1j*np.outer(k, u))
        # axes are (radial jet order, knot, material angle, xyz).
        work = np.ascontiguousarray(self.coeff.transpose(0, 1, 3, 2))
        arrays = []
        for j in range(3):
            val = (work@(((1j*k)**j)[:, None]*angles)).real.transpose(0, 1, 3, 2)
            val[0] += waist[j]
            arrays.append(val)
        return np.array(arrays)

    def raw_at(self, t, fields):
        idx = np.clip(np.searchsorted(self.t, t, side="right")-1, 0, len(self.t)-2)
        step = self.t[idx+1]-self.t[idx]
        s = (t-self.t[idx])/step
        out = np.zeros((3, 3, fields.shape[-2], 3))
        for k in range(3):
            for end in range(2):
                for order in range(3):
                    value = BASIS_DER[k][end][order](s)*step**(order-k)
                    out[k] += value*fields[:, order, idx+end]
        return out

    def radius(self, t):
        if t<=self.A: return parent.lower.profile(t)[0]
        if t<=self.B: return self.profile.at(t)[0]
        return np.sin(self.B+self.R-t)


class Closed:
    def __init__(self, raw, u, order):
        self.raw, self.u = raw, u
        waist, self.waist_period_error = true_waist(u, order)
        self.waist = waist
        self.fields = raw.evaluated(u, waist)
        disk, _ = disk_jets(raw.R, u, raw.sigma, raw.pole)
        self.gap = disk-raw.raw_at(raw.B, self.fields)

    def jets(self, t, source=None):
        r = self.raw
        if source=="disk" or (source is None and t>r.B):
            return disk_jets(max(0., r.B+r.R-t), self.u, r.sigma, r.pole)[0]
        Y = r.raw_at(t, self.fields)
        if t>=r.B-WIDTH and source!="unjoined":
            s = (t-(r.B-WIDTH))/WIDTH
            for k in range(3):
                for j in range(3):
                    Y[k] += WIDTH**(j-k)*BASIS_DER[k][1][j](s)*self.gap[j]
        return Y

def maxnorm(v):
    return float(np.max(np.linalg.norm(v, axis=-1)))


def six(Y):
    return Y[0,0], Y[1,0], Y[0,1], Y[2,0], Y[1,1], Y[0,2]


def read_geometry(Y, p):
    X, T, U, TT, TU, UU = six(Y)
    N = np.cross(T, U)/p
    area = np.linalg.norm(N, axis=1)
    area2 = area**2
    ok = area>1e-10
    N = np.divide(N, area[:, None], out=np.zeros_like(N), where=ok[:, None])
    def dot(a,b): return np.einsum("ij,ij->i", a, b)
    E, F, G = dot(T,T), dot(T,U)/p, dot(U,U)/p**2
    gram = np.stack((E-1, F, G-1), axis=1)
    mid = (E+G)/2
    sv = np.sqrt(np.maximum(0., mid-np.hypot((E-G)/2, F)))
    a, b, c = dot(TT,N), dot(TU,N)/p, dot(UU,N)/p**2
    cur = np.zeros(len(X))
    if np.any(ok):
        mean = ((a*G-2*b*F+c*E)[ok]/(2*area2[ok]))
        gauss = (a*c-b*b)[ok]/area2[ok]
        cur[ok] = abs(mean)+np.sqrt(np.maximum(0., mean*mean-gauss))
    return gram, sv, cur, N, ok


def phase_and_normals(rows, normals, mask, nu):
    # Each radial circle uses the same true material labels. Quarter-turn
    # indices refer to the same ring on the opposite marked state.
    n = rows.shape[1]
    if n!=nu or n%4: raise ValueError("Unmatched full-O(3) sample circles")
    k = np.unique(np.linspace(0,n,65,endpoint=True).astype(int)[:-1])
    r = np.unique(np.linspace(0,len(rows)-1,min(40,len(rows))).round().astype(int))
    X = rows[r][:, k]; Q = rows[r][:, (k+n//4)%n]
    N = normals[r][:, k]; good = mask[r][:, k]
    a = np.concatenate((X.reshape(-1,3), (X*REFLECT).reshape(-1,3)))
    b = np.concatenate((Q.reshape(-1,3), (Q*REFLECT).reshape(-1,3)))
    nn = np.concatenate((N.reshape(-1,3), (N*REFLECT).reshape(-1,3)))
    ok = np.tile(good.ravel(), 2)
    diam, mat, best = 0., 0., np.inf
    which = None
    for i in range(0,len(a),48):
        delta = a[None,:,:]-a[i:i+48,None,:]
        d2 = np.einsum("ijk,ijk->ij",delta,delta)
        dist = np.sqrt(d2)
        diam = max(diam,float(np.max(dist)))
        mat = max(mat,float(np.max(abs(dist-cdist(b[i:i+48],b))))/2)
        projection = abs(np.einsum("ijk,ik->ij",delta,nn[i:i+48]))
        usable = (d2>1e-20)&(projection>1e-14)&ok[i:i+48,None]
        q = np.divide(d2, 2*projection, out=np.full_like(d2,np.inf), where=usable)
        j0,j1 = np.unravel_index(np.argmin(q),q.shape)
        if q[j0,j1]<best:
            best = float(q[j0,j1]);which=[int(i+j0),int(j1)]
    ac, bc = a-a.mean(axis=0), b-b.mean(axis=0)
    u, _, vh = np.linalg.svd(ac.T@bc)
    rms = float(np.sqrt(np.mean(np.sum((bc-ac@(u@vh))**2,axis=1))))
    return dict(sampled_D_lower=diam, material_pair_lower=mat, material_full_O3_RMS_lower=rms,
                material_lower_over_sampled_D=mat/diam, material_ratio_certified=False,
                sampled_federer_quotient_upper=(best if np.isfinite(best) else None),
                quotient_flat_sample_pair=which, radial_indices=r.tolist(), angular_indices=k.tolist(),
                signed_normals_both_sheets=True, collision_exclusion_proved=False)


def measure(raw, angles, radial, order, out, name):
    if angles<64 or angles%8 or radial<40: raise ValueError("Invalid diagnostic grid")
    u = 2*np.pi*np.arange(angles)/angles
    closed = Closed(raw,u,order)
    # Material joins, physical p transitions and taper faces are actual nodes.
    marks = np.r_[0.,raw.t,raw.profile.starts,raw.B-WIDTH,raw.B,raw.B+raw.R]
    tt = np.unique(np.clip(np.r_[marks,np.linspace(0.,raw.B,radial+1),
                    np.linspace(raw.B,raw.B+raw.R,max(9,radial//10))], 0.,raw.B+raw.R))
    upper, normals, good = [], [], []
    grammax = np.zeros(3)
    rawmax = np.zeros(3); sing = np.inf; peak = 0.; rank_bad = 0
    parts = {}
    worst = [None]*3
    for t in tt:
        Y = closed.jets(t)
        p = raw.radius(t)
        tag = ("shoulder" if t<=raw.A else
               "free_bridge" if t<raw.B-WIDTH else "join" if t<=raw.B else "true_disk")
        sector = parts.setdefault(tag,dict(gram=np.zeros(3), max_curvature=0., min_singular=10., rows=0))
        if abs(t-raw.B-raw.R)<1e-12:
            _, N = disk_jets(0.,u,raw.sigma,raw.pole)
            gram = np.zeros((len(u),3));sv = np.ones(len(u));mask = np.ones(len(u),dtype=bool)
            cur = np.full(len(u),np.sqrt(1+raw.sigma));pole_rows = len(u)
        else:
            gram, sv, cur, N, mask = read_geometry(Y,p)
        G = np.max(abs(gram),axis=0)
        for j in range(3):
            pos=int(np.argmax(abs(gram[:,j])))
            if worst[j] is None or G[j]>grammax[j]:
                worst[j]=dict(t=float(t),azimuth_index=pos,azimuth_count=angles,value=float(gram[pos,j]))
        sector["gram"] = np.maximum(sector["gram"],G)
        sector["max_curvature"] = max(sector["max_curvature"],float(np.max(cur)))
        sector["min_singular"] = min(sector["min_singular"],float(np.min(sv)))
        sector["rows"] += 1
        grammax = np.maximum(grammax,G);sing = min(sing,float(np.min(sv)))
        peak = max(peak,float(np.max(cur)));rank_bad += int(np.count_nonzero(~mask))
        if t<=raw.B:
            rawY = closed.jets(t,"unjoined")
            rawmax = np.maximum(rawmax,np.max(abs(read_geometry(rawY,p)[0]),axis=0))
        upper.append(Y[0,0]);normals.append(N);good.append(mask)
    for sector in parts.values(): sector["gram"] = sector["gram"].tolist()
    # Supply the entire cylinder with its true curvature and metric, plus a
    # middle circle to the independent pair audit. The opposite half is a reflection.
    cylinder = closed.waist[0].copy();cylinder[:,2]=0.
    inward = np.cross(np.tile([0.,0.,1.],(len(u),1)),closed.waist[1])
    upper=np.array([cylinder]+upper);normals=np.array([inward]+normals)
    good=np.array([np.ones(len(u),bool)]+good)
    phase = phase_and_normals(upper,normals,good,angles)
    left = closed.jets(raw.B,"bridge");right = closed.jets(raw.B,"disk")
    left0 = closed.jets(raw.B-WIDTH,"bridge");left1 = closed.jets(raw.B-WIDTH,"unjoined")
    ordered = [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    h = min(np.min(np.diff(raw.t))/12,raw.R/60)
    def anchors(at,sgn,side):
        seq=np.stack([closed.jets(at+sgn*h*j,side)[0,0] for j in range(5)])
        f1=sgn*np.tensordot([-25,48,-36,16,-3],seq,axes=1)/(12*h)
        f2=np.tensordot([35,-104,114,-56,11],seq,axes=1)/(12*h*h)
        return f1,f2
    z1,z2 = anchors(raw.B,-1,"bridge");q1,q2 = anchors(raw.B,1,"disk")
    y = closed.jets(0.)
    initial = [maxnorm(y[0,0]-closed.waist[0]),maxnorm(y[1,0]-[0.,0.,1.]),
               maxnorm(y[2,0]),maxnorm(y[0,1]-closed.waist[1]),maxnorm(y[1,1]),
               maxnorm(y[0,2]-closed.waist[2])]
    high, high_error = true_waist(u,order+4)
    data=out/(name+"-grid.npz")
    np.savez_compressed(data, t=np.r_[-parent.lower.WAIST_HALF,tt],u=u,upper_X=upper,
                        upper_normal=normals,normal_usable=good,theta_quarter_shift=np.pi/2)
    ans=dict(grid_angles=angles,radial_nonpolar_rows=len(tt)-1, pole_cartesian_points_in_chart=1,
             schematic_polar_duplicate_labels=pole_rows, material_pole_exact_spindle=True,
             waist_quadrature_orders=[order,order+4], waist_quadrature_change=maxnorm(high-closed.waist),
             waist_period_error=[closed.waist_period_error,high_error], physical_jet_order=ordered,
             waist_actual_two_jet_errors=initial, both_join_rim_two_jet_jumps=[maxnorm(left[i,j]-right[i,j]) for i,j in ordered],
             start_taper_two_jet_jumps=[maxnorm(left0[i,j]-left1[i,j]) for i,j in ordered],
             independent_one_sided_stencil_step=h,one_sided_rim_radial_derivative_jumps=[maxnorm(z1-q1),maxnorm(z2-q2)],
             raw_end_gaps=[maxnorm(closed.gap[j,0]) for j in range(3)],
             raw_end_gaps_azimuth_derivatives=[maxnorm(closed.gap[j,1]) for j in range(3)],
             raw_position_gram_max=rawmax.tolist(),closed_position_gram_max=grammax.tolist(),
             worst_sampled_material_gram_nodes=worst,
             by_material_band=parts,min_sampled_material_singular=sing,
             sampled_principal_peak=max(peak,parent.lower.K_HIGH),bad_sampled_normals=rank_bad,
             central_cylinder_exact_gram=[0.,0.,0.],central_cylinder_principal_peak=parent.lower.K_HIGH,
             phase_and_normal_chords=phase, finite_map_closed_C2_by_construction=True,
             sampled_gram_globally_verified=False, immersion_verified_globally=False,
             embedding_verified=False, all_time_reach_verified=False, distinct_unmarked_images_verified=False,
             grid_file=dict(name=data.name,bytes=data.stat().st_size,sha256=digest(data)))
    return ans

def outward_l1_rows(coeff):
    """Sum coordinatewise absolute real/imaginary parts by outward binary64 operations.

    Values of the saved finite coefficients are the data for this bound.
    Neither trigonometric samples nor calculated position values enter it.
    """
    inf=np.inf
    val=np.nextafter(abs(coeff.real)+abs(coeff.imag),inf)
    def reduce_axis(a, axis):
        a=np.moveaxis(a,axis,-1)
        while a.shape[-1]>1:
            n=a.shape[-1]
            b=np.nextafter(a[...,:n//2*2:2]+a[...,1:n//2*2:2],inf)
            if n%2: b=np.concatenate((b,a[...,-1:]),axis=-1)
            a=b
        return a[...,0]
    return reduce_axis(reduce_axis(val,3),2)


def coarse_continuum(raw):
    """A directed coarse whole-domain bound for the finite map in exact material coordinates."""
    from fractions import Fraction as F
    from math import comb
    # Bernstein coefficients on [0,1]. All polynomial arithmetic here uses
    # the displayed half-integer coefficients, so the conversion is exact.
    def norm(poly):
        c=[F(float(v)) for v in poly.coef]
        n=len(c)-1
        return max(abs(sum(c[j]*F(comb(i,j),comb(n,j)) for j in range(i+1))) for i in range(n+1))
    cn=[[norm(BASIS_DER[k][1][j]) for j in range(3)] for k in range(2)]
    data=raw.coeff
    if not np.isfinite(data).all(): raise ArithmeticError("Nonfinite finite-map coefficient")
    # k=0 contributes no angular derivative. rfft conventions and exact
    # coordinatewise triangle give an upper bound for the Euclidean norm.
    k=np.arange(data.shape[2],dtype=float)[None,None,:,None]
    upper=outward_l1_rows(data)
    weighted_real=np.nextafter(abs(data.real)*k,np.inf)
    weighted_imag=np.nextafter(abs(data.imag)*k,np.inf)
    # Pack two already-upper nonnegative real arrays as separated components.
    weighted=np.empty(data.shape,dtype=complex)
    weighted.real=weighted_real;weighted.imag=weighted_imag
    upper_u=outward_l1_rows(weighted)
    if not np.isfinite(upper).all() or not np.isfinite(upper_u).all():
        raise ArithmeticError("Fourier bounds overflowed")
    coeff=[[[F(float(x)) for x in row] for row in a] for a in (upper,upper_u)]
    # Exact continuous rim bounds, for every returned sigma in [.19,.23].
    # |Z|<=1.17+.1, |T|=1, |Ztt|<=1.2, |Z_u|<=.1.
    # |T_u|<=1+.1*1.2; for n_u, |a'|<.011, a>.99,
    # |lambda'|<.002 and |(g2^2)'|<2.1 in the disk formula. Thus
    # |n_u|<.54 and |(nN)_u|<.54+1.2*.12<1.
    if not (.19-1e-13<=raw.sigma<=.23+1e-13 and 1.14-1e-13<=raw.pole<=1.17+1e-13):
        raise ValueError("Archived spindle outside the analytic bounds")
    n=len(raw.t)
    gamma=F(11,7)  # sqrt((pi/2)^2 + .01^2)<11/7, by half-period symmetry.
    g0=[F(13,10)+gamma+coeff[0][0][-1],1+coeff[0][1][-1],F(6,5)+coeff[0][2][-1]]
    g1=[F(1,10)+1+coeff[1][0][-1],F(6,5)+coeff[1][1][-1],1+coeff[1][2][-1]]
    width=F(9,20)
    correction0=sum(width**j*cn[0][j]*g0[j] for j in range(3))
    correction_t=sum(width**(j-1)*cn[1][j]*g0[j] for j in range(3))
    correction_u=sum(width**j*cn[0][j]*g1[j] for j in range(3))
    def bound(i,k,du):
        # Exact temporal cardinal basis for the two ends; reflection gives
        # the same norm. Gamma is the common additive curve and is counted once.
        p=raw.t
        a=F(0) if i==0 else F(float(p[i]))
        b=F(193,100) if i+1==n-1 else F(float(p[i+1]))
        if not b>a:raise ValueError("An exact material knot interval collapsed")
        return sum((b-a)**(j-k)*cn[k][j]*(coeff[du][j][i]+coeff[du][j][i+1]) for j in range(3))
    xmax=F(13,10);gmax=[F(0)]*3
    for i in range(n-1):
        active=F(float(raw.t[i+1]))>=F(148,100)-F(1,10**12)
        vmax=gamma+bound(i,0,0)+active*correction0
        speed=bound(i,1,0)+active*correction_t
        tangent=1+bound(i,0,1)+active*correction_u
        # This fixed profile has p>=sin(.10)>.099 everywhere before B:
        # the increasing then decreasing signed speed has one zero maximum,
        # with the minimum at the true outer seam. The cylinder has p=1.
        pmin=F(99,1000)
        cur=[max(1,speed**2-1),speed*tangent/pmin,max(1,(tangent/pmin)**2-1)]
        gmax=[max(x,y) for x,y in zip(gmax,cur)]
        xmax=max(xmax,vmax)
    def up(q):
        v=float(q)
        if F(v)<q:v=np.nextafter(v,np.inf)
        return float(v)
    return dict(complete_finite_map_directed_entry_upper=[up(x) for x in gmax],
                complete_finite_map_directed_D_upper=up(2*xmax),
                continuum_bound_method="outward binary64 coefficient sums, exact rational temporal Bernstein bounds",
                bound_input="saved Fourier coefficients and exact physical waist and spindle",
                all_material_phases_same_entry_bound=True,
                coarse_entry_bound_is_at_least_one=True,
                global_reach_proved=False)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ("parent","config","out"): ap.add_argument("--"+arg,required=True,type=Path)
    options=ap.parse_args();root=options.out;root.mkdir(parents=True,exist_ok=True)
    cfg=json.loads(options.config.read_text());start=time.perf_counter_ns()
    result=dict(status="entered",levels=[],frozen_width=WIDTH,parent_refit_performed=False,
                source_sha256=digest(Path(__file__)))
    def save():
        result["science_ns"]=time.perf_counter_ns()-start
        path=root/"partial.json"
        path.write_text(json.dumps(result,allow_nan=False)+"\n");path.replace(root/"summary.json")
    save()
    try:
        folder=options.parent;ref=cfg["parent"]
        meta=folder/"summary.json"
        if digest(meta)!=ref["summary_sha256"]:raise ValueError("Different compact scientific return")
        actual=json.loads(meta.read_bytes());result["parent_summary_sha256"]=digest(meta)
        if not actual["levels"] or not actual["material_parameters_frozen"]:
            raise ValueError("No actual compact fixed material")
        if actual["new_material"]!=ref["new_material"]:raise ValueError("The returned metric changed")
        frozen=None
        for spec in cfg["levels"]:
            i=spec["parent_level"];state=actual["levels"][i]
            incoming={}
            for key in ("field_checkpoint","real_position_checkpoint","single_disk_checkpoint"):
                if state[key]["sha256"]!=spec[key]:raise ValueError("Unmatched " + key)
                incoming[key]=checked_npz(folder,state[key])
            x=incoming["field_checkpoint"]["all_coefficients"]
            if spec.get("same_as_preceding",False):
                if frozen is None or not np.array_equal(frozen,x):
                    raise ValueError("The purported fixed physical field changed")
            frozen=x.copy()
            raw=Raw(incoming["real_position_checkpoint"],incoming["single_disk_checkpoint"],x,actual["new_material"])
            stem="closed-material-"+str(i);coeffpath=root/(stem+"-definition.npz")
            np.savez_compressed(coeffpath,knots_t=raw.t,real_Fourier_coefficients=raw.coeff,
                                true_disk_sigma=raw.sigma,true_disk_pole=raw.pole,
                                fixed_width=WIDTH,metric_A=raw.A,metric_B=raw.B,metric_R=raw.R,
                                final_knot_exact_numerator=193,final_knot_exact_denominator=100)
            rec=dict(parent_level=i,same_as_preceding=bool(spec.get("same_as_preceding",False)),
                     coefficient_archive=dict(name=coeffpath.name,sha256=digest(coeffpath),bytes=coeffpath.stat().st_size))
            result["levels"].append(rec);save()
            rec["whole_finite_map_bound"]=coarse_continuum(raw);save()
            rec["position"]=measure(raw,int(spec["angles"]),int(spec["radial"]),int(spec["waist_order"]),root,stem)
            save()
            if spec.get("directed_checks"):
                import r938_directed_local_gram_of_the_one_closed_hermite_position as verifier
                rec["local_directed_Gram"]=[]
                with np.load(coeffpath,allow_pickle=False) as stored:
                    definition={k:stored[k] for k in stored.files}
                for setting in spec["directed_checks"]:
                    bound=verifier.assess(definition,rec["position"],setting)
                    frontier=bound.pop("open_rectangles",[])
                    bound["open_rectangle_count"]=len(frontier)
                    if frontier:
                        path=root/(stem+"-open-rectangles-"+str(len(rec["local_directed_Gram"]))+".json")
                        path.write_text(json.dumps(frontier)+"\n")
                        bound["frontier_archive"]=dict(name=path.name,sha256=digest(path),bytes=path.stat().st_size)
                    rec["local_directed_Gram"].append(bound);save()
                    if bound["cover_passed"] or bound["proven_Gram_threshold_violation"]:break
            print("CLOSED_TRUE_POSITION_AND_WHOLE_COEFFICIENT_BOUND",json.dumps(rec),flush=True)
        result["status"]="completed on the returned states";save()
    except Exception as exc:
        result.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save()
        print("CLOSED_POSITION_FAILURE",result["traceback"],flush=True);raise


if __name__=="__main__":
    main()
