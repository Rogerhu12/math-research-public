# The two residual material hulls can be priced in the same directions as the affine image

Use the [directed difference-body cover](R940-a-directed-difference-body-cover-releases-the-entire-initial-affine-shape-under-the-actual-diameter-and-landmark-limits.md). Write each certified initial difference as $p+e$ with $|e|\le b$ and $p$ in the centrally symmetric covered body. The direction cell of $p$ has center $v$, $|p|\le h_v$, and $|p/|p|-v|\le\eta_v$. Set $A=I+M$ and $m\ge\|M\|_{\rm op}$. The actual two registered material corrections have possibly different arguments and finite vector control hulls $C_1,C_2$. Define $L\ge\operatorname{diam} C_1+\operatorname{diam} C_2$ and
$$w_v=\operatorname{width}_{C_1}(vA)+\operatorname{width}_{C_2}(vA),\qquad
\nu_v=|vA|+2\eta_v m.$$
The directions are row vectors and widths here use the given vector without renormalizing it.

Every difference takes the form $(p+e)A+l$ with $l\in(C_1-C_1)+(C_2-C_2)$. For $u=p/|p|$, the previous rotational conjugation bound gives $|uA|\le\nu_v$. The cross term in the squared norm independently obeys
$$uA\cdot l\le q_v:=\min\{\nu_v L,\;w_v+\eta_v(1+m)L\}.$$
All quantities on the right are nonnegative. Maximizing over the covered cells therefore gives the global initial diameter bound
$$D_0\le(1+m)b+\max_v\sqrt{h_v^2\nu_v^2+2h_v q_v+L^2}.$$
The case $p=0$ follows from $|l|\le L$. The expression is no larger than the separate affine-width plus control-diameter bound, since $q_v\le\nu_v L$. The widths require just two linear maximizations and minimizations over the actual finite control vectors. No relative registration between their arguments is assumed. Cells whose previous upper bound is below a retained cell's upper bound for the new maximum can be skipped.

[Directed implementation](../scripts/r940_keep_directional_torus_support_widths_joint_with_both_registered_control_hulls_under_every_actual_affine_update.py). The first physical application is to the returned inverse-shear torus with a new world update in its new material chart. The original directional bank and original intrinsic remainder are retained. The input geometry and calculation of its actual numerical improvement are distinct from this algebraic bound.

On the actual inverse-shear physical successor 48234142864 the retained bank has 1,134 directions. Only four need the evaluated residual widths. The continuous upper bound becomes $D_0\le9.5478533321$, improving $9.5480930935$ by $0.0002397614$. Consequently the same terminal phase has $\delta_{\rm mat}\ge2.9004506189$, $\delta_E\ge1.1530848211$, and $\delta_{\rm mat}-0.3D_0\ge0.03609461927$. The sufficient radius determined by this diameter bound alone is 0.95478533321. Reach at that radius remains to be proved. The former diameter bound was recovered at the original directed rounding precision before applying the new cross term. No original surface-oracle evaluation or search over 648,028 original net points was repeated.

[Actual calculation](../scripts/r940_apply_the_two_chart_directional_cross_term_to_the_selected_marked_torus_without_the_original_world_oracle.py). Native run 48238409198, job 148079140876, artifact 16253671100, 580 bytes, SHA-256 `834baa8acefe8e701f0ddeb9724dca9acba1ab3d20c01b2e20b02916525457ba`.
