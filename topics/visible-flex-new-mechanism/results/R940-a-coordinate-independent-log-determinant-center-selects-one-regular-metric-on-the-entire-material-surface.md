# A single regular reference metric from positive material tensors

Fix times \(s_1,\dots,s_m\) and let \(A_i=F_{s_i}^*e\) on a two-dimensional material manifold. Suppose each \(A_i\) is positive definite and \(C^k\). For a fixed \(\mu>0\), in each regular coordinate frame choose \(Y,t\) minimizing
\[
 t-\mu\sum_{i=1}^m\bigl[\log\det(Y-A_i)+\log\det(tA_i-Y)\bigr],
 \qquad A_i\prec Y\prec tA_i.
\]
The resulting material metric and its error allowance are
\[
 g_\mu=\frac{1+t}{2t}Y,\qquad \epsilon_\mu=\frac{t-1}{t+1}.
\]
Indeed \(Y/t\prec A_i\prec Y\), so the eigenvalues of \(A_i\) relative to \(g_\mu\) lie strictly between \(1-\epsilon_\mu\) and \(1+\epsilon_\mu\). The normalization refers to errors measured relative to the chosen \(g_\mu\).

**Existence and chart compatibility.** The strict feasible set is nonempty by taking \(Y\) above every \(A_i\) and then taking \(t\) sufficiently large. On a feasible sublevel, \(t\) remains bounded because each determinant is bounded above by \(C t^2\) and the linear objective dominates the logarithms. Then \(Y\) is bounded and the objective diverges on the boundary. In any nonzero direction \((H,h)\) the Hessian is positive. Each lower term is the square of the Frobenius norm of \((Y-A_i)^{-1/2}H(Y-A_i)^{-1/2}\) times \(\mu\). If all these vanish then \(H=0\), and the upper terms detect \(hA_i\). Thus the minimizer exists uniquely and the implicit function theorem gives \(C^k\) dependence on the input tensors. A congruence changes the objective by a constant independent of the variables. Uniqueness therefore makes \(g_\mu\) a single tensor field on the entire surface, including any poles represented in a second regular chart. Smooth input gives a smooth metric. A \(C^2\) embedding directly gives \(C^1\) input forms.

**Approximation to the best common metric at the anchors.** At the optimum let \(P_i=\mu(Y-A_i)^{-1}\) and \(Q_i=\mu(tA_i-Y)^{-1}\). Stationarity gives \(\sum_iP_i=\sum_i Q_i\) and \(\sum_i Q_i:A_i=1\). Thus \(l=\sum_iP_i:A_i\) is a feasible dual lower bound for the least possible ratio \(t_*\). Adding the two trace complementarity equations at each of the \(m\) times gives exactly \(t-l=4m\mu\). In particular
\[
 0\le t-t_*\le 4m\mu.
\]
This bound is independent of the coordinate frame and of eigenvalue multiplicities. It permits comparison with the [repaired finite conic bounds](R940-the-best-smooth-common-metric-error-is-determined-pointwise-and-all-nine-moving-spindle-tensors-identify-the-remaining-positive-time-loads.md) without choosing eigenvector branches. On a closed hard piece where all the \(A_i\) coincide with \(A\), direct stationarity gives \(t=1+4m\mu\), \(Y=(1+t)A/2\), and \(g_\mu=(1+t)^2 A/(4t)\).

The field is determined by the specified motion, anchors and \(\mu\). It can be fixed as a field for later refinement; recomputing the minimizer from a different motion chooses a different search reference. Controlling the intervening times and bounding the suprema over material points require further information. The implementation evaluates the direct relative spectrum of every original \(A_i\) after recovering \(g_\mu\). [Numerical field evaluation](../scripts/r940_define_one_smooth_material_metric_from_the_complete_positive_gram_tensors_at_fixed_spindle_times.py)
