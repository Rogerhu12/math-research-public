"""Read the true nodal/shoulder endpoint variations and form two material half-chord response rows."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.extend([str(HERE.parent), str(HERE.parent / 'resume_a1252693/geometry')])
from affine_macro_cartan import field_data
from affine_macro_model import SUPPORT, install_background, modification
from affine_macro_polynomials import EDGES
from annulus_lobatto import Annulus, fl
from radial977_joint_columns import fixed_basis

L = np.longdouble


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def scalar_slope(x, h, left, right):
    """Quintic height derivative plus mean-slope cubic, allowing any number of directions."""
    y, d, dd, m0, dm0 = left
    z, e, ee, m1, dm1 = right
    b = h*d
    c = h*h*dd/2
    A = z-y-b-c
    B = h*e-b-2*c
    C = h*h*ee-2*c
    p3, p4, p5 = 10*A-4*B+C/2, -15*A+7*B-C, 6*A-3*B+C/2
    v = d+x*(2*c+x*(3*p3+x*(4*p4+5*x*p5)))/h
    k = h*dm0
    a, b = m1-m0-k, h*dm1-k
    return v+m0+x*(k+x*(3*a-b+x*(b-2*a)))


def direction_data(sign, state, velocity, Y, V, r, w, wp, eta, ep, field_jets, means):
    """Columns in the saved nodal coordinates are converted to derivatives of the physical interpolant."""
    m = len(sign)
    def project(x, s):
        return np.einsum('m,nmk->nk', s, x, dtype=L, optimize=False)
    U = sign @ state[:m]
    P = sign @ state[m+1:]
    Pt = sign @ velocity[m+1:]
    Uv = project(Y[:, :m], sign)
    Pv = project(Y[:, m+1:], sign)
    Ptv = project(V[:, m+1:], sign)
    pmean = state[m]
    pmeant = velocity[m]
    dval = r[:, None] * (w[:, None]*Uv + eta*U[:, None])
    dsl = w[:, None]*Pv + eta*P[:, None]
    dss = (w/r)[:, None]*Ptv + wp[:, None]*Pv + eta/r[:, None]*Pt[:, None] + ep*P[:, None]
    dm = w[:, None]*Y[:, m] + eta*pmean[:, None]
    dmp = (w/r)[:, None]*V[:, m] + wp[:, None]*Y[:, m] + eta/r[:, None]*pmeant[:, None] + ep*pmean[:, None]
    val = [np.asarray(p, dtype=L) @ sign for p in field_jets] + [np.asarray(p, dtype=L) for p in means]
    return [np.column_stack((x, dx)) for x, dx in zip(val, [dval, dsl, dss, dm, dmp], strict=True)]


def quadrature(order, start, r, node_data, coefficients):
    g, weights = np.polynomial.legendre.leggauss(order)
    g, weights = (g.astype(L)+1)/2, weights.astype(L)/2
    acc = np.zeros(46, dtype=L)
    eye = np.eye(13)
    edges = sorted(L(int(v.numerator))/int(v.denominator) for v in EDGES)
    R = r[-1]
    K = L(int(fl.K.numerator))/int(fl.K.denominator)
    for i in range(start, len(r)-1):
        local = [r[i]] + [v for v in edges if r[i]<v<r[i+1]] + [r[i+1]]
        h = r[i+1]-r[i]
        for l, u in zip(local[:-1], local[1:], strict=True):
            t = l + (u-l)*g
            v = scalar_slope(((t-r[i])/h)[:, None], h, [p[i] for p in node_data], [p[i+1] for p in node_data])
            s = (t/R)**2
            w0 = K*t*(1-2*s/3+s*s/5)
            wp0 = K*(1-s)**2
            dw = modification(t, w0, wp0, coefficients)[0]
            w = w0+dw
            eta = np.column_stack([modification(t,w0,wp0,e)[0] for e in eye])
            p = w + v[:, 0]
            z = -v[:, 0]*(w+p)
            a = np.sqrt(1+z)
            col = -p[:, None]*v[:, 1:]
            col[:, :13] -= v[:, :1]*eta
            acc[1:] += (u-l)*(weights @ (col/a[:, None]))
            acc[0] += (u-l)*np.dot(weights, z/(1+a))
    return acc


def microscopic_bound(first, r, data, C):
    """Use an unsigned Bernstein majorant for all omitted regular-solution annulus subspans."""
    bound = np.zeros(45, dtype=L)
    for i in range(1, first):
        h = r[i+1]-r[i]
        _, d, dd, m0, dm0 = [abs(p[i, 1:]) for p in data]
        _, e, ee, m1, dm1 = [abs(p[i+1, 1:]) for p in data]
        # Triangle bound for each pair of adjacent quintic Bernstein controls.
        y, z = abs(data[0][i, 1:]), abs(data[0][i+1, 1:])
        deriv = 5*(y+z)/h + 3*(d+e) + h*(dd+ee)/2
        mean = np.maximum(m0+h*dm0/3, m1+h*dm1/3)
        bound += h*r[i+1]*(3+C)*(deriv+mean)/L('.99')
    return bound


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('cloud', 'cap', 'axis', 'out'):
        parser.add_argument('--'+name, required=True, type=Path)
    a = parser.parse_args()
    coldir, shdir = a.cloud/'strong-columns', a.cloud/'strong-shoulder-only'
    source = a.cloud/'spectral-strong-return'
    shoulder = a.cloud/'spectral-strong-shoulder/shoulder/dirichlet-001'
    inputs = {'field':source/'field-001.npz', 'geometry':source/'geometry-001.json', 'axis':a.axis, 'cap':a.cap/'cap.json',
              'splice':a.cap/'repaired-first-span.json','curvature':a.cap/'curvature.json','columns_receipt':coldir/'receipt.json',
              'macro_columns':coldir/'macro-columns.npz','node_tangents':coldir/'all-node-tangents.npz',
              'shoulder_receipt':shdir/'shoulder-only.json','shoulder_tangents':shdir/'shoulder-only.npz',
              'shoulder_summary':shoulder/'summary.json','shoulder_state':shoulder/'state.npz','shoulder_quintic':shoulder/'physical.npz'}
    hashes = {k:sha(v) for k,v in inputs.items()}
    cols, sh, cert, ax = [read(inputs[v]) for v in ('columns_receipt','shoulder_receipt','cap','axis')]
    for key in ('geometry','field'):
        assert hashes[key]==cols[key]==sh[key]==cert[key]==ax[key]
    assert hashes['cap']==ax['cap'] and hashes['splice']==cert['splice'] and hashes['curvature']==cert['curvature']
    assert cols['native_root']==cert['root'] and cols['true_cut']==cert['cut']
    assert hashes['node_tangents']==cols['nodal_tangent_file'] and hashes['macro_columns']==cols['guard_and_column_packet']
    assert hashes['shoulder_tangents']==sh['packet'] and hashes['shoulder_state']==sh['state']==cols['actual_shoulder']
    assert hashes['shoulder_quintic']==sh['physical']==cols['actual_shoulder_physical'] and hashes['shoulder_summary']==sh['shoulder_summary']
    z, cells, controls, r, jets, means, hsha = field_data(inputs['field'],inputs['geometry'])
    md = Annulus(fl.numerical(cells),z['Hphysical'],np.zeros(32),65)
    original = install_background(md,z['coefficients'])
    _, w, A = md.background(z['x'])
    eta, ep = fixed_basis(original,z['x'])
    eta, ep = [np.asarray(np.column_stack((v,np.zeros((len(r),32)))),dtype=L) for v in (eta,ep)]
    r, w, A = [np.asarray(v,dtype=L) for v in (r,w,A)]
    wp = A*w/r
    first = np.flatnonzero(r>=L('0.00001'))[0]
    assert r[first]<L('.000011') and r[first]<min(float(l) for _,l,_ in SUPPORT)
    splice = read(inputs['splice'])
    assert float(Fraction(splice['frame_radius']))==r[1]
    core_value = float(np.nextafter(float(r[1])+splice['horizontal_radius_support'],np.inf))
    with np.load(inputs['node_tangents']) as nt:
        Y, V = nt['y_tangent'], nt['dy_tangent']
    with np.load(inputs['shoulder_tangents']) as st:
        endpoint = st['endpoint']
        assert np.array_equal(st['H'],z['Hphysical']) and st['field'].item()==hashes['field']
    with np.load(inputs['shoulder_state']) as st:
        yb = st['y'][:,-1].astype(L)
    q = read(inputs['shoulder_summary'])['requested_q']
    assert Y.shape==V.shape==(977,65,45) and endpoint.shape==(97,32)
    C = L(read(inputs['curvature'])['fr_correction_over_r'])
    sol, micro, conv, shrows, caprows, center = [], [], [], [], [], []
    for axis, rec in enumerate(ax['symmetry_axes']):
        sign = np.ones(32,dtype=L) if axis==0 else (-L(1))**np.arange(1,33)
        sr = r[-1]+L(q)*(yb[0]+sign@yb[1:33])
        assert abs(sr-L(float(Fraction(rec['shoulder_horizontal_coordinate']))))<1e-14
        sy = L(q)*(endpoint[0]+sign@endpoint[1:33])
        sub = np.r_[np.zeros(13,dtype=L),sy]
        data = direction_data(sign,z['y'].astype(L),z['dy'].astype(L),Y,V,r,w,wp,eta,ep,jets,means)
        error = microscopic_bound(first,r,data,C)
        a8, a16, a32 = [quadrature(k,first,r,data,z['coefficients']) for k in (8,16,32)]
        change = float(np.max(abs(a16[1:]-a32[1:])))
        obs = float(r[-1]+a32[0]-sr)
        assert change<2e-10 and abs(obs-np.mean(rec['delta_xy_axis']))<2e-15
        sol.append(np.asarray(a32[1:]-sub,float).tolist());shrows.append(np.asarray(sub,float).tolist())
        caprows.append(np.asarray(a32[1:],float).tolist());micro.append(np.asarray(error*2+L('1e-32'),float).tolist())
        conv.append([float(np.max(abs(a8[1:]-a16[1:]))),change])
        center.append(rec['delta_xy_axis'])
    record = dict(angles=['0','pi/2'],sign='cap horizontal material half-chord minus shoulder horizontal material half-chord',
        column_order=[f'macro_{j+1}' for j in range(13)]+[f'H{j}' for j in range(2,65,2)], center_intervals=center,
        center=[float(np.mean(v)) for v in center],rows=sol,shoulder_rows=shrows,cap_regular_rows=caprows,
        regular_annulus_starts_at=float(r[first]),micro_annulus_derivative_bound=micro,
        inner_splice_value_error_upper=core_value, inner_splice_radius=float(r[1]),quadrature_row_change_infinity_8_16_32=conv,
        metric=cols['metric'],native_root=cert['root'],true_cut=cert['cut'],actual_outer=cols['actual_outer'],
        actual_height_jets=hsha,source=sha(Path(__file__)),sources=hashes,
        scope='Sensitivity of the regular annulus half-chord and exact physical shoulder endpoint rows. The listed microscopic annulus is bounded separately. The innermost native patch and corrected first interval carry the stated center value envelope, not a derived infinitesimal sensitivity. These finite modeling rows require nonlinear re-entry.')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(record,indent=2,allow_nan=False)+'\n')
    for i in range(2):
        print(record['angles'][i],center[i],max(abs(v) for v in sol[i]),max(micro[i]),conv[i],flush=True)


if __name__=='__main__':
    main()
