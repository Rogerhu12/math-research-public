# A continuum of rolling torus movies with a common material metric and different unmarked images

Take the seven-load torus and the spatial matrix transfer of its harmonic-chart sibling. These are actual integer periodic quintic nets on the same 435 slabs. They have the same endpoints, the same physical material clock, the same early positive scale and the same fixed reference tensor. Only 17 slabs differ. At knot 9 the signed-volume residues of the first and second movies are 57006 and 63185 modulo 65521, whose squares differ. The seven-load torus has a complete rolling radius $r$ equal to one tenth of its proved initial diameter cap, and full relative metric error $U<0.430271$.

Write $X_t$ for this torus, $X_t+V_t$ for the transferred one, and $h(t)$ for the linear interpolant of the indicator of genuinely changed **knots**. The early positive scale is included in both $X$ and $V$. Thus $h=0$ at the two endpoints. A common time factor will apply to every member of the new family.

## The geometric estimate

Suppose the bounds on a changed slab are
$$
 |V|\le vh,\qquad \|dV\|_{G_X}\le ah,\qquad \|\nabla^2_{G_X}V\|_{G_X}\le bh .
$$
If the material straight-coordinate lower singular value of $dX$ is $m$, ordinary coordinate derivative bounds $D_1h,D_2h$ for $V$ and $M$ for the Hessian of $X$ suffice with $a=D_1/m$ and $b=(D_2+D_1 M/m)/m^2$. Indeed the norm of the tangential Christoffel term on two Euclidean unit vectors in the parameter domain is at most $M/m$. On the unchanged slabs $V$ vanishes. In the calculation the initial tangent floor of the original certified world, its upper relative bound $1+2743/8192$, and the new whole-domain lower bound $1-U$ give a common positive $m$. Periodic cardinal derivative identities express the ordinary derivatives as convex combinations of the first and second integer control differences. Combining the knot estimates linearly bounds every intervening time.

For the old chord of length $c<2r$, the intrinsic length of its shortest joining curve satisfies $L\le2r\arcsin(c/(2r))<2c$. Parametrize that geodesic by arc length. Its ambient curvature is at most $1/r$. Write $d$ for the chord and $P d$ for its orthogonal projection onto the initial tangent plane. Taylor's estimate on the geodesic gives
$$
 \big|\Delta V-dV(Pd)\big|\le (b+a/r)h L^2/2.
$$
Here $Pd$ is identified with its unique old tangent vector. The new unit normal annihilates $Pd+\lambda dV(Pd)$. The original remainder is at most $c^2/(2r)$ by the two rolling balls. The new chord has length at least $(1-2\lambda a h)c$. For $c\ge2r$ the new chord has length at least $2r-2\lambda vh$. These two bounds prove injectivity and give the rolling radius of $X+\lambda V$ at least
$$
 r\min\left(\frac{(1-2\lambda a h)^2}{1+4\lambda(rb+a)h},\ 1-\frac{\lambda vh}{r}\right).
$$

Choose $0<\delta$ with $2\delta a<1$ and $\delta v<r$. Let
$$
 q=\max\left(\frac{1+4\delta(rb+a)}{(1-2\delta a)^2},\frac1{1-\delta v/r}\right)-1 .
$$
Both reciprocals of the two radius factors are convex increasing functions of $h\in[0,1]$ for fixed $\lambda\ge0$. The secant bound gives the **same** compensating scale $1+qh(t)$ for every $\lambda\in[0,\delta]$. Consequently the physical movies
$$
 Y_{t,\lambda}=(1+qh(t))(X_t+\lambda V_t)
$$
all have reach at least $r$, and all have the two original endpoints and their verified marked and unmarked motions. Their relative metric error on the frozen reference is at most
$$
 \max\{1-(1-U)(1-\delta a)^2,\ (1+U)(1+q)^2(1+\delta a)^2-1\}.
$$

## Distinguishing the physical images

At knot 9, let $P(\lambda)$ be the signed enclosed volume before the common compensation. The divergence formula makes $P$ a polynomial of degree at most three. The two squared residues prove that it is nonconstant and has a nonzero constant term, since the parent is embedded. Exact signed volumes at $0,1/3,2/3,1$ determine all four coefficients. If $c_m$ is the first nonzero coefficient of positive order, reducing $\delta$ until
$$
 \sum_{i>m}i|c_i|\delta^{i-m}<m|c_m|,\qquad
 \sum_{i>0}|c_i|\delta^i<|c_0|
$$
makes $|P|$ strictly monotone throughout the interval. All members have different absolute volumes at the same knot, including after their common compensation. Hence no pair of these images can be matched by any rigid motion and registration. The interval and its quantitative endpoint separation can be computed directly from the two saved control arrays. The proofs of the input tube and frozen tensor window are in [the two rolling-torus comparison](R940-critical-chords-and-time-dependent-physical-scales-of-two-genuinely-rolling-quintic-tori.md#exact-enclosed-volumes-separate-the-chart-loaded-and-period-loaded-surfaces-by-a-definite-distance).

## Two retained physical endpoint deformations

The independent second-jet repair on the three-world projection, which is a different input, is now fully bound to its original sampling and endpoint test. Its proper initial scale was $16757923/16777216$. Its proved initial diameter cap was $51728501/20000000=2.58642505$. Its two directed marked motions exceed 0.30891606984 and 0.57727621838 times the initial diameter, and its unmarked separation exceeds 0.19221185447 in the stored world coordinates. The comparison on the same finite sites and times changes the parent error 0.3293527967536989 to 0.3186899676004402. All 22 changed slabs passed focal and ordinary two-point tests, and 413 slabs inherit the previous result.

On the coupled inverse-ellipsoid surface the previously saved rational matrices reconstruct choice 3 exactly. The calculation rechecked the initial rolling allowance when released, the full matrix-law inequalities, both marked endpoint bounds and positive unmarked separation. Its common scale is $268358539/268435456$, its certified diameter cap is approximately 2.57789129646, and its rolling radius is at least a tenth of that cap. The directed marked bounds exceed 0.31063542115 and 0.41272106398 times that cap. The fine sampled error is 0.32914483161664243. The minimum sampled error of the donor after optimizing an arbitrary constant spatial scale is 0.3326609988174448. This recovery retains the rational matrices and re-evaluates the two bodies. A continuous-material spectrum bound for that comparison remains open. Run 49034420863, job 150825765085, artifact 16643623454 has SHA-256 `25be15a0afba10c97c7a1981001c6493e500b320f453c8f787c76b262ac41bda`.

## Comparing the harmonic squared-clock movie with its entire constant-scale parent family

The actual retained harmonic torus uses a physical scale with three factors on each registered interval. Its squared value is the common positive constant times a positive linear interpolation of squared knot scales times the square of the known late linear dilation. The product is cubic. Two directed rational material rays impose error greater than 0.32461546655 on the original movie under *every* constant scale, and greater than 0.32200795521 even when the original scale may vary freely with time. On the newly chosen physical law a directed ray gives error greater than 0.32357067940. Its finer sampled estimate of 0.32310864661 missed this ray.

The continuous interval calculation made 823,100,595 visits. The 663/2048 window has 414 remaining boxes. The 2659/8192 window has 402, and 345/1024 has 330. The four terminal counts were 411,643,162, 12, 72 and 330. None of these counts by itself closes a global error window. The reference, geometry and true 435-edge clock are the ones in run 49030107666, job 150811826684, artifact 16644201929 with SHA-256 `fe7f0ac88a94ba775206e36924f441a9403091d27a28425c546f8381a765bd0b`. On the original remaining intervals, the spatial derivative of the moving metric is multiplied by the true cubic. The time derivative also includes the product of the unscaled metric by the derivative of that cubic. Both polynomials have rational Bernstein controls on the physical edge, including the short late ramp.

## A second pair of whole-domain certified movies differs throughout the complete first interval

The integer-shift torus and choice 9 of the matrix-chord torus have identical Cartesian controls at knots 1 through 435 and different controls at knot 0. Their clocks and their frozen material tensors are identical. On the changed interval the directed interval test started from all 9,797 original material cells and returned 612,649 visits, 311,223 positive leaves and zero unresolved boxes at 171/512. The other 434 intervals already met that tolerance. The original strict material-point violation of 165/512 lies on unchanged interval 6. Thus the **new** matrix-chord movie as well as its parent satisfies $165/512<E\le171/512$ on the same fixed tensor over all 435 intervals.

Let $t\in[0,1]$ denote the first interval in knot units. The signed volume difference between these two actual linearly interpolated quintic surfaces is cubic and vanishes at $t=1$. Exact Chinese-remainder integration at $t=0,1/4,1/2$ gives $(1-t)q(t)$, where the rational quadratic $q$ has minimum greater than 0.01109986711251 and maximum less than 0.01119685256665 on $[0,1]$. Both embedded tori have the same orientation sign at the shared knot, hence $|\operatorname{Vol}|$ differs by $(1-t)q(t)$ throughout $0\le t<1$. The directly proved lower bounds on the infimum of their Hausdorff distances over all rigid motions exceed 0.00025304997, 0.00018976517 and 0.00012649690 at the three sampled knots of this interval, respectively.

There is also a bound at **every** time on this first interval. Put $D_*=2.586816506157$, $r=D_*/10$, $e=171/512$. The new initial surface has all three coordinate widths at most $D_*$. Its two-sided tube gives $A_0\le(D_*+2r)^3/(2r)$. The now proved whole-domain tensor bound gives $A_t\le A_0(1+e)/(1-e)<115.801$. If the rigid-image distance is $h<r$, its volume gap is at most $115.801h(1+h/r)$. Since
$$
 115.801\,(0.0000958)(1+0.0000958/r)<0.01109785<\min q,
$$
one obtains **$h>0.0000958(1-t)$ for every $0\le t<1$**. The case $h\ge r$ meets the same lower bound. At $t=1$ the two arrays coincide. The two movies are compared at common material times, with each allowed any rigid pose and any registration.

Run 49035798340, job 150830222120, artifact 16644929421 with SHA-256 `392fb74f61cde43b644742a014970f2a5e9b188fdc2795f23870c1b59beb6617` records the rational volume coefficients, the area and Hausdorff enclosures, and the new complete first-interval spectral certificate.

## A whole simplex of initial Cartesian surfaces

The two preceding movies end their first time interval at exactly the same physical quintic surface. Call the endpoint frames $A$, $B$ and $C$ at each material point, where $A,B$ come from the two initial surfaces and $C$ from their common knot 1. Interpolating the initial net at fraction $s$ and following the ordinary first edge at time $t$ gives the tangent frame
$$
 (1-t)(1-s)A+(1-t)sB+tC .
$$
The coefficients cover the entire closed probability triangle as $s,t$ vary from zero to one. This gives a two-parameter material metric test with no time discretization. For the upper window, convexity of the squared norm reduces the check to the three vertices. For the lower window, form the three diagonal Gram tensors and three mixed tensors $\operatorname{sym}(A_i A_j^T)$. If each exceeds the lower target in matrix order, their quadratic Bernstein convex combination proves the lower window everywhere on the triangle. The same test applies after subdividing the triangle by its three midpoints. Each interval calculation uses a common invertible material frame and the true exponential of the fixed cardinal log metric. The endpoint caps give the same diameter cap for every intermediate initial shape by convexity of chord length.

This test also permits three distinct physical movies with initial mixing fractions $1/4,1/2,3/4$ to be evaluated separately. The other 434 time intervals coincide as material surfaces. For a full physical result at any fraction, its own initial weights, full first-slab focal and ordinary two-point conditions still have to pass. Exact signed volume on each initial shape provides an independent way to distinguish their images.


### Exact volume change over the first material-time triangle

Write the first two initial maps as $A,B$ and their common next knot as $C$. At first-edge time $t$, an initial mixture $s$ gives the map $(1-x-y)A+xB+yC$ with $x=(1-t)s$ and $y=t$. Its signed parametrized volume $P(x,y)$ is a cubic by the alternating integral for volume. Ten values on the barycentric lattice of denominator three determine all coefficients over the rationals.

Each intermediate net admits a direct bound before testing its embedding. Translate each coordinate by the minimum of its controls, let $w_i$ be its control width, and write $n_1,n_2$ for the two grid sizes. The three coordinate bounds are $w_i$, and the two directional derivative bounds are $n_1w_i,n_2w_i$. Expanding the determinant under the integral gives $|P|\le 2n_1n_2 w_1w_2w_3$. This also supplies a finite stopping modulus for exact Chinese remainder reconstruction, followed by an independent prime check.

The scaled derivative $\partial_s P/(1-t)=P_x$ is quadratic. Its full range on the closed triangle follows from the three vertices, any stationary points on the three edges, and an interior stationary point when the Hessian is invertible. With singular Hessian an interior extremum also reaches the boundary along a null direction. If the resulting range has one strict sign, put $m=\min |P_x|$. Any two fractions with complete embedded first edges then have absolute enclosed volumes differing by at least $m(1-t)|s-s'|$ at each $t<1$. Their common nonzero endpoint volume fixes the sign on each entire edge. The previously proved thick-surface volume inequality turns this into an unmarked Hausdorff gap whenever their radii and areas are bounded. The numerical value of $m$ requires the actual ten volume evaluations.


### A directed tube test for the full interval of initial shapes

For a closed interval of initial fractions $[a,b]$, form the two actual initial Bernstein nets $L,H$ at its ends and retain the common following knot $C$. For the focal inequalities, take the componentwise interval hull of the degree-elevated first and second derivative control coefficients of $L$ and $H$ after differencing. For the two-point test take the interval hull of each position control in $L,H$. In both tests the other end of the physical time slab is exactly $C$. Convexity includes every material pair at every common fraction and time, even when the enclosing boxes admit additional independent variations. Split the fraction interval at its rational midpoint if any of the existing focal or normal-foot tests remain unresolved. The accepted and unresolved intervals are checked to form a closed partition with adjacent endpoints.

The required diameter cap on each interval is the larger endpoint value of the linear interpolation of the two known caps. This follows from convexity of every initial material chord norm. The following 434 physical slabs coincide for all fractions and are already certified at the larger parent cap. For each signed set of endpoint marks, the square root of the weighted variance of the initial displacement is a Lipschitz constant for the minimized root-mean-square rigid discrepancy in the fraction. It can be evaluated with the exact integer mark weights and rational cardinal values. Evaluation at a rational grid therefore yields a signed lower bound for the entire interval. The terminal diameter witness uses the same final image and the larger initial cap throughout.

If the metric, tube and marks all pass on the full interval, the cubic derivative above gives a uniform distance between its members. Take the smaller certified radius $r$, larger initial cap $D$ and full metric error $e$. Every initial tube of radius $r$ has volume $2rA_0$ and lies in a cube of side $D+2r$. Consequently the area bound $A=(D+2r)^3(1+e)/(2r(1-e))$ holds throughout the first edge. For every $c<r$ satisfying $A c(1+c/r)<m$, the Hausdorff distance after any rigid motion exceeds $c(1-t)|s-s'|$ for distinct certified fractions and $t<1$. This statement also applies to individually certified fractions if the full family test has unresolved regions.


### Independent shape choices over a positive time interval of two actual torus motions

For the two period and matrix-transfer motions with identical marked endpoints, the new family also admits independent choices of its shape parameter at different times. The periodic spline at knot 9 has a nonconstant signed volume polynomial $P(\lambda)$, certified by its two different endpoint residues. If its first nonzero nonconstant coefficient is $c_j$, then after reducing $\delta>0$ as needed, throughout $[\delta/2,\delta]$ the derivative has fixed sign and absolute value at least
\[
m=(\delta/2)^{j-1}\left(j|c_j|-\sum_{i>j}i|c_i|\delta^{i-j}\right)>0.
\]
The same choice can put the full metric error below $431/1000$, since the limiting period motion has certified error below $0.430271$, and the common compensating dilation tends to one with $\delta$.

Use the original linear blend coordinate $\tau$ on the physical edge from knot 9 to knot 10. For the unscaled map $Z=X+\lambda V$, periodic integration by parts gives
\[
\partial_\tau\partial_\lambda\operatorname{Vol}(Z)
=\int V_\tau\cdot(Z_u\times Z_v)+V\cdot(Z_{\tau u}\times Z_v+Z_u\times Z_{\tau v}).
\]
A bound $B$ on its absolute value follows from the two endpoint nets of each motion by the cardinal first differences. Thus the volume derivative in $\lambda$ keeps its sign and magnitude at least $m/2$ on a time interval of blend width $\min(1,m/(2B))$, using width one when $B=0$. Both original physical scales equal one at these knots. Multiplying by the common compensating dilation preserves this bound since the dilation is at least one and independent of $\lambda$.

On this interval choose any continuous function $\lambda(\tau)\in[\delta/2,\delta]$ which equals $\delta/2$ at its ends, and use that constant on the remaining movie. The focal, two-point and common metric bounds are pointwise in time and hold for every such choice. All these movies have exactly the same initial and final maps, including the original two signed motion witnesses and terminal unmarked witness. At every time of the free interval, two choices have absolute volume difference at least $(m/2)|\lambda-\widetilde\lambda|$. If $A$ bounds the area and $r$ is the common radius, their Hausdorff distance after any rigid motion exceeds $\min(r/\delta,m/(5A))|\lambda-\widetilde\lambda|$ wherever their choices differ. Here one can take $A=(D_0^{\mathrm{cap}}+2r)^3(1+e)/(2r(1-e))$ from the initial tube and the common metric window. Arbitrarily many independent smooth functions with disjoint time supports are permitted. The native calculation evaluates the width and distance coefficient from the saved physical arrays.


### Testing shape change under arbitrary positive scales

Three bounded-domain moments give a stronger test at an actual material time. For a closed regular parameterization write $J=X\cdot(X_u\times X_v)$ and compute the oriented volume $V=\int J/3$, the vector $M=\int XJ/4$, and the scalar $I=\int |X|^2J/5$. Each formula follows by taking the divergence of a homogeneous polynomial times the position vector. Then $W=VI-|M|^2$ is independent of translation and orientation. Under a positive scale $c$ it multiplies by $c^8$, while $|V|$ multiplies by $c^3$. Hence $W^3/V^8$ agrees for any two images related by a translation, an orthogonal map, and an arbitrary positive scale.

The last integral has degree at most 24 in each material variable on a quintic cell. A tensor product of two 25-point prime-field quadratures evaluates all five scalar moments of the original physical control nets exactly modulo 65521. The resulting cross product $W_1^3V_0^8-W_0^3V_1^8$ certifies different similarity classes if its residue is nonzero. A small independently calibrated torus checks the sign and all three transformation laws using a reflection, translation and dilation in one test.

For the parameterized movies this invariant is rational in $\lambda$ near the certified initial parameter, since $V,M,I$ have degrees at most 3, 4 and 5. A nonzero endpoint cross product makes this rational function nonconstant. There is then a positive subinterval of the certified shape window on which its derivative has a fixed strict sign. The same holds in a positive time neighborhood by continuity. Independent shape choices confined to this smaller rectangle yield different similarity classes wherever they differ. The universal rolling dilation does not affect the test. The code tests knot 9 of the two period-transfer worlds and the midpoint of the first edge of the two initial-chord worlds separately.


### A quantitative distance to the similarity orbit at an embedded time

At each of the two certified midpoint images all five integrals have a common integer denominator dividing $60(14400d)^5\operatorname{lcm}(1,\ldots,25)^2$, where $d$ is the common rational control denominator. Each bounded domain lies in the rectangular box of its control extrema. Its box volume, the maxima of the three coordinate magnitudes and their squared sum give componentwise bounds for the five signed integrals. Chinese remainder reconstruction followed by an extra prime then gives their exact rational values. For the separate six-by-six calibration surface, direct one-dimensional polynomial antiderivatives give the five residues $(14947,0,0,54246,45312)$ modulo 65521.

Let $S$ be the source image, $T$ the other image, and take an arbitrary positive similarity of $T$ at Hausdorff distance $h$ from $S$. Write $a$ for its scale and $r$ for a lower bound on both original reaches. A source diameter lower bound $d_-$ and target diameter upper bound $D_T$ give $a\ge(d_--2h)/D_T$. If $h<\min(r,ar)$, the two bounded domains differ only in the closed $h$-tube of $S$. This follows by testing the two connected deep components on either side of $S$ and the interior rolling ball of the target. The symmetric difference has volume at most $2h A_S$ on a torus.

Put $v=\min(|V_S|,a^3|V_T|)$ and let $D_S$ bound the source diameter. The total variation of the normalized volume measures is at most $2h A_S/v$. The minimum expected squared distance to a point is attained at the centroid, and a centroid of either domain is within $D_S+2h$ of both domains. It follows from this variation bound and the derivative of $V^{-2/3}$ that
\[
\left|\frac{W_S}{|V_S|^{8/3}}-\frac{W_T}{|V_T|^{8/3}}\right|
\le\frac{5}{3}(D_S+2h)^2\frac{2hA_S}{v^{5/3}} .
\]
Rational cube-root brackets and bisection give a distance bound with the first shape kept at its original scale and any similarity fitted to the second. Reversing the roles gives the corresponding bound in the other physical units. These comparisons use the original Euclidean volume distribution and allow arbitrary material registrations.

## An entire rigid material cell on the recovered parent

In a separate physical trial, all 36 integer controls on a complete quintic material patch were fitted to a rational rigid copy on the original integer parent at early and late times. The best fully moved independently sampled pair of squared stretches was $[0.365970454901448,1.8689841614677891]$, giving sampled error $0.8689841614677891$ against $0.3341219822914083$ on the true parent. The sampled attenuated candidates also failed to improve that parent. Four late candidates retained respectively 7,805, 48,932, 38,205 and 36,929 focal boxes on edge 431. The native selection returned no new certified candidate from this bank. These are measurements of these particular patch and transition choices. Source `6dc96056`, input `026082cd`, run 49038669163, job 150839532401, artifact 16647522415, SHA-256 `5bbce7b06e5ada0bf525e62bed2ac362fab03a9bce8ccac6e152d1c08c1da25e`.
