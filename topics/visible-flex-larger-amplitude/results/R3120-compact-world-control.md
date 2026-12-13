# R3120. Compact ambient corrections of the full 393 motion

Let $P=P_1$ be the degree-six full motion of R3116. Use the original material sphere, metric and clock. The following updates keep the reach and both original endpoint maps throughout any number of spatial and temporal refinements obeying the same coefficient budget. A local time estimate below tests their actual Gram error on whole clock intervals, without differentiating the old curvature.

For a center $c$, unit vector $a$ and radius $0<r\le .05$ use
$$
 U(y)=a(a\cdot(y-c))(1-|y-c|^2/r^2)_+^3 .
$$
Take the sum over coordinate reflections of $a,c$ for each column. Denote these sums by $U_j$ and set $m_j=2^{\#\{i:|c_{ji}|<r_j\}}$. Let $w_j$ be continuous real controls vanishing at both endpoints. Assume
$$
 \sum_j |w_j(t)|m_j\max(1,10/(800r_j))\le42.01 .
$$
For each finite family set $W_t=\sum_j w_j(t)U_j$ and
$$
 Z_t=P_t+10^{-9}W_t(P_t).
$$
Then $Z_t$ is continuous into spatial $C^2$, embedded, with reach $>.330655>D_0/10$. The endpoint displacement estimates in R3116 are unchanged. The whole relative Gram error is below 87 ppb even with arbitrary signs in this budget. Sharper metric bounds require the actual fitted fields.

## Ambient estimates

Put $u=(y-c)/r$, $s=1-|u|^2$ inside the support. The derivative of $u s^3$ has eigenvalues $s^3$ and $s^2(1-7|u|^2)$, each of modulus at most one. Projection to $a$ preserves the norm bound. The scalar Hessian of the component along $a$, multiplied by $r$, equals
$$
 -6s^2(au^\top+ua^\top+(a\cdot u)I)
 +24s(a\cdot u)uu^\top .
$$
Its norm is at most $18s^2|u|+24s|u|^3\le24s|u|<10$. Its derivative with respect to $u$ has norm at most $72s|u|^2+18s^2+72s|u|^2+48|u|^4<200$. The Hessian vanishes continuously at the boundary, so it is globally $200/r^2$-Lipschitz. At most $m_j$ reflected supports contribute to one point.

For $V=10^{-9}W_t$ we have $\|DV\|\le b=4.201\cdot10^{-8}$ and $\|D^2V\|\le A=3.3608\cdot10^{-5}$. The map $I+V$ increases the directional squared-length error by at most $(2b+b^2)(1+2.035\cdot10^{-9})$ and is bi-Lipschitz. At an old point $x$ with unit normal $n$ the new normal is proportional to $(I+DV(x))^{-T}n$. Apply Taylor's estimate to the transformed chord and use the old tangent balls at radius $R=.33066$. Its normal component is bounded by
$$
 \tfrac12((1+b)/R+A)|x-y|^2 .
$$
The new chord has length at least $(1-b)|x-y|$, hence the new tangent-ball radius is at least $(1-b)^2/((1+b)/R+A)>.330655$. This argument works for every linear combination in the coefficient budget, including interpolation in time.

## Whole-time pricing on a fixed material label

Take $W_t=f(t)W$ with $f$ a nonnegative linear function bounded by one on the subinterval being tested. Use a $g_*$-orthonormal frame and let $T$ have the two corresponding physical tangents of $P$ as rows. Write $M=DW(P)$. The signed Gram residual matrix in ppb is exactly
$$
 G+H+10^{-9}f^2 T M^\top M T^\top,
 \qquad G=10^9(TT^\top-I),\qquad
 H=fT(M+M^\top)T^\top .
$$
On a rescaled subinterval $[0,1]$ discard any reflected support disjoint from the convex hull of the seven Bernstein positions. The program uses a containing ball centered at the first position. Over the remaining **individual** supports sum $|w|$ times $1,10/r,200/r^2$ respectively, using the weights of $W$, and call the three sums $b_0,h_0,k_0$. Bound $|P'|,|P''|$ by $p,q$ and $\|T\|,\|T'\|,\|T''\|$ by $t,d,e$. R3116 allows $t=1.00001$. The other four bounds follow from the first and second differences of the degree-six control arrays multiplied by 6 and 30. The derivative of $M$ is Lipschitz with constant at most $h_0q+k_0p^2$. Consequently the endpoint linear interpolant of $H$ has uniform error at most one eighth of
$$
 4|f'|(2tdb_0+t^2 h_0 p)
 +2\max f\big((2te+2d^2)b_0+4td h_0p+t^2(h_0q+k_0p^2)\big).
$$
This follows by the product rule almost everywhere and the one-dimensional interpolation bound, applied to every directional Rayleigh value. Add the degree-twelve coefficients of this interpolant to those of $G$. Take the largest operator norm of the thirteen sums and add the interpolation allowance and $10^{-9}t^2 b_0^2$ for the true quadratic term. Subdivision can be independent at each label. Thus even where a support boundary crosses a time curve, the estimate does not assume smooth third derivatives there.


## A physical fit and its missed contact

Take the linear hat on the knots with zero-based indices $18,19,20$ and height one at 19. In [run 49059956654](https://github.com/Rogerhu12/math-research-public/actions/runs/49059956654/job/150908934503) the active directions at knot 19 and their perpendiculars supply an ambient dictionary. A cutting-plane linear program uses seven clocks and constrains the two neighboring intervals with a common peak at the central knot, allowing the linearly interpolated old envelope towards the outer knots. At iteration 31 it found a training peak of $1.458515$ ppb. There were 188 nonzero coefficients after rounding, with budget charge $18.419622$.

Two additional grids instead give $1.545391$ and $1.557606$ ppb at the central knot, compared with $1.492808$ before the update. The second grid finds the new contact at $(x,q)=(1.4871129771552036,.5584863208129389)$. The whole-time test at these fixed labels gives respective values below $1.545426$ and $1.557641$ on both intervals. Thus the main observed loss is due to the spatial grid. The discrepancy is also present on the real movie at an actual knot. The reported maximum entrywise difference between the linear and exact Gram residuals on the second central test is at most $3.6\cdot10^{-10}$ ppb. The report `true-compact-world.json` in artifact 16654868963 has SHA-256 `8f6602f34a678420ea0bb799c84e19e92722838b7b63f913d1d3c6d1b81dc2ae`.

## Restricting the field to one reflected contact

For the next trial the column center is the Cartesian position at the original contracting witness $(.023188143078557245,.2630912411596668)$ at knot 19. The vector $a$ follows its most contracting current tangent, scaled to length $.99999999$. The program tests $|a|<1$ on the stored binary numbers by exact rational arithmetic. All preceding estimates hold with $|a|\le1$. For the given motion take a single orbit and positive $w$ under the same hat, with $w\le76/4096$. The radius is at most $.049$ and less than twice the distance from the center to any mirror. At the center itself the response in the direction $a$ is expansive and the other reflected centers make zero contribution. On any material point outside the orbit of open balls the position and its two spatial jets remain unchanged. In particular this construction can be applied directly to the complete motion without an extra transition beyond the two clock intervals.

Even allowing all eight copies at a point gives $\|DV\|\le8(76/4096)10^{-9}$. Thus the whole-sphere, whole-time Gram error is below $2.332$ ppb by the same derivative estimate, with geometry certified as above. This coarse upper bound only uses the explicit coefficient, and does not assert descent.

[Run 49064691836, job 150924140125](https://github.com/Rogerhu12/math-research-public/actions/runs/49064691836/job/150924140125) selects $w=64/4096$ and $r=.008245915174484253$. The center and vector, with decimals specifying the stored binary64 numbers, are
$$
 c=(1.3149460064975544,.2118069722992192,.0061767169745816685),
$$
$$
 a=(-.19316513791884005,.4109229433591357,.8909711241751105).
$$
Here only the third mirror can double the multiplicity, so the actual derivative budget is at most $3.125\cdot10^{-11}$ and the coarse global Gram bound improves to $2.097045$ ppb. At the central knot the original witness now gives $1.461558$ ppb. The search used a local grid near the witness and three radii with ten positive weights each. On both whole-sphere grids the largest observed central value has moved to $(.3182210240038477,.3182404505891057)$. The two whole grids share this added old contact. Here are the new prices in ppb, including the time interpolation charge in the last two columns. These are floating point values on finite sets of labels.

Labels | At knot 19 | From 18 to 19 | From 19 to 20
---|---:|---:|---:
272144 whole | 1.476276 | 1.480553 | 1.476276
175896 whole | 1.476276 | 1.478974 | 1.476276
135783 local | 1.463478 | 1.481617 | 1.463478

Use the corrected third entry of each measurement, and the clock bounds in the report. The first column of the last log array is the **old** nine-clock maximum. The new clock calculation uses the corrected measurements. The two whole grids miss even the unchanged value above $1.48150946718$ at knot 18 from R3124. Thus a central decrease at the actual labels does not certify a new global maximum. Artifact 16658517419 contains `true-single-world.json`, SHA-256 `da9185937ba9c63093effa1d1d349f408e5093dd0542cc8803a4afb7606a6cac`.
