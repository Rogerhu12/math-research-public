"""Optimize a complete physical affine deformation on the unchanged R453 metric."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
import json
from math import comb
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh
from scipy.optimize import linprog


PARENT = '56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e'
METRIC = '03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8'
MAXIMUM = Q(3, 12500)
EXPANSION = Q(7, 2000)
DIAMETER = Q('3.6685086914405443')
REACH = Q(367, 1000)
PAIRS = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))


def local(name):
    path = Path(__file__).with_name(name + '.py')
    spec = spec_from_file_location(name, path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bernstein(degree, tau):
    return np.array([comb(degree, i) * tau**i * (1-tau)**(degree-i)
                     for i in range(1, degree+1)])


def rotation(h):
    c, s = np.cos(h), np.sin(h)
    return np.array([[c, -s, 0.], [s, c, 0.], [0., 0., 1.]])


def symmetric(row):
    out = np.zeros((3, 3), dtype=row.dtype)
    for v, (i, j) in zip(row, PAIRS):
        out[i, j] = out[j, i] = v
    return out


def max_radius(c):
    exact = np.vectorize(lambda a: Q(float(a)), otypes=[object])(c)
    return max(sum(abs(v) for v in row) for ctrl in exact for row in symmetric(ctrl))


def complete_geometry(c):
    radius = max_radius(c)
    exact = np.vectorize(lambda x: Q(float(x)), otypes=[object])(c)
    edges = [(Q(), Q())]
    for ctrl in exact:
        z = symmetric(ctrl)
        spread = [sum(abs(z[i,j]) for j in range(3) if i!=j) for i in range(3)]
        edges.append((min(z[i,i]-spread[i] for i in range(3)),
                      max(z[i,i]+spread[i] for i in range(3))))
    lower, upper = min(x for x,y in edges), max(y for x,y in edges)
    if lower <= -1 or radius > EXPANSION:
        raise ValueError('physical affine deformation exceeds the global eigenvalue budget')
    # The same Bernstein weights interpolate both numerators and denominators.
    reach = REACH*min((1+lo)/(1+hi/2) for lo,hi in edges)
    terminal_low, terminal_high = edges[-1]
    change_size = max(abs(terminal_low),abs(terminal_high))
    perturb = change_size/(2+min(Q(),terminal_low))
    contraction = max(Q(),-terminal_low)/(2+min(Q(),terminal_low))
    diameter = DIAMETER
    material = Q(186793742596199075802507, 10**24) - Q('1.874')*perturb
    # Directed 128-bit R453 chord [2,3] from run 46607881990.
    delta = Q(73093857271095878783867619250846266, 2**128)
    terminal = Q(601684709704175077120922312085903802997, 2**128)
    remaining = delta-contraction*terminal
    if reach < diameter/10 or material < diameter/20 or remaining <= 0:
        raise ArithmeticError('affine geometric transfer failed')
    return dict(whole_reach_lower=str(reach), initial_diameter_upper=str(diameter),
                material_lower=str(material), distinguished_chord_lower=str(remaining),
                spectral_radius_upper=str(radius), eigenvalue_range=[str(lower),str(upper)],
                image_separation_positive=True)


class Family:
    def __init__(self, parent, controls):
        self.parent = parent
        self.original = parent.original
        self.space = parent.space
        self.controls = np.ascontiguousarray(controls, dtype='<f8')
        self.controls.setflags(write=False)
        self.geometry = complete_geometry(self.controls) if parent.physical == PARENT else None
        self.identity = dict(parent=parent.physical, metric=self.original.metric_id,
            kind='positive definite corotating affine square root with zero initial strain matrix',
            matrix_slots=PAIRS, degree=len(controls),
            bernstein_coefficients=sha256(self.controls.tobytes()).hexdigest())
        self.physical = sha256(json.dumps(self.identity, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

    def six(self, chart, x, u, h):
        y = self.parent.six(chart, x, u, h)
        if h == 0:
            return y
        s = symmetric(bernstein(len(self.controls), h/self.space.time_endpoint) @ self.controls)
        vals, Z = np.linalg.eigh(np.eye(3)+s)
        if min(vals) <= 0:
            raise ValueError('invalid affine deformation')
        r = rotation(h)
        matrix = r @ ((Z * np.sqrt(vals)) @ Z.T) @ r.T
        return y @ matrix.T


class Observations:
    def __init__(self, family, radial, angles, phases, offset):
        self.rows = []
        self.times = (np.arange(phases)/(phases-1) if not offset else
                      np.unique(np.r_[0., 1., (np.arange(phases-1)+.37)/(phases-1)]))
        u = np.unique(np.mod(np.r_[2*np.pi*(np.arange(angles)+offset)/angles,
                                   getattr(family, 'material_angular_nodes', ())], 2*np.pi))
        extra = getattr(family, 'material_radial_nodes', {})
        for j in range(6):
            xs = np.r_[0., 1., (np.arange(radial)+(.72 if offset else .5))/radial, extra.get(j, ())]
            if j in (0, 5):
                focus = np.r_[.14, .17, .19, .20, .203125, .204, .205, .21, .23, .27, .51, .54]
                xs = np.r_[xs, focus if j == 5 else 1-focus]
            x = np.unique(xs)
            initial = family.original.six(j, x, u)
            v, w = initial[1], initial[2]
            e = np.sum(v*v, axis=-1)
            slope = np.sum(v*w, axis=-1)/e
            g = np.sum((w-slope[...,None]*v)**2, axis=-1)
            for tau in self.times[1:]:
                h = tau*family.space.time_endpoint
                y = family.six(j, x, u, h)
                v = (y[1]/np.sqrt(e)[...,None]) @ rotation(h)
                w = ((y[2]-slope[...,None]*y[1])/np.sqrt(g)[...,None]) @ rotation(h)
                v, w = v.reshape(-1,3), w.reshape(-1,3)
                initial_form = np.stack([np.sum(v*v,axis=1)-1, np.sum(v*w,axis=1),
                                         np.sum(w*w,axis=1)-1], axis=1)
                self.rows.append((j, tau, x, u, v, w, initial_form))

    def price(self, controls, cuts=False):
        peak = -1.
        witness = None
        rows = []
        for j, tau, x, u, v, w, initial in self.rows:
            clock = bernstein(len(controls), tau)
            s = symmetric(clock @ controls)
            a, b, c = initial.T
            sv, sw = v@s, w@s
            a = a + np.sum(v*sv, axis=1)
            b = b + np.sum(w*sv, axis=1)
            c = c + np.sum(w*sw, axis=1)
            spread = np.hypot(a-c, 2*b)
            angle = .5*np.arctan2(2*b, a-c)
            for sign in (-1, 1):
                values = (spread+sign*(a+c))/2
                idx = int(np.argmax(values))
                if values[idx] > peak:
                    peak = float(values[idx])
                    ix, iu = divmod(idx, len(u))
                    witness = [j, float(x[ix]), float(u[iu]), float(tau), sign]
                if not cuts:
                    continue
                sel = np.argpartition(values, -min(3,len(values)))[-min(3,len(values)):]
                ang = angle[sel] + (np.pi/2 if sign < 0 else 0)
                vec = np.cos(ang[:,None])*v[sel] + np.sin(ang[:,None])*w[sel]
                for d in vec:
                    factors = np.array([d[k]*d[m]*(2 if k!=m else 1) for k,m in PAIRS])
                    jacobian = sign*np.outer(clock, factors).ravel()
                    intercept = sign*(d@d-1)
                    rows.append((jacobian, intercept))
        return peak, witness, rows


def control_rows(order):
    rows = []
    for time in range(order):
        for ii in range(3):
            picked = [k for k, pair in enumerate(PAIRS) if ii in pair]
            for signs in product((-1,1), repeat=3):
                row = np.zeros(6*order+1)
                row[time*6+np.array(picked)] = signs
                rows.append(row)
    return rows


def correlated_shape_rows(order):
    # At each Bernstein index, the minimum of all lower row forms bounds
    # lambda_min below. The maximum of the upper row forms bounds lambda_max.
    # Enumerating the signs for both rows encodes their coupled reach test.
    forms=[]
    for i in range(3):
        cross=[k for k,(a,b) in enumerate(PAIRS) if a!=b and (i==a or i==b)]
        for signs in product((-1,1),repeat=2):
            vector=np.zeros(6)
            vector[i]=1
            vector[cross]=signs
            forms.append(vector)
    ratio=float((DIAMETER+Q(1,10**8))/(10*REACH))
    rows=[]; bounds=[]
    for k in range(order):
        def add(form,bound):
            full=np.zeros(6*order+1);full[6*k:6*k+6]=form
            rows.append(full);bounds.append(bound)
        for v in forms:
            add(v,1.-1e-8)
            add(-v,float(MAXIMUM/EXPANSION)*(1.-1e-8))
        for lo in forms:
            for hi in forms:
                add(.5*ratio*hi-lo, (1.-ratio)/float(EXPANSION))
    return rows,bounds


def optimize(observers, order, iterations, correlated_shape=False):
    base = np.zeros((order, 6))
    initial = [obs.price(base)[:2] for obs in observers]
    scale = max(row[0] for row in initial)
    if scale <= 0:
        return base, initial, []
    if correlated_shape:
        rows,rhs = correlated_shape_rows(order)
        amplitude = EXPANSION
    else:
        rows = control_rows(order)
        rhs = [1.-1e-9]*len(rows)
        amplitude = MAXIMUM
    current, best, best_value = base, base.copy(), scale
    history = []
    for it in range(iterations):
        for obs in observers:
            for row, gap in obs.price(current, cuts=True)[2]:
                rows.append(np.r_[float(amplitude)*row/scale, -1])
                rhs.append(-gap/scale)
        target = np.zeros(6*order+1)
        target[-1] = 1
        sol = linprog(target,A_ub=np.asarray(rows),b_ub=np.asarray(rhs),
                      bounds=[(-1,1)]*(6*order)+[(0,None)],method='highs',
                      options={'primal_feasibility_tolerance':1e-9, 'dual_feasibility_tolerance':1e-9})
        if not sol.success:
            raise ArithmeticError(('affine physical minimax', sol.message))
        current = float(amplitude)*sol.x[:-1].reshape(order,6)
        rho = max_radius(current)
        if rho > amplitude:
            current *= float((1-Q(1,2**35))*amplitude/rho)
        if max_radius(current) > amplitude:
            raise ArithmeticError('actual rounded controls exceed the shape constraint')
        if correlated_shape:
            complete_geometry(current)
        measured = [obs.price(current)[:2] for obs in observers]
        value = max(x[0] for x in measured)
        if value < best_value:
            best_value, best = value, current.copy()
        history.append(dict(pass_index=it+1, rows=len(rows), peaks=measured,
                            finite_restricted_lp=float(sol.fun*scale)))
        if value <= float(sol.fun*scale) + 2e-10:
            break
    return best, initial, history


def direct_witness(family, measured):
    j, x, u, tau, sign = measured[1]
    y = family.six(j, [x], [u], tau*family.space.time_endpoint)[1:3, 0, 0]
    y0 = family.original.six(j, [x], [u])[1:3, 0, 0]
    g = y0 @ y0.T
    direct = float(np.max(sign*eigvalsh(y@y.T-g, g)))
    if sign < 0:
        direct = float(-np.min(eigvalsh(y@y.T-g, g)))
    if abs(direct-measured[0]) > 3e-11:
        raise ArithmeticError(('independent affine square-root pullback', direct, measured))
    return direct


def main(args):
    parent = local('3f95_r262_r447_candidate_diameter').load_field(
        args.factory,args.exterior,args.reference,args.discovery)
    if parent.physical != PARENT or parent.original.metric_id != METRIC:
        raise ValueError('the affine completion uses the exact R453 initial family')
    obs = [Observations(parent,18,77,7,0), Observations(parent,25,103,9,.433)]
    controls, baseline, history = optimize(obs,args.degree,args.iterations,args.correlated_shape)
    family = Family(parent, controls)
    for row in history:
        print(json.dumps(row,allow_nan=False),flush=True)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    np.savez(args.out,c=controls,parent=PARENT,fixed_metric=METRIC,physical=family.physical)
    independent = Observations(parent,33,149,13,.173)
    final_test = independent.price(controls)[:2]
    direct = direct_witness(family, final_test)
    print(json.dumps(dict(stage='actual-affine-R453-fixed-initial-metric', identity=family.identity,
        physical=family.physical, archive=sha256(args.out.read_bytes()).hexdigest(),
        control_count=controls.size, changed=bool(np.any(controls)),
        training_parent=baseline, training_final=[o.price(controls)[:2] for o in obs],
        independent_parent=independent.price(np.zeros_like(controls))[:2],
        independent_final=final_test, independent_true_sixjet=direct, whole_geometry=family.geometry,
        continuous_gram_proved=False),allow_nan=False),flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for name in ('factory','exterior','reference','discovery','out'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--correlated-shape',action='store_true')
    p.add_argument('--degree',type=int,default=4)
    p.add_argument('--iterations',type=int,default=10)
    main(p.parse_args())
