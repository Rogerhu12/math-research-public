# R2645. A full-sphere clock at the midpoint of the next R2698 interval

Use the archived binary64 values $a=.697$, $b=.703125$, $c=.735$. Let $m$ be the stored value of $b+(c-b)/2$. With the original R2698 initial sphere and its own metric $g'$ fixed, there is a new physical sphere at $m$ satisfying
$$
 \sup_{p,v\ne0}\left|\frac{|dY_m(p)v|^2}{g'(p)(v,v)}-1\right|<\frac1{180\cdot10^9}.
$$

Write $P(t)$ for R2151, and $D_j=Y_j-P(j)$ for the three accepted displacements at $a,b,c$. Set $r=(c-b)/(b-a)$, $u=1/2$, $s=u^4$, $h=(u-s)r$. The tested three-dimensional position is
$$
 P(m)-hD_a+(1-s+h)D_b+sD_c+
 \sum_{k=1}^3((ur)^k-sr^k)T_k+A z_m .
$$
Here $A$ is the 553104-coordinate $C^2$ physical spline map. For $T_k$ combine the three interior displacement fields of the R2970 quartic with their frozen Lagrange multipliers. The verifier's `raw_layers` specifies these binary64 numbers, computed from the $k$th derivatives at the right endpoint divided by $k!$. The new vector $z_m$ is in archive 16644075077, NPZ SHA-256 `bbbe56530383ea8e6f5b09b473a26036003320eeae76aa10f3df84562dcdddd6`, ZIP `f123380f32db0e6176ccc3b8e63854ba1f0c8511c0fda18c3af3b62a1a8dfa79`. The two independent 3385607-label grids gave .004277285 and .004256078 ppb.

Combine the archived controls before taking Gram products. Use a regular polar frame at the origin and the cell midpoint radius as angular divisor on the other disk cells. The common refinement gives radial power series and Fourier modes up to 183. Discard a coefficient tail of total absolute mass below $5\cdot10^{-20}$ for each surface. Round the remaining coefficients within $2^{-84}$, with at most $50\cdot92$ coefficients per tangent component. Each component has mass below ten. Multiply exactly with integer stride 367, so no angular coefficient carries into the next radial row. For each sign test the resulting form
$$
 g'\pm(180\cdot10^9)(g_m-g').
$$
Subtract from the least nodal eigenvalue the maximum diagonal plus off-diagonal bounds on the linear interpolation errors. For a scalar entry on $N$ radial and $M$ angular intervals, these are bounded by the coefficient sums for the second derivatives times $1/(2N^2)$ and $\pi^2/(32M^2)$ respectively. The further deduction $2\cdot10^{-5}$ covers both tangent enclosures and binary64 evaluation, with total absolute coefficient sum per final entry below 1000 and checked trigonometric errors below $2\cdot10^{-16}$.

On the 834 disk cells the least remaining reserve exceeded .00257142564354. On the 1278 shoulder cells it exceeded .00024927215567. Both open counts were zero. Reflection covers the remaining sectors and hemisphere.

[Position solve](https://github.com/Rogerhu12/math-research-public/actions/runs/49005711344), position report `3cc6790c90a3e4f88f5168080876b7d0c390a0157df6d54cd8ae856f0f1bf75b`. [Continuum verifier](https://github.com/Rogerhu12/math-research-public/commit/7c8d47a2cb959dc08fbd34dd32ea955029ead756) and [run 49039658955](https://github.com/Rogerhu12/math-research-public/actions/runs/49039658955), report SHA-256 for the disk `85d585cce3dadd725c0ea3c23cc4326d6cefb58bb1da9348aa93e0e01f564c56` and the shoulder `c049be978578dc9776d2e957d65a2e67bfe48f97639fcea3900550631282a563`. This verifies the metric at the new clock. The intervening times and the reach of this continuation require separate bounds.
