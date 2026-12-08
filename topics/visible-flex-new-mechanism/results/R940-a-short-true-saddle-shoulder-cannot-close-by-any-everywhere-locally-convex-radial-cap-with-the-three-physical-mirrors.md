# A whole meridian length gap after the short true saddle shoulder

Consider the fixed changed-waist sphere construction with its real $R=300$ circular seat, hard halfheight $1.08$, and nominal strong-section angle modification. Keep the two vertical coordinate reflections and the upper/lower reflection as actual symmetries of the bare embedded carrier, with their indicated material actions. Keep its true two radial saddle shoulders of width $.43$. If an additional common radial collar of width $w\in[0,.02]$ is used, suppose it is a true immersion with the required curvature bound. This premise does not infer that a numerically reconstructed $.02$ collar is exact. Assume also that the weak and strong axis points and both poles used below remain in the decorated initial image, as in the preserved seat construction.

Suppose the rest of the upper disk is a radial metric about one regular pole, begins at the same latitude in the two mirror sections, and is locally convex throughout in a consistent normal orientation. Strictly positive intrinsic curvature in the whole interior implies the local convexity hypothesis. The same sign conclusion holds for a semidefinite second fundamental form in one continuous normal orientation, allowing flat intervals. A disk with sign-changing shape, a differently placed shoulder, or an immersion without the physical mirrors requires its own argument.

Under these hypotheses the prescribed thickness $\operatorname{reach}\ge D_0/10$ is impossible. The statement allows every radial profile on the proposed cap, not just the polynomial positive profile used in the [physical Cauchy trial](R940-all-harmonic-loads-and-one-normal-Hessian-determinant-test-the-complete-positive-cap-with-its-physical-Cauchy-rim.md).

## Endpoint data without a numerical terminal trace

The genuine waist halfwidths obey $A>4.1382$ and $b<1.0225$. The changed strong-section curvature exceeds 1 on an open part. Hence its unchanged points give $D_0/10<1$ by the focal bound. The opposite strong-axis boundary points give $D_0/10\ge2A/10>.82$. The reflected poles consequently have upper pole height $y_p<5$. Only these preserved parts are needed for the diameter estimates. See the [true changed waist and short shoulder](R940-the-first-saddle-shoulder-of-a-thick-circular-seat-has-a-quantitative-characteristic-range-and-the-full-changed-arc-develops-through-the-weak-wavefront.md) and the [long-shoulder diameter estimate](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md).

On the first $.43$ the established world position error relative to a straight vertical extrusion is below $.013109$. The established bound on the vertical meridian's normal curvature is $319.52(.12v)^2$, whose integral is below $.122$. On the additional unit-speed material geodesic of length $w$, the curvature bound gives additional turn at most $.02/.82<.0244$. Its horizontal displacement is at most $.02\sin(.15)<.003$. Thus at the start of the upper cap the strong horizontal coordinate $A_e$ exceeds $4.12$ and the weak coordinate $b_e$ is below $1.04$. Both meridional headings have absolute angle from upward vertical below $.15$. Writing $Y=1.08+.43+w$, each axis height is in $[Y-(.43+w)(.15)^2/2,Y]$. The two heights differ by less than $.006$. In the case $w=.02$ both exceed $1.524$. For all $0\le w\le.02$ they exceed $1.50516$.

## The two complete mirror arcs

The intersection along the weak material mirror is a simple regular Jordan curve. Reflection in $z=0$ and reflection in $y=0$ each reverse its traversal and its plane orientation, so all four quadrant arcs have the same signed turn. The curve crosses the positive $z$ axis at the waist with upward tangent; it encloses the coordinate origin, since the only crossings of the middle line are the two waist points. Extra crossings would identify distinct reflected material points, contradicting embedding. At the north pole the tangent is horizontal and directed toward the negative $z$ side. The turning theorem gives a total signed turn of $-\pi/2$ on each quadrant when headings $\theta$ are measured from $+y$ toward $+z$. This rules out an extra full turn on the positive cap.

A mirror meridian is an intrinsic geodesic and is a planar curve. Its acceleration on the locally convex cap has a fixed scalar sign relative to the continuous planar normal. Therefore its heading is monotone from the rim heading $\theta_e\in(-.15,.15)$ to $-\pi/2$. In particular $y$ is nondecreasing on this cap arc. For every such heading,
$$
 1\le -\sin\theta+C\cos\theta,\qquad
 C=\frac{1+\sin(.15)}{\cos(.15)}<1.164 .
$$
For unit speed this gives the exact integrated bound $L_{\rm weak}\le b_e+C(y_p-y_{\rm weak})$. There is no footprint restriction in this estimate; the initial outward bulge permitted by $\theta_e$ is included.

Let $H=y_p-y_{\rm weak}$. The strong arc joining its own rim point to the same pole has chord lower bound
$$
 L_{\rm strong}\ge \sqrt{4.12^2+\max(0,H-.006)^2}.
$$
The difference between this lower bound and $1.04+1.164H$ is decreasing for $H\ge0$, since the slope of the square root is at most one. For $w=.02$, take $H\le3.476$: the difference exceeds $.3005$. For every $0\le w\le.02$, take $H\le3.49484$: the difference exceeds $.2907$. These comparisons can also be checked by squaring the two positive sides. The exact radial metric would give $L_{\rm strong}=L_{\rm weak}$, a contradiction.

The geometric conclusion is about an exactly mirror-symmetric closed realization. The separate fine Cauchy calculation retained an actual closed-pole world representation and reduced its sampled log Gram peak from 1.79999 to .449055 at iteration 55. At that point the actual curvature reached 1.54533 and the least Gauss curvature was $-.35761$, with twice the maximum radius 9.65484. Further finite descent of the integrated objective to iteration 100 gave log peak .476878 and least Gauss curvature $-.38478$. The independent gradient comparison was .00814984193095 against .00814984194076. Source `2d607ba9690dbd3b14af07897db029aad7a0c89e`, trigger `08d8789147216427141d1db06cd6ece0b092cfa2`, run 48124698275, job 147684452282, artifact 16198025238 (901753 bytes, SHA256 `7ad92a98aae86105a774e6596ad38af2f412c729544c09379acf573a529eb00a`). This physical field is retained as a mixed-curvature construction input. It supplies no exact positive cap and is not a geometry certificate. The preceding length argument is independent of these approximations.

## A quantified reverse turn required of a mixed return

Use the heading convention above, and now allow arbitrary signed meridian curvature between the weak rim and the pole. Set $U=\int(\theta')_+\,d\ell$. The signed quadrant turn still fixes the lifted endpoint at $-\pi/2$. With $\delta=.15$, the entire heading then lies in $[-\pi/2-U,\delta+U]$. Put $v=(\delta-\pi/2)/2$, $z=(\delta+\pi/2)/2$ and $m=\cos(z+U)$. For $U\le .14$, projecting the weak chord onto the unit direction with angle $v$ gives
$$
 -b_e\sin v+H\cos v
 =\int\cos(\theta-v)\,d\ell
 \ge m L_{\rm weak}+r\{I-m(\pi/2-\delta)\},
 \qquad I=\sin(-\delta-v)-\sin(-\pi/2-v).
$$
Indeed the heading must cross every value in $[-\pi/2,-\delta]$; $\cos(\theta-v)-m\ge0$ everywhere and $|\theta'|\le1/r$ bounds its rate on this necessary crossing. For a precise one-dimensional argument, integrate the nonnegative function of the heading against $r|\theta'|d\ell$ and use the fundamental theorem on a primitive between the endpoint headings. No monotonicity is required.

Here $I>1.28962$ and $\pi/2-\delta<1.42080$. Substitute the strong-axis chord lower bound for $L_{\rm weak}$, $r\ge.82$, $b_e<1.04$ and $H\le3.49484$. The weakest comparison occurs at the largest $H$: the slope of the chord term multiplied by $m$ is at most $m\le\cos z<\cos v$. It also occurs at the smallest allowed $m$ since the strong length is larger than $.82(\pi/2-\delta)$. Even at $m=\cos(z+.14)$ the necessary right side exceeds the available chord projection by more than $.0158$. Thus every such exact mixed return needs $U>.14$ radians after the prescribed shoulder. At $w=.02,\ r\ge.941,\ D_0\le9.62$ the same expression gives $U>.189$ radians. An arbitrary inclusion of negative target curvature does not ensure this geometric turn.
