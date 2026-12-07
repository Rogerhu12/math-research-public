# A fixed equal-meridian sphere with both complete shoulders and caps retains the normal tube

Use the [fixed .105 shoulder, .28 return and translated spindle construction](R940-a-fixed-height-bracket-matches-the-two-complete-meridians-without-changing-the-retained-racetrack-side.md). At every cap height $t\in[.08,.09]$ the entire undecorated physical sphere has reach at least $.944$ and diameter below $9.418$. Choose the first height in that bracket that equalizes the two mirror meridians. On this single sphere insert the original radius-$1.04$, depth-$.055$ inward panel and move it along the original radius-$300$ seat through arclength $4.00$. Every decorated body has reach at least $.943$, and the marked chord witness exceeds $2.88757$. In particular the full geometry, both exact saddle pieces, both exact anisotropic positive pieces and the exact equality of the two mirror lengths hold on the same fixed reference. Equality of the first fundamental form to a rotational metric on the two intervening annuli remains open.

Write $r=.944$, $K=[-3.16,3.16]e_y$, $C=X-rN$, and $\Pi$ for nearest projection to $K$. We verify $|\kappa_i|<1/r$ and $N\cdot(C-\Pi C)>0$. The [convex-spine normal-tube theorem](R940-positive-support-from-a-convex-spine-on-the-inward-parallel-controls-the-normal-tube-of-a-non-star-shaped-closed-surface.md) then gives a degree-one projection on every normal layer, and the radii along each convex-spine ray increase strictly with the offset. These facts prove the full normal injectivity. The reflection producing the lower cap preserves both tests.

## The complete shoulder and its return

On $0\le v\le.28$, the 560 rational slabs of the [fixed cutoff bound](../scripts/r940_bound_the_full_cutoff_shoulder_curvature_and_vertical_capsule_transversality_by_one_dimensional_exact_rational_inequalities.py) give $|\kappa_i|<1.055$ and horizontal planar support larger than $1.010$. For the latter use the actual height-level tangent, subtracting its vertical motion in the material $s$ derivative. Its outward planar normal is $N_h/|N_h|$. The inward center lies at a height inside the spine interval. Thus
$$
 N\cdot(C-\Pi C)
 = |N_h|\bigl(X_h\cdot N_h/|N_h|-r|N_h|\bigr)>0.
$$
The same test holds on the unchanged straight cylinder. Its minimum planar support exceeds $1.022$.

Here are coarse independent diameter bounds for the complete replaced shoulder. Relative to its straight comparison, the position moves by less than $.363(.28)^4<.00224$. The two tangent columns change by less than $.005$ and $.057$, respectively. For the second use $1.45(.28)^3+(1.875/.175)\,.363(.28)^4$. Their cross product changes by less than $.063$, so normalization changes the unit normal by less than $.14$. The old planar inward parallel at radius $r$ lies in the rectangle of halfwidths $4.139-r$ and $1.023-r$. The new center consequently has horizontal norm below $\sqrt{(4.139-r)^2+(1.023-r)^2}+.00224+.14r$ and absolute vertical coordinate below $1.36+.00224+.14r$. These give $|C|+r<4.61$. Directly $|X|\le\sqrt{4.139^2+1.023^2+1.36^2}+.00224<4.49$.

## Retained nonconvex side

The [complete nonconstant-arc reference](R940-the-first-saddle-shoulder-of-a-thick-circular-seat-has-a-quantitative-characteristic-range-and-the-full-changed-arc-develops-through-the-weak-wavefront.md) already supplies the focal bounds, $|X|<4.707$ and $|C|+r<4.707$ on the retained original surface. For the latter bound its closed interior contains each inward ball and its entire centrally symmetric diameter is below $9.414$. We check transversality to the same spine used on the inserted pieces.

Let $H(\alpha,y)$ denote the support of the inward geometric core at horizontal bearing $\alpha$ and core height $y$. The actual surface is its $.947$ outward parallel. In its support chart, $N=(n,-H_y)/\sqrt{1+H_y^2}$ with horizontal component in direction $n=(\cos\alpha,\sin\alpha)$ and the last displayed component understood as the vertical coordinate. The inward center is the $.003$ outward parallel of the core. If $|C_y|\le3.16$, its required scalar is $H/\sqrt{1+H_y^2}+.003/(1+H_y^2)>0$ on this chart. If $C_y>3.16$, the scalar becomes
$$
 \frac{H-(y-3.16)H_y}{\sqrt{1+H_y^2}}+.003 .
$$
For $y<3.16$ the premise implies $3.16-y<.003$, and $H>0$ suffices. For $y\ge3.16$, $H_y\le0$ gives positivity directly. In the remaining case $H_y>0$, the complete support interpolation obeys $H>.98$, $H_y<1.90$ and $y<3.447$. To see the radial bound, the weak profile is the lower of the two core supports. On its first outward arc it is $b+.955-\sqrt{1.902^2-(y-1.526)^2}$, which is already larger than $.99$ for $y\ge3.157$ on that arc. It then increases along the tangent and enters the common last circle of horizontal center $b+.955-1.91\cos\theta+.48\sin\theta>1.50$. The last circle stays on or outside that horizontal radius before the chart terminates. The axial regularization uses support $2\cdot10^{-6}$, preserving the weaker bound $.98$. The largest increasing slope of either core is bounded by $\tan\theta<1.90$. The center height of the last circle is $1.526+1.91\sin\theta+.48\cos\theta$ and its core radius is $.008$, with $1.08102<\theta<1.08132$. These estimates imply positivity. On the remaining upper concave radial height graph the horizontal outward normal points radially outward, the vertical normal is nonnegative and the core height exceeds $3.16$. These two signs verify the same inequality up to the flat top. The common top is planar through radius $1.38$ because the last circle has center radius above $1.50$.

## Whole polar replacement

The cap is the regular off-axis spindle patch with $R=11$, $h=.51$ and $a=Rh$. For $p\le.64$ the absolute latitude is below $.059$, the absolute longitude below $.115$, and both principal curvatures have magnitude below $.185$. For example the two curvatures in latitude coordinates have magnitudes $\sqrt{1-h^2\sin^2\lambda}/(a\cos\lambda)$ and $h\cos\lambda/(R\sqrt{1-h^2\sin^2\lambda})$. The spherical radial arclength is at most $.64$, so $|N_h|<.12$ and $N_y>.992$. Direct substitution gives $|X_h|<.91$ and $4.35< X_y<4.49$. These imply $C_y>3.16$, $N\cdot(C-3.16e_y)>.12$, $|X|<4.709$ and $|C|+r<4.709$.

On the entire taper $.64\le p\le1.38$ we bound the physical two-jets. The interval variables are the polar radius, the reflected angle in $[0,\pi/2]$, and the entire cap translation interval $[.08,.09]$. Both mirror symmetries are used. The old pole height is enclosed in $[4.391,4.394]$. For the axial meridian integral, with $|\lambda|<.14$, use
$$
 \left|\int_0^\lambda \sqrt{1-h^2\sin^2 w}\,dw
       -\lambda+\frac{h^2\lambda^3}{6}\right|
 \le \frac{h^2/6+h^4/2}{5}|\lambda|^5 <.016|\lambda|^5 .
$$
This follows from $|\sin^2 w-w^2|\le w^4/3$ and the second-order remainder for $\sqrt{1-u}$. The derivatives of the integral are enclosed directly from its integrand. Form the true normal and $G,B$ from these physical derivatives in the polar orthonormal reference frame. The accepted boxes give $G\pm rB\succ0$, $C_y>3.160001$, $N\cdot(C-3.16e_y)>.001$, $|X|<4.709$ and $|C|+r<4.709$. The radial-eighth leaf counts are
$$
11903,\ 15031,\ 26963,\ 33995,\ 35820,\ 31020,\ 12409,\ 4087 .
$$
All $171228$ leaves pass and zero remain undecided; the maximum sum of the two dyadic levels is 19. The binary interval kernel expands each elementary endpoint result outward by $4\cdot10^{-15}|x|+10^{-310}$, brackets square roots by squaring, and evaluates the small transcendental arguments by Taylor enclosures. The independent Arb kernel expresses the same checks. [Reproducible complete polar interval cover](../scripts/r940_certify_the_full_spindle_cap_smoothing_and_capsule_support_for_every_height_in_the_meridian_root_bracket.mjs) · [Arb two-jet kernel](../scripts/r940_enclose_the_finite_raised_spindle_transition_the_equal_length_height_and_its_complete_capsule_support.py)

The complete sphere is centrally symmetric, giving bare diameter $D_0<9.418$. Its periodic hard cylinder, true circular seat and genuine moving panel are unchanged. Applying the [arbitrary-carrier panel insertion](R940-a-large-inward-moving-panel-preserves-the-normal-radius-of-any-thick-closed-carrier-with-the-prescribed-periodic-hard-cylinder.md), with its proved changed-arc foot estimate in the nonconstant-arc reference, gives the decorated radius $.943$ for the whole clock. The inward replacement preserves the diameter of the convex hull. Its original two marked chord evaluations likewise depend only on the retained waist. The unmodified intermediate annuli in this fixed geometric construction have an actual material metric; constructing a complete carrier whose metric agrees with its azimuthal shifts on those annuli is the remaining closure condition.
