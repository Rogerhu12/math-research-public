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