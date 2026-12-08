"""Price the uniform registration error of two restored correctors with independent plane and material integrals."""
import json
import sys
from pathlib import Path

import numpy as np

from paired_plane_parent import CauchyPolynomial, on_plane, physical_metric
from physical_mu_nodes import true_transform
from disk_plane_operators import grid, matrices, modes


class PolynomialResidual:
    def __init__(self, radius, center, coefficients, basis):
        self.radius = radius
        self.centers = (1j * center, -1j * center)
        self.source = []
        self.inside = []
        self.outside = []
        cauchy = CauchyPolynomial(center, radius, basis, coefficients)
        for disk in range(2):
            src = np.zeros_like(cauchy.inside[disk])
            for coefficient, (_, _, terms) in zip(coefficients[disk], basis):
                for m, n, value in terms:
                    src[m, n] += coefficient * value
            self.source.append(src)
            c = cauchy.inside[disk]
            self.inside.append(c[1:] * np.arange(1, len(c))[:, None] / radius)
            c = cauchy.outside[disk]
            self.outside.append(np.r_[0, -np.arange(len(c)) * c / radius])

    @staticmethod
    def polynomial(table, z):
        out = np.zeros(z.shape, complex)
        for row in table[::-1]:
            nz = np.flatnonzero(row)
            out *= z
            if nz.size:
                out += np.polynomial.polynomial.polyval(z.conj(), row[:nz[-1]+1])
        return out

    def evaluate(self, w, disk):
        z = (w-self.centers[disk])/self.radius
        zp = (w-self.centers[1-disk])/self.radius
        src = self.polynomial(self.source[disk], z)
        b = self.polynomial(self.inside[disk], z)
        b += np.polynomial.polynomial.polyval(1/zp, self.outside[1-disk])
        return src, b


def price(w, idx, mu, du, weights, p0, inc):
    result = np.zeros((3, 3))
    maxima = np.zeros(3)
    for disk in range(2):
        subset = np.flatnonzero(idx == disk)
        for start in range(0, len(subset), 4096):
            ids = subset[start:start+4096]
            v, bv = p0.evaluate(w[ids], disk)
            d, bd = inc.evaluate(w[ids], disk)
            rb = v-mu[ids]*(1+bv)
            rd = d-(mu[ids]+du[ids])*bd-du[ids]*(1+bv)
            errors = np.abs(np.stack((rb, rd, rb+rd)))
            maxima = np.maximum(maxima, errors.max(axis=1))
            for j, pp in enumerate((2., 2.25, 8/3)):
                result[j] += (errors**pp) @ weights[ids]
    return result**(1/np.array([2., 2.25, 8/3]))[:,None], maxima


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    root, out = Path(sys.argv[2]), Path(sys.argv[3])
    out.mkdir(exist_ok=True)
    with np.load(next(root.rglob('degree-18-correctors-for-the-27th-step-before-whole-material-area.npz'))) as z:
        base = z['base']
        increment = z['increment']
    with np.load(next(root.rglob('true-material-stations-two-disk-world-Beltrami-and-six-jet-plane-derivatives.npz'))) as z:
        ids = z['raw_flat_ids']
        w = z['w']
        mu = z['mu']
        weights = z['area_weight']
        radius, center = float(z['exact_disk_radius']), float(z['exact_center_abs'])
    with np.load(next(root.rglob(cfg['base_member']))) as z:
        qs = np.concatenate((z['Q_six_global_rows'].reshape(-1,6,3), z['Q_pole_six']))[ids]
        P = float(z['period'])
    wj = true_transform(qs, ids, -1j, 2*np.pi/P)
    with np.load(next(root.rglob(cfg['new_member']))) as z:
        ys = np.concatenate((z['world_six_global_rows'].reshape(-1,6,3), z['pole_six']))[ids]
    mu1, _ = physical_metric(ys, wj)
    du = mu1-mu
    if np.max(abs(wj[:,0]-w)) > 1e-12 or np.any(weights < 0):
        raise ArithmeticError('material registration or weights')
    basis = modes(18)
    polynomials = [PolynomialResidual(radius,center,coefs,basis) for coefs in (base,increment)]
    for k, poly in enumerate(polynomials):
        coef = (base,increment)[k]
        for j, c in enumerate(poly.centers):
            z = np.array([.02+.05j, .72-.1j, -.93+.2j])
            ww = c+radius*z
            a, b = poly.evaluate(ww,j)
            az = matrices(z,basis,True,'source') @ coef[j]
            bz = sum(matrices((ww-c0)/radius,basis,j==l,'B') @ coef[l] for l,c0 in enumerate(poly.centers))
            if max(np.max(abs(a-az)),np.max(abs(b-bz))) > 5e-9:
                raise ArithmeticError('complex polynomial derivative audit')
    orders = [(120,480),(144,576)]
    disk_grids = [grid(nr,na,radius,center) for nr,na in orders]
    # Interpolate once for both physical coefficients at exactly the same located material triangles.
    enclosed = on_plane(w, mu + 0j, radius, center, [q[0] for q in disk_grids])
    differences = on_plane(w, du, radius, center, [q[0] for q in disk_grids])
    datasets = [('true_material_node_areas', w,
                 (np.abs(w+1j*center)<np.abs(w-1j*center)).astype(int), mu,du,weights)]
    for (nr,na),(q,gw),mm,dd in zip(orders,disk_grids,enclosed,differences):
        datasets.append((f'plane_{nr}x{na}', q.ravel(), np.repeat([0,1],q.shape[1]), mm.ravel(), dd.ravel(), np.tile(np.pi*radius**2*gw,2)))
    k0, k1 = float(np.max(abs(mu))), float(np.max(abs(mu1)))
    dk = float(np.max(abs(du)))
    area = 2*np.pi*radius**2
    t = np.pi/P
    cA = np.sqrt(2/np.pi*np.log(center**2/t**2))
    cb = np.sqrt(2/np.pi*np.log1p(radius**2/(2*t*t)))
    cauchy = CauchyPolynomial(center,radius,basis,base)
    ca_inc = CauchyPolynomial(center,radius,basis,increment)
    anchors=np.array([0,t],complex)
    f0 = anchors+cauchy(anchors)
    df = ca_inc(anchors)
    bs = [float(abs(np.diff(f0).item())),float(abs(np.diff(f0+df).item()))]
    records = {}
    for name,ww,ii,mm,dd,weight in datasets:
        norms, peaks = price(ww,ii,mm,dd,weight,*polynomials)
        err2 = [norms[0,0]/(1-k0),norms[0,2]/(1-k1)]
        e2inc = (norms[0,1]+dk*err2[0])/(1-k1)
        stats = dict(area=float(weight.sum()), norms=norms.tolist(), peaks=peaks.tolist(), upper_if_integrals_certified=[])
        for i,p in enumerate((2.25,8/3),1):
            q=p/(p-1)
            M=(4*(1+np.sqrt(2))**2)**(2-4/p)
            C=(2*np.pi/(2-q)*(area/np.pi)**(1-q/2))**(1/q)/np.pi
            ep0=norms[i,0]/(1-k0*M)
            ed=(norms[i,1]+dk*M*ep0)/(1-k1*M)
            ep1=norms[i,2]/(1-k1*M)
            bstar = np.array(bs)-cb*np.array(err2)
            if np.min(bstar)<=0:raise ArithmeticError('anchor enclosure')
            chord = (2*C*np.array([ep0,ep1])+(2*cA+cb)*np.array(err2))/bstar
            stats['upper_if_integrals_certified'].append(dict(p=p, operator=float(M), anchor_lower=bstar.tolist(), physical_chord_sup=np.minimum(chord,2).tolist(), plane_increment_sup=float(C*ed),anchor_increment_error=float(cb*e2inc)))
        records[name]=stats
        print('INDEPENDENT_PHYSICAL_AND_PLANE_UNIFORM_RESIDUAL_PRICE',json.dumps(dict(rule=name,**stats)),flush=True)
    data=dict(k=[k0,k1],delta=dk,C_A=cA,C_b=cb,actual_anchor=bs,records=records)
    (out/'uniform-and-correlated-two-real-sphere-registration-error-prices.json').write_text(json.dumps(data,indent=2)+'\n')


if __name__=='__main__':
    main()
