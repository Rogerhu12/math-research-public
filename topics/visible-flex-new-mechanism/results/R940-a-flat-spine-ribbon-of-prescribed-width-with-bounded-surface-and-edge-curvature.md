# A flat spine ribbon of prescribed width with bounded surface and edge curvature

**Proved.** Use the [shortened trip](./R940-the-shortened-tilted-trip-has-room-for-a-ribbon-at-the-spine.md) and [the tilted frame notation](./R940-four-complete-rigid-meridional-annuli-on-a-moving-tilted-waist-through-a-round-member.md). With $R=.267$ take the spine $Y=G+Rn$. Around it there is an immersed **flat** surface ribbon occupying exactly $.012$ on each side in signed intrinsic normal distance, with principal norms below $1.85$ and both boundary curve curvatures below $1.82$. The width does not have to shrink under smoothing of the switch. Global separation and closing the rounded tube are separate issues.

## Development and shape

Use $p,k,h,\alpha,\gamma,V$ as in the tilted trip, including $n'=kT-hU$, $h=-p'$, $\alpha=.95$. Denote the signed ruling ratio by $a=h/k$. Define
$$
 \mathcal X(s,w)=G(s)+w(U(s)+a(s)T(s)),\qquad
 \mathcal Y(s,w)=\mathcal X(s,w)+R n(s).
$$
The common normal is $n$. In the orthogonal pair $T,U$, the two columns of $d\mathcal Y$ are
$$
 (1+Rk+w(\alpha+a'),-Rh-w\alpha a),\qquad (a,1).
$$
Put $X=k(1+a^2)$ and $J=\alpha(1+a^2)+a'$. The determinant is $1+RX+wJ$ and the normal differential has rank one, with nonzero principal value
$$
                           X/(1+RX+wJ).                                \tag{1}
$$
Indeed the differential kills $(a,1)$ and sends the first column to $k(1,-a)$. These statements include the $R=0$ version for $\mathcal X$. To develop $\mathcal Y$ into a plane use a frame $T_*,U_*$ with $T_*'=-\alpha U_*,U_*'=\alpha T_*$. Integrate the planar velocity $(1+Rk)T_*-Rh U_*$ and add $w(U_*+aT_*)$. This produces exactly the displayed columns. Work on the cover for angular coordinates.

In the development the center curve has speed $V$, geodesic curvature magnitude $g=|\alpha-\gamma'|/V$. Relative to its positive tangent and unit left normal, the unit ruling has components
$$
       C=\frac{a}{V\sqrt{1+a^2}},\qquad S=\frac{1+RX}{V\sqrt{1+a^2}} .
$$
In particular it points to the positive side. We use $g<1.6$ and $S>.515$ verified below.

## Obtaining the required edges in the development

In the planar development use local signed distance $z$ and arclength $b$ of the normal foot on the center curve. Continue these coordinates along a ruling from its center. Write $\ell$ for signed length along it. For $|\ell|\le .025$ and $|z|\le D=.012$ the foot displacement obeys
$$
   |b(\ell)-b(0)|\le 1.07|\ell C| .
$$
In fact its absolute derivative is bounded by $(|C|+1.6|b(\ell)-b(0)|)/(1-1.6D)$ by the planar normal-coordinate formula. Integration gives the claim since $\exp(1.6\cdot.025/(1-1.6D))/(1-1.6D)<1.07$. The angle of the normal can then change by at most $1.6\cdot1.07|\ell C|$. Thus $dz/d\ell$ is positive, and integrating its difference from $S$ gives $|z-S\ell|\le 1.6\cdot1.07\ell^2/2$. Since $.025(.515-.025)>.012$, both signed edges are reached. Throughout,
$$
             |w|\le W:=D/(\sqrt{1+a^2}(S-.025)).
$$
The construction of $b,z$ uses only planar data and short continuation, so one may verify positivity of the immersion determinant on the resulting part afterwards. We obtain $W|J|<.156$ below. For every fixed $z$ the map from the starting point on the center curve to the foot has positive derivative by the determinant and positive transverse derivative. It has degree one on a period by continuation from $z=0$. Thus this is an entire ribbon in normal coordinates, without any global injectivity assumption about the planar development.

At an edge, let $g_f$ be the magnitude of geodesic curvature of the center at the foot. The intrinsic edge curvature is at most $g_f/(1-Dg_f)$, by the parallel curve formula. Its tangent is the developed center tangent at the foot. Its angle from the initial tangent changes by at most $.046|C|$. The absolute sine of its angle to the ruling is therefore at most $\min(1,S+.046 C^2)$, by the sine addition identity. Since the ruling is the null direction of the second form, its spatial curvature is bounded by
$$
 \sqrt{\left(\frac{g_f}{1-Dg_f}\right)^2+
       \left(\frac{X}{1+RX-W|J|}\right)^2\min(1,S+.046 C^2)^4}.       \tag{2}
$$

## Bounds on the whole input

It suffices to verify the first quadrant and use reflection. The following inequalities hold there through sufficiently small smooth switch convolution, by $t\le .997$, $B<.582$ and the explicit shape of the switch:
$$
 .0159\le p\le .91,\quad 0\le h\le.966,\quad |h'|\le3,\quad
 h^2\le6(p-.0159).
$$
For the last one integrate to the constant low plateau. On the first ramp where $h'>0$ the unsmoothed switch has $F\le .26/(2\cdot.74)$. There $p>.25$. If additionally $h>.70$ then $t(B+C_0)>.70(1.25)(.74)$, giving $p>.54$ since the terminal inclination is at least $.0159$. Thus throughout we can use $h'\le0$ if $p<.25$ or if both $p<.49$ and $h>.70$. The strict separations give the same implications through sufficiently small smoothing (the derivative of the smoothed function averages the old derivative).

Use [the bound computation](../scripts/r940_curvature_of_a_flat_spine_ribbon_on_the_tilted_quadrants.js) in binary64, Node without arguments. The $2000$ by $110$ boxes are in $p,h$, with the inclination subdivision quadratic to resolve small values. It gives
$$
 g<1.56,\quad S>.5155,\quad W|J|<.155,\quad
 \frac{X}{1+RX-W|J|}<1.841,\qquad (2)<1.810 .
$$
Here are details of the enclosure. The interval for $k$ comes from its one minimum at $U_0$, and $\kappa=(\alpha-\cos p)/\sin p$ is increasing. For $g$ use
$$
 \gamma'=R(Rhk'-(1+Rk)h')/V^2,\quad k'=-\kappa h/\sin p .
$$
In boxes below $.25$, $\gamma'\ge0$. Use the larger endpoint magnitude of $\gamma'-\alpha$ with lower bound zero for $\gamma'$ and the triangle upper bound. For other boxes use the triangle inequality. For $|J|$ use $a'=(h'-ak')/k$ with the better sign of $h'$ above and omit $-ak'$ from the upper bound if $p<.3175$. For $X=k+h^2/k$ use convexity in $k$ for the upper bound and independent lower bounds in the two terms. For $|C|$ use monotonicity of $a/\sqrt{1+a^2}$. In (1) increasing the numerator variable $X$ simultaneously in both places increases the quotient, since $W|J|<1$. The first bound on $g$ and the bound on $S$ are computed independently of the foot estimates. This permits their use in the same loop for (2).

For $p$ boxes with upper endpoint $q<.19$, the inclination at the foot is at most
$$
          H=q+.029 |C| (h_{\max}+.09 |C|).
$$
Indeed the foot arclength displacement is below $.027|C|$ for nonzero $C$, $V\ge1$, and the variation of $h$ per unit seam parameter is at most $3$. The assertion for zero $C$ is immediate. This still gives $H<.25$. The small-inclination bound $0\le\gamma'\le1.3$ of the tilted trip gives $g_f\le\alpha/(1+Rk(H))$ using the decrease of $k$ there. Use $1.6$ on all other boxes.

For reproducibility, the smoothness sign tests are applied only when the entire box meets the indicated weak or strict inequalities with a spare gap in the switch proof. In the quadratic skip test $h_{\min}^2>6(q-.0159)$ the true admissible data have a gap since the actual minimum is above $.015907$ and $|h'|\le 3$. The inclination cells containing $U_0$ use the explicit lower bound $.31224$. Rounding allowances below $10^{-5}$ suffice for the reported inequalities. In detail one may enlarge each elementary range endpoint $p,h$ by $10^{-13}$, sine and cosine by a further $10^{-13}$ (series remainders below $1/21!$, under 60 operations and sum of absolute terms below 2). The checked square roots on arguments giving roots above $.1$ cost less than $10^{-12}$ in addition to their input errors. The initial quotients $k,\kappa$ then have absolute errors below $2\cdot10^{-10}$, using $\sin p>.0158$ and quotient magnitudes below $3.2$. The ratio $a$ and bounds on $X,V,\sqrt{1+a^2}$ have errors below $4\cdot10^{-9}$ using $k>.312$. In the term $|\kappa|h/\sin p$ one can use absolute error below $2\cdot10^{-8}$, and magnitude below $202$. For the product by $a$ in $J$ the latter crude magnitude already gives error below $4\cdot10^{-6}$ after division by $k$. Its contribution to the product by $W<.026$ is below $2\cdot10^{-7}$. Using $S-.025>.49$ in that bound and $1-Dg_f>.98$ in (2) keeps final errors below $10^{-5}$. The bounds have slack also relative to the looser stated curvature limits.

At a constant plateau $h=0$ the rulings are the normal lines in the plane development, so $w=z$ and $C=0$. A useful variant there is to replace the original $k$ by any smooth positive function in $[.30,3.16]$, still with $h=0$ and the same frame equations. Then the principal norm is $k/(1+Rk+z\alpha)$ and the edge curvature is $\sqrt{k^2+\alpha^2}/(1+Rk+z\alpha)$, below $1.82$ even at $z=-.012$ by direct substitution at the endpoints. This estimate does not use derivatives of the replacement. On the core, where the replacement is constant, the ruled ribbon and every circular rounding normal to either edge are carried by the frame as rigid patches.
