"""The same complete physical Jacobian, with disk-backed grids and streamed CG.

This changes the linear algebra and memory lifetime, not the target, physical
parent, training points, unknowns, or nonlinear acceptance conditions. No
normal equations are assembled. Every action uses the original complete
metric Jacobian and its adjoint. Generated caches remain local.
"""
import gc
import hashlib
import importlib.util
import os
from pathlib import Path
import resource
import sys

import numpy as np
from scipy.sparse.linalg import LinearOperator


def module(name):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


R = module('3f95_root_rolled_complete_spacetime')
Checkpoint = module('3f95_root_complete_spacetime_checkpointed_cg')
cg = Checkpoint.cg
OriginalGrid = R.B.Grid
output = Path(sys.argv[sys.argv.index('--out')+1])
CACHE = Path(os.environ.get('VISIBLE_COMPLETE_LINEAR_CACHE', output/'local-linear-cache'))
CACHE.mkdir(parents=True, exist_ok=True)
counter = 0


def mapped(array, name):
    destination = CACHE/(name+'.npy')
    if isinstance(array, np.memmap) and Path(array.filename) == destination:
        return array
    temporary = CACHE/(name+'.new.npy')
    np.save(temporary, array)
    # Existing readers retain the previous inode until their references die.
    # Never truncate a file that a previous linear solve might still map.
    os.replace(temporary, destination)
    return np.load(destination, mmap_mode='r', allow_pickle=False)


class DiskGrid(OriginalGrid):
    def __init__(self, *args, **kwargs):
        global counter
        super().__init__(*args, **kwargs)
        self.cache_number = counter
        counter += 1
        for name in ('base', 'metric', 'gamma', 'kg'):
            setattr(self, name, mapped(getattr(self, name), f'grid-{self.cache_number}-{name}'))
        gc.collect()
        R.emit('actual-disk-backed-complete-grid', label=self.label, points=self.npoints,
               max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def solve_direction(gs, obs, c, regularization, hot, iterations):
    s = gs[0].s
    for i, z in enumerate(obs):
        stored = list(z)
        for k in range(1, len(stored)):
            stored[k] = mapped(stored[k], f'linear-{i}-{k}')
        obs[i] = tuple(stored)
    del stored, z
    gc.collect()
    weights2 = [(1+hot*(z[4]/z[0]['peak'])**4)/(g.npoints*len(gs))
                for g, z in zip(gs, obs, strict=True)]
    diagonal = sum(g._diagonal for g in gs)/len(gs)
    scale = 1/np.sqrt(diagonal+regularization**2)

    def normal(x):
        d = x.reshape(s.shape)*scale[..., None]
        acc = regularization**2*d
        for g, z, w in zip(gs, obs, weights2, strict=True):
            row = g.tangent(d, z[2], z[3])*w[..., None]
            acc += g.tangent_adjoint(row, z[2], z[3])
        return (acc*scale[..., None]).ravel()

    b = np.zeros(s.shape)
    rhsnorm2 = 0.
    for g, z, w in zip(gs, obs, weights2, strict=True):
        b -= g.tangent_adjoint(z[1]*w[..., None], z[2], z[3])
        rhsnorm2 += float(np.sum(w[..., None]*z[1]**2))
    b = (b*scale[..., None]).ravel()
    operator = LinearOperator((s.size, s.size), matvec=normal, dtype=float)
    rng = np.random.default_rng(4231201)
    x0, y0 = rng.normal(size=s.size), rng.normal(size=s.size)
    a, b0 = float(x0@normal(y0)), float(y0@normal(x0))
    symmetry_error = abs(a-b0)/max(abs(a), abs(b0), 1.)
    if symmetry_error > 3e-11:
        raise ArithmeticError(('complete streamed normal adjoint', symmetry_error))
    delta, gradient = getattr(s,'optimization_material',s.registration)(c, True)
    ell = (gradient*scale[..., None]).ravel()
    ell2 = float(ell@ell)
    if ell2 < 1e-25:
        raise ArithmeticError('degenerate complete material gradient')
    material_target = s.material_floor+getattr(s,'material_headroom',.00015)
    target = material_target-delta

    def project(x):
        return x-ell*float(ell@x)/ell2

    ah = Checkpoint.array_hash
    binding = dict(physical_problem=s.identity() if hasattr(s,'identity') else str(type(s)),
        field=R.sha(c), shape=s.shape, regularization=float(regularization).hex(),
        hot=float(hot).hex(), scale=ah(scale), material_gradient=ah(ell),
        material_target=float(target).hex(),
        material_witness=getattr(s,'material_witness','weighted-all-O3-rms'),
        preconditioner=getattr(solve_direction,'preconditioner_identity','original-diagonal'),
        sources=[hashlib.sha256(Path(q.__file__).read_bytes()).hexdigest() for q in (R,R.B,R.C)],
        solver_source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), grids=[])
    for g,z,w in zip(gs,obs,weights2,strict=True):
        binding['grids'].append(dict(label=g.label, points=g.npoints,
            arrays=[ah(q) for q in (g.T,g.U[0],g.U[1],g.R[0],g.R[1],
                                    g.l,g.b,g.m,z[2],z[3],w)]))
        if hasattr(g,'release_linear'):
            g.release_linear(z)
    solve_number = [0]
    def iterate(op, rhs):
        calls = [0]
        kind = 'unconstrained' if solve_number[0] == 0 else 'material-projected'
        solve_number[0] += 1
        state = Checkpoint.State(output/'linear-checkpoints',dict(binding,kind=kind),R.emit)
        def callback(x):
            calls[0] += 1
            if calls[0] % 60 == 0:
                R.emit('actual-streamed-normal-cg-iteration', new_iterations_since_resume=calls[0],
                       max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        x, info = cg(op, rhs, atol=0., rtol=2e-9, maxiter=iterations,
                     callback=callback, checkpoint=state)
        return x, int(info), state.last_iteration

    R.emit('begin-streamed-complete-material-direction', unknowns=s.size,
           actual_points=sum(g.npoints for g in gs), regularization=regularization,
           hot=hot, iterations=iterations, symmetry_error=symmetry_error,
           material_before=delta, linear_lower=target,
           max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    x, info, count = iterate(operator, b)
    raw = dict(info=info, iterations=count, predicted_material=delta+float(ell@x))
    constrained = float(ell@x) < target
    if constrained:
        particular = target*ell/ell2
        projected = LinearOperator(operator.shape,
            matvec=lambda v: project(normal(project(v))), dtype=float)
        shifted = project(b-normal(particular))
        R.emit('streamed-material-inequality-active', **raw,
               projected_target=material_target)
        z, info, count = iterate(projected, shifted)
        x = particular+project(z)
        denominator = max(float(np.linalg.norm(shifted)), 1e-300)
    else:
        denominator = max(float(np.linalg.norm(b)), 1e-300)
    defect = normal(x)-b
    if constrained:
        defect = project(defect)
    direction = x.reshape(s.shape)*scale[..., None]
    residual2 = regularization**2*float(np.sum(direction**2))
    for g, z, w in zip(gs, obs, weights2, strict=True):
        row = g.tangent(direction, z[2], z[3])+z[1]
        residual2 += float(np.sum(w[..., None]*row**2))
    predicted = delta+float(ell@x)
    if constrained and abs(predicted-material_target) > 1e-9:
        raise ArithmeticError('projected affine material constraint failed')
    R.emit('actual-streamed-complete-material-direction', solver='normal-CG',
           info=info, iterations=count, constrained=bool(constrained),
           relative_residual=float(np.sqrt(residual2/rhsnorm2)),
           projected_normal_relative=float(np.linalg.norm(defect)/denominator),
           predicted_material=predicted, unconstrained=raw,
           field_bound=s.value_bound(direction),
           max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return direction


if __name__ == '__main__':
    R.emit('complete-streamed-solver-source',
           source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           underlying=hashlib.sha256(Path(R.__file__).read_bytes()).hexdigest(),
           normal_matrix_assembled=False, training_points_removed=False)
    R.B.Grid = DiskGrid
    R.C.solve_direction = solve_direction
    try:
        R.main()
    finally:
        R.emit('actual-streamed-process-resources',
               max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
