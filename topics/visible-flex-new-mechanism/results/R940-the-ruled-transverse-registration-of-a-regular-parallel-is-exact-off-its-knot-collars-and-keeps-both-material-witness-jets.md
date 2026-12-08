# A straight-line registration of the actual signed parallel coincides with the raw formula off the knot collars

Fix the raw $C^2$ embedding $X_t$ and signed distance $u_t$ of the [complete regular parallel](R940-the-two-one-sided-rolling-radii-balance-an-actual-repaired-equal-area-torus-by-a-signed-normal-offset.md). Its raw reach exceeds $r=.08$ throughout. This registration maps the same material torus to the same level $d=17/625$ and keeps the two original macroscopic labels and their first derivatives. The direction at the starting point is held fixed along each straight segment. An arbitrary query therefore only requires the starting direction jet and a scalar terminal level solve. The [global stopped world flow](R940-a-transverse-world-flow-gives-a-common-global-C2-material-atlas-on-the-regular-parallel-with-exact-marked-positions-and-first-jets.md) is a different atlas.

Let $K_t$ be the world image of the union of all material knot lines of the $96\times32$ raw mesh. One can also take a specified Hausdorff-continuous compact superset of this union. A finite explicit choice uses the two families of quintic Bernstein traces of the rational source before the ambient maps. Divide each original boundary edge into eight equal pieces. For each piece with controls $a_0,\ldots,a_5$ and its true midpoint $a$, take the closed ball centered at the final ambient image of $a$ with radius $L_t\max_j|a_j-a|$. Here $L_t$ is any specified continuous derivative upper bound for the complete ambient map. The convex hull property and the mean-value inequality cover the entire true knot. The finite ball centers/radii are continuous in time. A usable $L_t$ is the product over layers of their derivative bounds, using the induced operator norm of each affine part plus the sum of the suprema of the nonaffine elementary summands. The product can be enlarged by a fixed constant. This construction defines $K_t$ by the complete finite data and never uses a finite point cloud as if it were the true knot line.

Set $w=1/128$, $l=w/32$. On the cubic world lattice of spacing $l$, sample the scalar $\operatorname{clip}(2-\operatorname{dist}(x,K_t)/w,0,1)$, and interpolate by centered tensor cardinal quintics. The resulting $\chi_t$ is $C^4$, equals one throughout the $(w-3\sqrt3l)$-neighborhood of $K_t$ and vanishes at distances at least $2w+3\sqrt3l$. Its world gradient norm is at most $\sqrt3/w$, by the first-difference derivative identity for cardinal splines.

For the two true registered raw mark positions $P_i$ take
$$
\eta_t=\min(w/8,|P_1-P_2|/4),\qquad h_t=\eta_t/512.
$$
They are positive and continuous on the whole time interval. On the world lattice $h_t$ take the same centered cardinal quintic field $V$ of the collar normals as in the stopped-flow construction. At each raw starting point $X$ only samples at distance $3\sqrt3 h_t$ contribute. Along the lattice segments needed for a first difference the norm of $D\nabla u_t$ is at most $1/(r-(3\sqrt3+1)h_t)$. Thus
$$
|V(X)-N|\le 66h_t,\qquad \Vert DV(X)\Vert\le21.7 .
$$
The second estimate bounds each of the three column norms by $1/(r-(3\sqrt3+1)h_t)$. On the raw surface form $v=(1-\chi)N+\chi V(X)$. This is $C^2$ across every raw seam because $\chi=1$ on an open neighborhood of their entire union. Away from this union the raw normal is at least $C^2$. For the derivative from the induced raw metric to Euclidean space,
$$
\|D_M v\|\le21.7+(\sqrt3/w)66h_t <21.73 .
$$

First correct the marked values by adding $(N_i-v(P_i))(1-|X-P_i|^2/\eta_t^2)_+^4$ on each disjoint mark ball. Call the result $v_c$. Then $|v_c-N|\le132h_t$ and $\|D_Mv_c\|<22.77$. The bump gradient costs at most $8/\eta_t$, and only one such correction can be active. To correct the marked first jet, write $b_i=f(\log(\eta_t/|X-P_i|)/12)$, where $f=0$ below zero, $f=1$ above one, and $f(a)=10a^3-15a^4+6a^5$ between. At $P_i$ use one. Its derivatives through order two match at both ends and $|X-P_i|\,|Db_i|\le1.875/12$. On its support blend $v_c$ with $A_i(X)=N_i-S_i(X-P_i)$ using $b_i$, where $S_i$ is the raw world shape operator extended by zero on its normal. Denote this final material direction by $U$.

If $|X-P_i|\le\eta_t$, the two raw feet can be joined on the surface with length at most $2r\arcsin(|X-P_i|/(2r))<1.001|X-P_i|$, by the reach chord bound. Therefore $|A_i-v_c|\le(12.5+1.001\cdot22.77)|X-P_i|$. The convex blend and its cut-off term give $\Vert D_M U\Vert<28.4$. We also have $|U-N|<.025$ directly from $|A_i-N|\le(12.5+1.001\cdot12.5)\eta_t$ and $|v_c-N|\le132h_t$. All these bounds concern the fixed actual raw surface.

Consider $Z(p,s)=X(p)+sU(p)$ for $0\le s\le.03$. Since $U$ differs from its initial unit normal by less than $.025$, comparison with $X+sN$ and the signed-distance Hessian bound gives
$$
|\nabla u_t(Z)-N|\le .03(.025)/(.08-.03(1+.025))<.0153 .
$$
Consequently $\partial_s u_t(Z)>.95$ and $.03\cdot.95>d$. At every raw unit tangent vector $T$ the component of $T+sD_TU$ perpendicular to $U$ has norm at least $\sqrt{1-(.025/.975)^2}-.03(28.4)>.14$. Thus $(p,s)\mapsto Z$ has invertible differential everywhere. For each level $e\in[0,d]$ there is a unique first hit $s(p,e)$. Its restriction to the two material directions is an immersion; composing it with the raw normal projection gives a local diffeomorphism of the compact torus, homotopic to the identity through these very levels, hence a degree-one covering. The hit at $d$ is a global $C^2$ embedding onto the complete parallel, continuously in movie time in $C^2$.

Where the material point lies outside the support of both the knot cut-off and the active mark corrections the ray is exactly the original normal. At a marked point, $U=N$ and $D_MU=-S_i$, so the hit is $X+dN$ and its first derivative is $(I-dS_i)DX$. Its second derivative uses only the matched raw two-jet, with the same marked formula as the stopped-flow chart. The same two macroscopic material and image lower bounds hold. Independent prices of the whole re-registered Gram and of any subsequent new physical image remain necessary.

For direct second derivatives, put $V_i=X_i+sU_i$, $n=\nabla u_t(Y)$, $s_i=-n\cdot V_i/(n\cdot U)$ and $Y_i=V_i+s_i U$. Define $Q_{ij}=X_{ij}+sU_{ij}+s_iU_j+s_jU_i$. With $S_d=-D^2u_t(Y)$, use $s_{ij}=(Y_i\cdot S_dY_j-n\cdot Q_{ij})/(n\cdot U)$ and $Y_{ij}=Q_{ij}+s_{ij}U$. No third derivative at an original knot enters a terminal event.

## A larger grid with separate value and first-jet supports

For numerical use on the same physical movie, a second fully specified atlas admits the larger world mesh $h=1/4096$ whenever the raw mark spacing is at least $1/8$. Choose
$$
 w=1/64,\quad\eta_v=\min(1/16,|P_1-P_2|/4),\quad
 h=\min(1/4096,\eta_v/128),\quad
 \eta_j=\min(\eta_v,1/1024).
$$
Use $\eta_v$ in the preliminary value bump and $\eta_j$ in the logarithmic first-jet blend. Retain the eight-piece finite knot cover and scalar mask mesh $l=w/32$. The initial normal field error is at most $67h$ and its world derivative norm at most $22.1$. The scalar mask term adds less than $(\sqrt3/w)67/4096<1.82$. The value bump has gradient norm at most $2/\eta_v$, since the maximum of $8x(1-x^2)^3$ on $[0,1]$ occurs at $x=1/\sqrt7$. This adds at most $134/128$, giving $\|D_Mv_c\|<25$. The log correction adds less than $(1.875/12)(12.5+1.001\cdot25)$, so $\|D_M U\|<30.9$. The direction error is at most $\max(134h,25.013\eta_j)<.033$. Thus on $0\le s\le.03$, the signed-distance normal differs from the starting normal by less than $.03(.033)/(.08-.03(1.033))<.0203$, and the level speed exceeds $.945$. The two-dimensional projection bound is now $\sqrt{1-(.033/.967)^2}-.03(30.9)>.072$. Both the complete degree-one argument and the exact marked two-jet formulas apply. The larger mesh and these two supports are fixed when comparing its numerical refinements.

## Three phases with one fixed mark list

The [complete knot cover and ray evaluator](../scripts/r940_evaluate_the_localized_straight_material_atlas_of_the_actual_torus_with_a_complete_Bernstein_knot_cover.py) uses 49,152 Bernstein balls at each time, the two original marked positions and the larger-grid parameters above. The actual selected $h$ was $1/4096$ at all three tested phases. Every phase used the same 209 free material labels and the two protected labels. The knot limits used no additional seam mark. At material offsets $2^{-20},2^{-23},2^{-26},2^{-29}$ the full ray second-derivative separations were

| Phase | $2^{-20}$ | $2^{-23}$ | $2^{-26}$ | $2^{-29}$ | Raw normal chart at $2^{-29}$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $0$ | .434889 | .054809 | .0068520 | .00085650 | 1.40128 |
| $7/8$ | .101633 | .012809 | .0016013 | .00020016 | .892581 |
| $1$ | .975232 | .123377 | .0154250 | .00192814 | 4.73329 |

Across all bulk samples the largest position difference from the raw registration was $3.32\,10^{-10}$ and the largest Euclidean first-derivative difference was $6.49\,10^{-7}$ in the original material coordinates. The largest second-derivative difference was $.031260$. The data also include all six jets in the true registered coordinates. The marked six jets agree with the independent exact marked formula to $6.26\,10^{-13}$. The implicit signed-distance residual was below $2.60\,10^{-15}$. These comparisons concern the listed stations. Uniform $C^2$ regularity and the degree-one assertion follow from the proof above.

Native run `48148225461`, job `147767934877`, took 97.45 seconds. Artifact `16207234885` has 105,415 bytes, SHA256 `0344f2e29cfe2b6743a57e2b1e373bdea7ec1834d3888371ae618500db096469`. Its source/host commit is `22abe645312192537e34eec55e017df37cded84a`.
