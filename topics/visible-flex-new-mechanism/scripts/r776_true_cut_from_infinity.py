"""R776 true positive-cell cut. Signed finite forcing, with a rigorous remaining infinite interval.

Use a bound public Actions Book once(key, fn). Each complex harmonic is
reported as the two real coefficients cos and sin. Source and kernel members
come exclusively from the completed R745 transport of the R734/R735 journals.
"""
from r726_closed_spinor_fourier import public
from r734_true_dyadic_tail import (I, D, B, L0, ZERO, ONE, HALF, MID, sym,
    integral_power, matrix_norm, matrix_product, monotone_trans)
from r772_paid_true_ray import RATIOS, StableRay, into_interval, matvec, values
from r772_infinite_ray_bounds import envelope
from r776_signed_second_order_cells import (TARGETS, MODES, amplitude_identity, true_leaves,
    signed_field, charged_cell, pack, native_fields)


class HigherStable(StableRay):
    def __init__(self, paid, side, mode):
        if mode not in TARGETS or side not in RATIOS:
            raise ValueError('Wrong true target kernel.')
        self.side, self.mode, self.paid, self.first = side, mode, paid, 0
        self.prefix = f'side{side}_m{mode}_n'
        self.cone = paid(f'm{mode}_tail_cone')
        self.nstar = self.cone['cone_index']
        self.lines = {n:paid(self.key(n)+'_accepted_line') for n in range(self.nstar)}
        if any(v['cell'] != n for n,v in self.lines.items()):
            raise ValueError('A target line is at the wrong physical cell.')
        self.data, self.gauge = {}, {}
        self.count = dict(accepted_source_units=0, original_reduced_cells=0)
        line = self.line(0)
        self.gauge[0] = (B/(B-side*L0))**(mode**2)/line[0]


def eigendata(ray, n):
    """Actual source cone and its original O(2^-n) eigenbasis perturbation."""
    ls = I(*ray.cone['lam_stable'])
    e = I(I(*ray.cone['eigenbasis_error']).norm())
    j, k = ray.mode, ray.mode**2
    a = integral_power(HALF, MID, -5)
    b = 256*k*(k-1)*integral_power(MID, ONE, 3)/B**2
    P = (a/(ls-1+a*b), ONE, ONE, (16-ls)/a)
    det = P[0]*P[3]-P[1]*P[2]
    pin = tuple(v/det for v in (P[3],-P[1],-P[2],P[0]))
    st = ray.normalized_state(ray.nstar)
    stable = I(matvec(pin, st)[0].norm())
    for _ in range(ray.nstar, n):
        stable *= I(ls.norm())+2*e
        e /= 2
    partial = 2*(1+a)*(1+b)
    coord = partial*I(matrix_norm(P))*stable
    return coord, partial, I(ls.norm())+2*e


def uniform_data(ray, n):
    if n >= ray.nstar:
        size, partial, _ = eigendata(ray, n)
        return size, partial
    leaves = true_leaves(ray.paid, ray.side, ray.mode, n, ray.lines[n]['depth'])
    state = signed_field(ray, n, leaves)
    size = I(max(x.norm() for pair in state for x in pair))
    # Entrywise nonnegative upper matrices dominate any partial, skipping a
    # primitive is also bounded by it since both diagonal bounds are >=1.
    M = (ONE, ZERO, ZERO, ONE)
    for leaf in reversed(leaves):
        M = matrix_product(tuple(I(z.norm()) for z in leaf.partial), M)
    return size, I(matrix_norm(M))


def uniform_forcing(allrays, amplitudes, n):
    s = allrays[2].side
    L, rho = L0/(2**n), into_interval(RATIOS[s])
    rlo, rhi = rho*(B-L0), rho*(B+L0)
    R = rho*B
    hi = 8*L**3
    lo = L**5/1024
    m = 1+hi*hi
    mu = hi*hi/2
    lograte = (10/L+2*B*monotone_trans(1024/L**2, 'ln')/L**2)/rho
    sa, sb, sd, ba, da, sbb = [ZERO]*6
    size, kmat = {}, {}
    for j,ray in allrays.items():
        size[j], kmat[j] = uniform_data(ray, n)
        if j not in (2,3):
            continue
        b, d, _, _ = envelope(L, s, j, size[j], size[j])
        strength = sum((I(z.norm()) for z in amplitudes[j]), ZERO)
        b, d = strength*b, strength*d
        sb += j*b
        sd += j*d
        ba += b
        da += d
        sbb += j*j*b
    # At n+k beyond all fast cones the two contributions to A have growth
    # gamma^k 2^(5k) and gamma^k respectively, and log grows at most 1+k.
    q = 2*(lograte*(2*sd+sb)*(da+mu*ba)+(m/rlo)*sb*sbb)
    ds = rho*L/2
    dz = ds*rhi*hi*hi*q
    denominator = rlo*lo*lo/(m*m*(m+1))
    raw_coupling = lograte*hi**3/2+hi/(2*rlo)
    dx_direct = ds*hi*q
    kernels = {}
    for j in TARGETS:
        k = j*j
        S = rhi*hi*q/j
        a0 = rho*L*(R/rlo)**k*S
        a1 = 32*k*rho*rho*(rhi/R)**k*hi*S/(rlo*L**3)
        kernels[j] = 8*kmat[j]*I(max(a0.hi, a1.hi))
        # Half a t-cell and the terminal diag(1,16) give factor 8.
    return dict(jump=kernels, coordinates=size, dz=dz, den=denominator,
                dc=ds*raw_coupling, direct=dx_direct, ds=ds, q=q)


def cut_from_infinity(rays, amplitudes, side, subdivisions, once, signed_cells=None):
    """Corrected f_2(cut)=0 for j=4,5,6; both j=1 cap constants are fixed.

    signed_cells chooses how many ACTUAL shallow cells to integrate with signs.
    All other true cells and the whole remaining infinite tail retain a rigorous
    two-sided interval. A wider returned interval is an unresolved observation.
    """
    public()
    allrays = {j:rays[side,j] for j in (2,3)}
    for j in TARGETS:
        allrays[j] = HigherStable(allrays[2].paid, side, j)
    smallest = min(ray.nstar for ray in allrays.values())
    M = smallest if signed_cells is None else signed_cells
    if type(M) is not int or not 0 <= M <= smallest:
        raise ValueError('Signed prefix must be within the common completed true transfer archive.')
    N = max(ray.nstar for ray in allrays.values())
    gamma = ONE/1800
    while any(eigendata(ray, N)[2].hi > gamma.lo for ray in allrays.values()):
        N += 1
    identity = amplitude_identity(amplitudes)
    def bound(n):
        def compute():
            u = uniform_forcing(allrays, amplitudes, n)
            return {k:({str(i):v.bounds() for i,v in z.items()} if isinstance(z,dict) else z.bounds())
                    for k,z in u.items()}
        value = once(f'r776_abs_v1_{identity}_s{side}_n{n}', compute)
        return {k:({int(i):I(*v) for i,v in z.items()} if isinstance(z,dict) else I(*z))
                for k,z in value.items()}
    u = bound(N)
    alpha = gamma**2
    az, ax, aj = alpha*2**6, alpha*2**12, alpha*2**10
    if max(az.hi,ax.hi,aj.hi) >= 1:
        raise ArithmeticError('Weighted genuine cap sums did not contract.')
    Z = u['dz']/(1-az)**2
    # At depth N+k, |Y| <= (Z/den)(1+k) gamma^(2k)2^(16k).
    # True step times raw_coupling <= dc(1+k)2^(-4k).
    X = (u['direct']+u['dc']*Z/u['den'])*(1+ax)/(1-ax)**3
    first = [(sym(Z.hi), sym(X.hi)) for _ in range(2)]
    transverse = {}
    for j in TARGETS:
        # D_n = -sum det(h_{i+1},J_i)/16^(i+1-n).
        t = (2*u['coordinates'][j]*gamma*u['jump'][j]/16)/(1-aj*gamma/16)**2
        transverse[j] = [sym(t.hi), sym(t.hi)]
    deep = dict(first=[pack(x) for x in first],
                transverse={str(j):pack(v) for j,v in transverse.items()})
    for n in range(N-1, M-1, -1):
        u = bound(n)
        first = [(z+sym(u['dz'].hi), x+sym((u['direct']+
                  u['dc']*(I(z.norm())+u['dz'])/u['den']).hi)) for z,x in first]
        for j in TARGETS:
            # Both genuine ends of the same cell are in its continuous coordinate
            # enclosure before rescaling. At the smaller-t end Z changes by 16.
            upper = 32*u['coordinates'][j]*u['jump'][j]
            transverse[j] = [(v+sym(upper.hi))/16 for v in transverse[j]]
    for n in range(M-1, -1, -1):
        obs = charged_cell(rays, amplitudes, side, n, subdivisions, once)
        new = []
        for (z,x), row in zip(first, obs['j1_cap_toward_cut']):
            dz, gain, dx = values(row)
            new.append((z+dz, x+gain*z+dx))
        first = new
        for j in TARGETS:
            F, Z = allrays[j].normalized_state(n+1)
            row = obs['higher_cut_toward_cap'][str(j)]
            for i in range(2):
                p, q = values(row['J'][i])
                transverse[j][i] = (transverse[j][i]-F*q+Z*p)/16
    rho = into_interval(RATIOS[side])
    r, R, w = rho*(B-side*L0), rho*B, L0**4/2
    m = monotone_trans(1+w*w, 'sqrt')
    mu = w*w/(m*(1+m))
    traces = {}
    for j in MODES:
        port = []
        for phase in range(2):
            if j == 1:
                z,x = first[phase]
                d = x/w
                b = (m+1)*d-z/(r*mu/m)
            else:
                z = transverse[j][phase]/allrays[j].normalized_state(0)[0]
                H = side*(R/r)**(j*j)*L0**4*z/(32*rho*w)
                b,d = (m+1)*H/(j*w), -w*H/j
            port.append(dict(B=b.bounds(), D=d.bounds()))
        traces[str(j)] = port
    return dict(side=side, actual_cut=r.bounds(), amplitude_identity=identity,
                deep_start=N, common_archived_transfer_cells=smallest, signed_cells=M,
                all_deeper_cells_included=True, end_of_signed_prefix=M, deep_start_bounds=deep,
                gamma=gamma.bounds(), angular_basis=['cos','sin'], second_order_cap_to_cut=traces,
                j1_cut_primitives=[pack(v) for v in first],
                gauge='j1 zero cap constants; j456 true f_2(cut)=0',
                excludes_zero={j:[any(I(*x[k]).distance_from_zero()>0 for k in ('B','D')) for x in pairs]
                               for j,pairs in traces.items()}, full_shell_solution=False)


def closed_period_cut(rays, reference, oriented_positive_beta=None):
    """Intersect the two true j=1 primitives with horizontal period and optional height.

    The optional scalar must enclose -integral(r_cap -> actual_cut) J0/(W r^2)
    for the SAME positive-slope caps, original f2=f3=1 at cell-zero cut,
    with signed physical r measure. A predecessor's different cut, gauge
    or absolute enclosure must be converted by its actual recorded units.
    """
    from r772_paid_true_ray import BASE_LENGTH, inter
    side = reference['side']
    if reference['amplitude_identity'] != amplitude_identity({2:(ONE,ZERO),3:(ONE,ZERO)}):
        raise ValueError('The cap-period comparison uses its canonical real two-mode source.')
    rho = into_interval(RATIOS[side])
    R, r, w = rho*B, rho*(B-side*L0), L0**4/2
    m = monotone_trans(1+w*w, 'sqrt')
    mu = w*w/(m*(1+m))
    states = {j:rays[side,j].normalized_state(0) for j in (2,3)}
    modes = native_fields(side, BASE_LENGTH, r, w, states)
    (b2,d2),(b3,d3) = modes[2], modes[3]
    a2, a3 = d2/m+mu*b2, d3/m+mu*b3
    t2, t3 = 2*(d2/m-mu*b2), 3*(d3/m-mu*b3)
    horizontal = r*(t2*a3-t3*a2+a2*a3)/2
    (zc,xc),(zs,xs) = (values(row) for row in reference['j1_cut_primitives'])
    zc,xc,zs = inter(zc,ZERO),inter(xc,ZERO),inter(zs,horizontal)
    cross = dict(horizontal_period_z_sine=horizontal.bounds(),
                 original_double_integrals=reference['j1_cut_primitives'])
    if oriented_positive_beta is not None:
        if isinstance(oriented_positive_beta, (tuple, list)):
            if len(oriented_positive_beta) != 2:
                raise ValueError('Expected both directed endpoints of the R745 beta interval.')
            beta = I(*oriented_positive_beta)
        else:
            beta = I(oriented_positive_beta)
        # f_2=f_3=1 exactly at this physical cut; use the archived Z for f'.
        fp, gp = [j*j/r+side*(R/r)**(j*j)*L0**4*states[j][1]/(32*rho*w) for j in (2,3)]
        K = w*(9*fp/(2*r)-4*gp/(3*r)-6/r**2)
        angular = ((2*b2*a3-3*b3*a2)/(m+1)-(2*a2*d3-3*a3*d2))/2
        vertical = beta-K/2+w*zs/r-w*angular/m
        xs = inter(xs,vertical)
        cross.update(oriented_beta0=beta.bounds(), actual_R635_K=K.bounds(),
                     vertical_position_x_sine=vertical.bounds())
    refined = dict(reference)
    refined['second_order_cap_to_cut'] = dict(reference['second_order_cap_to_cut'])
    port = []
    for z,x in ((zc,xc),(zs,xs)):
        d = x/w
        b = (m+1)*d-z/(r*mu/m)
        port.append(dict(B=b.bounds(), D=d.bounds()))
    refined['second_order_cap_to_cut']['1'] = port
    refined['j1_cut_primitives'] = [pack((zc,xc)),pack((zs,xs))]
    refined['j1_independent_coordinates'] = cross
    refined['excludes_zero'] = dict(reference['excludes_zero'])
    refined['excludes_zero']['1'] = [any(I(*a[k]).distance_from_zero()>0 for k in ('B','D')) for a in port]
    return refined


def canonical_cut(rays, side, subdivisions, once, signed_cells=None):
    """One genuinely paid cosine/cosine source gives the entire four-amplitude family."""
    reference = {2:(ONE, ZERO), 3:(ONE, ZERO)}
    limit = 'all' if signed_cells is None else str(signed_cells)
    key = f'r776_canonical_cut_v2_s{side}_faces{subdivisions}_signed{limit}'
    def assemble():
        raw = cut_from_infinity(rays, reference, side, subdivisions, once, signed_cells=signed_cells)
        return closed_period_cut(rays, raw)
    return once(key, assemble)


def material_amplitudes(q_tail, normalizations, side):
    """Decode the ORIGINAL eight physical R772 coefficients and four stored binary scales.

    q_tail follows r772_true_cap_rows.augmented_labels: side -1,+1, j=2,3,
    cos,sin. normalizations must be from the same R772 physical row receipt.
    Python Decimal.from_float converts each stored binary64 number exactly.
    """
    if side not in RATIOS or len(q_tail) != 8:
        raise ValueError('Wrong R772 side or eight-parameter tail.')
    offset = 0 if side == -1 else 4
    result = {}
    for i, j in enumerate((2,3)):
        scale = I(D.from_float(float(normalizations[side,j])))
        pair = [I(D.from_float(float(q_tail[offset+2*i+k]))) for k in range(2)]
        if not scale.lo.is_finite() or scale.lo < 1 or not all(x.lo.is_finite() for x in pair):
            raise ValueError('Invalid original R772 coefficient or true source scale.')
        result[j] = tuple(x/scale for x in pair)
    return result


def oriented_cut(reference, amplitudes):
    """Exact phase covariance; the canonical pure-sine cut solves each real radial kernel once."""
    from r776_signed_second_order_cells import product
    canonical = {2:(ONE, ZERO), 3:(ONE, ZERO)}
    if reference['amplitude_identity'] != amplitude_identity(canonical):
        raise ValueError('Expected the original cos(2s)+cos(3s) computation.')
    z = {j:(p[0], -p[1]) for j,p in amplitudes.items()}
    factors = {1:product(z[3], (z[2][0],-z[2][1])), 4:product(z[2],z[2]),
               5:product(z[2],z[3]), 6:product(z[3],z[3])}
    traces = {}
    for j in MODES:
        real, imag = factors[j]
        c,s = reference['second_order_cap_to_cut'][str(j)]
        pairs = [{}, {}]
        for key in ('B','D'):
            if I(*c[key]).distance_from_zero() > 0:
                raise ArithmeticError('Original canonical enclosure contradicts exact odd parity.')
            base = I(*s[key])
            pairs[0][key], pairs[1][key] = (base*imag).bounds(), (base*real).bounds()
        traces[str(j)] = pairs
    return dict(side=reference['side'], actual_cut=reference['actual_cut'], gauge=reference['gauge'],
                source_identity=amplitude_identity(amplitudes), signed_reference=reference['amplitude_identity'],
                physical_amplitudes={str(j):pack(x) for j,x in amplitudes.items()},
                phase_factors={str(j):pack(x) for j,x in factors.items()},
                angular_basis=['cos','sin'], second_order_cap_to_cut=traces,
                new_integrals=0, full_shell_solution=False)
