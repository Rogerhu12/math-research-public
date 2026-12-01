"""Durable PCG recurrences bound to the literal complete physical operator.

Checkpoints are local numerical intermediates, never repository data.  The
same x, residual, conjugate direction and preconditioned residual product are
continued only after the full operator, right hand side and preconditioner
identities match.  Convergence always uses a freshly evaluated true residual.
"""
import hashlib
import json
import os
from pathlib import Path

import numpy as np


def array_hash(value):
    a = np.asarray(value)
    h = hashlib.sha256()
    h.update(str(a.dtype).encode())
    h.update(json.dumps(a.shape).encode())
    if a.flags.c_contiguous:
        h.update(memoryview(a).cast('B'))
    elif a.flags.f_contiguous:
        h.update(memoryview(a.ravel(order='F')).cast('B'))
    else:
        for row in a:
            h.update(np.ascontiguousarray(row).tobytes())
    return h.hexdigest()


class State:
    def __init__(self, directory, binding, emit, interval=60):
        self.directory = Path(directory)
        self.binding = binding
        self.emit = emit
        self.interval = interval
        self.last_iteration = 0
        if interval < 1:
            raise ValueError('positive checkpoint interval required')

    def bind(self, rhs, rtol, atol):
        self.metadata = dict(operator=self.binding, rhs=array_hash(rhs),
            rtol=float(rtol).hex(), atol=float(atol).hex(),
            implementation=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            numpy=np.__version__, version='complete-pcg-recurrence-v1')
        self.encoded = json.dumps(self.metadata, sort_keys=True, separators=(',', ':'))
        self.identity = hashlib.sha256(self.encoded.encode()).hexdigest()
        self.directory.mkdir(parents=True, exist_ok=True)
        self.path = self.directory/(self.identity+'.npz')

    def read(self, shape):
        if not self.path.exists():
            return None
        with np.load(self.path, allow_pickle=False) as z:
            if str(z['metadata']) != self.encoded:
                raise ValueError('foreign PCG operator checkpoint')
            arrays = [z[k].copy() for k in ('x', 'r', 'p')]
            if any(a.shape != shape or not np.isfinite(a).all() for a in arrays):
                raise ValueError('invalid actual PCG recurrence arrays')
            iteration, rho = int(z['iteration']), float(z['rho'])
            if iteration < 0 or not np.isfinite(rho):
                raise ValueError('invalid actual PCG recurrence scalar')
        self.last_iteration = iteration
        return (*arrays, rho, iteration)

    def save(self, x, r, p, rho, iteration, true_relative, converged):
        self.last_iteration = iteration
        temporary = self.path.with_suffix('.new.npz')
        with temporary.open('wb') as f:
            np.savez(f, metadata=self.encoded, x=x, r=r, p=p,
                     rho=rho, iteration=iteration, true_relative=true_relative,
                     converged=converged)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temporary, self.path)
        directory = os.open(self.directory, os.O_RDONLY)
        try:
            os.fsync(directory)
        finally:
            os.close(directory)
        self.emit('actual-complete-pcg-checkpoint', identity=self.identity,
                  iteration=iteration, true_normal_relative=float(true_relative),
                  converged=bool(converged), bytes=self.path.stat().st_size,
                  state_sha256=hashlib.sha256(self.path.read_bytes()).hexdigest())


def cg(A, b, x0=None, *, rtol=1e-5, atol=0., maxiter=None, M=None,
       callback=None, checkpoint=None):
    """Preconditioned conjugate gradients, retaining real resumable state."""
    b = np.asarray(b, dtype=float)
    if b.ndim != 1:
        raise ValueError('the complete physical solver uses a flat real RHS')
    if maxiter is None:
        maxiter = 10*len(b)
    if maxiter < 0 or rtol < 0 or atol < 0:
        raise ValueError('invalid CG limits')
    action = A.matvec if hasattr(A, 'matvec') else lambda x: A@x
    precondition = ((M.matvec if hasattr(M, 'matvec') else lambda x: M@x)
                    if M is not None else lambda x: x.copy())
    norm_b = float(np.linalg.norm(b))
    threshold = max(float(atol), float(rtol)*norm_b)
    denominator = max(norm_b, 1e-300)
    x = np.zeros_like(b) if x0 is None else np.asarray(x0, dtype=float).copy()
    if x.shape != b.shape:
        raise ValueError('foreign initial CG dimensions')
    iteration = 0
    saved = None
    if checkpoint is not None:
        checkpoint.bind(b, rtol, atol)
        saved = checkpoint.read(b.shape)
    if saved is not None:
        x, r, p, rho, iteration = saved
        true_r = b-action(x)
        drift = float(np.linalg.norm(r-true_r)/denominator)
        checkpoint.emit('resumed-actual-complete-pcg', identity=checkpoint.identity,
                        iteration=iteration, recurrence_drift=drift,
                        true_normal_relative=float(np.linalg.norm(true_r)/denominator))
        if drift > max(64*np.finfo(float).eps, .1*rtol):
            # The actual saved x is kept; refresh a drifted Krylov recurrence.
            r = true_r
            p = precondition(r)
            rho = float(r@p)
            checkpoint.emit('refreshed-actual-pcg-residual', iteration=iteration,
                            recurrence_drift=drift, actual_saved_iterate_retained=True)
    else:
        r = b-action(x)
        p = precondition(r)
        rho = float(r@p)
    true_r = b-action(x)
    true_norm = float(np.linalg.norm(true_r))
    if true_norm <= threshold:
        if checkpoint is not None:
            checkpoint.save(x, r, p, rho, iteration, true_norm/denominator, True)
        return x, 0
    if rho <= 0:
        raise ArithmeticError(('nonpositive physical PCG preconditioner', rho))
    while iteration < maxiter:
        q = action(p)
        curvature = float(p@q)
        if curvature <= 0 or not np.isfinite(curvature):
            raise ArithmeticError(('nonpositive actual PCG direction', iteration, curvature))
        alpha = rho/curvature
        x += alpha*p
        r -= alpha*q
        iteration += 1
        should_save = checkpoint is not None and iteration % checkpoint.interval == 0
        verify = should_save or iteration == maxiter or np.linalg.norm(r) <= threshold
        converged = False
        if verify:
            true_r = b-action(x)
            true_norm = float(np.linalg.norm(true_r))
            converged = true_norm <= threshold
        if converged:
            if checkpoint is not None:
                checkpoint.save(x, r, p, rho, iteration, true_norm/denominator, True)
            if callback is not None:
                callback(x)
            return x, 0
        # Residual replacement occurs only when recursive convergence was false.
        restart = verify and np.linalg.norm(r) <= threshold
        if restart:
            r = true_r
        z = precondition(r)
        next_rho = float(r@z)
        if next_rho <= 0 or not np.isfinite(next_rho):
            raise ArithmeticError(('nonpositive actual residual energy', iteration, next_rho))
        p = z if restart else z+(next_rho/rho)*p
        rho = next_rho
        if should_save or (checkpoint is not None and iteration == maxiter):
            checkpoint.save(x, r, p, rho, iteration, true_norm/denominator, False)
        if callback is not None:
            callback(x)
    return x, int(maxiter)


def physical_fixture():
    """Interrupt and resume a real nonzero, complete six-chart normal solve."""
    import importlib.util
    import sys
    from scipy.sparse.linalg import LinearOperator, cg as scipy_cg
    spec = importlib.util.spec_from_file_location('physical_blocks',
        Path(__file__).with_name('3f95_root_complete_spacetime_block_preconditioner.py'))
    P = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(P)
    s = P.R.C.Space(12, 5, 2)
    s.material_floor, s.diameter_search, s.offset_search = .1855, 3.70, .12
    rng = np.random.default_rng(4331201)
    c = rng.normal(size=s.shape)*.00001
    grids = [P.B.Grid(s, 8, 29, 4, .5, 'real-pcg-restart')]
    obs = [g.evaluate(c, True) for g in grids]
    w, scale = P.weights_and_scale(grids, obs, .001, 24.)
    normal = P.normal_operator(grids, obs, w, scale, .001)
    op = LinearOperator((s.size, s.size), matvec=normal, dtype=float)
    b = -(grids[0].tangent_adjoint(obs[0][1]*w[0][...,None],obs[0][2],obs[0][3])
          *scale[...,None]).ravel()
    root = Path(sys.argv[sys.argv.index('--out')+1])/'actual-recurrence-fixture'
    binding = dict(field=P.B.sha(c), unknowns=s.size, points=grids[0].npoints,
                   physical_parent='original-complete-cooriented-13b', reg=.001, hot=24.)
    uninterrupted, status = cg(op,b,rtol=1e-16,maxiter=24,
        checkpoint=State(root/'uninterrupted',binding,P.R.emit,interval=7))
    class Interruption(Exception):
        pass
    calls = [0]
    def stop(x):
        calls[0] += 1
        if calls[0] == 11:
            raise Interruption('actual interrupted PCG after checkpoint 7')
    try:
        cg(op,b,rtol=1e-16,maxiter=24,callback=stop,
           checkpoint=State(root/'interrupted',binding,P.R.emit,interval=7))
        raise ArithmeticError('fixture did not reach its actual interruption')
    except Interruption:
        pass
    resumed, resumed_status = cg(op,b,rtol=1e-16,maxiter=24,
        checkpoint=State(root/'interrupted',binding,P.R.emit,interval=7))
    baseline, baseline_status = scipy_cg(op,b,rtol=1e-16,atol=0.,maxiter=24)
    difference = float(np.linalg.norm(resumed-uninterrupted)/max(1.,np.linalg.norm(uninterrupted)))
    baseline_error = float(np.linalg.norm(baseline-uninterrupted)/max(1.,np.linalg.norm(uninterrupted)))
    if difference > 2e-14 or baseline_error > 2e-12 or status != resumed_status or status != baseline_status:
        raise ArithmeticError(('literal physical PCG checkpoint fixture',difference,baseline_error,status,resumed_status,baseline_status))
    P.R.emit('actual-complete-pcg-resume-fixture',field=P.B.sha(c),unknowns=s.size,
             actual_points=grids[0].npoints,interrupted_after=11,resumed_from=7,
             final_iterations=24,resume_relative_difference=difference,
             scipy_relative_difference=baseline_error,
             true_normal_relative=float(np.linalg.norm(normal(resumed)-b)/np.linalg.norm(b)),
             whole_continuous_proof=False)


if __name__ == '__main__':
    import sys
    if '--fixture' not in sys.argv:
        raise ValueError('Use this through the actual complete solver, or --fixture --out PATH.')
    physical_fixture()
