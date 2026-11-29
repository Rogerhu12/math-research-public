"""Differentiate the signed two-rim Dirichlet/Thomson witnesses of an actual annular position."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import os

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from scipy.linalg import solve_triangular

SCRIPTS = Path(__file__).resolve().parent
REFERENCE_SHA = "4d72b51104b7759e32a910baf8aa697a31bbded7d2eae93f4bebed1f071abd1c"
DEFAULT_MODES = (3, 6, 9, 15, 24, 36, 54, 78, 108)


def load_reference():
    """Expose the same computed matrices without modifying the registered energy consumer."""
    path = SCRIPTS / "3f95_strong_99958_boundary_energies.py"
    source = path.read_bytes()
    if hashlib.sha256(source).hexdigest() != REFERENCE_SHA:
        raise ValueError("The registered boundary-energy implementation has changed")
    marker = "    if not gradient:return data\n"
    if source.decode().count(marker) != 1:
        raise ValueError("The registered return site has changed")
    source = source.decode().replace(marker, "    if not gradient:return data,uw,low,Lc\n")
    spec = importlib.util.spec_from_file_location("frozen_boundary_trials", path)
    m = importlib.util.module_from_spec(spec)
    exec(compile(source, str(path), "exec"), m.__dict__)
    return m


def witness_vectors(upper, lower, cluster=2e-6):
    """Return signed violations and their fixed real boundary test vectors."""
    probes = []
    for side, matrix in (("upper", upper), ("lower", lower)):
        values, vectors = np.linalg.eigh(matrix)
        if side == "lower":
            values, vectors = values[::-1], vectors[:, ::-1]
        # In a nearly multiple eigenspace, separate the two diagonal and two off-diagonal rays.
        tests = [vectors[:, 0]]
        if len(values) > 1 and abs(values[1] - values[0]) <= cluster:
            a, b = vectors[:, 0], vectors[:, 1]
            tests.extend((b, (a + b) / np.sqrt(2), (a - b) / np.sqrt(2)))
        for index, vec in enumerate(tests):
            value = float(vec @ matrix @ vec)
            bad = 1 - value if side == "upper" else value - 1
            probes.append(dict(side=side, index=index, signed_violation=bad, vector=vec))
    return probes


def variation(V, U, x, y, side):
    """Physical first derivatives of one signed obstruction, before quadrature weights.

    Upper test takes h_s,h_u; dual test takes flux densities j^s,j^u.
    The signed obstructions are 1-U and Lo-1, so both rows carry a minus.
    """
    E, F, G = [np.sum(a*b, axis=-1, keepdims=True) for a, b in ((V,V),(V,U),(U,U))]
    area = np.linalg.norm(np.cross(V, U), axis=-1, keepdims=True)
    av, au = (G*V-F*U)/area, (E*U-F*V)/area
    if side == "upper":
        energy = (G*x*x - 2*F*x*y + E*y*y)/area
        pv, pu = 2*y*y*V-2*x*y*U, 2*x*x*U-2*x*y*V
    elif side == "lower":
        energy = (E*x*x + 2*F*x*y + G*y*y)/area
        pv, pu = 2*x*x*V+2*x*y*U, 2*y*y*U+2*x*y*V
    else:
        raise ValueError(side)
    return (energy*av-pv)/area, (energy*au-pu)/area


def matrices_and_rows(ref, field, W, nt=4, nu=379, modes=DEFAULT_MODES, cluster=2e-6):
    data, upper, lower, cholesky = ref.compute(field, W, nt, nu, modes)
    probes = witness_vectors(upper, lower, cluster)
    # Lo = (L^{-1} Q L^{-T})^{-1}, hence d(v^T Lo v) = -(Lo v)^T dQbar (Lo v).
    for p in probes:
        v = p["vector"] if p["side"] == "upper" else lower @ p["vector"]
        p["coefficients"] = solve_triangular(cholesky.T, v, lower=False)
    t, u, stretch, ds, x, length = ref.nodes(field, nt, nu)
    r0 = field.br.radial(np.clip(t/field.cap, 0, 1), field.nw, 0)
    r1 = field.br.radial(np.clip(t/field.cap, 0, 1), field.nw, 1)/(field.cap*field.L)
    r0[t>field.cap] = 0
    r1[t>field.cap] = 0
    a0, a1 = [field.br.angular(field.desc, u, k) for k in (0,1)]
    rows = np.zeros((len(probes), *W.shape))
    oracle = field.rp.Replay(field.br, field.ends, u)
    loc = ref.mod("3f95_strong_local_bridge")
    keys = ((1,0), (0,1))
    for start in range(0, len(t), 5):
        end = min(len(t), start+5)
        z = slice(start, end)
        vt = oracle.jets(field.seed, t[z], keys)
        core = loc.extension(field.br, *field.core, t[z], u, keys, field.L)
        overlay = loc.extension(field.br, field.meta["window"], field.M, W, t[z], u, keys, field.L)
        V, U = [b+c+d for b,c,d in zip(vt,core,overlay)]
        hx, hu, _ = ref.basis(x[z], u, length, modes)
        weight = ds[z,None,None]/nu
        for j, p in enumerate(probes):
            vx = (hx @ p["coefficients"])[...,None]
            vu = (hu @ p["coefficients"])[...,None]
            if p["side"] == "upper":
                vx = stretch[z,None,None]*vx
            else:
                vu = stretch[z,None,None]*vu
            pv, pu = variation(V, U, vx, vu, p["side"])
            rows[j] += r1[z].T @ np.einsum("tuc,uck->tk",weight*pv,a0,optimize=True)
            rows[j] += r0[z].T @ np.einsum("tuc,uck->tk",weight*pu,a1,optimize=True)
    return data, probes, rows


def signs_test():
    """Nondiagonal jets and a nondiagonal dual matrix both participate in this fixture."""
    rng = np.random.default_rng(2199)
    V = np.array([.04, -.32, 1.12])
    U = np.array([.89, .41, -.24])
    n = 4
    H = np.eye(n)
    J = rng.normal(size=(2,n))
    v = rng.normal(size=n)
    v /= np.linalg.norm(v)
    dV, dU = rng.normal(size=(2,3))*.07
    def integral(V, U, side):
        metric = np.array([[V@V,V@U],[V@U,U@U]])
        area = np.sqrt(np.linalg.det(metric))
        A = np.linalg.inv(metric)*area
        A = A if side == "upper" else metric/area
        return H + J.T@A@J
    errors = []
    for side in ("upper","lower"):
        trial = integral(V,U,side)
        w = v if side == "upper" else np.linalg.solve(trial,v)
        px, py = J@w
        pv, pu = variation(V,U,px,py,side)
        analytic = pv@dV + pu@dU
        def scalar(t):
            M = integral(V+t*dV,U+t*dU,side)
            return 1-v@M@v if side=="upper" else v@np.linalg.solve(M,v)-1
        h = 4e-5
        fd = (scalar(h)-scalar(-h))/(2*h)
        errors.append(float(abs(fd-analytic)))
    if max(errors)>2e-9:
        raise ArithmeticError(("Upper/dual physical gradients disagree", errors))
    return errors


def check_real_rows(ref, field, W, nt, nu, modes, probes, rows):
    r = np.arange(len(W))[:,None]
    k = np.arange(W.shape[1])[None,:]
    delta = 3e-6*np.sin(.197*(r+1)+.119*(k+1))*np.exp(-k/23)
    h = .035
    pair = [ref.compute(field, W+a*delta, nt, nu, modes)[1:3] for a in (-h, h)]
    errors = []
    for p, row in zip(probes, rows):
        v = p["vector"]
        j = 0 if p["side"] == "upper" else 1
        sign = -1 if j == 0 else 1
        difference = sign * (v @ (pair[1][j]-pair[0][j]) @ v)/(2*h)
        analytic = np.sum(row*delta)
        errors.append(float(abs(difference-analytic)))
    if max(errors) > 2e-9:
        raise ArithmeticError(("Actual two-rim fixed-vector derivatives disagree",errors))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("collar","port","frozen","seed","core","physical"):
        parser.add_argument(name,type=Path)
    parser.add_argument("--radial-degree",type=int,default=4)
    parser.add_argument("--angles",type=int,default=379)
    parser.add_argument("--modes",type=int,nargs="+",default=list(DEFAULT_MODES))
    parser.add_argument("--cluster",type=float,default=2e-6)
    parser.add_argument("--check-actual",action="store_true")
    options = parser.parse_args()
    ref = load_reference()
    field, ids = ref.input_field(options)
    modes = tuple(options.modes)
    error = signs_test()
    data, probes, rows = matrices_and_rows(ref,field,field.W,options.radial_degree,options.angles,modes,options.cluster)
    actual = check_real_rows(ref,field,field.W,options.radial_degree,options.angles,modes,probes,rows) if options.check_actual else None
    annotated = [dict(side=p["side"], index=p["index"], signed_violation=p["signed_violation"],
                      coefficient_gradient_norm=float(np.linalg.norm(row))) for p, row in zip(probes,rows)]
    print(json.dumps(dict(stage="two-rim-signed-shape-witnesses", identities=ids,
                          scalar_fixture_errors=error, actual_fd_errors=actual, trials=data,
                          physical_rows=annotated),allow_nan=False),flush=True)


if __name__ == "__main__":
    main()
