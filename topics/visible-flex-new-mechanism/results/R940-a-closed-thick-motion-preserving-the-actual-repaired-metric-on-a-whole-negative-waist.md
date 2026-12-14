# A closed thick motion with the actual repaired metric on an entire negatively curved band

**Proved.** Use exactly $H_1$ from the [fixed physical repair](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md). There exists a uniform open annulus about its entire waist and a continuous $C^2$ motion of three-mirror embedded spheres with these properties.

* On the annulus the metric is precisely $H_1$ at every time. The middle position there is the actual repaired comparison, and $K<0$ throughout.
* $D_0<2.73$ and every position has reach at least $.302>.1106D_0$.
* At one common time $\delta_{\rm mat}>1.011>.370D_0$ and $\delta_{\rm E}>0$.

If we keep the same intrinsic $H_1$ on the annulus but allow a different middle realization there, a second motion gives $D_0<2.62$, reach at least $.399>.152D_0$ and simultaneous $\delta_{\rm mat}>.862>.329D_0$ and $\delta_{\rm E}>0$.

The annulus can be narrow. The construction does **not** bound the metric error on the two complementary disks. It supplies full circumferential data and an exact local continuation for the fixed metric in the [whole-motion position solve](../notes/R940-the-actual-142-link-position-solves-on-the-fixed-repaired-middle.md).

## Turning with the actual arclength and curvature measure

Let $L$ be the length of the first quadrant of the physical waist, from the positive $x$-axis to the positive $y$-axis. Write $s$ for its arclength and $J(s)=\int_0^s |K_*(u)|\,du$. The exchange symmetry makes $|K_*(s)|$ even about the midpoint of this interval. Use the turning angle $\theta$ for which the unit tangent is $(-\sin\theta,\cos\theta)$. A convex waist in this symmetry class has positive axis half-chords
$$
             X=\int_0^L\sin\theta\,ds,\qquad
             Y=\int_0^L\cos\theta\,ds .
$$
For a proposed curvature radius $r$, require
$$
     r|K_*|\le\theta'\le 1/r,\qquad \theta(0)=0,\qquad\theta(L)=\pi/2.   \tag{1}
$$
These are necessary for exact continuation with the indicated principal-curvature bounds by the [whole-waist sign calculation](./R940-turning-and-the-local-index-of-the-gauss-map-under-metric-refinement-with-thickness.md#the-whole-repaired-waist-has-strictly-negative-gaussian-curvature).

If $rJ(L)<\pi/2<L/r$ and $r^2\max|K_*|<1$, the pointwise largest feasible turn is
$$
             \theta_r(s)=\min\{s/r,\ \pi/2-r(J(L)-J(s))\}.             \tag{2}
$$
This follows by integrating (1) from each end. There is one switch by strict monotonicity of the difference, and both slopes are feasible. Because $\sin\theta-\cos\theta$ is increasing on $[0,\pi/2]$, (2) maximizes $X-Y$. Its values are sharp suprema also for Lipschitz continuous rates. Replace the rate by a continuous Lipschitz transition between its two bounding functions over an interval of length tending to zero. Slide that transition past the switch to impose the exact total turn by continuity. The resulting curves converge in $C^1$ to the extremizer. Even reflection of the rate at both axis ends gives a periodic Lipschitz function. The curve on the quadrant, given by
$$
       \gamma(s)=\left(\int_s^L\sin\theta\,du,\int_0^s\cos\theta\,du\right),
$$
joins its reflected copies in a simple strictly convex $C^{2,1}$ curve.

The [arclength and signed curvature program](https://github.com/Rogerhu12/math-research-public/blob/5b22ba35bfc6bf4424a5fe997fe6131ab59a13cd/topics/visible-flex-new-mechanism/scripts/r940_the_sharpest_achievable_turning_envelope_for_the_true_fixed_hyperbolic_waist.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/5b22ba35bfc6bf4424a5fe997fe6131ab59a13cd/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 5b22ba35bfc6bf4424a5fe997fe6131ab59a13cd use the actual middle controls of the first radial span. See [run 49398656911, job 152042073688](https://github.com/Rogerhu12/math-research-public/actions/runs/49398656911/job/152042073688). In each of the 240 angular panels integrate $ds$ and $|K_*|\,ds$ on 256 equal closed subintervals, using interval enclosures for the two integrands. The normalized angular coordinate has total length 2 in a panel, hence the weight $1/128$. Accumulate the lower and upper endpoints with outward rounding. Monotonicity bounds (2) throughout each panel by its endpoint enclosures. Integrate the corresponding sine and cosine bounds against the panel lengths.

The output gives
$$
 1.53439756<L<1.53439867,\qquad .35820831<J(L)<.35839713 .
$$

| $r$ | Lower bound for the extremal $X-Y$ | Upper bound |
|---:|---:|---:|
| .299 | 1.01891794 | 1.03180860 |
| .303 | 1.01265386 | 1.02554539 |
| .400 | .86401139 | .87692362 |

Archive 16813212051 has SHA-256 44f93d73cff627287e1c8db9f6d76293179cdfaf5f0b74e1f511a889c24e6b44. The turn-envelope.json SHA-256 is 7844f133695662740562d4b769d174dd2261d57b91011ea5c378217e88a50b64. The preceding attempt at c02c34698917986cfa25c2365ddefef73a74fa5b stopped because the worker could not serialize a ball. The successful version transfers the two separately rounded endpoints.

For the first motion take $r=.303$ and a Lipschitz rate as above with $X-Y>1.012$. The true middle rate $k_*$ satisfies (1) strictly by $k_*<3.28398742$ and $|l_*|<3.04666282$. Hence we may interpolate the **rates** linearly to the actual middle and on to the reversed starting rate $s\mapsto k_0(L-s)$. This preserves (1), the exact total turn and positive curvature. The integrated curves depend continuously in $C^2$ on the clock, and the last one exchanges the two axial half-chords.

For the second motion take $r=.400$ and $X-Y>.863$. Interpolate directly between the selected rate and its reversal. In this case the middle rate is their average. Both motions have uniformly bounded Lipschitz constants in space and a uniform positive lower bound for the signed turn.

## Extending the turns into the unchanged intrinsic metric

Use actual material coordinates $(u,v)$ on the first radial span of [the fixed comparison](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md), with $u$ the periodic waist angle and $v\ge0$. Write $G$ for its metric, $D=K\det G$. In a neighborhood of the waist $D<0$. The symbols $\Gamma$ of $G$, the function $D$, and its one-sided derivative $D_v$ are Lipschitz there. To see the last assertion, use the original position on this span. Its radial dependence is polynomial with angular coefficients piecewise smooth and $C^2$ through the angular knots. The same holds for its radial derivatives. In the product of the second form entries no more than two angular derivatives are needed, even after a radial derivative. The repaired middle agrees here with the original position.

Prescribe the closed curve $\gamma_t$ of the preceding construction, parametrized by reference arclength $s(u)$, with
$$
 X_t(u,0)=\gamma_t(s(u)),\qquad
 (X_t)_v(u,0)=\sqrt{G_{vv}(u,0)}\,e_z .
$$
Choose the unit normal on the left of the oriented curve in its plane. Write the coefficients of the second form as $a,b,c$ in order $uu,uv,vv$. The Cauchy values
$$
                a=G_{uu} k_t,\qquad b=0,\qquad c=D/a
$$
obey the determinant equation. They are uniformly Lipschitz in the spatial argument and continuous in the clock in uniform norm.

Set $a=(D+b^2)/c$. For $h$ the matrix with entries $a,b,c$, let
$$
 P=\Gamma^i_{uv}h_{iu}-\Gamma^i_{uu}h_{iv},\qquad
 Q=\Gamma^i_{vv}h_{iu}-\Gamma^i_{uv}h_{iv}.
$$
Codazzi gives $a_v=b_u+P$ and $b_v=c_u+Q$. Thus $U=(b,c)^T$ satisfies
$$
 U_v=
 \begin{pmatrix}0&1\\-c/a&2b/a\end{pmatrix}U_u+
 \begin{pmatrix}Q\\(D_v+2bQ-cP)/a\end{pmatrix}.                    \tag{3}
$$
The derivative of $D$ on the right is specifically the radial one. The initial ranges of $a,-c$ have positive minima. In a fixed neighborhood of the compact graph of the initial data, the two speeds $(b\pm\sqrt{-D})/a$ are uniformly separated, and the coefficients are Lipschitz in space and smooth in $U$ with bounded derivatives.

Here are details giving the uniform strip at this regularity. In a linear step freeze the matrix and the source at a previous Lipschitz iterate $V$ with fixed uniform derivative bound $B$. Use the initial data for every step. The two scalar transport equations for the components along the left eigenvectors have only bounded zeroth-order coupling from differentiating those eigenvectors. Characteristics with these Lipschitz speeds and integration of the coupled linear terms give the solution. For a direct estimate first smooth the frozen coefficients. If $W=U_u$, $A$ denotes the frozen matrix and $f$ the frozen source, then
$$
 W_v=A W_u+(\partial_u A)W+\partial_u f .
$$
All differentiated coefficients including the derivatives of the diagonalizer and its inverse have bounds $C(1+B)$ on this neighborhood. Integration in the diagonal frame therefore bounds $\|W\|_\infty$ by
$$
 C_1(\|U_u(\cdot,0)\|_\infty+v C_2(1+B))\exp(C_2 v(1+B))
$$
with $C_1,C_2$ independent of $B$ and the clock. The equation itself bounds $U_v$ by $C(1+\|W\|_\infty)$. These bounds survive smoothing limits by uniform convergence and weak convergence of derivatives. Choose $B$ large compared with the initial bounds and then the width small. All steps stay in the stated neighborhood with derivative bound $B$, starting with the constant radial extension. The difference between successive solutions satisfies the same linear equation with zero initial values and source bounded by $C(1+B)$ times the previous uniform difference. The integrated estimate gives contraction after decreasing the width once. This gives a Lipschitz solution. For linear equations at Lipschitz regularity the characteristic identities hold first on almost every characteristic by the bi-Lipschitz characteristic flow, then the uniform bounds extend by continuity. The same difference estimate with nonzero initial data proves uniqueness and continuous dependence in uniform norm.

For completeness one can integrate this solution directly on the periodic band. The Gauss and Weingarten equations for the three columns $E=(X_u,X_v,N)$ have the form $E_u=E A_1,\ E_v=E A_2$. The connection matrices are Lipschitz. Their flatness equation is exactly Gauss and Codazzi almost everywhere, since the prescribed metric has the stated curvature. On the waist the chosen columns satisfy the tangential equation by the definitions above and mirror symmetry. Solve the radial equation with those columns. The difference $E_u-E A_1$ has radial derivative $(E_u-E A_1)A_2$ and zero initial value in the weak sense, as follows also by differentiating the radial integral. It vanishes. This proves the continuous first derivatives of the frame. Compatibility preserves its inner products, and integrating its second column from $\gamma_t$ gives the required $C^2$ position since the two mixed derivatives agree. All data are periodic, so radial integration introduces no additional period condition. The construction depends continuously in $C^2$ on the clock.

Vertical reflection gives the lower half of the band. The second derivatives match because the pure second derivatives on the waist are horizontal and the mixed derivative is vertical, by $b=0$ and the mirror identities for $\Gamma$. The other two reflections follow by uniqueness. For the first motion at the middle the same uniqueness recovers the original physical position on this entire band. Local injectivity and separation of distinct points of the compact family of simple waist curves give embeddedness on one uniform positive width. Only the width's positivity is asserted.

## Closing the two sides with their geometric bounds

The following construction controls geometry on both caps. There is no claimed isometry on their interiors.

Put $\rho=.3025$ and $h=.001$. Each strictly convex $\gamma_t$ above has radius of curvature at least $.303$. It bounds a planar body $P_t=B_t+\overline B^{\,2}_\rho$ with $B_t$ convex. Indeed in the normal-angle coordinate the support function loses $\rho$ under this subtraction, while its sum with its second derivative stays strictly positive. Equivalently subtract the outward normal times $\rho$ from the boundary, whose velocity with respect to normal angle stays a positive multiple of the original unit tangent. This is again a strictly convex closed curve. Its quadrant has length $L-\pi\rho/2$. At each point in the first quadrant the two positive coordinates are bounded by the remaining and preceding lengths of that quadrant, respectively. Hence $B_t$ lies in the disk of radius $L-\pi\rho/2$.

Start from the boundary of the convex body
$$
        (B_t\times[-h,h])+\overline B^{\,3}_\rho .
$$
It includes the exact cylinder $\gamma_t\times[-h,h]$ and lies in the ball of radius $L-(\pi/2-1)\rho+h$. Its boundary has reach at least $\rho$, by the inner tangent ball of radius $\rho$ and convexity. It depends continuously on the clock in Hausdorff distance. Uniform normal convergence in local graphs follows either by the metric projection to the generating convex body or by compactness and uniqueness of the supporting normal. Each surface here is $C^{1,1}$ and is $C^2$ on the interior cylinder.

Smooth the two ends while keeping $|z|<h/2$ fixed. Here and in the subsequent collar insertion one may keep any strict lower reach below the limiting bound. Details of both operations follow.

* The signed distance in the tube is $\operatorname{dist}(\cdot,B_t\times[-h,h])-\rho$. In $|d|<b<\rho$ it has gradient of norm one and Hessian between $0$ and $I/(\rho-b)$ almost everywhere. For the latter inequality use the upper supporting function given by distance to a single nearest point of the generating body, together with convexity. The gradient is locally Lipschitz by the formula using the nearest-point projection. Convolve with a radial smooth kernel of radius tending to zero. Blend the convolved and original distances by a fixed smooth even cutoff in $h/2<|z|<3h/4$, then use the zero level. All derivative errors from the cutoff tend to zero by uniform $C^1$ convergence there. On the retained region the original distance is $C^2$, continuously in the clock, by the normal coordinates of the cylinder. Outside the transition only the convolved function is used. The resulting $C^2$ surfaces vary continuously in $C^2$, converge uniformly in $C^1$ to the original surfaces in local graphs, and have curvature moduli at most $1/\rho+o(1)$ by taking $b\to0$ more slowly than the kernel radius. The levels are single radial graphs by transversality, since the convex bodies contain the ball of radius $\rho$ centered at zero.
* Parametrize the retained cylinder locally by
  $$
               Z_t(u,v)=\gamma_t(s(u))+z_*(u,v)e_z
  $$
  where $z_*$ is the physical height of the reference. It is a coordinate in the radial direction near $v=0$. This choice makes $X_t-Z_t$ and all its first derivatives vanish at $v=0$. Insert $X_t$ using $Z_t+\chi(v)(X_t-Z_t)$, with $\chi=1$ for $|v|\le d^2$, $\chi=0$ for $|v|\ge d$, and
  $$
              |v\chi'|+|v^2\chi''|\le C/\log(1/d).
  $$
  A fixed smooth transition in the rescaled logarithm of $|v|$ gives such a function. The change tends uniformly to zero in $C^1$. The second derivatives of the new position are the convex interpolation of the two original second derivatives up to $o(1)$, since the position difference is $O(v^2)$ and the derivative difference is $O(|v|)$. In the common tangent frame at the waist the two second forms have entries $\operatorname{diag}(k_t,0)$ and $\operatorname{diag}(k_t,K_*/k_t)$, in unit directions. Thus curvature moduli stay below $1/.302$ for sufficiently small $d$.
* For the reach assertion in either operation test the two-sided tangent inequality with any smaller radius. Violations at pairs with distance bounded away from zero would persist in the limit by compactness. If a violating pair coalesces, use a common graph neighborhood over the limiting tangent plane. Its slopes can be made arbitrarily small by uniform $C^1$ convergence and compactness of the parameter family. Curvature bound $A$ and slope at most $\eta$ bound graph Hessian by $A(1+\eta^2)^{3/2}$. The second-order Taylor inequality on the segment of projected points then excludes the violation, by the strict margin. Choose the smoothing first to give reach greater than $.30225$ and then the insertion to give reach at least $.302$. The new surfaces remain radial graphs by $C^1$ closeness.

One can use a single material sphere throughout. For detail, use the waist angle $u$ as longitude and a signed latitude coordinate $v$ in a spherical collar. Before the insertion choose the radial graph parameters to agree there with the displayed parametrization $Z_t$. The longitude of this cylinder is $\arg\gamma_t(s(u))$, increasing with derivative bounded away from zero by strict convexity and compactness. Its latitude is $\arctan(z_*/|\gamma_t|)$ with positive vertical derivative. First extend the latitude change with longitude fixed. Interpolate to the identity using a logarithmic cutoff as above. The vertical derivative is a convex combination of positive derivatives plus $o(1)$ since the scalar difference is $O(v)$. Next extend the longitude change using the interpolated latitude as the independent variable, keeping the change exact on the smaller collar. Use a convex combination of increasing degree-one lifts with the identity, depending smoothly on latitude and equal to the identity near both poles. These give diffeomorphisms varying continuously in $C^2$ and commuting with the three reflections. Apply the insertion in the retained material chart. This proves the assertion for marked surfaces with a common coordinate domain.

The initial diameter before smoothing and insertion is at most $2[L-(\pi/2-1)\rho+h]<2.726$. The operations can be made uniformly small enough to keep $D_0<2.73$. For the second motion use $\rho=.3995$, waist curvature radius $.400$ and final reach $.399$ instead, with intermediate reach greater than $.39925$. The corresponding diameter bound before smoothing is below $2.615$ and afterwards below $2.62$. The same local argument applies to both.

To get both displacements at once consider the positive $y$-axis half-chord, of initial length $Y$ and final length $X$. All spheres are centered at the origin by central symmetry. A congruence of the images would have to preserve that center since a nonempty compact set has at most one center of inversion. The axial endpoint on each sphere is a critical point of squared distance to the origin by the two other reflections. The initial sphere has a null set of critical values by Sard's theorem. Take an intermediate half-chord with increase greater than $1.011$ in the first construction or $.862$ in the second and whose square avoids this null set. The images cannot be congruent and compactness gives positive image separation. The same increase bounds material displacement below by half the change of length between the two opposite marked endpoints after any rigid alignment.

## The third-order height cannot be changed by one common radial correction

**Proved.** Consider exact realizations on a full annular neighborhood as above, with the three mirror labels preserved. They need only be $C^2$. For each waist arclength $s$ let $r$ now denote the signed intrinsic geodesic distance from the waist and let $z_t(s,r)$ be the upward vertical height of the point reached normally at distance $r$. Use the same vertical origin, the mirror plane, and the same choice of upper side. These material geodesics are the same for all realizations. See also the [whole normal collar lemma](./R940-turning-and-the-local-index-of-the-gauss-map-under-metric-refinement-with-thickness.md#a-full-normal-collar-of-the-physical-mirror) when the metric extends exactly on the whole sphere.

Write $l_t=K_*/k_t$ for the other principal curvature along the waist and use $z_*,l_*$ for the reference. Uniformly over $s$,
$$
  z_t(s,r)=r-\frac16 l_t(s)^2r^3+o(r^3).
$$
Indeed the ambient unit tangent $T(r)$ of the issuing geodesic satisfies $T(0)=e_z$ and $T'(0)=l_t N$. Its vertical component is exactly $1-|T(r)-e_z|^2/2$. Integrating proves the expansion without third derivatives of the position. Compactness and continuous second derivatives give uniformity also in time for a continuous family on a common neighborhood.

The difference $f=l_t^2-l_*^2$ vanishes identically or takes both signs. Otherwise $k_t=|K_*|/|l_t|$ is everywhere on one side of $k_*$ with strict inequality somewhere, contradicting the common quadrant turn. Consequently, if $z_t(s,r)-z_*(s,r)$ up to an $o(r^3)$ error is independent of $s$, then the whole waist agrees with the reference after normalization. In particular, preserving a common foliation by horizontal sections, even allowing different scalar labels of their heights at every time, forces this conclusion. To justify the last implication, horizontal sections for the reference give the local vertical coordinate $z_*$ along each issuing curve. The change of height label $z_t=b_t(z_*)$ can be read on any one issuing curve. The two expansions along that curve give $b_t(y)=y+d_t y^3+o(y^3)$ with a scalar $d_t$, which gives the required common coefficient.

More generally, write $A=\max f$ and $B=-\min f$. The best possible uniform height fit by a single translation of each horizontal section satisfies
$$
 \lim_{r\downarrow0}\frac1{r^3}\inf_{a\in\mathbb R}\max_s
               |z_t(s,r)-z_*(s,r)-a|
      =\frac{A+B}{12}.
$$
This follows by taking half the range of the difference at each $r$. It is a statement about the limit, with no chosen finite $r$.

For reach bound $R$, at each label the admissible turning rates with this additional interval constraint are exactly
$$
  |K_*|\max\{R,1/\sqrt{l_*^2+A}\}
   \ \le k_t\le\
  \min\{1/R,\ |K_*|/\sqrt{(l_*^2-B)_+}\},                              \tag{4}
$$
where a quotient with zero denominator in the upper rate is $+\infty$. This is a pointwise equivalence. The quadrant integral and closure still have to be imposed. The upper envelope angle is again the minimum of the cumulative upper rate and $\pi/2$ minus the remaining lower rate. For $R\le.303$, $A,B>0$ the two bounds strictly bracket $k_*$, so the smoothing, exact total-turn correction and extension above apply. Hence the envelope again gives a sharp supremum for the axis difference on the band.

## The two old initial waists must move by more than .0002642 at this comparison

**Proved for exact realizations, with interval computation.** Consider either the [forty-span input](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) or the [74.75 ppm input with reach .299](./R940-lower-material-errors-on-every-pair-of-the-142-link-motion-by-opening-the-exterior-regions.md). Compare its **initial** labeled image with any three-mirror exact realization of $H_1$ on a full waist neighborhood satisfying the assumptions above. Suppose the principal curvatures of the exact realization on the waist have modulus at most $1/R$.

| $R$ | Required maximum position change | Required change with the $y$-axis half-chord fixed |
|---:|---:|---:|
| .298645 | $>.00026420287$ | $>.00052840574$ |
| .299 | $>.00026531537$ | $>.00053063074$ |

These bounds hold even after the best rigid alignment. For the first column it is enough to check the two labels at $\phi=\pi/2$ and $\phi=198\pi/480$ and their reflections across $y=0$. In the last column it is enough to check the latter label and its reflection. In particular a uniform position constraint of $.0002175$ from either of those actual initial inputs rules out the exact realization in this class. The larger $.001764$ window is consistent with this test. The result does not rule out a single finite-accuracy approximation or apply the positive-turn assertion to a merely $C^{1,1}$ limit.

Start at the positive $y$-axis and follow the waist toward the positive $x$-axis in the first quadrant. Number the 42 consecutive panels from zero in this order and write $h_i=\int_i ds$ and $p_i=\int_i|K_*|\,ds$ using the actual comparison. The angle measured from the initial tangent satisfies (1), with the order reversed. Thus the drop of the $y$ coordinate at the second marked label is at least
$$
                     D_R=\sum_{i=0}^{41} h_i\sin\left(R\sum_{j<i}p_j\right).
$$
Indeed the actual turn stays in $[0,\pi/2]$, and its value on each panel is no less than the partial sum used there. Either original initial drop $D_{\rm old}$ is between $.00134344789953$ and $.00134344789954$. Direct interval evaluation gives
$$
 (D_{.298645}-D_{\rm old})/2>.0002642028775,\qquad
 (D_{.299}-D_{\rm old})/2>.0002653153731 .
$$
At each marked label the positive $y$ coordinate is half the distance to its partner under reflection. Thus each coordinate changes by at most the uniform aligned displacement. If the first half-chord is fixed, the full difference of the drops must be paid at the second label. This proves both columns.

Use [the two position inputs and the turning integrals](https://github.com/Rogerhu12/math-research-public/blob/82a239b8d787b87bc66702ca6a54b21a656b59a9/topics/visible-flex-new-mechanism/scripts/r940_move_the_actual_axis_chords_to_the_allowed_curvature_of_the_repaired_waist.py) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/82a239b8d787b87bc66702ca6a54b21a656b59a9/.github/workflows/angular-projection-at-seventeen-spheres.yml) at 82a239b8d787b87bc66702ca6a54b21a656b59a9, [run 49400431266, job 152048444941](https://github.com/Rogerhu12/math-research-public/actions/runs/49400431266/job/152048444941). Evaluate $h_i,p_i$ as in the interval computation above. The input coordinate at boundary index $i$ for $0\le i\le42$ is the value at normalized coordinate $+1$ on panel $239-i$ in the original numbering. The value reported as half is the lower endpoint of the difference before formatting the two individual terms for display.

The same script also contains a separate **numerical** fit of piecewise constant rates in 240 panels, with four successive linear programs controlling the coordinate errors in twelve directions. Without fixed axial half-chords, the 71 integer poses preceding the reference gave sampled displacements below $.000385$. This changed the initial axis difference to about $.895743$, so the old marked guarantee cannot be used there. The version that imposes two linearized axial constraints still missed the initial axes by more than $.000107$ after evaluating the nonlinear positions. Neither calculation is an upper certificate. The lower bounds use only the interval part of the script.

| Output | SHA-256 |
|---|---|
| Archive 16813149469 | 5b24b7ab89c9b5f2b9b2d87914f7282be6bb588046eeeee139b702675abd54be |
| waist-sizes.json | 71a1bdaf77e1cd0c3bbd44d5715658a9b6d00f9cada38ae5ccdafdeea1abe7af |
| closest-turns.npz | a575ead0eddf2978d8458a0142bd1ca99e5cf727ba0c31f55c96081abae4511b |

### Quantitative cost of the cubic height coefficient on the repaired input

**Proved by interval arithmetic.** Let the axis difference denote $|X-Y|$ in this quadrant. For exact realizations as above with reach at least $.298645$, the following amounts of nonuniformity in the cubic height coefficient are necessary. The last columns give a separate construction, with turning radius $.303$ before closing the two sides as above. For the constructed motion $A+B$ is at most the displayed sum at **every** time and the desired axis difference occurs at an end. All amounts use the physical scale of $H_1$.

| Axis difference at least | Necessary $A+B$ strictly greater than | Feasible $A$ allowance | Feasible $B$ allowance | Sum |
|---:|---:|---:|---:|---:|
| .820 | 2.40 | 1.25 | 1.86 | 3.11 |
| .896 | 4.79 | 2.13 | 4.41 | 6.54 |
| 1.000 | 12.27 | 6.04 | 9.29 | 15.33 |

In particular at axis difference $.896$ the best height-translation error divided by $r^3$ has limit greater than $.39916$. This is a restriction on the **height**, not an assertion of large first-order metric error. The construction in the last columns concerns the same band, without any metric estimate on the two caps.

The [bound program](https://github.com/Rogerhu12/math-research-public/blob/37a0692ff9ebeaf11124961e572ddd3b526426d5/topics/visible-flex-new-mechanism/scripts/r940_the_vertical_height_load_of_an_exact_large_axis_exchange_on_the_repaired_waist.py) at 37a0692ff9ebeaf11124961e572ddd3b526426d5 uses just the two verified archives for the signed rates and the integrated panel lengths and curvature. It verifies both archive and individual file hashes, as recorded above and in the [signed waist proof](./R940-turning-and-the-local-index-of-the-gauss-map-under-metric-refinement-with-thickness.md#the-whole-repaired-waist-has-strictly-negative-gaussian-curvature). See [run 49401667260, job 152052858765](https://github.com/Rogerhu12/math-research-public/actions/runs/49401667260/job/152052858765) and [workflow](https://github.com/Rogerhu12/math-research-public/blob/37a0692ff9ebeaf11124961e572ddd3b526426d5/.github/workflows/angular-projection-at-seventeen-spheres.yml). Archive 16814530260 has SHA-256 4dc8ab6f95cae76e32a3897cb02d3ba16bbb61d5dfe5d50554bc69b56b20fa0d. The height-load.json SHA-256 is ee047f46969e93638b03e6cda65e896cd48e207af49870a820e29b921e25e0ec.

For each panel let $h,p$ be its arclength and integrated absolute curvature, $[a,b]$ the squared transverse curvature interval, and $m$ a lower bound on $|K_*|$. The integral of the lower rate in (4) lies between
$$
 p\max(R,1/\sqrt{b+A}),\qquad p\max(R,1/\sqrt{a+A}).
$$
The integral of the upper rate lies between
$$
 h\min(1/R,m/\sqrt{(b-B)_+}),\qquad
       \min(h/R,p/\sqrt{(a-B)_+}).
$$
For the lower side of this last estimate, the minimum is taken on pointwise lower bounds before integration. The upper side only needs the two separate integral bounds. Use these inequalities in the prefix and tail of the extremal angle. For the upper test take the upper angle at the right endpoint of every panel, capped at $\pi/2$. For the lower test take the lower angle at the left endpoint, bounded below by zero. Integrating $\sin\theta-\cos\theta$ with the resulting bounds uses its monotonicity. Time reversal combined with exchange of axes is not needed for this comparison. Reversal of the arclength order suffices since the curvature data of the reference are symmetric.

The upper tests need cover all allocations of the total allowance $q$. Necessarily $A<11.30$ and $B<9.30$ by the radius and reference bounds. Round $100A$ **up** to $j$ and use an allowance $j/100$. If $A+B\le q$, the other allowance can be rounded up to $p_j/100$ with
$$
                 p_j=\min\{930,100q+1-j\}.
$$
For $j=0,\ldots,\min(1130,100q)$ the script checks an upper test with this $j$ and at least this $p_j$. Its final assertion checks this coverage regardless of the intermediate search. Enlarging allowances enlarges the feasible class. The certified maximum upper bounds for the three rows are below $.81999786,.89599912,.99998043$, respectively. This proves the exclusions. At the displayed feasible pairs the lower tests exceed $.82009167,.89607604,1.00003149$, respectively. Continuous transitions of the rates can therefore retain the three strict goals. Interpolation through the middle stays in (4), and the same holds under angular reversal.
