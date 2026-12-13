# R3196. Closing the inverse meridian in the all-direction price of the fifteen actual intervals

Take the saved R3144 arrays and their R3144 piecewise affine vector update in ambient coordinates. On each of the fifteen physical clock intervals the new position is the unscaled R3116 $P$ plus that interpolated vector. The old clock polynomial still has degree six and the new Gram still has degree twelve. R3148's compact support avoided the disk. Here its single radial grid is replaced by two common subdivisions, including the disk all the way to its center. The inverse collar and the pole modes enter the derivative **before** forming the Gram. There is no replacement of the physical disk position by a Taylor polynomial in the definition of the motion.

## A local polynomial with an explicit price for the nonlinear inverse

Use $X,a,k,\ell,E$ and $r(s)$ of R3140, so $r'(s)=a(1+k(s-X)e^{-(s-X)^2/\ell^2})$. Retain the full R3140 tensor and the five pole coordinates. Split the radius axis at every native knot, the three-layer cap knots, every image of a tensor radial knot, and the image of the cutoff face $s=E-.83(E-X)$. Compute these images with Arb enclosures. On a closed subinterval $[l,u]$ let $m=(l+u)/2$, $h=(u-l)/2$. The derivative columns for the price are
$$
 \partial_r,\quad \partial_q/c,\qquad c=m\ \text{if }l>0,\quad c=r\ \text{if }l=0.
$$
Use the same two columns for the old and new positions. The first strip uses the regular polar derivatives including their directional limits at the center. All other strips use only a constant invertible change of coordinates.

For any $r_0$ in the strip, expand in $z$ at $r=r_0+hz$. Let $y=s-X$, $e=\exp(-y^2/\ell^2)$ and $v=ye$. Coefficients with subscript $i$ are ordinary Taylor coefficients. Since $a(1+kv)y'=h$ and $e'=-2y'v/\ell^2$, the recursion for $i\ge1$ is
$$
 \begin{aligned}
 y_i&=\frac{(h/a){\bf1}_{i=1}-k\sum_{j=1}^{i-1} j y_jv_{i-j}}{i(1+kv_0)},\\
 e_i&=-\frac{2}{i\ell^2}\sum_{j=1}^i j y_j v_{i-j},\qquad
 v_i=\sum_{j=0}^i y_j e_{i-j}.
 \end{aligned}
$$
The denominator factor is between $.569$ and $1.431$ by R3140. Start the interval computation with the hull from $s(u)$ to $s(l)$ for $s(r_0)$. To enclose either end invert by monotone bisection. A residual bound $\delta$ in radius gives an inverse error at most $\delta/(.569|a|)$. Use this also in computing the final knot $E$ at zero. No real interval has been skipped by rounding the inverse images of the knots.

For a local radial spline factor $f$ use this arithmetic through order $d+2$, substituting $X+y$ into the polynomial for the active spline on this strip. The interval for $f_j$ then contains $h^j f^{(j)}(r_0)/j!$ throughout the strip. By Taylor expansion at $m$ there exists a polynomial through degree $d$ approximating $f'$ with error at most $(d+2)\sup|f_{d+2}|/h$. A polynomial for $f/m$ has error at most $\sup|f_{d+1}|/m$.

For the first strip use $f(0)=0$ in every active tensor row, since the three final controls vanish. The precise replacement for the last estimate is
$$
 \frac{f(r)}r=\int_0^1 f'(tr)\,dt,\qquad
 \left|\frac{h^{d+1}}{(d+1)!}\left(\frac{f(r)}r\right)^{(d+1)}\right|
 \le \frac{\sup|f_{d+2}|}h .
$$
The factor $d+2$ cancels against $\int_0^1t^{d+1}\,dt$. This uses no differentiability of the inverse map at a fictitious point of negative radius. The extra pole factors are $\chi(s) r^p$ with $p=0,1,1,2,2$. For $p=0$ the angular derivative vanishes, and for $p>0$ the corresponding angular radial factor on the first strip is exactly $\chi(s)r^{p-1}$.

For each row the angular cubics are nonnegative with sum one. The sum of their absolute derivatives is bounded by $6/(\pi/144)<276$, from the first differences of cubic controls. Each of the five trigonometric factors has absolute derivative at most two. The program checks all physical controls below $10^{-6}$ in magnitude, sums these remainder bounds with those factors, and raises the degree or subdivides until the total is below $10^{-18}$ per derivative entry. Convexity gives the same bound at every intervening physical time, with the same degree in radius.

## The whole tensor and the arithmetic

On each shoulder strip use the R3148 degrees. On the disk take $d$ at least the R2300 coframe truncation degree plus six to include the radial factor in the second column and the quintic affine cap functions. Form the Gram with reproduced radial degree $2d$. At the evaluating nodes compute the true inverse, spline derivatives and pole terms, using ordinary units throughout. The polar angular functions are harmonics of frequencies at most two. After radial truncation each component is a sum of harmonics through order 128 and a cubic polynomial on one angular span. The three angular cases of R3148 therefore apply unchanged. Use its discrete cosine projections, $W$ comparison, and second-derivative subdivision of the reconstructed signed matrices. This bound includes all time values and all real material directions.

The saved coefficients and dyadic scales enter as exact binary inputs. Use the R3148 directed conversion test. Evaluate the cap terms from the original endpoint positions, including the product rule in the affine correction. The pure cap dot products use blocks of eight with extended precision summation and total absolute load below $.05$ per Fourier row sum. Their error, including basis rounding, is below $4\cdot10^{-15}$. For an endpoint coframe Fourier error $e_*$ in row sum, use additionally
$$
 \max|\mathrm{aff}|\left(\max|p|+\max|p'|\max c\right)(e_*+32\cdot3\cdot10^{-15})
$$
for the affine contribution, where $p$ is the quintic radial mode and the computed endpoint Fourier row sums are below 32. Indeed the position multiplier recovers a nonzero harmonic by multiplying the second derivative column's Fourier coefficient by $c$ and dividing by its frequency. Only the first two Cartesian coordinates occur there and both have zero constant harmonic. This estimate charges propagation and the extra short operations before adding to the other corrections.

The added vector has tensor contraction load below $.0002$ and the five pole factors use degree at most two in sine and cosine with radial coefficients below 100. In addition to R3148's existing coframe charges allow $5\cdot10^{-17}$ per entry for their short products, both radial approximation errors and interpolation of the new derivative, plus $1.3\cdot10^{-16}$ times the moving tangent stack norm at the final addition. The radial estimates are existence bounds for polynomials of the reproduced degrees. They enter the nodal comparison with the projection norm and the unprojected comparison once. The verification evaluates the genuine maps at the nodes in both cases.

## Strict descent over a full band around the original extremum

Use the R3144 archive and chosen path exactly as specified there. In particular the dyadic geometry multipliers and the eighths at each knot multiply the **original** fourteen floating point coefficient arrays. Let $U$ be the resulting physical displacement. [Job 150992479093](https://github.com/Rogerhu12/math-research-public/actions/runs/49086323711/job/150992479093) completed the following nine entire shoulder strips before the separate disk test stopped at a polar evaluation. The output was saved in artifact 16665871251, with SHA-256 `82d744d3b66b6bfabb36b842cc9854515590770b02645a75c1b19a823458a0f4` for `true-fifteen-0-0-certified.json`. The subdivision has 800 shoulder strips in increasing radial order, numbered from zero. Every entry includes all 72 angular spans and all fifteen closed intervals. Prices are rounded up in ppb for $P+U$.

Strip | Price | Strip | Price | Strip | Price
---:|---:|---:|---:|---:|---:
0 | 1.389952 | 10 | 1.442711 | 266 | 1.443104
8 | 1.125656 | 11 | 1.442132 | 533 | 1.308029
9 | 1.439554 | 12 | 1.440690 | 799 | .530121

Let $K$ be the **closed** union of strips 8 through 12 over these times and all longitudes, including reflections. Its radial extent is from $.019085798265974376$ to $.026953046043957513$ with the binary64 endpoints. The R2300 lower witness at knot 19 belongs to $K$, giving $E_K(P)>1.49281027626$. The whole new price on $K$ is below $1.442711$. The difference of actual suprema is therefore greater than $.050099$ ppb.

For $0<s\le1$ the same upper estimate yields
$$
 E_K(P+sU)<E_K(P)-.04984s .
$$
Indeed the negative signed direction only loses the variance term $s(1-s)D\|dU\|_{g_*}^2$ with $D=10^9$. R3144 bounds its coefficient by $.00025$ ppb. The positive direction needs no charge. On the union of **all nine** strips, which also contains $K$, the same proof gives $.04945s$ in place of $.04984s$. Both conclusions are strict decreases of the actual regional maxima.

For $P_0$ of R3116 the original witness is unchanged. Replacing $P$ by $P_0$ in the complete price of $P+U$ on these regions costs less than $.000166$ ppb by R3104. Apply the same argument to obtain $.04968s$ on $K$ and $.04929s$ on the nine strips. The geometry test for $P_0$ uses the same caps $3.02423$ and $3.022825$ and the R3128 vector Hessian bound $3.2$, so the whole R3144 tube and endpoint witnesses persist. These comparisons do not bound the remaining active strips at this accuracy.

## Coverage of the physical polar limits and both sides of the seam

[Job 151003772301](https://github.com/Rogerhu12/math-research-public/actions/runs/49089887130/job/151003772301) reconstructs the same fourteen vectors at the same multipliers. It uses the inverse-series test on all 497 disk strips and takes seven complete strips through the Gram comparison. At $r=0$ evaluate $s=E$ directly and use the limiting radial factors for the pole supplements. For interval jets the powers at zero can be evaluated by multiplication, including the products defining the quintic cutoff. This avoids an indeterminate power evaluation at the polar endpoint in the first run.

Disk strip | Reproduced radial Gram degree | Bound in ppb
---:|---:|---:
0 | 32 | .036221
1 | 26 | .333277
165 | 32 | .128537
248 | 36 | .226571
494 | 48 | .891027
495 | 48 | .799429
496 | 48 | .675155

Every bound includes all fifteen closed clock intervals, every longitude and every tangent direction. In particular the estimate at the center does not rely on a punctured-disk test. The outermost disk strip meets shoulder strip 799 on the material seam. The seven disk strips and nine shoulder strips together satisfy the same strict descent estimates as the nine shoulder strips alone, since the maximum of the new upper bounds on this union is still $1.443104$ ppb and the old lower witness still belongs to it. Neither this union nor the inverse-series test alone covers the Gram error on the intervening strips.

Artifact 16668603825 contains `true-fifteen-1-0-certified.json` with SHA-256 `9cb24baf5304359e5b79a82ab906bb400251dbbc182fec0a037dad65c0013184`.
