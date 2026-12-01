# Complete-normal contact correction with retained period equations

This note supplies the linear constrained step needed after the actual six-phase ef48 period step violated the full paired-metric budget. It is not another closed-surface result. The real five-grid producer was interrupted before its full-normal terminal record; the contact producer below has not yet been run on that field.

Let N be the positive definite, fully coupled physical normal matrix, including its stated regularization. Let D and r be the actual period differential and residual. Define G=DN^{-1}D^T. Choose an orthonormal matrix U whose columns span specified positive eigenspaces of G. Write C=U^TD, q=U^Tr, and G_U=U^TGU. These definitions make the retained equations explicit; an eigenvalue cutoff does not impose any discarded equation.

For the physical quadratic objective one half d^T N d-f^T d, first compute the genuinely unconstrained d0=N^{-1}f. A vector previously adjusted to meet a material halfspace cannot be silently used instead. The unique equality-constrained minimizer and its homogeneous restricted inverse are

    e = d0 - N^{-1} C^T G_U^{-1}(q+C d0),
    Q = N^{-1} - N^{-1} C^T G_U^{-1} C N^{-1}.

They satisfy Ce=-q, CQ=0 and Q=Q^T positive semidefinite. Indeed, Q is N^{-1/2} times the orthogonal projector onto ker(CN^{-1/2}) times N^{-1/2}. Every retained-period-feasible d can be written e+z with Cz=0, and the objective differs from its value at e by one half z^TNz.

Keep every original signed linear hard contact in Ad<=b. The dual of its correction within the retained period subspace is

    minimize over lambda>=0:
        one half lambda^T (A Q A^T) lambda + (b-Ae)^T lambda,
    d = e-Q A^T lambda.

The dual gradient is b-Ad. Thus nonnegative lambda, original primal feasibility, and lambda_i(b_i-(Ad)_i)=0 give the contact KKT conditions with the correct sign. The full physical stationarity equation must also be verified. With

    eta = G_U^{-1}(q+C d0-C N^{-1}A^T lambda)

it is N(d-d0)+A^T lambda+C^T eta=0.

Redundant contacts can make AQA^T singular without making the primal problem ill posed. Adding a ridge to that dual changes the proposed correction and cannot be advertised as solving the original problem. A nonnegative mu satisfying QA^T mu=0 and mu^T(b-Ae)<0 instead proves that these retained equations and original contacts are infeasible together. A numerical failure or a small diagonal alone does not establish such a certificate. The implementation reports an unresolved zero contact norm rather than dropping its inequality.

The actual producer scripts/3f95_root_period_preserving_contact_qp.py therefore:

- requires the literal complete normal inverse and the same physical field identity;
- reconstructs d0 from the actual physical right-hand side and checks N d0=f and every N^{-1}D row;
- keeps every submitted original contact row and adds no dual ridge;
- records the original CSR row/bound hashes, retained period rank, direct original primal slacks, complementary slackness and full-normal stationarity;
- checks the actual full-period directional derivative 2 r^T Dd, since the discarded period component may prevent descent;
- returns no accepted nonlinear field. All original five grids, retained curvature rays, material witness, pose, area and geometric guards remain the caller's responsibility.

For a backtracked alpha d with 0<alpha<1, the retained linear period residual is (1-alpha)q, not zero. Linear contacts remain satisfied for the whole segment only if the parent is already feasible, equivalently b>=0 for this increment convention. Nonlinear feasibility never follows merely from that linear statement. The seven stationary potential solves at the true trial field must be repeated with the original phase rule before its period objective can be accepted.

Two independent derivations checked the projector, dual signs, singular-case condition and backtracking limitation. No actual ef48 contact-QP convergence, continuous Gram bound, embedding, reach or completed task is inferred from this algebra.
