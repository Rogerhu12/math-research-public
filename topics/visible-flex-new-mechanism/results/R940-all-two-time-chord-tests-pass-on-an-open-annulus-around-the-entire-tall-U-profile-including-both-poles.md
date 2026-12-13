# All two-time chord tests on an open annulus around the high U

**Proved.** Choose the smooth [two-corridor U](R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md) sufficiently near its specified limit. It has a closed annulus $\mathcal A$ of positive width around the **entire** plane profile $P$, including both poles, contained in the common-metric region. For every pair of material points in this annulus and **independent** phases $v,t$,
$$
   |X_t(p)-X_t(q)|\le d_{G_v}(p,q),\qquad G_v=X_v^*e .
$$
The right side uses the full smooth closed surface. In particular all prescribed chords there pass this test with the actual initial metric as target, with no enlargement. Every path between those marks going as high as $|y|\ge H-\delta$ costs more than the target chord by $.10$ for some fixed $\delta>0$. A sufficiently short minimizing path which can challenge the comparison has to stay in the common region. The annulus can be narrower than the full prescribed rigid cap domains. This does not assert the comparison for all the extra cap points or solve the common metric on the missing disks.

## The limiting physical body

Use $B=1.10$, $b=.55$, $H=1.34$, $A=.045$, $F=3.225$ and $L=2A+F+\pi B$. The motion parameter is $h\in[0,F]$. The planar axis has legs of length $\ell=A+(F-h)/2$, two quarter circles of radius $B$, and an intervening bar of length $h$. Its accumulated turn is $\alpha(s)$. In the ideal limit the surface is the round tube of radius $b$ with hemispherical caps, split along its plane profile and extruded by $[-H,H]$ perpendicular to that plane. The side of the extrusion is the flat cylinder over $P$.

Put $a=\pi b$, $p=L-a$, $q=L+a$. The plane loop has length $2q$, consisting in order of the outer arc of length $q$, right end semicircle of length $a$, the reversed inner arc of length $p$, and the left end semicircle. Use its arclength from the left outer rim as a fixed circular material label. These are the limits of the true labels. For a label let $s$ be the foot station on the axis and $\theta\in[0,\pi]$ its angular distance from the outer side. Thus $\theta=0,\pi$ on the two long arcs and on either cap it varies linearly with slope of absolute value $1/b$. The endpoint station is fixed on each cap. Along the two long arcs the increasing arclengths from the left are $s+b\alpha(s)$ and $s-b\alpha(s)$.

In particular the positions used below are explicit. For an outer or inner long arc use $R=B+b$ or $B-b$. On its left half let $u$ be arclength from the left, $\gamma$ the clipping of $(u-\ell)/R$ into $[0,\pi/2]$. Then
$$
 s=u-(R-B)\gamma,\quad \alpha=\gamma,\qquad
 x=-h/2-R\cos\gamma+(u-\ell-\pi R/2)_+,\quad z=B-R\sin\gamma+(\ell-u)_+ .
$$
Reflect the other half. On the right cap the coordinates are $(h/2+B+b\cos\theta,B+\ell+b\sin\theta)$, and on the left reflect.

## A lower bound through every entrance and exit

Fold a rectifiable path by $y\mapsto |y|$. Suppose it reaches $y=H$. Let $i,j$ be the two labels at $y=0$ and $k,l$ the labels at first and last contact with $y=H$. The two side costs are at least
$$
 S(i,k)+S(j,l),\qquad S(i,k)=\sqrt{H^2+\operatorname{dist}_{2q}(i,k)^2},
$$
where the distance is circular arclength. In the middle replace any excursions down the side cylinder by their vertical projections to its edge. This does not increase length. The resulting path stays on the translated upper half, including its edge.

On the half tube use the same station and angle, measured toward the inside through the upper half. Its metric is
$$
 (1+b\kappa(s)\cos\theta)^2\,ds^2 + b^2d\theta^2 .
$$
On a half cap keep $s$ at the end station and take $\theta$ to be spherical distance from the outer rim point divided by $b$. This agrees on the joining semicircle and on the plane profile. Thus the angular length element $b|d\theta|$ is still a lower bound there. With $\beta$ the largest angle visited, the longitudinal element on the tube dominates $|d(s+b\cos\beta\,\alpha(s))|$ since $\kappa\ge0$. The two coordinate bounds hold in Euclidean norm, also on caps by constancy of the first coordinate. They integrate across the joins by local Lipschitz continuity and the common restrictions there. The total angular variation is at least $2\beta-\theta_k-\theta_l$. Hence a lower bound for the middle is
$$
 T_h(k,l)=\min_{\max(\theta_k,\theta_l)\le\beta\le\pi}
 \sqrt{( |s_k-s_l|+b\cos\beta\,|\alpha_k-\alpha_l| )^2
              + b^2(2\beta-\theta_k-\theta_l)^2}.
$$
The first entry is nonnegative by $\kappa\le1/B$ and monotonicity of $\alpha$. In particular it decreases with $\beta$ and the second entry increases.

The test is on four independent circular labels, the intrinsic source parameter $h$, and another target parameter $h'$:
$$
 S(i,k)+T_h(k,l)+S(j,l) - |P_{h'}(i)-P_{h'}(j)| .
$$
The following bound includes paths that enter on a cap, leave on a different cap, travel partly down the wall or switch between the two halves of the original surface. In particular there is no assumption that the shortest crossing goes straight over a transverse semicircle.

## Complete continuum estimate

The [checker](../scripts/r940_check_all_times_all_plane_profile_chords_on_the_tall_U_against_every_path_using_either_upper_half.js) uses $N=400$ equal loop intervals, $K=48$ equal parameter intervals including both endpoints, and $J=64$ equal maximum-angle intervals. On each admissible angular interval it takes the longitudinal entry at its upper end and the angular entry at the lower end raised to the admissible lower limit. It minimizes the resulting norm over intervals and **source** phases, and separately maximizes the chord over **target** phases. Adding the two $S$ terms and minimizing over $k,l$ requires two successive minimum-of-sums matrix products. These enumerate all four labels, with no stationarity restriction.

Here are the continuum errors.

* Each side cost is 1-Lipschitz in each label, as is the target chord. The middle bound is also 1-Lipschitz per label. On the outer long arc the derivative ratio $(1+b\cos\beta\,\kappa)/(1+b\kappa)$ is at most one. On the inner arc only $\beta=\pi$ is possible. On a cap an increase in its endpoint angle can require increasing the old minimizing $\beta$. Take the larger of that endpoint angle and the old $\beta$. The longitudinal entry can only decrease, and the increase in the angular entry is at most $b$ times the change in endpoint angle. A decrease of the endpoint angle permits the old $\beta$. This proves the assertion across each arc and hence on the circle. The four roundings cost at most $4(2q/N)$.
* The physical speed in $h$ for a fixed label has norm at most $1/\sqrt2$ by the displayed coordinate formulas. On a left quarter circle the two derivatives are $(-1+\sin\gamma,-\cos\gamma)/2$. They vanish on the bar. Thus the chord costs at most $1.415 F/(2K)$.
* For the middle bound the angles of fixed labels and the angular search domain are independent of $h$. At fixed $\beta$ the projected coordinate $s+b\cos\beta\,\alpha$ has speed at most $1/3$ on an outer arc since $|\partial_h\alpha|\le1/(2(B+b))$. On the inner arc it is constant by $\beta=\pi$, and it is constant on a cap. Thus minimization costs at most $(2/3)F/(2K)$.

For the arithmetic bound the script needs only ordinary binary64 operations and comparisons. The literal for $\pi$ errs by less than $10^{-15}$. Sine and cosine are summed by the successive alternating Taylor terms through degrees 25 and 24 on $[0,\pi]$, with truncation below $10^{-12}$ by the next term. For clarity, every term uses fewer than 60 elementary arithmetic operations from the supplied angle, the sum of absolute terms is below 24, and $2^{-52}$ times $100\cdot24$ is below $10^{-12}$. Before evaluating those polynomials the coordinate formulas have absolute error below $10^{-11}$, using quantities of magnitude below 32 and divisors at least $.55$ in forming the phase coordinates. Branches agree at the joins, with one-sided slopes bounded by 4 in the relevant scalar parameters. Thus $10^{-8}$ per coordinate including the angular values is ample. The angle skip allows $10^{-7}$, so no admissible bin can be missed. For either entry of a norm the resulting absolute error is below $10^{-6}$ by addition and multiplication of the displayed quantities. Taking the norm is 1-Lipschitz on the vector. Squaring and adding the computed entries contributes less than $10^{-11}$ to the squared norm and thus less than $4\cdot10^{-6}$ to the norm even near zero. The separate bisection from 0 to 64 has 34 steps. Comparisons with a rounded square shift its root threshold by less than $10^{-6}$ on this range, by the relative square error. Minimum and maximum preserve sup error. The reserved $.001$ covers all arithmetic including all final additions and output rounding.

The default run in V8 using the single script (or run with Node, no arguments) made $94\,518\,060$ angular comparisons. The minimum table gap before continuum losses was above $.3677$, at grid labels 21 and 179. The combined loss including arithmetic was below $.2411$. Thus every path in the stated class has excess **greater than $.126$**. The single JSON output with LF has SHA-256
`3da6244e0d2e16200419613f80e702fcd662ef9a22756e1859d9608828c8e275`.

The large transverse height matters. For instance in the round, unextruded limit, take initial $h=0$ and stations $s=1.78$ on both sides. The half section costs $\pi b<1.73$. Moving those same arclength labels to $h=F$ gives a chord exceeding $1.8$ by the coordinate formulas. Keeping that geometry would obstruct even the two center curves.

## From the ideal cost to the smooth closed body

There is a $\delta>0$ so that for sufficiently close smooth constructions any path between plane labels with $|y|\ge H-\delta$ somewhere has excess above $.11$. Otherwise take a sequence approaching the ideal geometry and $\delta\downarrow0$. The paths of bounded length can be parametrized with bounded speed. Subsequence convergence of the parameters and uniform convergence of the paths give a path on the limiting physical surface, reaching $|y|=H$ after folding. The labeled endpoints and target chords converge by the construction. Lower semicontinuity of length contradicts the bound just proved. The same argument permits sufficiently small changes of the geometric parameters, for instance the addition of a short common central bar, provided the limiting profiles and labels are unchanged.

For paths confined to $|y|<H-\delta$, one must control possible small decreases of length off a geodesic. Here is the required control. First choose the round smoothing in the construction, then take the stretching interval sufficiently small at fixed smoothing, and finally narrow the inserted strips. In this low region use coordinates $(r,Y)$, $r$ arclength on the actual plane loop, $Y$ the actual signed ambient height. For any prescribed $\epsilon>0$ we can arrange
$$
             G\ \ge\ (1-\epsilon Y^2)\,dr^2+\tfrac14\,dY^2.       \tag{1}
$$
Indeed on the unstretched smooth body use Fermi coordinates $(r,\rho)$ from the plane loop. The reflection makes this a geodesic and its metric is $d\rho^2+J^2 dr^2$ with $J=1+O(\rho^2)$. The old ambient height $y$ satisfies $\partial_\rho y=1$ at zero. The inverse of the stretch on $[0,H-\delta]$ has derivative at most $\eta/\delta$ by convexity, since it sends $H$ below $\eta$. Thus $|\rho|\le 2\eta |Y|/\delta$ and the additional positive tensor $(\mathcal S'(y)^2-1)dy^2$ of the stretch $Y=\mathcal S(y)$ dominates $\tfrac12 dY^2$ for small stretch interval $\eta$. These low regions cover just this one coordinate cylinder, by the old compact embedded plane intersection and monotonicity in $\rho$.

On the tube these Fermi transverse lines are precisely the old transverse profiles. At the inner replacement and splice, the expansion in the linked proof in the transverse parameter $v$ gives $Y=v+O(v^3)$, $Y_r=O(v^3)$, positive quadratic coefficient in $G_{rr}-1$, cross entry $O(v^2)$ and $G_{vv}=1+O(v^2)$. This proves (1) after narrowing, also on the tapered logarithmic part, for the true $Y$. At the outer replacement the quadratic coefficient of $G_{rr}-1$ has absolute value at most the curvature of the plane arc times the original stretched transverse curvature at its center. The latter is $1/(b_*\Lambda^2)$ and can be made arbitrarily small before narrowing. This follows directly by writing the displacement from the tangent line as $Q(r,v)Nv^2/2+O(v^3)$ with $Q=(1-\chi(v)\zeta(r))/(b_*\Lambda^2)$ using the smooth end taper $\zeta$ and the transverse cutoff $\chi$. Again the cross entry is $O(v^2)$ and the $Y$ estimates are the same, giving (1). The small integral corrections are supported high up, outside this low region. The change of material labels fixing the plane does not affect the inequality in physical coordinates.

For a path of length $d\le10$ parametrized at unit speed with ends on the plane, (1) gives, for small enough $\epsilon$,
$$
 |r'|\le 1+2\epsilon Y^2-\tfrac18 |Y'|^2.
$$
Use $\int Y^2\le d^2\int |Y'|^2$ by integration from the endpoint. With $200\epsilon<1/8$ the length is at least the shorter plane arclength and strictly greater if the path leaves the plane. Longer paths already cost more than the shorter arclength, which stays below 9. The plane loop itself has identical arclength labels in every phase. Hence the cost is at least the target chord, also for the low paths.

Finally take the chosen smooth movie, with an open neighborhood of the entire loop having a common metric. If no positive annular width passed the chord test, violating pairs approaching the plane would have minimizing paths with a subsequential uniform limit at some source phase. Their target chords also converge. The limiting path must attain equality and therefore lies entirely on the plane by the high and low estimates. Compactness places the preceding minimizing paths inside the open exact region for all sufficiently late indices. Their lengths are identical there in the respective target phases, a contradiction. The high-path excess remains greater than $.10$ after decreasing the width by the same compactness argument. This proves the result.
