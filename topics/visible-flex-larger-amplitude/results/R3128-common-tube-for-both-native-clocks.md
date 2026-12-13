# R3128. A common tube for both native clocks and their full convex hull

Use $F$ from R2151 with $g_*=F_0^*e$ and the same material points throughout. In both native approximations the background is exactly $F$. All refinement takes place in the position correction, with physical-time affine interpolation between the stored knots.

Let $A=F+C_{197}$ and $P_0=F+C_{393}$. For $C_{197}$ take the even knots of the fine clock and at each knot keep the waist and disk anchors, the seed and the $165/40$ spline layer. On the disk form the affine term using that knot's own pose before interpolating the whole correction. The $393$ version uses all anchors and adds the $209/47$ layer as in R2300. For the nested position spaces keep the span of the coarse anchor functions when adjoining the new anchors. This matters for the disk, where prolonging a product differs from multiplying two prolongations. The coarse field is in the enlarged space by taking the new layer zero and prolonging the complete coarse value affinely at the odd knots. The optimized corrections need not agree at even knots. The initial correction is zero.

Also include $P=Q_6F+C_{393}$ of R3116. Every continuous convex combination in time of $F,A,P_0,P$ is a motion with reach $>.33066>D_0/10$ throughout, $\delta_{\rm mat}>.6636544$ and $\delta_{\rm E}>.0653544$. Moreover every constant positive step up to one toward any mixture of the two fine positions strictly reduces the original whole-time metric error, with a uniform bound below. This result leaves the exact ordering of the native 197 and 393 suprema open.

## The strict lower bound

At the even knot
$$
 (t,x,q)=(.012001338359569583,1.7578591820328242,.7337013809772567)
$$
the level-two witness of [run 48995238459](https://github.com/Rogerhu12/math-research-public/actions/runs/48995238459/job/150698750186) gives $E(A)>1.5262737387$ ppb. The witness uses the same two layers and complete waist anchor, with the $g_*$ denominator at the identical label. It is a bound on the actual map with unchanged background. The 320-bit report has SHA-256 `1d1759e31d6375acb982bdf9530935ed1af71e9c148d518e731f25ff4bc533ff`.

## Native curvature on the preceding clock

Use the R3116 normal archives and native material roots. On each radial piece evaluate the first two layers, the waist terms and the corresponding disk terms on 19 Lobatto nodes. In the shoulder use the radial factor $\sec(8\pi/36)$, on the disk $\sec(5\pi/36)$. The polar coframe uses division by the actual radius on the first cell after cancelling the vanishing powers. On a cell with left endpoint $l>0$ each row with $1/r$ or $1/r^2$ can be enlarged by the positive factor $r/l$ or $(r/l)^2$ respectively before the polynomial bound. The radial affine cutoff on the disk is handled separately by the product rule as in R2253.

Write $D,H$ for the flat differential and second bounds of $C_{197}$. A separate calculation first subtracts the fine Fourier rows from the affinely prolonged coarse ones at the 393 knots and only then sums absolute values. Include twice the uniform affine differential bound on the disk. The resulting $D_\Delta$ bounds $d(C_{197}-C_{393})$ on each radial cell, since the difference between consecutive knots is affine. In the $a=F_t^*e$ norm let $\nu$ bound $D/\sigma$, taking maxima over the consecutive endpoint list meeting each quarter of a native slab. On $a$-unit directions the lower bound on squared speed of $A$ is $1-\mu$ where
$$
 \mu=\min(2\nu,10^{-8}+2.0001D_\Delta/\sigma+10^{-10}).
$$
The first choice is the reverse triangle inequality. The second uses R3116 on $P_0$ and the identity $|u+v|^2\ge|u|^2-2|u||v|$, with $|u|<1.00001$. The program uses one common lower bound per quarter and material root, valid for all intersecting clock subintervals.

On this same root take the R3116 caps for the absolute normal projection $J_0$ of $\nabla^2_a C_{197}$, starting from $(H+\Gamma D)/\sigma^2$ and using signed angular sectors if needed. At two consecutive clock endpoints the projected bound uses the same cap, widened by $2\nu/(1-\nu)$ and the rounding margin. The cap calculation optimizes over all permitted normals and all eligible connection errors, so by affine interpolation the larger endpoint bound applies between them. The old contribution is bounded by $k_0$. Thus both absolute principal curvatures are at most $(k_0+J_0)/(1-\mu)$.

[Geometric program](https://github.com/Rogerhu12/math-research-public/actions/runs/49062628275/workflow), [run 49062628275](https://github.com/Rogerhu12/math-research-public/actions/runs/49062628275). Here are upward bounds from the two chart reports, covering all 196 closed intervals. The last column uses the initial metric $g_*$, with $D_\Delta$ divided by $.22777$ or $.86250$ from R2159 on the respective charts.

Chart | Job | Artifact | Absolute curvature | Position increment | $D$ | $H$ | Difference differential
---|---|---|---:|---:|---:|---:|---:
Shoulder | 150917568748 | 16658876106 | 3.024219 | $5.047\cdot10^{-8}$ | $1.780\cdot10^{-6}$ | $.00013319$ | $4.123\cdot10^{-6}$
Disk | 150917568441 | 16657454876 | 3.022810 | $6.468\cdot10^{-8}$ | $2.710\cdot10^{-6}$ | $.0034700$ | $2.856\cdot10^{-6}$

SHA-256 of the shoulder report is `952a514fb7cb64734450b22eab8eed645aea0b8c2fd60834b841b52c28913223`, and that of the disk report is `091c964fcc29dce9412aaadda9be9bbc76c23aa1146f4043f79cd5518c38fcb5`.

## A common tube throughout the convex hull

Take arbitrary continuous nonnegative coefficients $w_i(t)$ summing to one. Write $Y_i$ for the four positions, $V_i=Y_i-F$, $Z=\sum_iw_iY_i$. On $a$-unit vectors take bounds $\nu_i$ on the differential of $V_i$ and $B_i$ on the directional norm of its $a$-covariant Hessian. Write $K=3.02423$. The individual positions have curvature bounded by $K$ and the following uniform bounds suffice.
$$
 \nu_i<1.25\cdot10^{-5}=\epsilon,\qquad
 B_A<.128,\qquad B_F=0,\qquad B_{P_0},B_P<.005 .
$$
For $A$ use $D<2.710\cdot10^{-6}$ and $H<.0034700$ in $(H+1000D)/.22^2$. For $P_0$ use the [full covariant bound](https://github.com/Rogerhu12/math-research-public/actions/runs/48985324151/job/150709973675) $.004362$ and the corresponding relative first derivative bound $1.084\cdot10^{-5}$. For $P$ add the R3104 interpolation charges.

At a unit direction $v$ the tangential part, relative to $Y_i$, of $\nabla_a^2 Y_i(v,v)$ has length at most $B_i+K\nu_i$. Indeed the old second derivative is normal to $F$ with length at most $K$, and the normal of $Y_i$ has projection on the tangent space of $F$ of length at most $\nu_i$. Two planes have the same sine of angle in either order. The normal of $Z$ has projection on the tangent space of $Y_i$ of length at most $2\epsilon(1-w_i)/(1-\epsilon)$, by bounding $d(Z-Y_i)$ on $Y_i$-unit vectors. Consequently the new absolute normal curvature is at most
$$
 K+\frac{K\epsilon^2}{(1-\epsilon)^2}
  +\frac{2\epsilon}{(1-\epsilon)^3}\sum_iw_i(1-w_i)(B_i+K\nu_i)
 <3.024231.
$$
For the middle term we used $\sum_i w_i |dY_i v|^2-|dZ v|^2\le\epsilon^2$ by taking $dFv$ as a common center. For the last inequality use $w_i(1-w_i)\le1/4$. This keeps the full original curvature out of the first-order loss from rotating the normal.

The common position loss from $F$ is below $10^{-7}$, the normal chord below $.00003$, so the R3116 support margin at $.3308$ remains positive. Thus the full convex hull gives motions of reach $>.33066>D_0/10$ with the same initial position and metric. The terminal displacement bounds follow by the common position estimate and R3116.

## Steps in the original metric

For mixtures of $A$ and $P_0$ the sharper difference price $J=10^9\sup\|d(C_{197}-C_{393})\|_{g_*}^2$ gives
$$
 E((1-s)A+sP_0)\le(1-s)E(A)+sE(P_0)+s(1-s)J.
$$
This follows from the same variance identity for the squared speeds on $g_*$-unit directions. In particular all $0<s\le1$ with $(1-s)J<E(A)-E(P_0)$ give a strict reduction relative to $A$. The table yields $J<.0171$ ppb. Also the squared differential price from $F$ to $A$ is below $.062$ ppb by dividing each displayed $D$ by the same initial stretch as in the table.

For either fine position the squared differential price from $F$ is below $.118$ ppb by the relative first derivative bound just used, the R2300 bound on $F$ converting to $g_*$, and the R3104 interpolation cost. Also $E(P),E(P_0)<2.03471$ ppb by R3116. For any continuous mixture $Y$ of those two fine positions the squared differential bound from $F$ still holds by convexity. The variance between them costs less than $10^{-15}$ ppb by R3104. Thus $E(Y)<2.034711$ ppb and, using the R2300 lower witness on $F$, for every $0<s\le1$,
$$
 E(F)-E((1-s)F+sY)\ge s(E(F)-E(Y)-(1-s)\,.118)>.467s.
$$
All estimates concern the same original relative Gram error on the whole marked sphere and the entire clock.
