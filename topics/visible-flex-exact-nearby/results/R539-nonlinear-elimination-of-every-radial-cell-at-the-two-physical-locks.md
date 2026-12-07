# Nonlinear Dirichlet elimination on every original radial cell at the two physical locks

Fix the two distinct actual irrational-rotation candidates of [R536](R536-two-nonlinear-physically-locked-trials-with-complete-projected-weak-error-bounds.md), one for $m=3$ and the other for $m=7$. Write $(v_x,g_x)$ for the chosen scalar and metric, $g_x=w^2(d\tau^2+d\theta^2)$. Use its actual shell parameter $x_m$, both original physical parameters, $\nu=\kappa=0$, and material test space $E_m=\operatorname{span}\{\cos(3j\theta):0\le j\le m\}$ with the normalized $L^2_\theta$ norm. Denote its orthogonal projector by $P_m$. On **each of the 19601 original material cells** $I$ there is a correction $y_I\in C^2(I;E_m)$, vanishing at both endpoints, such that pointwise on the closed cell
$$
 P_m\left[\frac{F(v_x+y_I,g_x)}{W(v_x+y_I,g_x)^{3/2}}\right]=0 .
$$
Multiplying by $w^2$ leaves the same actual equations. Each cell solution is unique in the closed ball $\sup_I\|y''/w^2\|_{L^2_\theta}\le2\,10^{-6}$. The following rigorous prices hold, uniformly in the cell including the two turning cells. All three Hessian entries in the table are physical orthonormal-frame real suprema over angle and time.

| Highest material index | Nonlinear contraction | $\sup_I\|y''/w^2\|_2$ | $|\operatorname{Hess}_{ss} y|$ | $|\operatorname{Hess}_{s\theta} y|$ | $|\operatorname{Hess}_{\theta\theta} y|$ |
|---:|---:|---:|---:|---:|---:|
|3|.339113|$6.06301\,10^{-7}$|$1.604828\,10^{-6}$|$4.991\,10^{-9}$|$5.633\,10^{-10}$|
|7|.531168|$8.54668\,10^{-7}$|$3.312131\,10^{-6}$|$2.404\,10^{-8}$|$1.234\,10^{-9}$|

On the full piecewise scalar, all original nodal trace values and both material gauges agree with R536, as do the two actual exterior nonlinear Dirichlet fills. The normalized radial slope jump at any internal node has absolute value $<1.109\,10^{-9},2.289\,10^{-9}$, respectively. A continuous global radial solution requires those jumps and the two exterior cap equations to vanish. If the equalities of the original nodes are relaxed, the solutions on each cell depend continuously and smoothly on sufficiently small changes of its two trace vectors; thus the full nonlinear radial interior is locally replaced by a finite set of actual matching equations. Solving these equations and then maintaining the irrational rotation on the resulting negative-band solution remain necessary. A version preserving the *original* locked return exactly is obtained by performing only the positive-cell solves, keeping the two turning cells and the whole negative band as in R536. It still has the displayed interface equations. A piecewise field before interface closure is only used as an interior Dirichlet construction.

## The small signed strong source on the actual broad metric shell

Use coordinates $p=v_\tau$, $a=v_\theta$, $P=p/w$, $A=a/w$, $X=B_{ss},M=B_{s\theta},C=B_{\theta\theta}$. The R536 quintic changes every physical Hessian component by at most $1.006\,10^{-9}$. The [current coefficient comparison](../notes/2026-12-07-e68bc6c3-R536-recentered-radial-inverses.md) gives $|F_x-F_b|<1.825\,10^{-8}$ off the shell, $|F_x|<2.03\,10^{-6}$ everywhere, $\Re W_x>.6314$ on the real circle, $D_x=-C_xW_x^{-3/2}>.10050$, and complete bounds for the coefficients below. Hence the unweighted normalized projected source has magnitude $<4.027\,10^{-8}$ outside the shell (a weak inequality at the rounded bound suffices).

Inside the shell write $T=\operatorname{Hess}(q_m+x d a_m)+D_\gamma(v_b+q_m+x d a_m)-(e^{2\gamma}-1)I$, $\gamma=xd$, in the exact R536 formula $B_x=e^{-2\gamma}(B_b+T)$. Isolate the only wide-shape second derivative in $T_{11}$ as $x d'' a_m/w_b^2$ and the corresponding curvature term $x d'' W_b/w_b^2$. After normalization by $W_b^{-3/2}$ these give
$$
 \frac{x d''}{w_b^2}P_m\!\left(\frac{C_b a_m}{W_b^{3/2}}+\frac1{\sqrt{W_b}}\right).
$$
The sign and the complete angular projection are essential here. On all 65 closed boxes the $L^2_\theta$ norm of the projected function in parentheses is at most $.003953471,.004705223$, respectively, by the [actual R528 wide-shape receipt](../notes/2026-12-07-e68bc6c3-R487-broad-phase-control-receipt.json), entries selected.peak[0]. The evaluator's dual cosine row sums have squared weights $1,2,\ldots,2$, exactly the normalized $L^2$ norm of this projection. It uses the full constant box containing $c=0$. Therefore this leading part costs less than $.680\,10^{-9},1.358\,10^{-9}$.

For the rest denote $e=e^{2|\gamma|}-1$, $D=W_1+W_2+2(v_b+q_m+x d a_m)(e^{2\gamma}-1)$ with $W_1,W_2$ as in R536. With $E_{11}=T_{11}-x d''a_m/w_b^2$, the remaining raw bound is
$$
 |F_b|+|C_bE_{11}|+|X_bT_{22}|+2|M_b T_{12}|
 +|T_{11}T_{22}|+|T_{12}|^2+(|K_b|+|x|/w_b^2)|D|.
$$
The two normalizations differ by at most $4.78|\Delta W|$, with the shell $|\Delta W|<2.821\,10^{-9}$, and the independent factor $e^{-4\gamma}<1.00001$. The [directed calculation](../notes/2026-12-07-e68bc6c3-R539-nonlinear-dirichlet-panels.mjs) gives $\|P_m(W_x^{-3/2}F_x)\|_2<1.791\,10^{-8},2.531\,10^{-8}$ there. Thus the same $4.027\,10^{-8}$ source works on every cell, without requiring its endpoints to coincide with the shell.

## Fixed endpoint equation

Let $k(\tau)=y''(\tau)/w(\tau)^2$ in the complete space $C(I;E_m)$. Integrate twice with zero Dirichlet values to obtain $y=y(k)$. Write $H=1/1449$, $n=3m$, $c_m=\sqrt{1+2m}$ and $E=1.0014$. Each original interval has length below $H$, by the [selected grid](../notes/2026-12-07-e68bc6c3-R536-quintic-turn-germs.py). The metric has $|u|=|w_\tau/w|<1.002$, so $w(s)^2/w(t)^2\le e^{2(1.002)H}<E$ on a cell. The elementary zero-Dirichlet Green kernel has absolute integral at most $H^2/8$ and its first time derivative has absolute integral at most $H/2$. Consequently, writing $v=EH^2/8$, $p=EH/2$, with $r=\sup\|k\|_2$,
$$
 \|y/w^2\|_2\le vr,\qquad \|y_\tau/w^2\|_2\le pr .
$$
Each angular derivative costs at most $n$ and passing to angular supremum costs $c_m$. Define
$$
 y_s=uy_\tau/w^2,\quad y_c=(y_{\theta\theta}+uy_\tau)/w^2,\quad y_M=(y_{\tau\theta}-uy_\theta)/w^2.
$$
Their $L^2$ coefficients per unit $r$ are bounded by $s=1.002p$, $t=n^2v+s$, $b=np+1.002nv$. The actual normal, mixed and tangential Hessian of the correction equals $(k-y_s,y_M,y_c)$.

Set $W_y=W(v_x+y,g_x)$, $J_y=W_y^{-3/2}$, $\Delta W=W_y-W_x$. With $P_x=(v_x)_\tau/w$ and $A_x=(v_x)_\theta/w$,
$$
 \Delta W=2y-2(P_x y_\tau+A_x y_\theta)/w-[(y_\tau/w)^2+(y_\theta/w)^2].
$$
Let
$$
 E_y=F_x+X_x y_c-C_x y_s-2M_x y_M-y_s y_c-y_M^2-K_x\Delta W.
$$
The determinant identity gives $F(v_x+y,g_x)=E_y+(C_x+y_c)k$ exactly. The positive operator
$$
 A_0 k=P_m[-J_x C_x k]\quad\text{on }E_m
$$
has inverse norm at most $1/.10050$ in normalized complete angular $L^2$, at every material time. The fixed point equation, with all remaining multiplications made on the full circle before the final projection, is
$$
 k=A_0^{-1}P_m\!\left[J_y E_y+
       \{(J_y-J_x)C_x+J_y y_c\}\,k\right].
$$
It is this physical nonlinear normalization, including every mode of its denominator, that is solved.

For the contraction estimate write $r_0=2\,10^{-6}$, $v_0=2.967v$, $p_1=1.723p$, $p_2=1.723nv$, $d_W=2(v_0+1.513p_1+.514p_2)$, $q_W=p_1^2+p_2^2$. The actual $L^\infty$ Lipschitz cost of $\Delta W$ per unit change of $k$ is bounded by $L_W=c_m(d_W+2c_mr_0q_W)$. Hence $W_y>.6313$ on the whole ball, $|J_y|<2$, and its $L^\infty$ Lipschitz cost is at most $L_J=4.78L_W$. For the $L^2$ bounds on $E_y$ take
$$
 L_0=8.153t+2(1.142)b+7.526s+2.478d_W,\qquad
 Q_0=c_m(st+b^2+2.478q_W).
$$
It follows that $L_E=L_0+2r_0Q_0$ is a Lipschitz cost and $E_{\max}=2.03\,10^{-6}+r_0(L_0+r_0Q_0)$ is an absolute cost. For the brace multiplying $k$, the $L^\infty$ Lipschitz cost is $L_A=7.526L_J+c_mt(2+r_0L_J)$, and its value at zero vanishes. Thus the complete contraction costs at most
$$
 (L_J E_{\max}+2L_E+2r_0L_A)/.10050 .
$$
The rational upper values are in the table. Its value at zero costs at most $4.027\,10^{-8}/.10050$, giving strict invariance of the ball and the smaller solution norm in the table. All estimates also hold for differences of fields, including the radial and angular mixed terms. The resulting fixed point is continuous on the closed cell, hence gives the stated classical cell solution. Strict invariance and the same contraction on a slightly smaller open neighborhood of the nodal data yield smooth local dependence, by adjoining the affine endpoint lift and solving the differentiated contraction at each parameter value.

Since $y_I=0$ at every node, its angular derivatives there vanish. At each shared node the single-sided increments in $y_\tau/w^2$ cost at most $c_mpr$. Equality of the two radial slopes is the exact interior matching equation. When those slopes agree, the same actual positive radial coefficient determines $k$ uniquely at the node by the displayed pointwise projected equation, so second derivatives also agree. At the two outer cuts one still imposes the actual nonlinear polar slope equations with the appropriate physical orientations. The original optical return is an observable on the negative band; changing all negative cells requires a new phase matching argument. The finite interface solution and its full angular complement are not asserted here.

[Q128-independent directed prices](../notes/2026-12-07-e68bc6c3-R539-nonlinear-dirichlet-panels-receipt.json) · [Full angular error of the input trials](../notes/2026-12-07-e68bc6c3-R536-complete-angular-forcing.md)


## The joined interior characteristic also attains the required irrational rotation

Allow the same shell parameter throughout $|x|\le10^{-6}$. Subdivide only the original 4057 cells meeting the true negative band (indices 6798 through 10854, inclusive) into 32 equal parts each; the full mesh then has 145368 cells. At each new and old node take the actual corresponding $v_b+q_m+xd a_m$ trace, and solve the preceding nonlinear Dirichlet equations on every cell. The negative-band positive characteristic is defined by integrating the actual scalar and metric speed on each successive open piece and matching the angular argument continuously at their boundaries. Its reflected branch is then determined. As a function of $x$ this piecewise return attains **exactly** the prescribed $\alpha_{1693}$ for some parameters satisfying
$$
 |x_3|<5.420344\,10^{-7},\qquad |x_7|<9.758606\,10^{-7}.
$$
These are parameters for the refined nonlinear cell solutions, each with its own scalar and true exterior Dirichlet values. In the finite interface system the phase equation is already attainable on this family. Global regularity, including equality of the two normal derivatives at each node, is still an additional condition. Only after these equalities hold does the concatenated map represent the return of a globally twice-differentiable scalar. No uniqueness of the refined parameter follows from the bracket.

Here are the uniform estimates on the whole parameter window. In the source calculation use $|x|\le10^{-6}$, $|\Delta W|<4.1\,10^{-9}$ and $|F_x|<2.8\,10^{-6}$, obtained from the same determinant expansion with the larger $|x|$. The leading $d''$ price remains its directed complete-angular projection from the 65 original shell cells. On those supports $\|P_m(J_xF_x)\|_2<3.198\,10^{-8}$ for both fields. Elsewhere the earlier $4.027\,10^{-8}$ still applies. The original contraction proof then applies to every cell on the whole window. Every negative-band cell lies in the original material grid of density 2600, its new length is at most $1/(2599\cdot32)$. On these refined cells the contraction constants are $<.005894,.009179$ and the two acceleration norms are $<4.031\,10^{-7},4.045\,10^{-7}$. This controls all speeds up to and including each turning circle. The exterior cells use the original bound $H=1/1449$.

Write $f_{0,t\to N}$ for the uncorrected terminal positive foot of the R536 field at the *same* fixed $x$, and let $\theta_1(t)$ be the piecewise characteristic of the corrected scalar. On each smooth interval,
$$
 \frac d{dt}f_{0,t\to N}(\theta_1(t))
  =(\partial_\theta f_{0,t\to N})(\theta_1(t))
     [c_1(t,\theta_1(t))-c_0(t,\theta_1(t))].
$$
The values of the expression on the left agree from the two incidents at every node. Thus the comparison uses only one continuous *unperturbed* terminal Jacobian. The genuine off-shell identity in [R505](R505-a-uniform-one-foot-twist-and-robust-physical-phase-shooting.md) bounds it by $1.016Q_0(t,\theta_1(t))/.69023238$, all $|x|\le10^{-6}$ as in R536. There is no product of transfer constants over the 129824 fine negative-band cells.

On a fixed point within each cell let $z=y_I$, use the segment $v_x+s z$, $0\le s\le1$, and set $M_z=(z_{\tau\theta}-uz_\theta)/w^2,\ C_z=(z_{\theta\theta}+uz_\tau)/w^2$. Since the metric is unchanged, the square-root factor has no parameter derivative. We have
$$
 Q_s\partial_s c_s=
 \frac w{\sqrt{W_s}}(M_z-M_s C_z/C_s)
 +\sqrt{-k}(-C_z/C_s+\partial_sW_s/(2W_s)).
$$
The prior cell bounds imply $Q_0/Q_s<1.00001$, using $Q=-wC/\sqrt W$, $\sup|C_z|<10^{-11}$ and $\sup|\partial_sW_s|<5\,10^{-11}$. The actual negative band has $w<1.723$, $-C_s>.3879$, $\sqrt{W_s}>.7946$, $W_s>.6314$, $|M_s|<1.142$, $\sqrt{-k}<3.091$ even at the larger shell extent. In the notation above the three source prices for the last display are $c_m b r,c_m t r,L_W r$, respectively. Integrating over the full band length $<1.561$ gives complete positive-foot displacements in physical radians less than $6.885\,10^{-10}$ and $1.575554\,10^{-9}$ on the full parameter interval.

The original R536 whole positive foot is strictly increasing with derivative at least $.0064119753$ in $x$. Center the new comparison at its actual R536 irrational parameter. Take the displacements just obtained divided by that lower derivative to form two surrounding endpoints (or enlarge them arbitrarily slightly). The left and right corrected feet bracket the original foot pointwise. Their reflected branches then bracket its return. Continuous dependence on $x$ of all the local fixed points and finite characteristic compositions gives the claimed irrational rotation by the intermediate value theorem. The two required windows fit strictly inside $[-10^{-6},10^{-6}]$ by the [refined directed receipt](../notes/2026-12-07-e68bc6c3-R539-nonlinear-dirichlet-panels-phase-receipt.json).
