# Free all endpoint positions while retaining a certified material-macro criterion

The entire initial shape, every initial and final marker position, and all intermediate marker trajectories are now admissible unknowns. The eight labels themselves remain the same material points. The former forty-eight scalar endpoint value equations are removed. The physical family still has 65 independent continuous piecewise-affine time controls, the same actual material isotopy, and the same whole-surface ambient basis.

## A sufficient macro constraint with no fixed endpoint positions

Write the eight initial and final positions as \(X_i,Y_i\). For each orientation \(b\in\{-1,+1\}\), choose nonnegative weights \(w_i^{(b)}\) of total one, and set
\[
 E_b(X,Y)=\min_{\substack{Q\in O(3),\ \det Q=b\\c\in\mathbb R^3}}
       \sum_i w_i^{(b)}|Y_i-QX_i-c|^2.
\]
For every rigid alignment in that component, its maximum squared displacement on the material surface is at least \(E_b\). Consequently
\[
 \delta_{\rm mat}(F_0,F_T)\ \ge\ \min\{\sqrt{E_{-1}},\sqrt{E_{+1}}\}.
\]
The weights may differ between the components. They are fixed within each branch and each actual minimum is over the entire corresponding component, including translation.

This continuation uses the following exact binary rational probabilities in the original label order \(u=-0.3+j\pi/4\).

| Orientation | Weight at even \(j\) | Weight at odd \(j\) |
| --- | ---: | ---: |
| \(-1\) | \(43/256\) | \(21/256\) |
| \(+1\) | \(0\) | \(1/4\) |

The prescribed branch lower bound is \(1.297\). Together with an actual initial diameter bound \(D_0\le4.32\), this would give \(\delta_{\rm mat}\ge0.3D_0+0.001\). The current finite solver separately checks its sampled diameter and geometry; those checks still require continuous certification before making this implication for a complete surface.

The original projected seed satisfies the strict macro lower bound \(1.304658944\) by the [directed marker-foot certificate](../results/R940-every-marker-foot-and-cardinal-step-of-the-complete-geometry-preserving-material-isotopy-is-directedly-certified.md). The saved physical field has exactly the same sixteen endpoint positions. Therefore this larger admissible family starts from the same actual field without sacrificing the existing seed macro margin.

## Exact evaluation and the eventual directed certificate

For one weight vector, center the two position lists by their weighted means. Put
\[
 C=\sum_iw_iX_i^c(Y_i^c)^T,\qquad
 V=\sum_iw_i(|X_i^c|^2+|Y_i^c|^2).
\]
Then \(E_b=V-2\max_{\det Q=b}\operatorname{tr}(QC)\). The numerical implementation uses the complete signed singular-value solution and separately checks the equivalent quaternion eigenvalue identity.

For a matrix \(B\), define
\[
 \sigma=\operatorname{tr}B,\quad
 z=(B_{23}-B_{32},B_{31}-B_{13},B_{12}-B_{21})^T,\qquad
 K(B)=\begin{pmatrix}\sigma&z^T\\z&B+B^T-\sigma I\end{pmatrix}.
\]
The maximum over \(SO(3)\) equals \(\lambda_{\max}K(B)\). Use \(B=C\) for \(b=+1\) and \(B=\operatorname{diag}(1,1,-1)C\) for \(b=-1\). A directed upper bound \(m\) for this largest eigenvalue, obtained for example by proving \(mI-K(B)\) positive definite with outward interval LDL pivots, gives the rigorous lower bound \(E_b\ge V_{\rm lower}-2m\). This direction of the estimate matters: evaluating the residual at an approximate best rigid alignment alone gives an upper estimate of the minimum and cannot certify a macro lower bound.

At a unique minimizing alignment \(Q\), let \(r_i=Y_i^c-QX_i^c\). The first variation is
\[
 dE_b=2\sum_iw_i\,r_i\cdot(dY_i-Q\,dX_i).
\]
The centering terms vanish since \(\sum_iw_ir_i=0\). At a degenerate minimum, the code differentiates a selected minimizing alignment only for its local linear row and its frozen-alignment audit. Every nonlinear trial independently re-minimizes the complete two branches. No differentiability or tangent-cone certificate is inferred from a selected row at a tie.

## Coupled endpoint geometry and the actual continuation

The two endpoint controls now form one 3,630-dimensional geometry projection block. Its rows are the initial geometry inequalities, the final geometry inequalities, and the two macro rows. The other 63 time blocks retain their actual geometry constraints. Every accepted step must decrease the actual work and held metric costs and pass every recomputed nonlinear geometry and macro test.

The source is [r940_release_every_endpoint_position_and_preserve_the_material_macro_by_both_orthogonal_Procrustes_minima.py](../scripts/r940_release_every_endpoint_position_and_preserve_the_material_macro_by_both_orthogonal_Procrustes_minima.py), pinned blob **898a123855efa6f7bdfd87f1487d870a8ef6d283**. The [registered configuration](../computations/20261207-free-endpoint-world-positions-with-two-global-orthogonal-macro-constraints.json) has unique trigger **9cb63b593dce09bd98a1c37af9bb8d071c41fbd9**, blob **981b1ed8ef30e250a9904dbe1798df760eb85335**. Original workflow **47803035570** consumes the actual final 26-update field from artifact 16051458757. It restores all 1,625 existing work points and performs new derivative and adjoint audits for the changed endpoint operator and the added macro constraints. Previously completed states and physical updates are not repeated.

This is a change of the admissible full family, not an achieved common metric. The current mean metric remains variable; a continuous embedding/reach proof, fixed-metric refinement and genuine unmarked motion remain required.
