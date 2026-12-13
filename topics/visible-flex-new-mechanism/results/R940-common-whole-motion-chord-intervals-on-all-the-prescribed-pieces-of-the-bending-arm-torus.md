# Common chord intervals for every pair on the two-shoulder torus pieces

**Proved by estimates and finite interval computation.** Use the [fixed inner wall, two complete shoulders and four bending arms](R940-a-rigid-inner-wall-two-fixed-shoulders-and-four-full-bending-arms-with-common-distances-through-a-large-torus-opening.md), taking the positive smoothing widths sufficiently small and fixed. Write $d_t$ for the chord between any two prescribed material labels. With $r=1.001$ there is a number $l$ depending on those labels, common to **all times**, satisfying
$$
 d_t\le l,\qquad
 l\le 2r\arcsin(d_t/(2r))\quad\text{when }d_t<2r. \tag{1}
$$
This applies to the complete widths, including the outer waist $|z|\le .060$ against the arms $|w|\le .012$. The previous complete isometric extensions already supply actual intrinsic comparison distances for the inner data against the arms and for the parallel arms. Here we settle the remaining **chord inequalities**. The new numbers are pairwise witnesses only. In particular this does not check all endpoint tangent conditions, the triangle inequalities or the existence of a filling metric. The earlier rectangular profiles were already obstructed by the outer chord test for one range of heights.

## Material coordinates and the choice of length

By the earlier comparisons it suffices to consider the outer waist versus an arm outside the fixed portion. Use the positive arm and the upper half, by the symmetries. The opposite waist half with axial coordinate nonpositive has chord greater than $2r$ from this part of the arm, whose axial coordinate is at least $B>2.026$. Reflect the transverse axis so that the waist label has arclength $m\ge0$ from the axial tip along the first quadrant. Its height is $z$. The arm label has arclength $u\ge0$ from the outer crossing along its upper meridian, and signed transverse coordinate $w$.

If $m\le.014$ use the complete arm extension, which contains this flat part of the waist at every time. If $u\le .074$ on $x$ or $u\le .249$ on $y$, the arm point is still on the straight vertical part, by choosing the smoothing width below $.001$. Use the complete outer cylindrical extension. Else set
$$
 M=m-w,\qquad U=u-z,\qquad S=M^2+U^2,\qquad N=M^2U^2,\qquad Q=S+kN,
$$
where $k=.08$ for the $y$ arm and for $u\le1.16$ on the $x$ arm, and $k=0$ for $u>1.16$ on the $x$ arm. At the transition either works. We will use $l=\sqrt Q$ if any chord is shorter than $2r$. If all chords are at least $2r$, any common upper bound of the chords suffices.

Define
$$
 f(q)=4r^2\sin^2\left(\min\left\{\frac{\sqrt q}{2r},\frac\pi2\right\}\right),\qquad
 \Omega(q)=q-f(q).
$$
The required inequalities will follow from
$$
 d_t^2> f(Q),\qquad d_t^2<Q\quad\text{if }Q\le(\pi r)^2 . \tag{2}
$$
Indeed a short chord forces $Q<(\pi r)^2$ and the inverse sine recovers the second inequality of (1).

## Reduction to just two edges of the strips

Use the piecewise circular limiting profiles before smoothing. From the common outer tip write the waist planar displacement as $(-a,b)$ in radial and transverse coordinates, and the arm displacement as $(D,Z)$ in radial and vertical coordinates. Thus
$$
 d_t^2=(a+D)^2+(b-w)^2+(Z-z)^2 .
$$
We have $a\ge0$, $b\le m$, $Z\le u$, $b>w$ and $Z>z$ in the remaining range. The inequality $d_t^2<Q$ is hardest at $w=.012,\ z=.060$, by differentiation of the difference. The same is true for $d_t^2>f(Q)$.

For the latter assertion write $\operatorname{sinc} x=\sin x/x$ with value one at zero. When $Q<(\pi r)^2$,
$$
 f'(Q)(1+kU^2)
 =\operatorname{sinc}(\sqrt Q/r)(1+kU^2)
 \le\operatorname{sinc}(M/r).
$$
Indeed $-(\log\operatorname{sinc} x)'\ge x/3$ on $(0,\pi)$. After multiplication by $3x\sin x$ this follows from the nonnegativity of $3(\sin x-x\cos x)-x^2\sin x$, whose derivative is $x(\sin x-x\cos x)$. Now use $k<1/(6r^2)$. The planar arc from the flat label $w$ to $m$ starts with tangent along the transverse axis and has curvature bounded by $1/r$. Thus $b-w\ge r\sin(M/r)$ by integrating the projection of the tangent. The analogous inequality holds for $Z-z$ by starting the meridian at the straight label $z$. These comparisons prove the derivative signs for the lower inequality of (2). Above the cutoff $f'=0$ the signs are immediate. The coefficient $k$ stays fixed in this operation since it is chosen by $u$.

From now on put $w=.012,\ z=.060$. The reduction also preserves any fixed positive squared-distance slack on this domain. If $Q\le(\pi r)^2$ at the given pair, this still holds at the testing edges.

## Why outward motion is easier for the lower test

When $D\ge0$, the squared chord dominates the sum of the two squared planar chords. For either planar arc of length $v\le\pi r$, the squared chord is at least $f(v^2)$, by projection on its middle tangent. If $M>\pi r$ the waist chord is at least $2r$ by monotonicity of both planar components after length $\pi r$ in the first quadrant. We will only need $U\le3.14<\pi r$.

For $0\le q\le(\pi r)^2$,
$$
 \Omega''(q)=\frac{\sin x-x\cos x}{2r^2 x^3}
 =\frac1{2r^2}\int_0^1 v^2\operatorname{sinc}(vx)\,dv,
 \qquad x=\sqrt q/r .
$$
This is decreasing and convex in $q$. To check convexity, write $\operatorname{sinc}(\sqrt y)$ as the integral of $\cos(p\sqrt y)$ for $0\le p\le1$, and use the increasing derivative $-(p^2/2)\operatorname{sinc}(p\sqrt y)$ of the integrand on $0\le y\le\pi^2$. When $S\le(\pi r)^2$, integration of $\Omega''(p+q)$ over $[0,M^2]\times[0,U^2]$ and Jensen's inequality give
$$
 f(M^2)+f(U^2)-f(S)
 \ge N\Omega''(S/2)>.097 N.
$$
Since $f$ is 1-Lipschitz, $d_t^2-f(Q)>.017N$ in this case. When both lengths are at most $\pi r$ but $S>(\pi r)^2$, shorten both by the factor $\pi r/\sqrt S\ge1/\sqrt2$ in this comparison, using monotonicity of $f$ separately. The lower bound then exceeds $.097N/4$ above $4r^2$. When $M>\pi r$ use the additional positive squared meridian chord. This proves the lower test with slack whenever $D\ge0$.

## The finite cover

Run [the JavaScript checker](../scripts/r940_check_each_chord_interval_between_the_moving_waist_and_the_four_bending_arms.js) without arguments under Node. Its input is built into the source. The following details give the derivation and bounds used by the checker.

**Waist angles.** In the limit of zero angular and flattening smoothing widths the two flat insertions have length $.015$ at each end of a quadrant, the core intercept of the hole is $2.026$ and the circular radius added to the original outer outline is $R=1.004$ including the offset. Use
$$
 \theta_0=\arccos(2.055/3.92),\quad
 \theta_1=\arccos(b_*/5.07),\quad
 a_0=3.92\sin\theta_0,\quad a_1=5.07\sin\theta_1 ,
$$
where $b_*$ is the terminal disk radius determined by the common perimeter. The waist arclength measures in angle add under Minkowski interpolation. This follows on the smooth arcs from the sum of support points with given normal. Flat jumps are exactly the weighted lengths of the corresponding support segments. Starting at the test label $.012$, put $P=R+3.92(1-t)$. In order along the quadrant the pieces are

* a line of length $.003+(1-t)a_0$,
* a turn from $0$ to $\theta_0$ of radius $R$,
* a turn from $\theta_0$ to $\theta_1$ of radius $P$,
* a straight length $t a_1$ at angle $\theta_1$,
* a turn to $\pi/2$ of radius $P+t b_*$ and a final flat tip.

In the $y$ case reverse this list, taking the initial flat tip to have length $.003$, and complement the angles. The checker needs the first four pieces in either direction. For $x$ these extend past $M=3.99$ at both endpoints and hence for all $t$, as lengths of the pieces are affine. At that station the transverse component is at least
$R\sin\theta_1+(3.99-R\theta_1)\cos\theta_1>2.07$
by the pointwise angle bound $\min(v/R,\theta_1)$. For $y$ the first four pieces extend past $M=2.5$, where the component is at least $2.5\sin\theta_0>2.12$. The component is nondecreasing in either traversal. Hence all larger $M$ give no short chord.

**Arm angles.** The previous profile equation has $a-A=.0448+3.015t$ on $x$ and $a-A=1.9098+(b_*-3.92)t$ on $y$. The root $\beta$ decreases for $x$ and increases for $y$. In the equation the derivatives in $a-A$ and $h$ are $\sin\phi$ and $1-\cos\phi$, respectively. The checker brackets the endpoint roots of each time interval by strict signs. It then bounds $\phi$ from the two components of the slope vector, allowing the trivial upper angle $\pi/2$ in wide boxes. From the edge at height $.060$ the arm has

* straight length $h-.060$,
* positive turn to $\beta$ of radius $C-s$,
* return to zero of radius $s$,
* negative turn to $-\phi$ of radius $s$,
* straight travel at angle $-\phi$.

Angles here measure the radial component by sine and vertical component by cosine. This list covers $U=3.14$, since the straight travel ends at $u=L+s\phi$ with $L=4.01$ or $2.95$. In the latter case $\phi>.25$ follows by using $a-A>.98$ for $t\le.5$ and $\beta>.60$ for $t\ge.5$ by substitution in the profile equation at $.5$. A separate cover by these 2048 intervals gives $Z-.060>2.07$ on $x$ and $>2.36$ on $y$ at $U=3.14$. The height remains nondecreasing to the fixed top, excluding the remaining labels.

**Enclosures.** If one arc contributes length $v_i$ with absolute half turn $q_i$ and middle tangent angle $\gamma_i$, its chord has length $v_i p_i$ with $p_i=\operatorname{sinc} q_i$ and direction $\gamma_i$. A straight segment has $q_i=0$. In addition to summing components, the checker bounds the squared chord deficit
$$
 \Delta=\sum_i v_i^2(1-p_i^2)
       +2\sum_{j<i}v_i v_j(1-p_i p_j\cos(\gamma_i-\gamma_j)).
$$
All terms are nonnegative. The lengths are obtained by clipping the running station minus the start station to the segment interval. The angles and sinc bounds use the resulting length and turning radius intervals, reversing order for a negative turn. For the cosine of a difference of middle angles, take the smallest and largest absolute differences, capped at $\pi$. This avoids cancellation against long straight pieces. In the code the waist and arm deficits are bounded in the fields $\mathrm{def0}$ and $\mathrm{def1}$ of the two component summaries.

The basic identity is
$$
 d_t^2=S-\Delta_{\rm waist}-\Delta_{\rm arm}+2aD.
$$
For the upper test subtract $2a\max(0,D)$ from the sum of the deficits plus $kN$. If $k>0$ and one of the component arcs is straight the cross term vanishes and $kN$ supplies strict slack. The lower test either uses the previous analytic estimate, the direct lower squared norm, or
$$
 \Omega(Q)> kN+\Delta_{\rm waist}+\Delta_{\rm arm}+2a\max(0,-D).
$$
The last test uses $\Omega$ increasing. Up to station $U=h-.060+C\beta$ the radial displacement $D$ is nonnegative by the listed turns. The program splits all three intervals $(t,M,U)$ in half at once if a test remains undecided. The two $x$ ranges share $U=1.1$ and test both choices of $k$ there.

**Rounding details.** Binary64 arithmetic with round-to-nearest and correctly rounded square root suffices. The angle constants and $b_*,a_0,a_1$ in the file are within $10^{-13}$ of their exact values. One way to check is to bracket $\theta_0$ within $10^{-15}$ of the listed value by cosine, then $\theta_1$ within $10^{-14}$ by the decreasing function
$$
 5.07\big(\sin\theta+(\pi/2-\theta)\cos\theta\big)
$$
against $3.92(\sin\theta_0+\pi/2-\theta_0)$. For these constant checks the rational Taylor sums through degrees 24 and 25 with first omitted term bounds and $3.14159265358979323846<\pi<3.14159265358979323847$ suffice. The remaining constants follow by sine and cosine.

The code evaluates sine, cosine and sinc by the 16-step Horner recurrences on $|x|<3.15$. Absolute error at the supplied binary argument is less than $10^{-12}$, since the omitted term is bounded by $3.15^{34}/34!$ for cosine and $3.15^{35}/35!$ for sine. For the roundoff, the sum of absolute terms is bounded by $\exp(3.15)$ and at most 100 rounding factors occur in any term even counting the repeated square, giving an error below $100\cdot 2^{-53}\exp(3.15)/(1-100\cdot 2^{-53})$. This also covers sinc evaluated directly at zero.

Only the final guarded signs of the bisections are needed. In each sign the sine and cosine errors contribute at most $10^{-12}$ times the sum of the absolute multipliers, bounded by $12$. In the slope test this includes the two trigonometric contributions to the slope components themselves. In the length test use the Euclidean norm's 1-Lipschitz bound for perturbing its two components. The input constants, operations on quantities smaller than 50 and the correctly rounded square root add less than $2\cdot10^{-12}$ here. Thus the $2\cdot10^{-11}$ sign guards suffice. The actual bisection proposals have no further role. The mesh endpoints are exact dyadic subdivisions of the stated decimal endpoints up to roundoff below $10^{-13}$ through the permitted depth 19.

In forming a segment the start and length formulas have at most 30 elementary operations on quantities below 20 and input constant errors below $10^{-13}$ amplified by at most 100. The certified $\beta,\phi$ intervals are used directly. Length, half angle and middle angle are expanded by $2\cdot10^{-10}$ at their respective stages, with nonzero absolute turning radii at least one. Subsequent trigonometric and component propagation uses the $2\cdot10^{-9}$ final padding. For the deficit sum, the upper segment lengths total less than 15 even when counted independently in a broad box. For example the arm bounds by $.335,1.27,1.26,1.58,3.15$ and the waist by $3.35,1.03,.65,4$ on $x$ or $.004,2.08,2.51,.65$ on $y$ suffice with upward rounding. Thus trigonometric errors in the factors $p_i p_j\cos(\gamma_i-\gamma_j)$ and their elementary evaluation cost less than $4\cdot10^{-12}\cdot15^2$ in the sum. All residual arithmetic on at most 15 terms and their sums costs less than $10^{-10}$. For the final tests the additional $2\cdot10^{-9}$ pad dominates evaluating $f,\Omega$ and the elementary comparisons, whose arithmetic errors are below $10^{-10}$.

The V8 execution of the script at commit `0daab4db1148ad89a9ffd1c4f3a43ec940bfc5c5` gave the following counts.

| Axis | $U$ range | $k$ | Accepted boxes | Maximum depth |
|---|---|---|---|---|
| $x$ | $.014$ to $1.1$ | $.08$ | 5468 | 8 |
| $x$ | $1.1$ to $3.14$ | $0$ | 133680 | 11 |
| $y$ | $.189$ to $3.14$ | $.08$ | 16290 | 8 |

The SHA-256 of the single JSON line including LF was `e15286c5286c931b2fe8f8305091007a8a8fe7666ac6377fd24837cdb0f23bb4`. No Actions job or generated array is required.

## Uniform transfer to the smooth pieces

In (2) the limiting tests on the relevant closed parameter boxes have squared slack greater than $10^{-12}$. For the numerical exits this follows from the last padding and the above error bounds. For the elementary straight and outward comparisons use $N\ge .002^2\cdot .014^2$. For the discarded tails the transverse or vertical bounds have strictly larger margins. The edge reduction preserves these bounds.

Take the angular and coordinate smoothing widths of the original waist simultaneously to zero. The limiting convex waist is the one used above. In fact support convolution converges uniformly, and the inserted lengths tend to $.015$ by the perimeter comparison. The flattening operation lies between an exact square addition of the prescribed lengths and one with those lengths increased by the smoothing width, by the two bounds for the flattening function. Therefore the planar outlines including the offset converge in Hausdorff distance, uniformly in time. Their arclength parametrizations from the tip converge uniformly too. To see this along any converging sequence of times, take a uniformly convergent subsequence by the unit speed bound. Its image is the limiting boundary and it has the same parameter length as that boundary by perimeter continuity. A 1-Lipschitz traversal covering that simple curve has to be the arclength traversal, with the orientation and start fixed by the first quadrant. This identifies every limit. The arm profiles converge uniformly in arclength by the strict root brackets, nonzero derivative and the arclength smoothing argument in the construction. The fixed upper ends and the remaining untested tails have uniform separation as above.

Consequently sufficiently small positive widths preserve both inequalities with strict slack on the tested part. They can be fixed once and for all. The exact cylindrical comparisons at the crossings were on open flat neighborhoods with room to spare. This proves (1) for the smooth pieces. It leaves open whether a single metric on the eight disks can realize compatible distances and tangent data.
