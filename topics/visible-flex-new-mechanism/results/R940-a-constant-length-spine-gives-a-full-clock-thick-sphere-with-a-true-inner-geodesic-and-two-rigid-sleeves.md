# A constant length spine gives a full clock thick sphere with a true inner geodesic and two rigid sleeves

**Proved.** There is a continuous $C^2$ family of embedded spheres over $.08\le q\le .63$, with the following simultaneous properties.

* The initial diameter is less than $9.223$ and the reach of the whole closed surface is greater than one at **every** pose.
* The two marked tips give $\delta_{\rm mat}>2.962$. The unmarked images give $\delta_{\rm E}>.840$.
* The material area element, enclosed volume and total mean curvature are stationary.
* A single disk has an exact common metric. It includes the two complete terminal sleeves from abscissa $5.90$ onward, joined by a strip of fixed positive material width through the inside of the bend. Its middle geodesic runs continuously between two rigid seats and has the length of the earlier inward path extended to those seats.

For comparison, [the previous two-return carrier](R940-the-two-return-annulus-has-a-closed-sphere-carrier-with-a-thick-initial-window.md) had an extra exact passage on the outside and proved a full tube only on an initial interval. Here we release the outside connection. A single complementary disk remains to satisfy the common metric requirement. The proof includes a reproducible certification of a continuous family of reference curves. The subsequent strip and filling arguments are existence proofs.

## 1. Recovering the curved body from an inner geodesic

Write $n_q=(\cos q,\sin q,0)$, $e_q=(-\sin q,\cos q,0)$, $E=(0,0,1)$ and let $J$ denote the half turn about $n_0$. Take
$$
 b=1.005,\quad H=2.4,\quad h=H-b,\quad x=5.80,\quad
 T=x-(H+b)+\pi h/2,\quad S_*=T+\pi b/2 .
$$
Start the upper half of the inner path at $Y=x n_q+hE$, with $U=-n_q$, $N=-E$ and $W=N\times U=e_q$. Evolve in arclength $0\le s\le T$ by
$$
 Y'=U,\quad U'=a N,\quad W'=m N,\quad N'=-aU-mW .
$$
Divide $[0,T]$ into twelve equal cells. Specify $A$ constant in each cell and $\ell$ continuous piecewise affine, with $\ell(0)=0$. Put
$$
 ba=A,\qquad bm=(1+A)\sinh\ell,\qquad \Gamma=Y-bN,\qquad
 S(s)=\int_0^s(1+A)\cosh\ell\,ds .
$$
Our five endpoint equations are
$$
 F=(Y_2(T),Y_3(T),N_2(T),N_3(T),S(T)-S_*)=0,\qquad N_1(T)>0 .       \tag{1}
$$
Thus $Y$ and $N$ are on the half turn axis at $T$. Complete both curves by reversing the parameter and applying $J$, taking $N$ into $JN$ and both $U,W$ into $-JU,-JW$. The frames match at $T$. Extend at the two outer ends by straight segments up to abscissa $7.305$, with constant frames. In particular the upper spine begins at $7.305 n_q+HE$. The total spine length is fixed at $2(S_*+1.505)$.

Here $S$ is precisely spine arclength. With $\sin\psi=\tanh\ell$ its unit tangent is $V=\cos\psi\,U+\sin\psi\,W$. Thus a jump of $A$ preserves this tangent, and $\Gamma$ in its own arclength is $C^{1,1}$. The components of its curvature along $N$ and $-\sin\psi\,U+\cos\psi\,W$ are
$$
       \frac{A+\sin^2\psi}{b(1+A)},\qquad
       \frac{\ell'}{(1+A)\cosh^2\ell}.
$$
For $z=1-2\tanh^2\ell$ we will check the sufficient inequalities
$$
        0<A<z,\qquad (z-A)(2-z+3A)>2(b\ell')^2(1+z).                    \tag{2}
$$
They give $a^2+m^2<1/b^2$ and $|\partial_S V|<1/(2b)$. Indeed $1-A^2-(bm)^2=(1+A)\cosh^2\ell\,(z-A)$ and the right side of (2) dominates $4(b\ell')^2/\cosh^4\ell$. On the straight extensions both rates are zero.

As verified below, for all $q$ we have continuous choices satisfying (1) and (2), with uniform strict margins. Any two spine stations at arclength separation at least $2\pi b$ have chord greater than $4.16$. This implies $\operatorname{reach}\Gamma\ge 2b$. For the short case take two stations separated by $l<2\pi b$. The chord projects on the middle tangent by at least $4b\sin(l/(4b))$, by integrating the tangent rotation bound. Two nearest feet at distance $\rho<2b$ would give projection at most $2\rho\sin(l/(4b))$, by perpendicularity to the end tangents. At a physical endpoint the one-sided nearest-point inequality gives the same upper bound. The long case follows from the chord estimate. The arguments also prove injectivity.

Consequently the actual surface $\Sigma_q=\partial(\Gamma+\overline B_b)$ is an embedded $C^{1,1}$ sphere of reach at least $b$. The normal rays of the spine out to distance $2b$ give both sides of its tube. Equivalently for the short pairs just considered, two proximal rays of any lengths below $2b$ cannot meet by the same projection argument. Polar coordinates in normal planes together with two terminal hemispheres give the sphere topology. They also show $C^1$ continuity of the images and oriented tangent planes over the clock, in local graph coordinates. For example the unit tangents vary continuously in spine arclength, so compact normal bundles and the sets of foot-normal pairs on the radius $b$ layers vary continuously. The tube bound gives uniform local graphs. At every station $N$ is perpendicular to $V$, so the entire $Y$ is on this sphere with normal $N$.

## 2. A continuous five-variable correction over the clock

The [replay script](../scripts/r940_shoot_a_fixed_length_spine_from_the_inner_geodesic_of_a_bent_capsule.js) takes no arguments. The shooting vector $p$ has 24 entries, first the twelve successive right values of $\ell$, then the twelve rates $A$. The thirteen integer rows only start the search. Approximate solves and approximate right inverses are allowed arbitrary errors until they are checked. Each retained $p$ and each of the five columns of a proposed right inverse $P$ is rounded to multiples of $2^{-34}$.

On one time interval write $u\in[0,1]$ for its affine parameter. Put $q$ affine, $p(u)$ quadratic through the proposed left, middle and right values and $P(u)$ linear between the two endpoint matrices. We solve
$$
           F\big(p(u)+P(u)\xi,q(u)\big)=0
$$
by contraction of $\xi\mapsto\xi-F$ in the maximum norm. All corrections are within a closed cube of radius $R$ that may differ across intervals. The knot data $p,P$ are shared by the two neighbors. Their fixed points at that knot agree by uniqueness on the larger cube, so the resulting controls are continuous. The program bisects when a bound fails, with new knot data shared in the same way.

Here are the derivative estimates used in the check. For a parameter variation $v$ write $Q_v=|\delta q|$, $A_v$ for the absolute change of $A$ in a given cell and $B_v$ for the larger absolute change of the two end values of $\ell$ there. Use the same symbols for upper bounds. With $t=T/12$, sum over the twelve cells to define
$$
 \begin{aligned}
 D_v&=Q_v+t\sum(1.28 A_v+2.33 B_v),\\
 L_{vw}&=t\sum[1.23(A_vB_w+A_wB_v)+1.38B_vB_w],\\
 M_{vvw}&=t\sum[1.23(2A_vB_vB_w+A_wB_v^2)+2.35B_v^2 B_w].
 \end{aligned}
$$
Throughout $0\le A\le .91$, $|\ell|\le .65$. These bounds dominate the integrals of the norms of the corresponding derivatives of the skew generator. For the spine speed the same bounds work except that the second derivative in two $\ell$ directions can cost $2.33$ instead of $1.38$. For that term use $T L_{vw}$, as in $C$ below, since $1.38 T>2.33$. For the first derivative in $A$ of the generator use $\sqrt{1+\sinh^2\ell}/b$, and for the derivative in $\ell$ use $(1+A)\cosh\ell/b$. Products use the displayed hyperbolic formulas directly. Variation of the frame has norm at most $D_v$, using the operator norm on orthogonal propagation. For variations through order three, set
$$
 \begin{aligned}
 C(v,w)&=xQ_vQ_w+T(D_vD_w+L_{vw}),\\
 C(v,v,w)&=xQ_v^2Q_w+T(D_v^2 D_w+L_{vv}D_w+2L_{vw}D_v+M_{vvw}).
 \end{aligned}
$$
They bound the second and third derivatives of each component of $F$. To see the product constants, insert differentiated generators in the evolution between orthogonal propagators. Summing the ordered integrals over all orders of individually labeled insertions gives the product of the corresponding integral bounds. A higher derivative on one insertion groups those labels together. The initial rotation contributes a factor $Q_v$ per derivative on it, already allowed by $D_v$. Integration for $Y$ costs at most $T$ and the starting position contributes the first terms in $C$.

Let $d,d_2$ be componentwise bounds for the first and second $u$ derivatives of $(p,q)$. For $p$ use the absolute endpoint difference plus four times the absolute deviation of the middle from their average, and eight times this deviation, respectively. Let $P_*,P_1$ bound $P(u)\xi,P'(u)\xi$ on the unit cube by absolute row sums, assigning zero $q$ variation. The program uses the sum of the larger absolute endpoint values in each row entry for $P_*$. Take $R=.20/C(P_*,P_*)$.

At all three nodes we check residuals below $10^{-8}$ before the numerical allowance of Section 3. Quadratic interpolation of $F(p(u),q(u))$ thus bounds its norm on the full interval by
$$
      3\cdot 10^{-8}+ .0081[C(d,d,d)+3C(d_2,d)] .                         \tag{3}
$$
Indeed the Lebesgue constant is $1.25$ and $\max |u(u-.5)(u-1)|/6<.0081$. At a knot the script checks the sum over columns of the maximum absolute errors from the identity using forward differences of step $a_*=2^{-19}$ in the column directions $P_i$. That sum is below $.0011$. Thus
$$
    \|I-F_pP\|_\infty\le .015+\tfrac12 a_*\sum_i C(P_i,P_i).
$$
Here $.015$ covers the numerical errors and observed discrepancy. For the full interval add
$$
 \frac{C(d,d,P_*)+C(d_2,P_*)+2 C(d,P_1)}8                                \tag{4}
$$
to the larger endpoint bound by linear interpolation. Apply the estimate first to each fixed vector in the unit cube and then take the supremum. Finally add $.20$ for moving from zero correction to the full cube. The script verifies that this derivative bound plus (3) divided by $R$ is below $.92$. Thus contraction and invariance both hold, and continuity follows also within each interval.

In the same cube the script checks the hypotheses on the controls, $|\Delta\ell|<.219$ on each cell and (2). It encloses their values from the middle node with half the first derivative bound plus the cube correction. The test uses an upper bound for $|b\ell'|$, then both endpoints of the interval for $A$ and both endpoints of $[1-2\tanh^2(\max|\ell|),1]$ for $z$. This works by separate concavity of the difference in (2) in $A,z$.

## 3. Spine pairs and numerical allowances

At the middle parameter we compute the spine at six substeps per cell, and at eight equal subdivisions of the terminal rod. Every station has a sampled neighbor within $.097$ in arclength at the actual pose, since $(1+A)\cosh\ell<2.34$. At a given sampled station the partial length and spatial changes from the middle calculation are bounded by
$$
  \mu=\tfrac12 D_d+R D_{P_*},\qquad
  \nu=7.31\,Q_d/2+(T+b)\mu ,
$$
respectively. For the position use $\Gamma=Y-bN$. In particular $N_1$ stays positive at $T$ since its computed middle value exceeds $.99999$ and $\mu<.05$. By (1) a reflected station has arclength $2S_*-S$ in the coordinates measured from the upper entrance. Test all sampled pairs in the same half and across halves whose computed arclength separation is at least $2\pi b-2(.097+\mu+10^{-6})$. Subtract $2(.097+\nu+10^{-6})$ from each computed chord. This gives the lower bound claimed in Section 1. At the first pose use all pairs, adding $2b$ and twice the sample and position error. There $.003$ suffices for position change from the first proposed knot to the true one. Indeed $\|\xi\|_\infty\le 1.2\cdot10^{-8}/(1-.92)$ at the knot and $D_{P_*}<150$ from $R>2\cdot10^{-6}$.

We detail errors to make the finite check reproducible. The exact time nodes are dyadic subdivisions of the indicated fractions with denominator 100. The maximum bisection depth was five. The binary64 values of $q$ differ from the exact nodes by less than $10^{-14}$. The snapped controls are exact, including each finite difference shift since $2^{-34}2^{-19}=2^{-53}$ and magnitudes stay below one. The columns are bounded entrywise by 20. On accepted cubes $A$ lies between $.0029$ and $.864$, $|\ell|<.573$ and $|\Delta\ell|<.208$, so the relaxed bounds $0<A<.91$, $|\ell|<.65$, $|\Delta\ell|<.22$ hold also on the difference segments.

The function `shot` uses two or six substeps per cell, each of length $\delta\le .192$. In the substep variable $0\le v\le1$ set $\ell=\ell_0+Dv$, $|D|\le .11$. For each coordinate row the exact Taylor coefficients of $(U,W,N)$ solve
$$
 (i+1)(U_{i+1},W_{i+1},N_{i+1})=
 (\alpha N_i,\ \sum_{j=0}^i S_j N_{i-j},\
             -\alpha U_i-\sum_{j=0}^i S_j W_{i-j}),
$$
where $\alpha=\delta A/b$ and $S_j$ are the coefficients of $\delta(1+A)\sinh(\ell_0+Dv)/b$. The companion cosh series times $b$ gives the length increments. $Y$ uses the integral of the $U$ series times $\delta$. Terms through degree 26 suffice. With coefficients weighted by $r^j$, the sum of absolute generator norms in the maximum norm is bounded by
$$
        L(r)=.192[.91+1.91\sinh(.65+.11r)].
$$
The summed norms of frame coefficients are bounded by the initial row maximum times $\exp(rL(r))$, by the series recursion or scalar majorization of the ordered integrals. At $r=5$ this factor is below 41, giving tail $<10^{-16}$ at one. The integrated hyperbolic and position series have the same tolerance.

For clarity, the following conservative rounding estimates apply separately to each row.

* The unit roundoff is below $1.12\cdot10^{-16}$. Sine and cosine and their hyperbolic versions use the first 13 terms in Horner form at arguments of absolute value below $.66$. Each coefficient path uses fewer than 60 elementary roundings including reuse of the square, with absolute sum of terms below 2. Truncation is below $10^{-26}$. Allowing also for the input errors gives absolute error below $5\cdot10^{-14}$ per initial function value. This includes the first rotation. In the substep multipliers $\delta,\alpha,\delta(1+A)/b,D$ direct absolute error is below $3\cdot10^{-15}$ each, using $|\mathrm{fl}(\pi)-\pi|<10^{-15}$. 
* For the scaled sinh and cosh coefficient lists allow $10^{-13}$ each for the sum of absolute errors. In fact their starting errors are below $3\cdot10^{-14}$ including evaluation of $\ell_0$ at a substep, and subsequent terms use multiplication by $D$ and division by the next integer. The initial errors propagate by a factor at most $e^{.11}$, perturbing $D$ costs at most $3\cdot10^{-15}e^{.11}$ times the larger scaled initial modulus, and at most 52 roundings per path cost less than $10^{-14}$ in the sum.
* In any truncated recursion the sum of computed coefficient norms of a row is below 3. To check this, $L(1)<.49$ and the initial maximum is below $1.01$. Even bounding each division by one, and multiplying the generator bound by $1+10^{-12}$ with an additional $2\cdot10^{-13}$ absolute allowance, the sum is at most $1.01/(1-.50)$. Therefore substituting these lists in the exact frame recursion, after division by $i+1$, leaves errors summing to less than $10^{-12}$. The generator coefficient errors cost at most $3(10^{-13}+3\cdot10^{-15})$, and each convolution and scaling uses fewer than 70 roundings per term, with absolute sums bounded by $3(.50)$ per component. The effect on the sum of solution coefficients is at most twice this error by the same geometric bound. Final summation of the 27 terms and termwise integration cost below $10^{-13}$ each.
* Exact propagation of the initial frame error preserves Euclidean row norm. Thus at most 72 substeps, each with row error below $4\cdot10^{-12}$ in Euclidean norm including truncation, give a row error below $3\cdot10^{-10}$. This also keeps the initial maximum below $1.01$ as used above. Integrating for positions over $T<4.59$ and forming $Y-bN$ costs less than $2\cdot10^{-9}$ per coordinate in total, including substep summations. The same $2\cdot10^{-9}$ allowance covers every length and residual component.

Consequently the error in the sum of five column discrepancies from the two evaluations per difference is at most $5(4\cdot10^{-9})2^{19}<.01049$. The observed sum is below $.0011$. The remaining majorants use only nonnegative sums and products of magnitudes with the subtractions of the snapped numbers, the small time differences, and the elementary curvature and distance tests. The $10^{-8}$ additions on control widths, $10^{-10}$ reduction of $z$ and $10^{-6}$ additions on distance tests cover rounding there. In particular the derivative majorants use fewer than 500 roundings along any product and sum path, time differences greater than $10^{-4}$, and $2\cdot10^{-6}<R<10^{-4}$. Even charging $10^{-8}$ absolute error in the dimensionless contraction test and $10^{-8}$ in the curvature inequalities leaves the displayed margins.

A direct V8 replay without arguments gave the following results. The SHA-256 of the UTF-8 standard output with final newline was `2e52e0937266cd6e588d9949175481f6e015d9e33bcb406dbe80b6c8fa9465cd`.

| Quantity | Result |
|---|---:|
| Accepted closed time intervals | 192 |
| Maximum total in the contraction and inclusion test | $<.91016$ |
| Maximum $R$ | $<.00005286$ |
| Minimum of $z-A$ and the excess in (2) | $>.04386$ |
| Maximum $\nu$ | $<.23584$ |
| Minimum certified long-pair distance | $>4.1657$ |
| Upper bound for diameter of the first closed layer | $9.22162$ |

## 4. Putting the real fixed metric through the bend

Retain the framed line to abscissa $5.85$ at each end, thus including $.05$ of each straight piece. Its common length is $2(T+.05)$. At every fixed $w<b$ and all distinct stations both ordered inequalities
$$
              |Y(s)+wN(s)-Y(t)+wN(t)|>2w                                 \tag{5}
$$
hold because the whole guide is on the boundary of a solid with tube $b$. The two open normal balls of opposite signs are disjoint. Equality for the smaller radius would put their touching point on the boundary with two distinct feet, whereas each closed smaller ball meets the boundary only at its own foot.

As in [the inner return construction, Section 7](R940-an-exact-inner-return-closes-the-two-long-arms-to-an-annulus-with-both-rolling-signs.md), extend the controls by zero, smooth at small scale and restore the exact two frames and positions by an interior variation of six parameters. The initial frame and position are imposed directly. The six independent variations of the terminal pose exist on any fixed subinterval inside a cell, since $a$ has a positive uniform lower bound there. More explicitly, the infinitesimal axes are the two tangent directions through each station. A functional annihilating them has moment parallel to $N$ along the interval. Differentiating and pairing with $U$ forces its normal coefficient to vanish by $a>0$. The force must then be parallel to the nonconstant $U$, hence zero. The Gram matrix using an interior weight is uniformly invertible. This gives a continuous small correction leaving $a\ge0$ and strict control norm below $1/b$. There is no length correction to make on the framed line. The perturbed spine is no longer needed.

We check uniformity of (5) under this operation. For the two signs $P_\pm=Y\pm wN$ the excess of the squared distance over $4w^2$ between stations $s<t$ is
$$
           2\int_s^t\int_s^v P_+'(u)\cdot P_-'(v)\,du\,dv
$$
or the same integral with signs interchanged. It follows by differentiation. At a cell boundary all limiting controls have the same $\ell$. At $w=b$ the product between controls with values $A_i,A_j$ is
$$
   (1-A_i)(1+A_j)-(1+A_i)(1+A_j)\sinh^2\ell
             =(1+A_j)\cosh^2\ell\,(z-A_i)>0 .
$$
This includes the straight join, where $\ell=0$. The reflected half has the same controls in its running frame. The product is separately affine in the controls, hence remains positive on both convex hulls, uniformly also for $w$ sufficiently close to $b$ from below. Thus all shrinking pairs pass (5) after smoothing and restoration, by the integral above. Separated pairs pass by compactness and first jet convergence.

Choose such a fixed $1<w<b$ and apply the [two-sign version](R940-logarithmic-switches-preserve-both-rolling-ball-signs-on-a-twisting-geodesic-strip.md) of the [geodesic strip theorem](R940-turning-and-twisting-a-whole-geodesic-strip-with-prescribed-end-frames-at-unit-curvature-cost.md) with cost $1/w$. We obtain fixed positive width, an exact common metric and two exact flat seats. These $C^3$ strips may be made arbitrarily close in position and first derivatives to the prescribed frames, with both ordered inequalities on the whole strip.

Use round terminal cylinders of radius $b$ and the hemispheres up to the outward tip marks $(7.305+b)n_{\pm q}\pm HE$. Round the cylinder-hemisphere joins with arbitrarily small first jet error, leaving both tips unchanged. For example in meridian graph coordinates about the join, convolve the radial function in a short interval and restore the smooth parts outside a smaller interval. First choose that interval small, then the smoothing scale much smaller. The absolute curvatures remain at most $1/b+o(1)$, since the original meridian is $C^{1,1}$ with curvature bounded by $1/b$ and the graph slope tends to zero at the join.

On each cylinder flatten a small patch at the inner seat at $5.85$, preserving its point and tangent plane. In coordinates along its tangent plane the original height from that plane is $O(l^2)$ with slope $O(l)$ at distance $l$ from the point. Use a smooth radial cutoff from the plane inside radius $\tau^2$ to the original graph outside $\tau$ satisfying $l|D\chi|+l^2|D^2\chi|\le C/|\log\tau|$. Then the shape operator is bounded in norm by $1/b+o(1)$. Attach a rigid tongue in the cylinder running along the inside from this seat and widening before the complete sleeve from $5.90$. Keep the part close to the seat of constant width, small enough for a planar overlap with the strip. All tongue and terminal shapes are fixed in their own rigid frames. The cylindrical tongue can stay narrow up to a fixed axial distance from the seat, for example to $5.87$. Its width at the flat overlap is chosen after the flattening and strip scales. Take the smoothing and overlap so the retained material has a larger assigned collar.

For detail on (5) across this attachment one may first fix the small flattening, retaining a planar continuation of fixed positive length at the seat. The center line of the tongue is unchanged by the flattening, as are all its normals. The rigid close pairs have the uniform curvature margin and local tangent charts with small slope, giving rolling inequalities at a slightly smaller radius $w'$ with $1<w'<w$. In a graph chart this follows by integrating the two center velocities along straight parameter segments. The ordinary tangent-plane contribution and the mixed terms can equivalently be estimated by the ordinary tangent balls of the complete local graph, whose signed-distance tube follows from the curvature margin on a sufficiently small uniform chart. In detail the ordinary tangent ball inequalities follow by Taylor expansion along plane segments with Hessian norm below $1/w'$. If two opposite open balls intersect for nearby feet, both balls lie on their specified sides over the small chart. Their intersection contains the midpoint of the centers, which is in that chart neighborhood as the feet approach one another. This is impossible. A small further decrease gives strictness.

On the constant-width rectangle across the join use straight parameter segments. The two unmixed pieces of the integral for (5) give nonnegative excesses by the strip result and flatness. On the planar portion both signed velocities equal the constant parameter velocity in the seat frame. Their product against either signed velocity in the strip, divided by squared parameter speed, is at least $1-w'/w-o(1)$ near the join, by the first derivative approximation and curvature bound. Thus the cross terms are positive. Pairs separated from the join on a fixed scale pass by approximation to the reference. More explicitly, as the flattenings and widths vanish, a mixed pair tending to equality can only approach the same seat. With the flattening fixed, all rigid feet **outside** the planar part of the narrow tongue have a fixed positive separation from the limiting strip line, since the center generator toward the sleeve is unchanged and the widened region is separated. One can take the entire cylinder on the sleeve side of the planar length cut for this comparison. For points near the seat use the straight limiting line extended over the flattened graph, whose ordinary and signed inequalities were just proved. For points a fixed distance away use the strict reference inequalities before fixing the flattening. Then make the strip approximation sufficiently good and the planar tongue sufficiently narrow. This order of choices proves (5) at a common smaller radius independent of the small scales. Boundary corners can be rounded in the assigned collar.

The resulting prescribed connected disk is the union of two terminal disks and a single band between them. Its metric is independent of $q$ across both flat identifications. As the small parameters shrink its first jets approach those of $\Sigma_q$ in the pointwise proximity sense of Section 2 of the two-return carrier proof.

## 5. Closed surfaces and simultaneous integral corrections

We first prepare three fixed open patches for corrections. The volumes of the reference parallel solids of radius $b+v$ about the spine are
$$
     2\pi(S_*+1.505)(b+v)^2+\frac{4\pi}3(b+v)^3
$$
for $|v|$ small. This follows by integrating in normal planes, since the odd linear curvature term integrates to zero on each disk. Thus volume, surface area and total mean curvature are constant. For a full-rank variation use three small separate patches of the straight upper cylinder, with abscissas between $5.81$ and $5.84$, on the side opposite the prescribed line. These neighborhoods are identical up to rigid motion for every $q$. Make fixed small smooth changes on two of them, leaving the center points and tangent planes unchanged. In the orthonormal principal frame at the centers set the following three pairs of eigenvalues of the normal differential, for a fixed sufficiently small $\epsilon>0$:
$$
        (0,1/b),\qquad (0,1/b+\epsilon),\qquad(\epsilon,1/b).
$$
This uses a quadratic graph times a compact cutoff. The modified references still have a common tube strictly greater than $w'$ by local curvature and the compact separated-pair margin. The prescribed limiting data are unchanged. The integral changes agree at all poses since the two graph modifications take place on identical pieces and agree with the old surfaces on the patch collars. We can make these modifications first, independently of all strip widths.

Apply the attachment estimate of [the two-return carrier, Section 2](R940-the-two-return-annulus-has-a-closed-sphere-carrier-with-a-thick-initial-window.md) with the modified references. We explain two details of this application.

1. The proof works for the continuously varying references here. On a uniform tube their signed distances vary continuously in $C^1$ on common compact subcharts, by continuity of the foot-normal sets, uniqueness of projection and the common radius. The smooth transverse bases and fields in that proof can therefore be taken separately at each pose by spatial convolution at one fixed small scale. Their dependence on the pose is continuous in every spatial derivative. Local coordinates may be chosen on finitely many parameter windows with the same uniform chart constants. To make the interpolations independent of chart choices, the smoothing kernels on the bases can use ambient distance with a smooth cutoff and normalization to integral one. Equivalently one uses a finite partition in charts and on the parameter windows for the smoothing operators. The bounds on cutoff derivatives, the graph interpolation with error $O(1/|\log\tau|)$, and preservation of the curvature margin under final smoothing are unchanged. They are uniform by compactness. The normal-ball comparison with the reference for separated pairs is at each pose against that pose's reference.
2. The three open correction patches can be restored on smaller open neighborhoods. They are at uniformly positive distance from the assigned regions. On these neighborhoods the logarithmic attachment leaves the reference graph unchanged before the last smoothing. The graph is smooth there, so ordinary smooth cutoff restoration converges in $C^2$. In the strip and sleeve interiors the original $C^3$ maps can likewise be kept, yielding a $C^3$ family continuous in the spatial $C^3$ topology.

We have obtained actual embedded spheres with a uniform tube greater than one and arbitrarily close in first jets to the modified references. The three integrals approach their reference values uniformly, using the volumes at three fixed small parallel distances and the parallel volume polynomial. For a smooth compact normal variation of speed $f$ the first variations of volume, area and total mean curvature (half trace convention) are integrals of
$$
                f(1,\operatorname{tr}dN,\det dN)
$$
against surface area, by differentiating parallel volumes. At the three indicated centers these vectors are independent. Smooth normalized test functions in sufficiently small patches give an invertible matrix, identical in the rigid coordinates at every pose. The inverse function theorem now corrects all three integrals to constant values by arbitrarily small amplitudes continuous over the clock. The strict tube margin persists.

Use the registration in Section 4 of the two-return carrier proof. Transverse identification in small time steps followed by the correction within a spare assigned collar gives the exact material maps on the disk. On the one remaining disk the two area forms differ only in a compact interior region and have equal integrals, since the prescribed disk has a common metric. The relative area adjustment there keeps the prescribed material fixed and makes the whole area element independent of pose. It gives continuity in spatial $C^2$ from the $C^3$ family before registration.

All modifications can be taken small enough for the actual initial diameter to be below $9.223$. The two unchanged terminal tip marks have distance
$$
                2\sqrt{2.4^2+8.31^2\sin^2q}.
$$
This is below $4.9804$ at $.08$ and above $10.9048$ at $.63$. The difference of pair distances divided by two bounds the marked discrepancy from below under every rigid motion, including reflections. Half the excess of the last chord over the whole first diameter gives the asserted Hausdorff bound. These conclusions use the same family of closed surfaces throughout. There is no spectral error estimate here on the complementary disk.
