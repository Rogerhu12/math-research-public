# An asymmetric return with four broad flat crossings on a tapered ribbon

**Proved.** For the same shortened trip there is a smooth embedded closed torus movie with
$$
  D_0<2.650,\qquad \operatorname{reach}>.265,\qquad
  \delta_{\rm mat}>.83,\qquad \delta_{\rm E}>0 .
$$
Both changes hold at the last pose. A negative-curvature waist and four full transverse annuli are exactly isometric with a single metric. At the four axes the straight portions before rounding extend $.034$ and $.012$ on the two sides of the contact. The long side tapers to $.003$ in the critical regions between axes. This asymmetry changes the [third comparison](./R940-weighted-normal-turning-along-a-geodesic-and-a-third-comparison-for-the-flat-spine-tube.md), keeping the old widths on the side used for the marked displacement. The three specified comparisons now admit the initial and round chords. The common metric on the four remaining disks, including comparison with all other markings, is open.

Use the [spine trip](./R940-the-shortened-tilted-trip-has-room-for-a-ribbon-at-the-spine.md), the [development and its notation](./R940-a-flat-spine-ribbon-of-prescribed-width-with-bounded-surface-and-edge-curvature.md), and the [asymmetric separation estimates](./R940-asymmetric-room-at-the-core-and-a-longer-short-arc-test-for-the-rounded-tube.md). Below $D=.034$, $R=.267$. The positive side is the unchanged $z=.012$ side, with $z$ the signed distance in the development. We construct a negative boundary $z=-d$ of variable width. It is important to control the angle of this boundary. A direct interpolation of the width as a function of the original seam parameter could introduce the uncontrolled third derivative of the inclination into the curvature.

## Prescribing an angle in the plane

Work on one quadrant. In the development let $b$ be spine arclength measured away from the nearer axis and let $g=(\alpha-\gamma')/V$ at that center point. The formula for $g$ is unchanged under reversal when the same conormal is used. The unit tangent $E$ and positive conormal $Q$ satisfy $E_b=-gQ$, $Q_b=gE$. We verify $|\gamma'|<.823$ and $0<g<1.56$ on the original branch below. The center speed is above $1.083$ so the half quadrant has spine length above $.85$.

Let $p_0$ be a triangular pulse, zero outside $[.03,.83]$, linear to height $2/.80$ at $.56$ and linear down afterwards. Its integral is one. Smooth by an even nonnegative convolution of mass one and radius below $10^{-7}$. Call the result $p_1$. On each half quadrant independently use
$$
       z(0)=-D,\quad \frac{dz}{db}=m(b)(1+g z),\qquad m=c p_1.
$$
There is a unique $c$ giving terminal value $-.003$ with
$$
          .031\le c\le .031/(1-1.6D).
$$
Indeed before that value is reached $1-1.6D\le 1+gz\le1$. Use continuity, comparison and strict increase with $c$ at the end of the pulse (also by differentiating the scalar equation). This gives smooth dependence when the data are smooth. The middle parts are constant and match, as do the two sides near each axis. Thus $|m|<.087$, the direction of the boundary makes angle $\beta=\arctan m$ with the developed center tangent, and its absolute geodesic curvature is
$$
       \frac{|\beta'-g|}{(1+gz)\sqrt{1+m^2}} .                        \tag{1}
$$
Here the prime on $\beta$ denotes $b$ derivative, with $-.31<\beta'<.16$. At $b\ge .559$ the width is below $.016$. More generally, putting $Z(b)=\int_0^b p_0$, we have
$$
                 d\le\min(D,\ D-.031(.94)Z(b)+.00001).                \tag{2}
$$
This follows by integrating the lower bound and the pulse smoothing error. We first do the estimates without the local replacements near axes, then account for them below.

## Following a ruling to the new boundary

For a ray in the development starting on $Y$ use the components $C,S$ of the unit ruling and signed length $\ell$ as in the development proof. Until $|\ell|=.09$ or the boundary is reached, the foot displacement in center arclength has absolute value at most
$$
                     x_f=1.17|\ell C|.
$$
Indeed the bound from integrating the scalar differential inequality there now has factor
$$
    \frac{\exp(1.6|\ell|/(1-1.6D))-1}{1.6|\ell|}<1.17
$$
with the limiting interpretation at zero. The change in the direction of the conormal is at most $1.6x_f$. Thus $|z-S\ell|\le .98\ell^2$. Since $S>.515$, the negative ray reaches the boundary before length $.09$. The intersection is transverse and unique up to first exit. In fact $dz/d\ell\ge .515-1.6(.107)$, whereas the change of the boundary ordinate per unit ray length has absolute value below $.087/(1-1.6D)$. The estimates can also be applied to any intermediate boundary obtained by scaling $d$ by a constant in $[0,1]$. Positivity of the determinant verified below now gives the full normal-coordinate domain. For example along each scaled boundary the correspondence from ruling labels to feet has nonzero derivative by transversality and the determinant, and degree one by continuation from zero.

Here are details of how the inclination bounds control the width long before the ray enters the region of large principal value. Use boxes $[p,q]$ of inclination and $[l,h]$ of $-p'$ on the first quadrant, reusing a letter for an endpoint. Let $E_0=t(B+C_0)$ in the trip notation. Then
$$
       .925 l\le E_0<.884,\qquad
       p_{\rm actual}=U_0-tC_0+E_0(1-F)
                  \ \le\ .3176+E_0(.66-F).
$$
For the last inequality $C_0/(B+C_0)>.34$. If $.925l>.01$, invert the switch using
$$
  1-\frac{q-.0159}{.925l}\le F\le .66+
  \begin{cases}
    (.3176-p)/.884 & p>.3176,\\
    (.3176-p)/(.925l)& p\le .3176 .
  \end{cases}
$$
For positive $l$ we have also $s\ge .05+l/3$ and $P-s\ge .27+l/3$ from the two zero plateaus and $|h'|\le3$. Use the smaller of the resulting two distance lower bounds multiplied by $1.083$ as a lower bound $b_0$ for the distance from either axis in spine arclength. For $l=0$ use zero. The inverse switch estimates are needed only on the limiting unsmoothed profiles. They retain slack by the roundings indicated below.

Start with length bound $.09$ and foot displacement bound $.107|C|$. Repeatedly use $b\ge b_0-x_f$ in (2), then $|\ell|\le d/(S-.98|\ell|)$ to improve the length bound at the intersection. Improve $x_f$ as well, using the preceding upper bounds on the right. Use six repetitions. The same bounds hold on the scaled boundaries. Thus $|w|\le W$ on the negative part, with $W$ the resulting ray length upper bound divided by the lower bound of $\sqrt{1+a^2}$. For $J=\alpha(1+a^2)+a'$ we need only an upper bound $J_+$ since $w\le0$. Equations (1) and (2) of the development proof then bound the principal norm by
$$
                      \chi=X/(1+RX-WJ_+).
$$

## Bounding the turning boundary

Let $g_f$ denote $g$ at the foot. Take $H=q+x_f(h+3x_f)$ as an upper bound on that inclination, since $V\ge1$. Use $g_f\le1.56$, improving it for $H<.24999$ to $\alpha/(1+Rk(H))$ as before. The sine of the angle from the ruling to the boundary tangent in absolute value is at most
$$
                \min(1,S+(1.6x_f+.087)|C|).
$$
This follows by the sine addition formula, since the angle of the ordinary parallel tangent changes by at most $1.6x_f$. Thus the normal curvature bound is $\chi$ times the square of this last display. Combine it in Euclidean norm with (1) using three cases.

1. Suppose $g_f>1.01$. Then the foot is on the first ramp where $h'>0$ or its smoothing neighborhood. Indeed where $h'\le0$ and $\kappa\le0$, $\gamma'\ge0$. For $\kappa>0$ and $h'\le0$, use $|\kappa|<.45$, $\sin p\ge\sqrt{1-\alpha^2}$, $V>1.083$ in $\gamma'$ to get $g<1.01$. On the first ramp the foot lies within $.377$ of the first axis in seam parameter, where $p>.25$, $k<.55$ and $V<1.18$. Hence $b<.45$ and $\beta'\ge0$. The width angle rotates **toward** the ruling in the increasing quadrant direction. More precisely $C\ge0$ in this direction, and subtracting $\beta\in[0,.087]$ from the original ruling angle cannot increase its sine in absolute value since $S>.515$. When allowing also the change of the parallel tangent, the bound $\min(1,S+1.6x_f |C|)$ follows directly by expanding the sine of the original angle minus the sum of the two signed turns. That sum lies between $-1.6x_f$ and $1.6x_f+.087$, so the adverse contribution is at most $1.6x_f C$. Use $g_f/(1-dg_f)$ for the geodesic curvature bound.
2. For $g_f\le1.01$ with $\beta'\ge0$ use the bound including $.087$, and replace $g_f$ in the first case's geodesic bound by the smaller of $1.01$ and the computed upper bound on $g_f$. This is valid since this upper bound is always above $.16$.
3. For $\beta'<0$ one has $b>.559$, so $d<.016$ and $|\ell|\le .016/(S-.04)$. In fact the first inequality $|\ell|\le .016/(S-.98(.09))$ already makes $.98|\ell|<.04$. Recompute $W$ and $\chi$ with this improvement when better. Use the sine bound including $.087$. In the numerator of (1) allow $.31$ in addition to the bound on $g_f$ from case 2. The denominator is bounded below by one minus $.016$ times this enlarged numerator bound.

There are two useful refinements in case 3. If the entire ruling-start box satisfies $q<.0165$, this case is absent. For then $t>.995$, $E_0>.45$, and the start is at angular distance at most
$$
             .27+\sqrt{.60125(.0165-.0159)/.45}<.299
$$
from the low-inclination axis, by the quadratic switch. On the intervening interval $h<.061$, $k<3.16$, $V<1.845$. The foot displacement is at most $.107|C|<.003$ there. Thus the foot is at arclength below $.559$ from that axis. Using the bound without $.31$ there is harmless.

If $H<.035$, then at the foot $t>.93$ and $E_0>.422$. The foot is in the last decreasing ramp and away from its ends. Indeed $b>.559$ puts it beyond the constant plateau of spine length at most $.27(1.845)$, while at the start of this last ramp the inclination exceeds $.0159+.422(.26)/(2\cdot.74)$. Thus $-h'>1.4$, $h<.34$, and $V<1.85$. Since $\kappa<0$ here, the positive term in $\gamma'$ from $-h'$ gives
$$
 \gamma'/V\ \ge\ R\cdot1.4\cos\gamma/V^2>.10 .
$$
Here $\cos\gamma>.995$ from $Rh<.091$ and $1+Rk>1.083$. Hence use only $.21$ extra over $\alpha/(1+Rk(H))$ in case 3. This proves the stated case distinctions.

### Reproduction and margins

Run [the inclination and width verification](../scripts/r940_the_asymmetric_taper_in_signed_distance_on_a_developed_ribbon.js) without arguments in Node. Use the same box rules as for the fixed-width calculation, here with $1000$ by $110$ boxes, keeping only the upper side of $J$ for the negative part. The extra test for $\gamma'$ uses its two absolute terms. The estimates give
$$
 \begin{gathered}
 |\gamma'|<.823,\qquad g<1.56,\qquad S>.5155,\qquad WJ_+<.396,\\
            \chi<1.831,\qquad
            \max\{\text{three edge curvature bounds}\}<1.852 .
 \end{gathered}
$$
The script's variable $x$ for the upper bound on $X$ uses the same monotonic quotient as in the fixed-width proof. The variables cur0, cur2, cur1 correspond to cases 1, 2, 3 in that order. For additional arithmetic details, the constants used in the inverse switch are $.3848=2r(1-r)$ and the two rounded threshold arguments differ from $r/(2(1-r))$ and its reflection by less than $10^{-6}$, with switch parameter $r=.26$. The branch values there differ by less than $10^{-9}$ since they agree to first order at the true joins. The $.0001$ subtracted in the distance estimates also covers the endpoint square roots: the input errors are below $10^{-10}$ using the minimum nonzero divisor $.01$, so even an error $2\cdot10^{-5}$ in a root is allowed. One can use correctly rounded binary64 square roots, or verify the squared residual below $10^{-13}$ as in the norm evaluations. The other box operations have the same margins as the fixed-width calculation. In the six updates the lower denominators $S-.98|\ell|$ are above $.426$. As a function of the old length bound, the update before taking a minimum has derivative below $.19$ at fixed $d$. The extra contribution through (2) and the foot bound is below $.23$ since $|Z'|\le2.5$. Thus these updates do not amplify accumulated input errors. With bounds $10^{-8}$ for the errors in $S,C$ and the inclination ratios, $10^{-6}$ in the final length and foot bounds suffices. The last shape and edge tests use $1-WJ_+>.60$, $J_+<20$, and $1-dg_f>.94$. Even allowing $.0005$ in the last curvature bounds retains the claimed limits (the actual computed maxima are below $1.8300$ and $1.8510$). Case switches can be taken with the slack above. In particular the special $.0165$ switch is separated from the $b>.559$ condition, and a change of at most $10^{-6}$ in $H$ does not affect the proof of the ramp tests.

One can take limits in these calculations to justify smoothing the original switch. The limiting inclination and first derivative are the unsmoothed ones. The second derivative can take either adjacent value or an intermediate value at a join. All the inequalities used for the second derivative hold also on those intervals of values. At the fixed box edges choose a convergent subsequence in one closed box. The plateau, pulse and ramp comparisons above use strict separations, and all angle and foot estimates depend continuously on the remaining bounds. Equivalently, failure for arbitrarily short smoothings would yield a limiting violation of the estimates with their slack. The positive side of the ribbon retains the preceding fixed-width proof.

## Axes and closed return

The numerical bounds for the original ribbon hold with strict margins. Perform the same axis corrections as in the [first flat-spine tube](./R940-four-noncircular-crossings-on-the-boundary-of-a-thickened-flat-ribbon.md) with $k_*=.32$. The angle prescription uses the actual corrected spine. The total spine length on every partial quadrant and the scalar pulse solution change uniformly by arbitrarily little. Indeed in the rapid portions $g=\alpha/(1+Rk)$ remains bounded and those portions have vanishing spine arclength. Elsewhere the coefficients in the frame equations converge with the derivatives needed for $g$. Thus the scalar equations in base arclength, their terminal normalizations and the angles converge by integration and strict monotonicity. The correction intervals can be chosen well inside the constant plateaus with distance to the associated axis below $.04$ in seam parameter. Their curvature and edge estimates are stable as in the fixed-width proof. The rapid portions are chosen entirely within the zone $b<.02$, where the boundary is constant. On them $h=0$ and the two edge curvatures are bounded by the larger of the endpoint values for $.30\le k\le3.16$ of
$$
              \frac{\sqrt{k^2+\alpha^2}}{1+Rk-.034\alpha}<1.823 .
$$
The same bound covers the principal norm. Foot labels cannot pass through such an interval from outside, by the increasing correspondence proved above and fixed labels in the plateau. This proves the required strict $1.854$ bounds after all modifications.

The asymmetric separation result now gives set reach at least $.533$ and initial core diameter below $2.115$. Take the distance surface at $.267$ and smooth and insert the negative waist exactly as in the first tube proof. To specify labels with variable width on the two faces, map the negative part of the model section from $[-.034,0]$ affinely to $[-d,0]$ and keep the positive part fixed. Smooth this label map around zero, preserving endpoints and using the identity on a smaller neighborhood of zero. For example prescribe derivative one at zero and in a tiny interval around it, interpolate to a positive constant on the remainder by a fixed smooth cutoff, and choose the constant by the required integral. This works uniformly since $d\ge.003$. At full width the derivative is identically one. Use the reflected parametrization on the opposite face and the unchanged angular labels on the two semicircles. Match the derivatives at the joins as in the first tube proof. These choices preserve ordinary section arclength on the constant cores. All operations can be made identical on equally oriented copies of the same profile, giving the quarter-turn match at the round member. The new inner side does not move the two marks on the positive side used for the displacement. We obtain diameter below $2.650$ since $2.115+.534=2.649$ and all additional changes can be arbitrarily small in position. The same $C^1$ and curvature arguments yield reach above $.265$. The final volume variation on a free disk gives the stated simultaneous image change. The rigid sections and exact waist leave four disks as before.

## The three specific comparisons

Make any smoothing or waist insertion supports narrow enough to avoid all marks below. In particular leave a gap of less than $.001$ for smoothing at the join $v=-.034$. Use the notation of the weighted normal comparison linked above, now with $D=.034$. For $v\le-D$ use $\phi=(v+D)/R$, $\xi=-D+R\sin\phi$, $\eta=R(1-\cos\phi)$. For $-D<v<0$ use $\phi=0,\xi=v,\eta=0$. At each mark pair take $d$ to be the smaller of the round and initial chords and $\Delta$ the absolute normal-projection difference of that same pose. Here are the resulting comparisons at $r=.267$.

| $s$ | $v$ | smaller chord | larger chord | $\Delta$ | floor for the output of (1) of the weighted test, in length |
| --- | --- | --- | --- | --- | --- |
| $.113$ | $-.127092$ | $.1650440$ | $.1664253$ | $.2304811$ | $.16671$ |
| $.041$ | $-.0328$ | $.0519807$ | $.0520022$ | $.1001547$ | $.05204$ |
| $.21$ | $-.17$ | $.2562387$ | $.2615281$ | $.2432859$ | $.26190$ |

The chords and $\Delta$ in the table have error below $.0000003$ by the scalar formulas in the weighted test, using its same sine and cosine bounds. The middle row takes the smaller chord in the **initial** pose. For the last column substitute $U=d$ in the right hand side of that test and take a square root. This gives a lower bound on every iterated right hand side with $U\ge d$ by monotonicity, **not** a lower bound on the true intrinsic distance. The initial arcsine bounds are also larger than the larger chords. The specific graph test with $M=4.19$ for the middle row takes its upper bound from the round pose, which now already has the longer chord. Thus these tests no longer exclude equality on the changed input. A uniform test between the registered regions, including all poses, and the actual common disk metrics are still required.
