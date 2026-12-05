# R452. A positive nonlinear quarter-period weight controls the mean of every frozen circular discrepancy

For every actual [R422 regular double-pulse disk](R422-two-pulse-positive-metrics-with-common-whole-cap-budgets.md) carrying the complete [R407 frozen mixed primitive](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md), let \(D=C_g[Q_*]-C_*\) in the common physical angle. There is an even \(\pi\)-periodic weight \(W=W_g\) for which
\[
 \langle W D\rangle=0,\qquad .382<W<1.720,\qquad
 \|W'\|_\infty<1.041,\qquad
 \|W''\|_{\rm TV}<12.53.                                      \tag{1}
\]
Here \(\langle\cdot\rangle\) and the variation of the distributional second derivative are normalized by the period. No closeness of the two circular rows is required.

Write \(P_{1:N}\) for the orthogonal projection onto \(\cos(2j\theta)\), \(1\le j\le N\), and \(P_{>N}\) for the nonconstant tail in normalized \(L^2\). For every \(N\ge1\) and simultaneously for all the actual disks,
\[
 |\langle D\rangle|
 \le 1.752\|P_{1:N}D\|_2+
 \min\left\{\frac{1.364}{N+1},\frac{6.8}{N^{3/2}}\right\}
       \|P_{>N}D\|_2.                                          \tag{2}
\]
In particular a genuine disk with all nonconstant moments matched already has \(D\equiv0\). Complete nonconstant matching at one metric remains open.

## True endpoint angles

Use the oriented Darboux frame \((X,T,N)\), the derivative convention and the material quadrant of [R389](R389-physical-mixed-row-comparison-and-quarter-period-on-a-positive-overlap.md). Write \(L=\pi/2,\ \ell=a'_*,\ h=a_*B_*,\ c=-a_*C\). Then
\[
 X_\theta=\ell T+hN,\quad T_\theta=-\ell X+cN,\quad
 N_\theta=-hX-cT .
\]
Changing simultaneously the normal convention changes both angular curvature coefficients by the same sign. Both actual rows use the stated common convention. The true R422 shooting data give \(1.14<a_*<1.15,\ 0<\ell<.568\). R407 gives \(\|Q_*'\|_\infty<.235228\), \(\|Q_*''\|_\infty<1.201689\). Hence
\[
 q=\sqrt{\ell^2+\|h\|_\infty^2}
 <\sqrt{.568^2+(.235228/1.14)^2}<.6044,\quad
 V=\int_0^L |X_\theta|\,d\theta<.950.                         \tag{3}
\]
These bounds hold for every angular-frame trajectory with this fixed \(h,\ell\), regardless of its \(c\).

For the frozen negative development, the original waist is strictly convex and positively traversed in its horizontal plane. The [actual seven-angle certificate](../notes/2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md) gives \(\int\sup|A|<.737,\ \int\sup|M|<.1834\) from the waist to the root. By the meridional frame equations the radial tangent remains within .737 of its initial vertical vector and the angular tangent within .1834 of its initial horizontal unit tangent. Thus the vertical axis selected by \(z\cdot X(0)>0\) is the original positive axis, and the projected horizontal tangent has winding \(+1\) throughout.

For each positive disk the two commuting material reflections develop into reflections in orthogonal vertical planes, as is seen from their orthogonal axes at the smooth pole. At its real quadrant endpoints the tangent vectors are perpendicular. The positive-disk winding argument of R389 applies with (3). More explicitly, the unit vector along the intersection of the two reflection planes, oriented by \(z\cdot X(0)>0\), has \(z\cdot X>0\) all around the boundary by the quadrant estimate below. Height in direction \(z\) therefore has strictly inward gradient at the boundary. Every interior critical point is a nondegenerate extremum because the shape is definite. The outward negative gradient has index sum one, so there is one critical point, the pole, and it is a maximum. In the R389 orientation the Gauss map preserves orientation there. Its horizontal projection has one positive zero, and its nonzero boundary projection has the same winding as the horizontal tangent because \(z\cdot X>0\). Thus the positive winding is also \(+1\). These arguments use the classical boundary regularity of [R413](R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md) in the R422 uniform geometry. The curvature vanishes only at the rim and all critical-point arguments are interior.

For either endpoint, rotating the projection axis along the short arc from its \(z\) to \(X(0)\) does not change the quadrant lift. All projected tangents remain nonzero; its two end directions stay perpendicular by reflection, since both projection axes and the interpolating short arc are orthogonal to \(T(0)\). The four reflected quadrants have equal lifts about \(z\), with sum \(2\pi\). It follows that both true end angles lifted about their common initial frame vector \(X_0\) are exactly \(\pi/2\).

## Interpolating the circular rows

Place both initial frames in the same orientation. Insert \(c_u=(1-u)c_*+u c_g\), \(0\le u\le1\), in the Darboux equation, retaining the actual \(h,\ell\) throughout. For each \(u\), \(X_0\cdot X_u(\theta)\ge\cos V>0\). Consequently \(T_u(\theta)\) never points along \(X_0\) and its projected angle has the unambiguous continuous lift starting from \(T(0)\). Only the two endpoints here are required to be realized by disks.

Set \(T_1=T_u(L)\), \(Y=X_0-(X_0\cdot T_1)T_1\), \(v=Y/|Y|\). By \(T_1\perp X_u(L)\),
\[
 (v\cdot X_0)(v\cdot X_u(L))=X_0\cdot X_u(L)\ge \cos V,\qquad
 v\cdot X_0=|Y|>0 .
\]
Both factors are positive, at most one, and \(|Y|\ge\cos V\). The latitude \(\arcsin(v\cdot X_u(\theta))\) is 1-Lipschitz in spherical distance. Its value throughout the arc is therefore at least half the sum of its endpoint values minus \(V/2\). Convexity of \(x\mapsto\arcsin(e^x)\) gives
\[
 v\cdot X_u(\theta)\ \ge\
 \sin(\arcsin\sqrt{\cos V}-V/2)
 =\frac{\sqrt{\cos V(1+\cos V)}-(1-\cos V)}{\sqrt2}.
\]
For a true end frame \(v=z\), giving the positivity used in the endpoint argument. The Taylor lower bound \(1-.950^2/2+.950^4/24-.950^6/720>.5816\) for \(\cos V\) shows that the last display exceeds .382.

By the R389 angular-frame variation formula, the derivative in \(u\) of the lifted terminal angle is
\[
 -\int_0^L(c_g-c_*)(\theta)\,w_u(\theta)\,d\theta,\qquad
 w_u=\frac{X_u\cdot Y}{|Y|^2}.
\]
This follows by integrating the world angular velocity \(-X_u(\theta)(c_g-c_*)(\theta)\) and differentiating the projected terminal angle. The bound \(.382<w_u<1/.5816<1.720\) holds on the whole interpolation. Integrate in \(u\), use the equality of both true end lifts, and cancel the fixed factor \(a_*\). Extend \(W(\theta)=\int_0^1 w_u(\theta)\,du\) from the quadrant by both reflections. The actual \(D\) has these same symmetries, proving the exact normalized identity in (1).

On the open quadrant, \(|w'_u|\le q/|Y|<1.041\). Also
\[
 X_{\theta\theta}=-(\ell^2+h^2)X+(\ell c_u+h')N-hc_uT .
\]
The shape bounds \(7.27\) and \(6.86540\) at the two endpoints imply \(|c_u|<1.15\cdot7.27\) throughout; the frozen boundary gives \(|h'|<1.201689/1.14\) almost everywhere. Thus \(|w_u''|\le(q^2+q\,1.15\cdot7.27+1.201689/1.14)/.5816<11.2\). Reflections can create derivative jumps at the two axes in a period. Their combined contribution to normalized variation is at most \(4(1.041)/\pi\), so \(11.2+4(1.041)/\pi<12.53\). These estimates pass to the average \(W\).

## Quantitative consequence for high modes

The standard deviation of \(W\) is bounded by half its range, which is below .669. Parseval gives \(\|P_{>N}W\|_2\le1.041/[2(N+1)]\). Alternatively, integration by parts twice against each cosine, including the axis atoms, gives \(|\langle W\cos(2j\theta)\rangle|<12.53/(4j^2)\). Using the factor two in normalized real Parseval and \(\sum_{j>N}j^{-4}\le1/(3N^3)\) gives
\(\|P_{>N}W\|_2\le(12.53/4)\sqrt{2/3}\,N^{-3/2}\).
Subtract the constant component in (1), pair the low and high projections separately, and divide by \(\langle W\rangle>.382\). This gives (2). If every nonconstant mode vanishes, uniqueness of the Fourier series and the actual continuity from R413 leave a constant discrepancy, and (1) sets that constant to zero.
