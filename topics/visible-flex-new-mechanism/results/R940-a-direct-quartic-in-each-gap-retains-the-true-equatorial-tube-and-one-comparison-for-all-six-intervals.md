# A direct quartic in each gap retains the true equatorial tube and one comparison for all six intervals

**Proved.** Keep the six actual intervals of [the full five-position certificate](./R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md). A single physical quartic suffices on each gap
$$
              0\ \to\ 9\ \to\ 18\ \to\ 27\ \to\ 36
$$
to preserve one smooth metric within one ppm and the whole normal tube of radius $R=.298653$ on a uniform open collar of the waist. All the same comparisons hold on the complete spheres of the six original intervals. The quartics attain the true corrected sphere maps at each joint. This eliminates the four adjustment pieces per gap used in the [previous collar construction](./R940-a-tenth-diameter-normal-tube-on-a-common-collar-joining-all-six-actual-intervals-at-one-ppm.md), while retaining the actual unequal speeds, all spatial mirrors and horizontal exchange. No bound is claimed for the cap interiors of the new connectors.

## A smooth choice of comparison

Let $c_i$ be the speed at the waist of a center $i$. Denote the speed of an arbitrary position from any of the six intervals by $c_\nu$. Let $l_i>0$ be the actual vertical derivative in signed latitude and $Z_i$ the horizontal second derivative. Use the following uniform estimates, verified below. A prime denotes differentiation in longitude.
$$
\begin{split}
  &1<c_\nu<1.015,\qquad |c_\nu'|<.10,\qquad
        |c_\nu'-c_\mu'|<.012,\\
  &R|\beta_i'|/c_i<.992,\qquad R|Z_i|/l_i^2<1.18,
  \qquad \cos(\beta_i-\beta_j)>.70
\end{split}                                                    \tag{1}
$$
Here $\beta_i$ denotes a continuously lifted tangent angle locally, and the last bound applies to adjacent centers. Use the short angular difference.

Put $\epsilon=10^{-6}$, $a=\sqrt{1-\epsilon}$ and $b=\sqrt{1+\epsilon}$. Joint strict feasibility implies that the functions
$$
         L(\theta)=\max_\nu c_\nu(\theta)/b,\qquad
         U(\theta)=\min_\nu c_\nu(\theta)/a
$$
satisfy $L<U$ with a uniform positive gap. Both are Lipschitz. For each fixed center $i$ the differences $L-c_i$ and $U-c_i$ have Lipschitz constants at most $.012001$ by (1), since all functions in the respective extrema have this property. Smooth $(L+U)/2$ by even circular convolution at a sufficiently small fixed width. This gives a smooth mirror- and exchange-invariant $C$ with
$$
   L<C<U,\qquad .999<C<1.016,\qquad
   |C'-c_i'|<.0121,\qquad |C'|<.113 .
$$
Indeed the smoothed $c_i$ converge to $c_i$ in $C^1$ and the remaining Lipschitz constants cannot increase. The same argument works around the full circle by reflection. Choose the smooth comparison metric for the six intervals to have $g_{\theta\theta}=C^2$ at the waist. Starting with the symmetric metric of the earlier proof, this replaces only its angular entry there. The transverse inequality stays strict, and the mixed entry stays zero. The replacement extends to a sufficiently narrow collar by compactness and can be blended into the prior metric by a cutoff by convexity of the strict tests. Do this once for all six intervals and four connectors.

## The quartic velocity

On one gap use subscripts $-,+$ for its endpoint centers and write $t\in[-1,1]$, $s=(1+t)/2$, $\Delta=\beta_+-\beta_-$. Let $\eta=\cos(\pi/16)$, and take $B_r$ of degree four as in the [sharp angle inequality](./R940-the-sharp-angle-of-a-polynomial-material-tangent-and-a-single-quartic-on-the-actual-waist.md). Choose $2\arg B_r(\eta)=\Delta$. Then
$$
 |r|<.08,\qquad E=\frac{2r^8}{1+r^{16}}<3.356\cdot10^{-9}.
$$
Indeed $|\Delta|<.80$. At $r=.08$, using the half-angle bounds from the sharp inequality gives $.916<\operatorname{Re}B_r(\eta)<.918$ and $.398<\operatorname{Im}B_r(\eta)<.400$, so the phase exceeds $.40$.

Use the complex planar velocities
$$
\begin{split}
 P_0&=C\exp(i(\beta_-+\Delta/2))\frac{B_r(\eta t)}{\sqrt{1+r^{16}}},\\
 H&=(1-s)^2(c_--C)e^{i\beta_-}+s^2(c_+-C)e^{i\beta_+},\qquad P=P_0+H .
\end{split}                                                     \tag{2}
$$
This polynomial is exact at both endpoint velocities. The sum of the two correction weights is $w=1-(1-t^2)/2$. The phase of $P_0$ is on the short arc, so its unit vector has scalar product greater than $.70$ with each endpoint direction. Since each normalized speed discrepancy is bounded by $5.01\cdot10^{-7}$ in absolute value, $|P|$ is increasing in each discrepancy having nonzero weight, throughout the full allowed rectangle. For an upper bound substitute both discrepancies equal to $b-1$ and use the triangle inequality. For a lower bound use $a-1$ and the reverse triangle inequality. As $T_8(\pm\eta)=0$ and $|T'_8|\le64$ on the interval,
$$
   \left|\frac{|P_0|}C-1\right|
    =|\sqrt{1+E T_8(\eta t)}-1|
     \le1.08\cdot10^{-7}(1-t^2).
$$
This is less than $(1-w)\min(1-a,b-1)$ in the open interval. We have proved $a<|P|/C<b$, including at both endpoints by construction.

The implicit parameter is $C^1$ in the angular label, so the centered primitive is $C^2$. The mirrors and half-turn imply exact closure, and reversal combined with horizontal exchange respects all four formulas. For the vertical derivative use $l=(1-s)l_-+sl_+$, which again stays in its strict interval. This proves the full two-dimensional metric comparison at the waist.

## Both principal curvatures

Let $\gamma=\arg P$ and $\gamma_0=\arg P_0$. The [phase derivative identity](./R940-the-single-quartic-waist-is-strictly-convex-and-refines-at-fixed-metric-to-the-exact-angle-interpolation.md) makes $\gamma_0'$ a convex combination of $\beta_-'$ and $\beta_+'$, including when a turning rate is negative. In particular
$$
 R|\gamma_0'|\le .992\,b C.
$$
Here the imaginary part of $P_0'/P_0$ is independent of $C'$. For the other bounds observe that the derivative of $\arg B_r(\eta)$ in $r$ exceeds 3. Indeed each factor with $\phi_j=(2j+1)\pi/8$ contributes at least $2\sin\phi_j(.98-.16)/(1.08)^4$ by the phase formula. Therefore $|r'|<1.2$ by (1). Bounding the individual logarithmic derivatives of the four factors gives
$$
   |P_0'/P_0| < .113/.999+3.4+
          1.2\left(\frac{8(1+.08)}{(1-.08)^2}+8(.08)^{15}\right)<17 .
$$
Also $|H|<5.1\cdot10^{-7}$ and $|H'|<.01211$. Consequently
$$
 |\gamma'-\gamma_0'|\le
     \frac{|H'|+|H|\,|P_0'/P_0|}{|P|}<.0122,\qquad
 R|\gamma'|/|P|<.997 .
$$
The correction is small enough in derivative as well as value.

For the transverse second derivative use the polynomial
$$
               Z=(1-s)^4Z_-+s^4Z_+ .
$$
Let $n$ be the outward planar normal of $P$. Differentiating the same factors in time gives
$$
 |(P_0)_s/P_0|\le 16(.08)/(1-.08)^2,\qquad
 |H_s|\le 1.02\cdot10^{-6},\qquad |n_s|\le |P_s/P|<1.54 .
$$
At the actual endpoints the full curvature test gives $R|n_\pm\cdot Z_\pm|<l_\pm^2$. Using also $R|Z_\pm|<1.18\,l_\pm^2$ and $1.18\cdot1.54<2$, obtain
$$
 \begin{split}
 R|n\cdot Z|
 &<(1-s)^4(1+2s)l_-^2 + s^4(1+2(1-s))l_+^2\\
 &\le (1-s)^2 l_-^2 + s^2 l_+^2\le l^2 .
 \end{split}
$$
The mixed derivative is vertical, giving the two strict principal curvature inequalities separately.

## The normal map on the whole collar

The projection and integrated-quadrant test of the unequal-speed result applies to $P_0$, whose direction lies on the required arc and whose speed ratios at each label differ from one by less than $2\cdot10^{-6}$. Its derivative of $y-x$ on the fundamental quadrant is greater than 1 by the endpoint bound $1.006$. Until the indicated cut its derivative of $y$ exceeds $.435$, and after the cut $y>.307$ with a margin of at least $.00003$ from the integrated bound $.30704$. The additional $H$ changes any such component of the derivative by at most $1.02\cdot10^{-6}$ and the ordinate by at most $\pi/2$ times that amount. The same estimates hold from the opposite end for $x$. Thus the projected graph and nested offset argument of the previous collar construction proves global normal injectivity at waist points through $[-R,R]$.

Use the formula at the end of that construction to extend the three jets, now with $L$ the ordinary straight interpolation of the **entire** endpoint surfaces throughout the gap. This gives one quartic in $C^2$ maps on each gap, since $W$, $L$ and $Z$ all have degree at most four and the transverse derivative of $L$ is already the prescribed one. The two strict curvature bounds, planar normal injectivity and the full metric inequality at waist points give the collar by the same compactness argument. The four gaps use the minimum common width. This width has no numerical lower bound here.

## Validation of the input estimates

[Source](https://github.com/Rogerhu12/math-research-public/blob/43c0d57c2fdb01ee01f14c864d85b8d8c894d879/topics/visible-flex-new-mechanism/scripts/r940_the_two_true_quartic_gap_angles_the_velocity_slope_and_transverse_second_trace_at_all_five_centers.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/43c0d57c2fdb01ee01f14c864d85b8d8c894d879/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49268874987](https://github.com/Rogerhu12/math-research-public/actions/runs/49268874987). The inputs and their checksums are those of the six full intervals. In addition to the [actual waist calculation](./R940-a-single-quartic-for-unequal-end-speeds-on-every-corrected-waist-and-the-same-metric.md) include the 56-span direction field multiplied by $[-1/2,1/2]$ for the tangents and their derivatives. For the estimate on $Z_i,l_i$, use the centers alone.

Write $C_0$ for the scaled base speed and $\alpha$ for the base normal angle, with the same coefficients as the waist calculation. The base transverse first derivative has length $L_0\sigma$ for the prescribed length $L_0$ and physical multiplier $\sigma$. Its horizontal transverse second derivative is
$$
  -\frac{L_0^2 C_0}{\alpha'}\left(\sum_k d_k\cos(4k\theta)\right)
              (\cos\alpha,\sin\alpha),
$$
where $d_k$ are the shared waist controls of the original base. This follows by twice differentiating the initial quintic at zero. No other base radial functions have a horizontal second derivative at that end. For each cubic correction use the first three radial coefficient rows $Y_0,Y_1,Y_2$ and first positive radial knots $h,k$. The increments to $Z_i$ in each horizontal component are the angular spline with coefficients $6(Y_0-Y_1)/(h(h+k))$, and those to $l_i$ have coefficients $3Y_2/(h+k)$ from the vertical rows. Indeed the first radial basis function on the first interval equals $(h-v)^3/(2h^2(h+k))$. The two outer rows coincide horizontally and are negatives vertically. Symmetry at zero gives the formulas. For the angular cubic with four local coefficients $x,y,z,d$ and fractional coordinate $p$ use
$$
 y+(z-y)p+\frac{(x-2y+z)(1-p)^3+(d-2z+y)p^3}6 .
$$

For a velocity $T=X+P$ with base $X$ and total increment $P$, the script forms the squared speed, its half derivative and the signed curvature numerator by expanding the products and using $X\cdot X'=0$, $|X|^2=C_0^2$ and $\det(X,X')=C_0^2\alpha'$. For the common speed derivative bound it takes the union of the three independent derivative ranges at the material angle and the negatives of all three at the reflected angle. This includes both moving intervals at the central position. All tests are by 184-bit Arb enclosure on the entire angular spans. Widths preventing a test, including nonfinite enclosures, require subdivision. Every final value must be finite.

The 5340 initial spans gave 5613 accepted leaves with maximum depth 6. Rounding the logged extrema outward gives
$$
 \begin{split}
   &1.00659<c_\nu<1.00801,\qquad |c_\nu'|<.06298,\qquad
       |c_\nu'-c_\mu'|<.00337,\\
   & R|\beta_i'|/c_i<.98879,\qquad R|Z_i|/l_i^2<1.02615,
       \qquad 2.19184<l_i<2.19922 .
 \end{split}
$$
The normalized dot products for the first two adjacent pairs exceed $.77860$ and $.70399$ respectively, with the others obtained by exchange. These are stronger than (1). The output archive 16742650099 has SHA-256 db996d548832033240fc66f2dbbc9a3d2c1b292585dace4e42f9b033525c18e1, with waist-signs.json SHA-256 bda8a422837f77b86fb1c92301ebd00be9fead9eb8364a538fb19d9f48959384.
