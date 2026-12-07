# Time coefficients must retain the freedom allowed at the fixed material-map junctions

The [certified material map](../results/R940-every-marker-foot-and-cardinal-step-of-the-complete-geometry-preserving-material-isotopy-is-directedly-certified.md) is a fixed finite composition of projected translations. It is continuous in spatial \(C^2\), smooth in time within each of its 64 pieces, and may have a jump in its first time derivative at a junction. The problem requires spatial \(C^2\) continuity in time; it does not require these artificial junction velocities to agree.

The first endpoint-only physical search used nine global polynomial time controls for its ambient map \(B_t\), with \(F_t=B_t\circ\Psi_t\). That is a legitimate finite search space, but it imposes additional compatibility at the junctions. Its finite work and held-time residuals alone cannot establish that these conditions hold.

## The precise extra condition

Suppose that \(B_t\) is differentiable in time across a junction \(t_j\) and that the complete pulled-back metric is the same \(g\) on both sides. Put \(h_t=B_t^*\delta\). In Eulerian coordinates on the reference sphere the one-sided material velocities are
\[
 v_j^\pm=\partial_t\Psi_{t_j}^\pm\circ\Psi_{t_j}^{-1}.
\]
Differentiating \(g_t=\Psi_t^*h_t\) on both sides and subtracting cancels the common \(\dot h_{t_j}\), giving
\[
 0=\Psi_{t_j}^*\mathcal L_{v_j^+-v_j^-}h_{t_j}
   =\mathcal L_{X_j}g,\qquad
 X_j=(D\Psi_{t_j})^{-1}
      (\partial_t\Psi_{t_j}^+-\partial_t\Psi_{t_j}^-).
\]
Thus every velocity-jump field \(X_j\), which is fixed by the chosen material seed, must be a Killing field of the same metric \(g\).

For the smooth finite ambient model, four linearly independent such vector fields would rule out an exact common metric in that globally time-smooth parameter class: the Killing algebra of a connected Riemannian surface has dimension at most three. No independence claim has been numerically or rigorously established for the present 64 fields. This note is **not** a no-go theorem for the current finite solve, for the seed, or for the underlying completion problem. It identifies a structural restriction that should not be silently carried into the final search space.

## Removing that unrequested restriction

Allow the ambient coefficients to be continuous and piecewise polynomial with knots containing all 64 fixed material-map junctions. Independent one-sided coefficient derivatives can then participate in the metric equation; the artificial jump fields are no longer forced to be Killing by global time differentiability of \(B_t\).

The underlying reference sphere, marker feet, Gaussian cardinal coefficients and piecewise definition of \(\Psi_t\) stay fixed. The existing 17 recorded material states are retained exactly. For all 65 junction values, only the 48 previously unstored states need evaluation. Each three-state block starts from its already stored predecessor; its already stored fourth state is reused without reintegration. This is new time data for the same mathematical map, not a change of initial metric or trajectory endpoints.

At the initial and final controls the exact marker nullspaces remain imposed. Interior controls remain free. Within a fixed spatial coefficient space, continuous piecewise polynomial coefficient functions approximate any continuous coefficient function uniformly, including its induced spatial derivatives through order two. Once an actual candidate initial geometry is selected, time refinement can preserve its initial coefficient exactly while resolving the rest of the same fixed-metric problem.

A finite set of time values still does not prove an all-time metric or reach bound. Between-knot errors must be bounded or refined, with the fixed initial geometry, registered parameters and physical interval held unchanged. The earlier global-polynomial run is retained with its actual original receipt; its outcome must be read before deciding whether to retain its physical coefficients as a starting point.
