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

Redundant contacts can make AQA^T singular without making the primal problem ill posed. Adding a ridge to that dual changes the proposed correction and cannot be advertised as solving the original problem. A nonnegative mu satisfying QA^T mu=0 and mu^T(b-Ae)<0 instead proves that these retained equations and original contacts are infeasible together. A numerical failure or a small diagonal alone does not establish such a certificate. A literal zero coefficient row is exactly the scalar inequality 0<=b_i. Other nonpositive computed contact norms do not prove that their rows vanish. The implementation may provisionally fix their dual multipliers at zero, but keeps their original rows in every primal, projected dual, complementarity and stationarity check. Failure of any original KKT check returns no direction; this provisional active-set choice is not permission to discard a constraint.

The actual producer scripts/3f95_root_period_preserving_contact_qp.py therefore:

- requires the literal complete normal inverse and the same physical field identity;
- reconstructs d0 from the actual physical right-hand side and checks N d0=f and every N^{-1}D row;
- keeps every submitted original contact row and adds no dual ridge;
- records the original CSR row/bound hashes, retained period rank, direct original primal slacks, complementary slackness and full-normal stationarity;
- checks the actual full-period directional derivative 2 r^T Dd, since the discarded period component may prevent descent;
- returns no accepted nonlinear field. All original five grids, retained curvature rays, material witness, pose, area and geometric guards remain the caller's responsibility.

For a backtracked alpha d with 0<alpha<1, the retained linear period residual is (1-alpha)q, not zero. Linear contacts remain satisfied for the whole segment only if the parent is already feasible, equivalently b>=0 for this increment convention. Nonlinear feasibility never follows merely from that linear statement. The seven stationary potential solves at the true trial field must be repeated with the original phase rule before its period objective can be accepted.

Two independent derivations checked the projector, dual signs, singular-case condition and backtracking limitation. No actual ef48 contact-QP convergence, continuous Gram bound, embedding, reach or completed task is inferred from this algebra.

## Explicit feasible fractions of the retained period correction

The full correction C d=-q can be incompatible with the original contacts even when a smaller decrease is possible. For an explicit scalar 0<beta<=1, replace only the retained target by C d=-beta q. The corresponding equality minimizer is

    e_beta = d0 - N^{-1} C^T G_U^{-1}(beta q+C d0).

The restricted inverse Q and contact Hessian AQA^T do not change. All dual and full-normal stationarity formulas above remain valid after replacing q by beta q. The reported actual period residual and derivative still use the original full r, not beta r. In particular, solving these retained equations alone does not justify claiming that the full original period residual vanishes.

The optional producer `scripts/3f95_root_period_contact_fraction.py` selects a finite candidate fraction through the LP

    maximize beta, subject to
        A d <= b,
        C d + beta q = 0,
        2 r^T D d <= -beta ||q||^2,
        0 <= beta <= 1.

The third row checks descent of the complete original period objective, including the discarded complement. For beta>0 and q!=0 it gives a strictly negative true first derivative. Every original geometric contact remains in the LP. The Euclidean least-squares vector used to equilibrate its variable units is not its output direction and never replaces the complete normal inverse.

When b>=0, (d,beta)=(0,0) is feasible. If (d,beta) is feasible, then (theta d,theta beta) is feasible for every theta in [0,1]: the period equality and extra descent inequality are homogeneous, while A(theta d)<=theta b<=b. Thus an explicitly recorded safety fraction is valid from this zero anchor. If some original b_i<0, the code does not infer that scaling property and retains the computed LP fraction. No infeasibility theorem follows from a floating-point LP status, a zero returned fraction, or a solver failure.

After choosing beta, the complete-normal QP includes the same extra descent inequality with right-hand side -beta||q||^2. It records that extra row separately from every original geometric row. If its projected norm vanishes, a zero multiplier is admissible only if the subsequent original KKT checks succeed. Consequently the singularity of this extra row cannot justify a dual ridge or the removal of an original ray. A backtracked nonlinear trial alpha d targets retained linear residual (1-alpha beta)q; its seven true potential solves and every original geometric observer still have to pass.

Implementation records: fraction producer `3e087efecd2bd8ad787d6f4a68082ea4649eadda`; full-normal contact kernel `1f4c408b14d41e089f6a2a81d3de12d09f307692`; integrated caller `cce2834ced3056094e09aec51234c5fdc6d971bd`. Enable the optional LP with `--period-contact-fraction-module scripts/3f95_root_period_contact_fraction.py` and the contact kernel with `--period-contact-module scripts/3f95_root_period_preserving_contact_qp.py`. These new producers have not yet run on the actual ef48 field. The already prepared native-replay workflow retains its separately frozen older science tree; no result from that run may be attributed to these later sources.
