# A two-unit core lift inside an unchanged tube and diameter budget

The waist is the actual closed unit-speed planar curve \(\Gamma(s)\) of length \(P=18.881051973846255\), using the two strong-arc parameters \((-.005622256722869226,-9.657507530260358\,10^{-8})\). The previously certified bounds include \(\kappa_\Gamma\le1.10\), coordinate half-widths \(A<4.152,b<1.095\), and a support radius larger than .98. The weak circular seats and the entire open flat cylinder \(|y|\le1.08\) keep their world geometry and material arclength. See the [original carrier and waist bounds](R940-the-unchanged-moving-panel-waist-has-an-explicit-complete-mixed-curvature-cartesian-disk-carrier-of-reach-089-and-diameter-below-8856.md).

Write \(R=.900,\ r_i=.0035,\ e=.00025,\ H=1.36,\ X=3.252\). Build a convex inner cylinder on the inward offset \(\Gamma-Rn\). At its upper edge use a meridian of length \(l_i=\pi r_i/2+e\) whose curvature ramps from zero to \(1/r_i\) via \(3u^2-2u^3,\ 0\le u\le1\), is constant on the middle segment, and takes the reversed ramp on the last width \(e\). Its unit tangent is \((\sin\theta,\cos\theta)\) in inward-distance/vertical-height coordinates. Reflection gives \(\theta(l_i)=\pi/2\); the rise and inward distance are equal and at most \(r_i+e<.00375\). For the upper bound, compare the curve with the radius-\(r_i\) tangent circle, or note that \(\int\cos\theta\,du\le r_i\int\cos\theta\,d\theta+\int(1-r_i\theta')\,du=r_i+e\). Cap the top with its flat convex inner planar domain. All inward offsets used are shorter than \(1/1.10\). Each horizontal cross section is the convex planar erosion of the initial core by inward distance \(l(y)\). The relation \(dl/dy=\tan\theta\) shows convexity of \(l(y)\); the inequalities with every horizontal supporting normal therefore give a convex closed core. The upper roof height, expressed as a function on the horizontal footprint, is concave. It meets the vertical boundary with a vertical tangent. Both curvature and its first derivative vanish at the outer joins of the rounded meridian.

Now change that entire upper roof to its old height plus
\[
 f_a(x)=a(1-x^2/X^2),\qquad 0\le a\le2,
\]
and the lower roof to its opposite. With the same vertical boundary this is still a centrally symmetric convex body \(K_a\), since \(f_a\) is concave, even, and nonnegative throughout the footprint. It contains the vertical segment \(I=[-H,H]e_y\). On the rounded upper part, before thickening, the explicit sheared outer normal is
\[
 n'_i=\frac{(\cos\theta\,n_x-f'_a(x)\sin\theta,\ \sin\theta,\ \cos\theta\,n_z)}
 {|(\cos\theta\,n_x-f'_a(x)\sin\theta,\ \sin\theta,\ \cos\theta\,n_z)|}.
\]
Take the boundary of \(K_a+R B^3\). Its principal curvatures with the convex sign are \(k/(1+Rk)\) for the core curvatures \(k\ge0\), hence are at most \(1/R\). The wall remains on the original \(\Gamma\). Replace its strip \(1.09<|y|<1.33\) by \((\Gamma+w(y)n,y)\), \(w=.002[4u(1-u)]^3,\ u=(|y|-1.09)/.24\). The replacement and its first two derivatives meet the old wall. It has both signs of Gaussian curvature. Its absolute principal curvatures are bounded by 1.10 and .834 as in the preceding construction.

For the entire new surface \(F\), take \(r=.89,\ C=F-rN\). Off the replacement \(C=X_i+(R-r)N\) at a supporting point of \(K_a\). Since \(I\subset K_a\), \(N\cdot(C-\pi_I C)\ge R-r=.010\). On the replacement the identical original estimate uses \(|C_y|<H\) and the positive horizontal support of \(\Gamma\). The nested-layer ray proof in the preceding carrier note therefore gives geometric reach at least .89 for every \(a\), with one common capsule segment. Here all principal curvature bounds are strict at \(1/.89\).

A point of \(K_a\) has \(|x|\le3.252,\ |z|\le.195,\ |y|<1.365+f_a(x)\). The maximum of \(x^2+[1.365+a-ax^2/X^2]^2\) on \(0\le x^2\le X^2\) occurs at one of its two endpoints because it is a convex quadratic in \(x^2\). Consequently the whole physical diameter including the strip is at most
\[
 2\!\left[.900+\sqrt{.195^2+\max\{(1.365+2)^2,\ 3.252^2+1.365^2\}}\right]+.004<8.873 .
\]
The pole can move a full two physical units inside that same budget. At a fixed \(a\) this is an initial carrier for a clock construction; varying \(a\) here changes the initial metric.

The source `scripts/r940_shear_an_entire_convex_inner_dome_before_the_fixed_outer_roll_to_vary_a_complete_thick_sphere.py`, blob 0de1dfdae63e2b74c376319f10727f784a44b092, defines an actual Cartesian disk material map. The wall takes the shear through a quintic in the material rows from 1.33 to \(H\), which affects only the geometric parametrization of a vertical cylinder. On the roll use \(v=t+R\theta(t)\); it is strictly increasing and its first two inverse derivatives are explicit. Flat curvature and curvature derivative at the joins give the same positional two-jets in adjacent charts. On the planar core roof, an interior point \((x,z)\) goes to
\[
 (x-R f'_a/\sqrt{1+f_a'^2},\ H+y_i^*+f_a+R/\sqrt{1+f_a'^2},\ z).
\]
Its metric is diagonal with entries \((1+f_a'^2)(1-R f_a''/(1+f_a'^2)^{3/2})^2\) and 1. The registered planar disk chart from the preceding note is applied to the new inner roof. The maximum inward distance, including its .0045 chart transition, is below \(.900+.00375+.0045<1/1.10\); the smallest support radius stays larger than the inner circular chart radius .07. The polar core uses a nonzero linear horizontal map, followed by the displayed roof map. This gives rank two and true second jets at the pole. The lower chart is its reflection. Native configuration b0769f9cdd11cfb84ddf124e586a2797dd40be19 evaluates four actual full world fields at \(a=0,.7,1.4,2\).

## The remaining exact metric condition

The negative strip is part of the soft region. If its present embedding were held fixed, its metric would be
\[
 (1+\kappa_\Gamma(s)w(y))^2\,ds^2+(1+w'(y)^2)\,dy^2 .
\]
The curves with \(s\) constant are the equatorial normal geodesics in the common distance coordinate \(\int\sqrt{1+w'^2}\,dy\). An exact isometric extension of the circle clock would therefore act on this strip by \(s\mapsto s+t\). Since \(w>0\) and \(\kappa_\Gamma\) is not constant, these particular metrics do not admit the clock. Genuine space/metric changes on the strip are available while keeping the actual specified seats open. This explicit family gives strictly feasible geometric initial shapes for the complete Green functional; convergence to zero of that functional still requires changes beyond the single parameter \(a\).
## Whole-hemisphere measurements

Native run 47967969085, job 147146449476, succeeded. Artifact 16126531678 has 42215357 bytes and SHA-256 4a2bd7f9607932fa62f7e8dc1e6ca3cfde9c085e59209c54b026c7ae3996f6b2. It includes both true Cartesian two-jets on 58113 disk nodes per hemisphere for every height and contains both independently assembled Green fields and their complete level data.

| Lift | Pole height | Curved mesh 20447, positive price | Curved mesh 72636, positive price | Finer area-minus-length price | Sampled inner-ball diameter |
|---:|---:|---:|---:|---:|---:|
| 0 | 2.26362544 | 43.83209 | 43.71104 | 43.53317 | 8.82510627 |
| .7 | 2.96362544 | 26.30118 | 26.06692 | 25.99747 | 8.82980686 |
| 1.4 | 3.66362544 | 16.50226 | 16.14016 | 16.10553 | 8.83458084 |
| 2 | 4.26362544 | 11.88599 | 11.22875 | 11.16993 | 8.83875761 |

The finer positive price fell by 74.31 percent. Dividing by the actual hemispherical area times (2\pi) gives .13638 and .02455 at the two endpoints. The four independent Cartesian two-jet finite differences had relative errors below (4.5\times10^{-7}). The finest endpoint maximum sampled absolute principal curvature was 1.109319 and the minimum Gaussian curvature was −.68814. The continuous tube proof above is independent of the discretizations. The observed Green decrease has two supporting spatial grids and two coarea integrations; a directed continuous PDE error estimate is still required for a certified decrease. In particular the fixed Cartesian radial-log peak increases to 9.2350 even as the intrinsic Green objective falls, so that one chart's raw distortion cannot replace the properly registered area test.
