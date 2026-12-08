"""Evaluate material heights and two angular derivatives of the actual linear response."""
import argparse
import hashlib
import json
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np

WEIGHT_SHA = "3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231"
RHO = 4.79154174e-10
UP = 1.000000001
DOWN = .999999999
STRIPS = ('0', '.0009', '.00225', '.005')
BANDS = ((0, 15), (0, 24), (0, 46), (47, 128), (129, 256), (257, 354), (0, 354))
SUBDIVISIONS = 4


def new_impedance(initial, s_lower, t_lower, t_upper):
    """Lower bound after an interval with tanh argument contained in [t_lower,t_upper]."""
    def evaluate(t):
        # At fixed t this expression increases in both the incoming impedance and s.
        return s_lower * (initial + s_lower * t) / (s_lower + initial * t)

    # For fixed initial and s it is monotone in t, in either direction.
    return np.minimum(evaluate(t_lower), evaluate(t_upper)) * DOWN


def setup_transfer(nodes, principal):
    h = np.diff(nodes)
    n = 3 * np.arange(355, dtype=float)
    weights = (principal / 34 + RHO) * DOWN
    v = weights[:, 2, None] + weights[:, 1, None] * n[None, :]**2
    a = weights[:, 0, None]
    s = np.sqrt(a * v) * DOWN
    step = h[:, None] * np.sqrt(v / a) / SUBDIVISIONS
    zl, zu = step * DOWN, step * UP
    # tanh(z) >= z/(1+z), tanh(z) <= min(z,1).
    tl = (zl / (1 + zl)) * DOWN
    tu = np.minimum(1.0, zu * UP)
    count = len(h) * SUBDIVISIONS
    left = np.zeros((count + 1, 355))
    right = np.zeros_like(left)
    for k in range(count):
        i = k // SUBDIVISIONS
        left[k+1] = new_impedance(left[k], s[i], tl[i], tu[i])
        j = (count - 1 - k) // SUBDIVISIONS
        right[count-1-k] = new_impedance(right[count-k], s[j], tl[j], tu[j])
    if not np.isfinite(left).all() or not np.isfinite(right).all():
        raise ArithmeticError("invalid admittance recursion")
    return left, right


def observations():
    n = 3 * np.arange(355, dtype=float)
    mass = np.where(n == 0, 1., .5)
    omega = np.sqrt(1 + n*n)
    rows, labels = [], []
    with localcontext() as ctx:
        ctx.prec = 50
        for label in STRIPS:
            delta = Decimal(label)
            hyperbolic = [((delta*(3*j)).exp()+(-delta*(3*j)).exp())/2 for j in range(355)]
            rad = np.array([float(c) for c in hyperbolic]) * UP
            for lo, hi in BANDS:
                mask = (n >= 3*lo) & (n <= 3*hi)
                for order in range(3):
                    # Point evaluation uses one real test for every argument of the complex output.
                    rows.append(mask * rad**2 * n**(2*order) / mass * UP)
                    labels.append((label,lo,hi,order))
    coeff = np.asarray(rows)
    norm = np.sqrt(np.sum(coeff/omega[None, :], axis=1) * 1.00000001) * UP
    return coeff, norm, labels


def estimate(impedance, zfactor, coeff, ordinary, trial, gamma, ports):
    if np.min(impedance) <= 0 or not np.isfinite(impedance).all():
        raise ArithmeticError("zero weight at an observation")
    w2 = (1 / impedance) @ coeff.T
    z2 = zfactor[:, None] * np.sum(coeff, axis=1)[None, :]
    diagonal = np.sqrt((w2 + (306/.0998) * z2) * UP) * UP
    port = 4094536292 * ports * (2.533 * ordinary[None, :] + np.sqrt(z2) * UP)
    return (trial * ordinary[None, :] + diagonal * gamma + port) * UP


def complement_quarters():
    """Squared P6-complement derivative traces on the four quarters of [0,1]."""
    n, q = 4096, 1 << 120
    denominators = [1, n]
    for degree in range(2, 7):
        denominators.append(degree * n * denominators[-1])
    maxima = [0] * 4
    for i in range(n + 1):
        x = 2*i - n
        p = [1, x]
        for degree in range(2, 7):
            p.append((2*degree-1)*x*p[-1] - (degree-1)**2*n*n*p[-2])
        cost = q*i*(n-i)//(n*n) + 1
        for degree in range(1, 6):
            top = p[degree+1]*denominators[degree-1] - p[degree-1]*denominators[degree+1]
            bot = denominators[degree+1]*denominators[degree-1]
            cost -= q*top**2//(4*(2*degree+1)*bot**2)
        for quarter in range(4):
            if quarter*n <= 4*i <= (quarter+1)*n:
                maxima[quarter] = max(maxima[quarter],cost)
    upper = [x + 9*q//(n*n) + 2 for x in maxima]
    if max(upper)*1000000000 >= 27993005*q:
        raise ArithmeticError('unexpected complementary trace')
    return np.array(upper,dtype=float) / float(q) * UP


def main(weights_path, out, resolved_source=False):
    if hashlib.sha256(weights_path.read_bytes()).hexdigest() != WEIGHT_SHA:
        raise ValueError("unexpected installed weight tape")
    with np.load(weights_path, allow_pickle=False) as data:
        nodes = data['nodes'].copy()
        d = data['principal'].copy()
        if float(data['comparisonFactor']) != 34 or float(data['reserve']) != RHO:
            raise ValueError("different signed comparison")
    if d.shape != (4119,3) or len(nodes) != 4120 or np.min(np.diff(nodes))<=0 or nodes[-1]-nodes[0]<=10:
        raise ValueError("different material mesh")
    if not np.isfinite(d).all() or np.min(d)<0:
        raise ValueError("invalid component weights")
    left, right = setup_transfer(nodes, d)
    coeff, ordinary, labels = observations()
    xi = 1.349704e-8 if resolved_source else 2.635e-8
    residual_root = 1.810296e-13 if resolved_source else 3.516374e-13
    # The unprojected independent gauges and the physical mean trials remain in the port price.
    gamma = (residual_root + xi * 3.479143e-6) * UP
    ports = (2.241e-20 + xi * 3.074358e-18) * UP
    trial = (3.917e-17 + 1.444e-19 + 7.223e-20 + xi *
             (1.236115e-5 + 3.358096e-11*31.433103 + 1.002192e-11*95.329815)) * UP
    N = SUBDIVISIONS
    at_node = estimate((left[::N]+right[::N])*DOWN, np.zeros(len(nodes)), coeff, ordinary,
                       trial, gamma, ports)
    totals=[]
    h = np.diff(nodes) * UP
    quarter_bounds = complement_quarters() if resolved_source else np.ones(N)
    for k in range(N):
        low,high = k/N,(k+1)/N
        # The exact load of a zero-end test at an interior point has derivative dual
        # <= sqrt(h*u*(1-u)); the P6 restriction only improves it.
        maximizer = min(high,max(low,.5))
        z = h * min(maximizer*(1-maximizer), float(quarter_bounds[k])) * UP
        before = np.minimum(left[k:-1:N],left[k+1::N])
        after = np.minimum(right[k:-1:N],right[k+1::N])
        # Between the endpoints each true admittance is monotone on this uniform subcell.
        totals.append(estimate((before+after)*DOWN,z,coeff,ordinary,trial,gamma,ports))
    continuous = np.maximum.reduce(totals)
    if np.any(continuous+1e-130 < np.maximum(at_node[:-1],at_node[1:])*(1-1e-8)):
        raise ArithmeticError("continuous certificate missed a node")
    out.mkdir(exist_ok=True,parents=True)
    target = out / 'physical-height-angular-observations.npz'
    shape = (len(STRIPS),len(BANDS),3)
    nodal = at_node.reshape((len(nodes),)+shape)
    cells = continuous.reshape((len(h),)+shape)
    np.savez_compressed(target,nodes=nodes,strip=np.array(list(map(float, STRIPS))),bands=np.array(BANDS),
                        atNode=nodal,allPoints=cells)
    if not np.isfinite(cells).all() or not np.isfinite(nodal).all():
        raise ArithmeticError("nonfinite physical observation")
    report = dict(sourceDiagonal=gamma,trialH1=trial,scalarPorts=ports,commonWeightSha256=WEIGHT_SHA,
                  fileSha256=hashlib.sha256(target.read_bytes()).hexdigest(),maxAll=cells.max(axis=0).tolist(),
                  maxNegative=cells[1216:3160].max(axis=0).tolist(),turns=cells[[1216,3159]].tolist())
    (out/'observations.json').write_text(json.dumps(report,separators=(',',':'))+'\n')
    print('MATERIAL_ANGULAR_OBSERVATIONS',json.dumps({k:report[k] for k in
          ('sourceDiagonal','trialH1','scalarPorts','fileSha256','maxNegative')}),flush=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('weights',type=Path)
    cli.add_argument('out',type=Path)
    cli.add_argument('--resolved-source',action='store_true')
    opt = cli.parse_args()
    main(opt.weights,opt.out,opt.resolved_source)
