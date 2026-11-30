"""Run150: exact temporal principal-block right scaling of the Run148 model.

The original physical residuals, their complete derivatives, actual geometry
line acceptance and fixed initial metric are unchanged. Every temporal block
is formed from all current rows, including both ends of each active chord.
Damping is represented in physical coefficient coordinates, not in the scaled
coordinates. The complete original scientific schedule remains in the driver.
"""
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
import r1165_cartesian_inverse as original


def spatial_column_squares(rows, features, tile):
    """Exact mode/component diagonal of the actual single-phase row operator."""
    count, jets, modes = features.shape
    out = np.zeros((modes, 3))
    for ids, gradients, values in rows.group:
        for first in range(0, len(ids), tile):
            last = min(len(ids), first + tile)
            columns = np.einsum('bjc,bjk->bkc', gradients[first:last],
                                features[ids[first:last]], optimize=True)
            out += np.einsum('bkc,bkc->kc', columns, columns, optimize=True)
    if rows.pair is not None:
        ids, ends, gradients, end_gradients, values = rows.pair
        for first in range(0, len(ids), tile):
            last = min(len(ids), first + tile)
            columns = np.einsum('bjc,bjk->bkc', gradients[first:last],
                                features[ids[first:last]], optimize=True)
            columns += np.einsum('bjc,bjk->bkc', end_gradients[first:last],
                                 features[ends[first:last]], optimize=True)
            # The cross term between both physical endpoints belongs here.
            out += np.einsum('bkc,bkc->kc', columns, columns, optimize=True)
    if rows.volume is not None:
        columns = np.zeros((modes, 3))
        gradient = rows.volume[1]
        for first in range(0, count, tile):
            last = min(count, first + tile)
            columns += np.einsum('bc,bk->kc', gradient[first:last],
                                 features[first:last, 0], optimize=True)
        # This is one global scalar row, not a sum of per-vertex squares.
        out += columns * columns
    return out


class TemporalBlocks:
    """S = blockdiag(L^{-T}) in actual (time, mode, component) ordering."""
    def __init__(self, problem, rows):
        w = problem.w
        dimension = w.degree + 1
        features = problem.tab.b.reshape(len(problem.mesh.a), 6, len(w.keys))
        tile = int(problem.cfg['preconditioner_tile'])
        damping = float(problem.cfg['damping'])
        if tile < 1 or not damping > 0.:
            raise ValueError('The declared positive tile and physical damping are required.')
        spatial = np.stack([spatial_column_squares(r, features, tile) for r in rows])
        blocks = np.einsum('pd,pe,pkc->kcde', problem.tau, problem.tau,
                            spatial, optimize=True) / problem.norm**2
        index = np.arange(dimension)
        diagonal = (problem.reg**2 + damping**2).transpose(1, 2, 0)
        blocks[:, :, index, index] += diagonal
        # Symmetrize the accumulated floating representation of the same
        # analytically symmetric principal block before its Cholesky factor.
        blocks = .5 * (blocks + blocks.swapaxes(-1, -2))
        self.lower = np.linalg.cholesky(blocks)
        self.shape = w.shape
        eigenvalues = np.linalg.eigvalsh(blocks)
        self.report = dict(
            algorithm='all actual residual rows, exact temporal principal blocks',
            block_count=int(len(w.keys)*3), block_dimension=int(dimension),
            included_phases=int(len(rows)), physical_damping=damping,
            block_eigenvalue_min=float(eigenvalues.min()),
            block_eigenvalue_max=float(eigenvalues.max()),
            block_condition_max=float((eigenvalues[..., -1]/eigenvalues[..., 0]).max()),
            model='unchanged ||J dz + residual||^2 + damping^2 ||dz||^2',
            normal_column_squared_sum=float(spatial.sum()),
            coefficient_shape=list(w.shape))

    def forward(self, values):
        right = np.asarray(values, dtype=float).reshape(self.shape).transpose(1, 2, 0)
        answer = np.linalg.solve(self.lower.swapaxes(-1, -2), right[..., None])[..., 0]
        return answer.transpose(2, 0, 1).reshape(-1)

    def transpose(self, values):
        right = np.asarray(values, dtype=float).reshape(self.shape).transpose(1, 2, 0)
        answer = np.linalg.solve(self.lower, right[..., None])[..., 0]
        return answer.transpose(2, 0, 1).reshape(-1)


class Problem(original.Problem):
    def block_operator(self, rows, residual_length):
        ordinary = self.operator(rows, residual_length)
        blocks = TemporalBlocks(self, rows)
        damping = float(self.cfg['damping'])
        size = self.w.z.size

        def matvec(values):
            physical = blocks.forward(values)
            return np.r_[ordinary.matvec(physical), damping * physical]

        def rmatvec(values):
            ordinary_part = ordinary.rmatvec(values[:residual_length])
            physical = ordinary_part + damping * values[residual_length:]
            return blocks.transpose(physical)

        op = LinearOperator((residual_length + size, size), matvec=matvec,
                            rmatvec=rmatvec, dtype=float)
        return op, blocks



def train(w,cfg,seed,jitter,progress=None):
    p=Problem(w,cfg);z=w.z.copy();hist=[];rng=np.random.default_rng(seed)
    if jitter:
        z+=rng.normal(size=z.shape)*cfg['jitter']/(1+p.reg/cfg['regularization'])/np.sqrt(z.size)
    rows,res=p.eval(z);cost=float(res@res)
    violation=max(r.finite_geometry_violation for r in rows)
    tolerance=cfg['geometry_relative_tolerance']
    for it in range(cfg['iterations']):
        op,blocks=p.block_operator(rows,len(res))
        rhs=np.r_[-res,np.zeros(w.z.size)]
        ans=lsmr(op,rhs,damp=0.,atol=cfg['linear_atol'],btol=cfg['linear_btol'],
                 maxiter=cfg['krylov'])
        step=blocks.forward(ans[0]).reshape(w.shape)
        moved=p.apply(step)[:,0]
        maxmove=float(np.linalg.norm(moved,axis=-1).max());scale=min(1.,cfg['position_trust']/max(1e-30,maxmove))
        before=cost;before_violation=violation;used=0.;errors=[];trial_constraints=[]
        restoring=violation>tolerance
        for factor in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            weight=scale*factor;candidate=z+weight*step
            try:
                nxt,nres=p.eval(candidate);objective=float(nres@nres)
                next_violation=max(r.finite_geometry_violation for r in nxt)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                errors.append(dict(type=type(exc).__name__,message=str(exc)));continue
            trial_constraints.append(dict(scale=float(weight),objective=objective,
                geometry_relative_violation=float(next_violation)))
            if restoring:
                allowed=(next_violation<=tolerance or
                         next_violation<violation-max(1e-14,1e-6*violation))
            else:
                allowed=next_violation<=tolerance and objective<cost
            if np.isfinite(objective) and allowed:
                z,rows,res,cost=candidate,nxt,nres,objective
                violation=next_violation;used=weight;break
        row=dict(iteration=it,objective_before=before,objective_after=cost,accepted_scale=used,
            training_vertices=int(p.mesh.facts['vertices']),
            training_material_sha256=p.mesh.facts['material_address_sha256'],
            peak_gram=max(r.peak for r in rows),principal_absmax=max(r.curvature for r in rows),
            ordered_training_inverse=max(r.chord for r in rows),
            terminal_held_support_gap=max(r.held_gap for r in rows if hasattr(r,'held_gap')),
            lsmr_iterations=int(ans[2]),
            lsmr_stop=int(ans[1]),lsmr_augmented_residual=float(ans[3]),
            lsmr_augmented_normal_residual=float(ans[4]),
            lsmr_operator_norm=float(ans[5]),lsmr_condition_estimate=float(ans[6]),
            temporal_preconditioner=blocks.report,
            position_trial=maxmove,trial_errors=errors,
            geometry_relative_violation_before=float(before_violation),
            geometry_relative_violation_after=float(violation),
            finite_geometry_feasible=bool(violation<=tolerance),
            restoring_geometry=bool(restoring),
            signed_ball_shortfall=max(r.ball_shortfall for r in rows),
            signed_ball_worst=max(rows,key=lambda r:r.ball_shortfall).ball_witness,
            geometry_trials=trial_constraints)
        if it==0:row['training_topology']=p.mesh.facts
        hist.append(row)
        if progress:progress(dict(optimization=row))
    return z,hist
