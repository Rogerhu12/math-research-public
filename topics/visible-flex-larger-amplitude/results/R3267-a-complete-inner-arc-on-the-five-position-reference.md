# R3267. A whole inner arc below .01 ppb on the five-position reference

**Proved.** With the single initial metric $g_S$ of R3127 there is a continuous arc in spatial $C^2$ from the R3163 central position to its right pressure, over the entire closed interval from the stored $31/48$ to the stored $.650625$. Every position is an embedding of the entire material sphere with reach above $.3307$. The absolute relative squared-length error on all materials and all directions, in ppb, is below

Chart | Metric cells | All-time bound
---|---:|---:
Shoulder | 1550 | .009999
Disk | 1016 | .007954

The true maximum is greater than $1/132$ ppb by R3163 at the right end. The clock is the original one, using binary64 dyadic endpoints. This establishes a closed subinterval of the five-position motion at the requested tolerance. It leaves the adjoining arcs and the full-time refinement open.

**One polynomial on the inner right arc.** Keep the R3127 sphere and endpoints and the full [R3219](../notes/2026-12-13-inner-right-schur-cubics.md) degree-six seed including its true R2151 background. At the seven R3219 nodes let $Z_1,\ldots,Z_{28}$ be the two position and two velocity fields per node from that result. Their exact order is by stage, then node, then position before velocity. In normalized time $u$ add
$$
 4u(1-u)\sum_{j=1}^{28}\sum_{k=0}^{12} C_{jk}T_k(2u-1)Z_j
$$
to the Cartesian positions, with $C$ the saved binary64 matrix named C in archive 16664964175. Thus both ends are untouched and all terms added to R2151 have degree at most fourteen. Only the fields and the matrix are exported from the numerical optimization. The seed uses the exact R3219 nodes and all endpoint maps are those of R3163.

To fit $C$, first project the R3219 first cubic correction by unweighted least squares on the 145 cosine abscissae. This gives $C_0$. At the 31 internal abscissae of order 32 take both signed extreme eigenvalues of the actual Gram increment in the initial orthonormal frame, in ppb, plus $.00065\cdot 4u(1-u)$. Minimize their maximum by successive linear programs on the tangent eigenvectors. At each step add the worst 24 sites at each time to the retained constraints, keeping up to 1200 sites of least slack between steps. Use a box in the basis obtained by whitening the 28 directions against the Gram differential as in the linked source. Reevaluate the actual signed extrema at each trial step. The saved matrix attained a penalized training value below $.008036$.

Use R3219's training grid and two checks with five radii per fine cell, its two knot sets and 331 angles plus endpoints. The checks use shifts $.219,.797$, order 48 in time, the seven first-kind nodes, $(i+\mathrm{shift})/17$ for $0\le i<17$ and the three extra times in the source. The sampled maxima rounded up are

Shift | R3219 first cubic | $C_0$ | $C$
---|---:|---:|---:
$.219$ | .008959 | .008995 | .009006
$.797$ | .009373 | .009399 | .008661

[Fit](https://github.com/Rogerhu12/math-research-public/actions/runs/49079509636), [source](https://github.com/Rogerhu12/math-research-public/commit/528f7f84dd8d2d6a291c030984a3494e9a29f4a2). The position and velocity fields are from R3219 artifact 16661567387. SHA-256 of the fitted state and its final held report

    62c93744cb0fa10d98e56df4d5227528e794bac700c483204adf97592d7f8301
    68dfaa4a7dce89a0785b7c8dcd54d9cc9b1556a55669e503e4cb78e1ca193592

**Uniform geometry on the arc.** Apply the R3179 jet test to this position, using its 320-interval background transform and the exact degree-14 transform for all additions. In each addition column first combine layers with ball arithmetic. Before rounding to binary64 the coefficient arrays in local powers through degree five and longitude have been differentiated twice with the R2778 cancellations. The clock transform has total absolute mass below 37. On each cell the sum over columns of absolute clock mass times the absolute sum of all jet coefficients of the column is below 1.19. Thus this contraction, with at most 35 entries, costs below $1.19(3\cdot35+10)2^{-53}+10^{-24}$ per jet component. All comparisons here include slack for rounding the positive sums.

The remaining contractions use at most 33 radial powers, 121 time modes and 184 longitude slots. Even with this last length the three contractions in R3179 cost below $8\cdot10^{-12},6\cdot10^{-11}$ in tangent and Hessian components by the mass caps 40 and 300. The arithmetic deduction $6\cdot10^{-6}$ therefore suffices as in R3179. No new rational perturbation is needed. The results below use $k=3.02378$ for the absolute curvature test. The last three columns are upper bounds for the increment from R2151 alone.

Chart | Cells | Stretch | Final signed margin | Position | Tangent | Hessian
---|---:|---:|---:|---:|---:|---:
Shoulder | 1506 | .21659 | .000563 | .000399 | .001269 | .06387
Disk | 986 | .81766 | .3866 | .000339 | .002633 | .51692

Undoing the R3179 disk scaling costs at most $17/16$ on tangents. Thus the sine of the normal change stays below $.0056$ along the straight join with R2151, using R2159's $.22777,.86250$. As $.11476-.000399-(1.987947+2\cdot.3308)\,.0057>0$, R2694 gives embeddings and reach at least $1/3.02378$ throughout the arc.

**Metric and clock.** In the initial frame repeat the R3163 signed tests with $g_B$ as comparison metric. The passing multipliers in the two signs are $2500000,3000000$ on 1164 shoulder cells and $8000000,8000000$ on 764 disk cells. Thus $|g_S/g_B-1|<4\cdot10^{-7}$ on every nonzero direction. In particular the R2618 tangent approximation of degree 16 on $[31/48,2/3]$, restricting it to this shorter arc, costs at most $1.002\cdot10^{-14}$ on $g_S$-unit vectors. The squared lengths after this substitution have time degree at most 32. Use 168 cosine intervals in the affine time variable.

At every test time form the full $A=W^T G_0W$ and $B=W^T(G_t-G_0)W$ as in R3179. Use the two spectral approximations of R3203 with local degrees 24 and 35, as the combined entry masses at all clocks including zero are below $.03$. Their entry tails are below $2.5\cdot10^{-19},2.5\cdot10^{-18}$. With nonspectral Frobenius bounds $8,26$ and $W$ bounds $4.9,2$ in chart order, these cost below $10^{-15}$ on either transformed matrix. Multiply the approximations by $q=(r/r_{\min})^2$ on positive disk cells and by one elsewhere, obtaining $\hat A,\hat B$. The clearing factor lies in $[1,\rho]$ with $\rho=1.266$ or 1. The degrees in the radial cosine angle and longitude are at most $37,398$. Use 112 cosine intervals per radial cell and 480 intervals per quadrant. Thus $\|\hat A/q-I\|\le k$, using $k=1.46\rho$ times the measured maximum of $\|A-I\|$ increased inside this product by $2\cdot10^{-7}$. Here $1.46$ bounds the ordinary secant product and all $k<.12$.

Apply $H=I-.31\Delta^2$ of R3138 on both axes to the measured $qA,qB$ with the actual reflections. Let $m$ be the maximum relative spectral cost of the second filtered matrix against the first on a clock and cell, increased by $10^{-21}$. The filtered first matrix differs from identity by less than $.75$. For its entries $(a,b,c)$ take the orthonormal axes $e_1/\sqrt a$ and $(e_2-(b/a)e_1)/\sqrt{c-b^2/a}$. Both pivots exceed $.2499$ and $|b/a|<3.01$.

For $d_1=37,d_2=398$ and $h_1=\pi/112,h_2=\pi/960$ put $e_i=(35/32768)(d_i h_i)^8$. The tensor interpolation error is at most $\eta=e_1+e_2+e_1e_2<.011$ times the norm, by R3275's product identity. The tensor interpolant of the measured $q(\pm B-m A)$ is nonpositive up to short arithmetic by R3138. At the nodes the cost of using the approximate and measured expressions interchangeably is at most $\rho d$, with $d$ below. Apply the original Lagrange weights to these errors. The one-axis negative mass for $z=s(1-s)$ is $z(6+z)(12+z)/80+z(2+z)(6+z)/720$ so the tensor Lebesgue factor is below 2.22.

Write $M$ for the maximum relative cost of $\hat B$ against $\hat A$. Interpolation of $\pm\hat B-m\hat A$ costs at most
$$
 \rho\big(\eta((1+k)M+km)+10^{-9}m\big).
$$
Indeed $\|\hat B\|\le\rho(1+k)M$, $\|\hat A-qI\|\le\rho k$, and $q$ alone has degree at most two on the first axis and zero on the second. Using $\hat A\ge(1-k)I$ gives
$$
 M\le\frac{m[1-k+\rho(.011 k+10^{-9})]+2.22\rho d}{1-k-.011\rho(1+k)} .
$$
Take the largest right side at the 169 times. Restoring the spatial tails costs below $2.5\cdot10^{-15}$ on each direction. Use $\sec(16\pi/168)<1.049$ on the time polynomial with a charge below $2.05\cdot10^{-14}$ for each background substitution. Indeed the spatial result bounds the derivative lengths at nodes and then the same time estimate bounds them everywhere by $1.000001$. This gives the full upper price $1.049(M+2.3\cdot10^{-14})+2.05\cdot10^{-14}$ using the upper bound for $M$.

One may instead apply $I-\Delta_t^2/6$ to the measured relative matrices in the same axes, using even cosine reflection. With $m_H$ the new maximum and $m_0$ the old maximum in the cell, substitute $\max(m_0,(m_0+3m_H)/4)$ for $m$ in the spatial estimate and $2.776$ for $2.22$. This bounds the maximum $M_3$ after four-point cubic interpolation of the approximate ratios on each material direction. The filtered time weight is $3s(1-s)\le3/4$ by R3227, the Lebesgue factor $5/4$, and the denominator is independent of time. The degree-32 surrogate differs from its own cubic interpolant by at most $(3/128)(32\pi/168)^4<.0031$ times its supremum norm. This gives a second full upper price
$$
 (M_3+(5/4)2.3\cdot10^{-14})/(1-.0031)+2.05\cdot10^{-14}.
$$
Use the smaller bound per cell.

**Grid arithmetic.** Write $u=2^{-53}$. For a binary64 row $a$ and column $b$ of length $p\le256$ let $M_a,M_b$ be the next powers of two strictly above their largest absolute entries or $2^{-150}$, whichever is larger. Round to multiples of $2^{-22}M_a,2^{-22}M_b$ by nearest rounding to obtain $h,k$. Both differences are exact by Sterbenz, including the case of rounding to zero. The sum $hk$ is exact in any ordinary reduction since the integer partial sums have absolute value at most $p2^{44}\le2^{52}$. Evaluate
$$
 C=\mathrm{fl}\big(hk+\mathrm{fl}((a-h)b+h(b-k))\big).
$$
The two residual contractions use ordinary binary64. With magnitudes below $2^{64}$ this gives
$$
 |C-ab|\le u|ab|+B_puM_a M_b+10^{-280},
 \qquad B_p=(3p^2+2p+1)2^{-22}.
$$
Indeed the residuals have combined absolute product sum at most $p2^{-22}M_aM_b$. Apply $3pu$ to this sum, then pay for both additions.

In three successive time, radial and angular contractions of lengths $p,j,l$, assume every control has entry mass at most $D$ in mode and radial power, with absolute sum of time weights at most $L$. The raw entry error is bounded by
$$
 (7.41+4pB_p+4B_j+4B_l)uLD+10^{-25}
$$
for the sizes here. The first-stage sum of coefficient maxima over spatial labels is at most $pD$. In subsequent stages the sum of row maxima is at most the preceding total mass, and radial and angular weights are bounded by one. Include four exports from 640-bit balls at relative error $1.1u$ plus $2^{-142}$ and three final roundings. The floor cases fit the absolute allowance. Pay another $1.01uLD$ for contributions added before the last contraction. Keep exactly the prescribed parity in longitude.

Now let $D,s$ be the native and single spectral entry masses, $b_j$ the sum of separately exported layer masses in added column $j$, $L$ the matrix of added weights, $z=\max_i\sum_j|L_{ij}|b_j$, $y=\max_{ij}|L_{ij}|\sum_j b_j$. A common raw tangent entry error bound is
$$
 f=(8.6D+13.5\cdot21s+9.5z+.006y)u.
$$
The first two terms use lengths $(27,6,29),(114,120,29)$ and clock masses 1 and 21. For the added fields take $(36,6,92)$ as length bounds. The first absolute-product term can use $4B_{36}y<.004y$ by summing coefficient maxima. The other bounds use $z$. Layer additions in at least 64 significant bits followed by a binary64 export cost at most $1.02uz$ after the individual exports. The weight cap $10^7$ and the slack in the multipliers cover the small absolute terms and positive sums.

At the measured $W$ with coefficient norm bound $c$ the transformed tangent error is at most $2.45cf+4\cdot10^{-16}$. This covers applying $W$ in at least 64 significant bits with raw Frobenius norms below 30. The measured Gram tests bound the transformed operator norms by $1.1$. Thus for both Grams together allow $4.5(2.45cf+4\cdot10^{-16})$ including short dot products. The measured $W$ differs from its exact nine-term prescription by less than $2\cdot10^{-14}$ as in R3111. Its inverse norm is below 34 by the measured initial Gram and raw tangent bound. Passing to the exact $W$ therefore gives a common congruence within $7\cdot10^{-13}$ of identity. On the measured difference below $10^{-8}$ this costs below $2\cdot10^{-20}$.

Use $d=4.5(2.45cf+4\cdot10^{-16})+3\cdot10^{-15}$. The extra term includes spatial tails at nodes, the initial Gram error in the signed test multiplied by $m$, both filters and the relative arithmetic. Indeed the initial error before filtering is below $10^{-10}$ and the filter norm below 5.02. Even at $m=10^{-6}$ the product fits $6.4\cdot10^{-16}$. For the filters the signed arrays have entry size below $3\cdot10^{-6}$. With the pivot bounds above the short operations in the change of axes cost below $10^{-15}$ in the signed test by $10^5u$ times that entry size. All stated final prices have further outward slack.

**Three shoulder cells.** The logged comparison prints all final cell bounds above $9.99\cdot10^{-12}$, as well as regular progress reports. Only cells 0, 3 and 4 (zero based) require the following sharpening. Their unsharpened maximum is below $1.005219\cdot10^{-11}$.

Their radial half width in the global coordinate is below $.000788$. In R3203 take local ellipse parameter 100 and global parameter 1.34, since $2+.000788(100+.01-2)<1.34+1/1.34$. Use degrees 19 and 26 for the mixed and quadratic spectral tests. The two entry tails are now below $10^{-24}$ by
$$
 \frac{.06(1.34)^{120}}{.99\cdot100^{20}},
 \qquad
 \frac{.0054(1.34)^{240}}{.99\cdot100^{27}}.
$$
Thus take $d_1=26$, $d_2=398$ and $\eta<.00905$ on these cells.

The measured initial defect is below $.004291$ in all three, and the measured difference norm below $8.72\cdot10^{-12}$. In particular both transformed operator norms at the nodes are below $1.0022$. Use $4.012$ instead of $4.5$ in $d$, since $4(1.0022)<4.009$ and the short dot products use at least 64 significant bits. The spare $.003$ times the tangent allowance (at least $2\cdot10^{-14}$ here) more than covers those products. Use $10^{-16}$ instead of $3\cdot10^{-15}$ for the remaining error. Indeed the new transformed tails are below $10^{-20}$, the common congruence error is below $2\cdot10^{-20}$, and $m,m_H<10^{-10}$, so even the filtered initial error times the price is below $6\cdot10^{-20}$. The signed arrays in the short operations have size below $10^{-8}$, so the preceding $10^5u$ bound suffices.

By the ARC_CELL records, in ordinary units multiplied by $10^{12}$ the three cells satisfy
$$
 m_0<9.570702,\qquad m_H<9.581672,\qquad
 d_{\rm old}<.100651.
$$
In the same units the new reserve is below $4.012(.100651-.003)/4.5+.0001<.08717$ and the weighted time maximum below $9.57893$. With $k<.00627$ the upper bound in these units is
$$
 \frac{1}{.9969}\left(
 \frac{9.57893(1-.00627+.00905\cdot.00627+10^{-9})+2.776\cdot.08717}
 {1-.00627-.00905(1+.00627)}
 +1.25\cdot.023\right)+.0205<9.998 .
$$

[Initial comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/49061655235), [source](https://github.com/Rogerhu12/math-research-public/commit/7cc080c74ccdf162a881dfdef0a104d2b2546d07), [full metric](https://github.com/Rogerhu12/math-research-public/actions/runs/49088301326), [source](https://github.com/Rogerhu12/math-research-public/commit/9a4b9a60ece7d2a5f08b7522a925df651749ab69), [full geometry](https://github.com/Rogerhu12/math-research-public/actions/runs/49088332365), [source](https://github.com/Rogerhu12/math-research-public/commit/b3cab871da85bebb8d81ecdd514ab035ca5f2b86). Report SHA-256 in this order, shoulder before disk

    51adafb98bff076ee08b4c0b440ab64b478428079729e738d93ad8e8822a04a5
    cdb61ff1f31df733cd8b583b87034f5f69527d40eb0a3a9e5dac3ed8dfb539f7
    8606f3e073aba4b01c5c5b4a0060cdc33ebf97eb639f9e1354cf0a930b7da23f
    0e5b9bbb86a910523ff8bef348cde10875805578eaf91b1d2db0ccbb3c94717e
    78fc0aa73c91fa237363cf1ea0d8ec74b95ee6c755d9334d551b8d9ca206b970
    be63877c6022b105ebc057bcc8eb691145bc42b0711c9b664d4d768946d0ade2
