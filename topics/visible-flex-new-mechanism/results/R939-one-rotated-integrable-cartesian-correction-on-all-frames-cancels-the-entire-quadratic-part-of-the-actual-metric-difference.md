# One rotated integrable Cartesian correction on all frames cancels the entire quadratic part of the actual metric difference

Let \(X_t:M\to\mathbb R^3\) be a family of actual \(C^2\) surfaces in **one material chart**. Choose an anchor time \(t_*\) and a smooth clock of orthogonal matrices \(Q_t\), constant in space at each time. For a single \(C^2\) vector field \(C:M\to\mathbb R^3\), define
\[
Y_t=X_t+Q_t C,\quad P_t=dX_t,\quad D=dC,\quad A_t=Q_t^{T}P_t,\quad H_t=dY_t^{T}dY_t.
\]
At any material point, with these matrices expressed in the same local coordinates,
\[
E_t=H_t-H_*=(P_t^TP_t-P_*^TP_*)+(A_t-A_*)^TD+D^T(A_t-A_*).
\]
Thus the entire finite difference of the two **true** induced tensors is affine in the coefficients of an integrable spatial field. Each frame remains the specified \(Y_t\) throughout the computation, including the anchor.

Set \(L_*=P_*^TP_*+A_*^TD+D^TA_*\). For a fixed \(0<\epsilon<1\), the following are convex sufficient conditions in the coefficients of \(C\),
\[
L_*>0,\qquad -\epsilon L_*\preceq E_t\preceq\epsilon L_* .
\]
Indeed \(H_*=L_*+D^TD\) and \(H_t=H_*+E_t\). Both desired bounds \((1-\epsilon)H_*\preceq H_t\preceq(1+\epsilon)H_*\) follow. The slack discarded at each side is exactly \(\epsilon D^TD\). The conditions may be tested by separating directions in a two-dimensional tangent plane. The inequalities alone imply all-time control only if they hold on the full parameter domain. A numerical run over finitely many stations retains its sampling qualifications.

Hard disks and their prescribed open collars are preserved by taking \(C=0\) on those open sets. If \(C\) is expanded in nonnegative compact scalar splines whose sum is at most one, every \(|Q_t C|\) is bounded by the largest Euclidean norm of the vector control points, denoted by \(d\). Endpoint diameters move by at most \(2d\) each and the absolute difference of endpoint diameters loses at most \(4d\). A material pole pair outside all support keeps its original pairwise chord at every time. Curvature, both rolling-ball inequalities and global embeddedness must still be established for the new physical surfaces.

The same cancellation applies separately on any disjoint open supports equipped with different rigid clocks, provided the actual corrections extend \(C^2\) through their boundaries with zero value and first two spatial jets. On overlaps, the cross terms require an additional check because the clock of one component may differ from the clock of another. A spatially varying rotation inside a single component contributes \((dQ_t)C\) to the derivative and requires a different calculation.
