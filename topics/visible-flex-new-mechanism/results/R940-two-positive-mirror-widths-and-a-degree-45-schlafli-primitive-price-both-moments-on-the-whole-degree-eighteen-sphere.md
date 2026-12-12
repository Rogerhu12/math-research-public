# Two positive mirror widths for area and integrated mean curvature

Let \(A,M\) denote area and integrated half-trace mean curvature with the convex sphere positive. A cylindrical strip of half-width \(w\) on a single Jordan reflection curve of perimeter \(P\) changes these to \(A+2Pw,M+2\pi w\). Positive spatial scaling then changes the two by its square and its first power. The scalar to set before that scaling is therefore
\[
                 \frac{M+2\pi w}{\sqrt{A+2Pw}}.
\]
This yields two real deformation directions of opposite sign on the [degree-eighteen moving sphere](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md). Its horizontal perimeter is about 6.29, its vertical perimeters about 9.17, and \(2\pi A/M\) about 8.17. The width is always added on the mirror whose direction is required. Neither an inward offset nor a negative width is needed.

## A uniform material registration for a changing width

Use a closed embedded reflection-symmetric initial sphere of reach at least \(r\) as the reference \(G_0\), with a single Jordan mirror. Assume the reference and the world on which one inserts the width have been prepared with genuine cylindrical collars. Assume also that the registered old world stretches \(G_0\)-lengths by factors in \([k^{-1},k]\). Any \(h<\pi r/2\) admits mirror Fermi coordinates \((u,s)\) on the initial reference, with \(u\) arclength on the mirror and \(s\) signed normal length. Indeed the intrinsic injectivity radius is at least \(\pi r\) by the sectional-curvature bound, the shortest geodesic loop alternative and Fenchel's inequality. Reflecting two minimizing normal segments of length below \(\pi r/2\) gives a unique point-to-reflection geodesic and the same mirror midpoint. Reflection doubles a first focal Jacobi field into a conjugate field with two zero endpoints, so there is no earlier focal point. Equivalently one can use a smooth symmetric preparation with arbitrarily small losses in the strict bounds below.

For an extra physical half-width \(w\) put \(a=1+w/h,\ s'=as-w\) on \(0\le s\le h\). Map \(s'\ge0\) to the translated old labeled point \((u,s')\). Map \(s'<0\) to the new cylinder at height \(as\) over the old point \((u,0)\). Use the reflected rule for \(s<0\) and a translation outside the collar. On the original reference \(G_0=ds^2+J(u,s)^2du^2\), with \(J(u,0)=1,\ J_s(u,0)=0\). The two Jacobi comparisons give
\[
      |\partial_s\log J|\le r^{-1}\tan(s/r)\le(h-s)^{-1}.
\]
Integrating, and using \(h-s'=a(h-s)\), bounds \(J(u,\max(0,s'))/J(u,s)\) in \([a^{-1},a]\). On the cylinder the tangential length is measured at its centerline and the transverse direction is orthogonal with length factor \(a\). Both on and off the cylinder the stretched lengths are thus within \([(ka)^{-1},ka]\) throughout the surface.

These estimates persist with arbitrary additional strict slack under smooth material registration onto the actual images. One may keep a small positive base width on each mirror so that the image collars vary continuously in \(C^2\) even when the *extra* width changes mirrors. At the moving seam the two tangent columns along the mirror agree and the transverse columns are positive multiples of the same unit vector. At \(s=h\) the map on the old world factors through its old differential and \(ds\) has one positive scalar jump. Smoothing the reference-to-image map in fixed small charts preserves the two singular-value bounds up to arbitrarily small error. More explicitly, the convex combinations of the adjacent differentials have the same bounds on the seam, and at \(h\) the intermediate one-dimensional factor belongs to \([1,a]\). At a collapsing extra width all limiting seam columns are the same positive transverse ray. At an intersection of two mirrors both frames are diagonal by the reflections. Compactness in \((t,p)\) permits a common smoothing radius. Use finite mirror-equivariant charts and then re-register on the actual smooth image to keep its area, tube and six marked axis feet. A small smoothing of the original input before preparation is allowed in strict estimates.

## A sufficient window on the actual T18

Prepare the three mirrors equivariantly, insert fixed base half-widths \(10^{-6}\) on the \(y\) mirror and \(10^{-8}\) on the horizontal \(z\) mirror, and denote the resulting quantities by \(A_b,M_b,P_{y,b},P_{z,b}\). Relative area-perimeter corrections are the exact strip expressions, including \(8b_yb_z\) in area. Use \(m_*=M_b(0)/\sqrt{A_b(0)}\). For each \(t\) set \(Q_j(w)=M_b(t)+2\pi w-m_*\sqrt{A_b(t)+2P_{j,b}(t)w}\). When \(Q(0)>0\), take the decreasing \(y\) branch, and when \(Q(0)<0\), take the increasing \(z\) branch. Zero selects zero extra width. Finally scale by \(d_t=\sqrt{A_b(0)/(A_b(t)+2P_{j,b}(t)w)}\).

The following raw bounds suffice. They refer to the actual unmodified 610 ppm film:
\[
\begin{gathered}
 23.547<A_0<23.550,\quad 18.105<M_0<18.109,\quad
 9.15<P_y(t)<9.19,\quad 6.27<P_z(t)<6.31,\\
 -.00050<A_t-A_0<.000810,\qquad
 -.00120<M_t-M_0<.000930.
\end{gathered}
\]
The upper raw area-growth bound is already [strict on the entire interval](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#a-complete-exactly-equal-area-thick-sphere-movie-from-one-sided-time-interpolation). The separate fine 649-clock quadrature gave \(M_0=18.1068826323457,\ M_t\in[18.10615438908,18.10746800909]\), and \(A_t-A_0\in[-.000139752,.000616824]\). Those samples fall inside the displayed windows. They do not enclose the unsampled times or the continuous spatial quadrature error.

For the implication choose the preparation small enough that the two base increments obey \(-.0005011<\Delta A_b<.000812,\ -.001202<\Delta M_b<.000932\). For \(0\le w\le.00154\) differentiating \(Q_j\) gives \(Q_y'<-.738,\ Q_z'>1.42\). In \(\sqrt{A_b(t)}-\sqrt{A_b(0)}\) the multiplier after difference of squares is at most .386 once multiplied by \(m_*\). Consequently the \(y\) root has \(w<(.000932+.386\cdot.0005011)/.738<.00154\), and the \(z\) root has \(w<(.001202+.386\cdot.000812)/1.42<.00108\). The active widths extend continuously through zero. The extra pre-scaling area growth, including the change of \(A_b\) itself, is below \(.000812+2(9.20)(.00154)<.02915\).

Every positive insertion preserves all signed ball inequalities on the actual prepared body. The [certified original T18 radius .29902](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md) leaves .29901999 before scaling. Since \(A_b(0)>23.547\), the new radius exceeds \(.29901999\sqrt{23.547/(23.547+.02915)}>.2988350\). Its initial diameter is below 2.988243. Both integrals are exactly constant by construction. At \(h=.46\) the variable-width estimate compares the new film to the initial prepared \(G_0\). The baseline lengths have \(k=\sqrt{(1+.000610001)/(1-.000610001)}\). The subsequent homotheties are between .9993815 and 1.0000107. With \(a\le1+.00154/.46\), a single smooth registered metric therefore has full relative error below .0092.

The terminal tests survive the second integral. Before the small preparation the two ends are related by a quarter turn. The fixed horizontal base has equal section area at both ends. The asymmetry of the \(y\) base gives terminal minus initial volume of magnitude \(>2b_y(2.2569)-4b_yb_z(2D_0)\). The endpoint area difference at this stage is \(<2b_y(.01032)\) and the two total mean curvatures agree. Thus the extra terminal width is \(<.386(2b_y)(.01032)/.738<1.09\,10^{-8}\). Its direct volume cost is below \(2w(7.02)\). The terminal area change including this root costs less than \(2b_y(.01032)+2(9.20)w\); the ensuing physical volume rescaling costs less than .75 times this absolute amount by the mean-value theorem and the initial divergence bound \(3V/(2A)<.748\). After an arbitrarily small equivariant preparation the final volume difference exceeds \(4.1\,10^{-6}\), and hence \(\delta_E>1.70\,10^{-7}\) from the one-sided parallel-volume bound with coefficient 24. The original horizontal half-chord gap \(>.89711524\) loses less than \(2\,10^{-6}\) under these fixed and terminal widths and rescalings. It still gives both marked signs above \(.30021D_0^\mathrm{new}\) at that same terminal time.

## A degree-45 time estimate for the remaining mean curvature window

Write \(\theta\) for the original Chebyshev angle, \(G=dX^\top dX\), \(W\) for the fixed metric, and \(C_{ij}=-(X_1\times X_2)\cdot X_{ij}\) in an oriented material chart. Smooth first variation on the closed surface gives
\[
 M_\theta'=\frac14\int\frac{\operatorname{adj}C:\partial_\theta G}{\det G}\,dx.
\]
Indeed the divergence-free Newton tensor \(2H G^{-1}-b^\sharp\) annihilates tangential variations upon integration. Its contraction with the normal metric variation is \(4K\) times the normal speed. The same identity follows by approximation at the original spatial spline seams.

Replace only \(\det G\) in this derivative by \(\det W\), integrate from zero and choose the additive constant arbitrarily. The numerator is a trigonometric polynomial of degree at most 90: \(C\) uses three real Cartesian factors of degree 18, and the metric derivative has degree 36. The derivative in \(\theta\) is odd. Quarter-turn symmetry with the invariant material measure and tensor gives an even primitive using only even harmonics. Thus in \(\varphi=2\theta\) the primitive \(P\) has degree at most 45. Put \(E=M-P\). The substituted density differs from the exact density by its product with \(\det G/\det W-1\), whose absolute value is at most \(2e+e^2\), \(e=.000610\). Bernstein's inequality on each frozen \(W\)-unit direction gives \(\|\partial_\varphi G\|_G\le18e/(1-e)\). Both eigenvalues of the Newton tensor in an orthonormal frame have magnitude at most \(1/r\). Hence
\[
       \operatorname{Lip}_\varphi E
       \le(2e+e^2)\frac{9e\,\sup A_t}{r(1-e)}<.000530 .
\]
Here \(\sup A_t<23.58\) follows from any one of the old directed area nodes and the 610 ppm proof. This bound uses the actual Schläfli variation of the film and does not require time derivatives of its second form.

Use the 108 equally spaced points on the full \(\varphi\)-circle. There are 55 distinct scalar values by reflection. With \(F_m\) the Fejér kernel of mean one put \(V=(54F_{54}-45F_{45})/9\). Its weights equal one for \(|k|\le45\), and vanish above 53. Periodic convolution on the 108-point grid reproduces \(P\) exactly since \(45+53<108\). A continuous \(L\)-Lipschitz remainder incurs at most \(L\) times the discrete mean of \(d(\varphi,\varphi_j)|V(\varphi-\varphi_j)|\). The [directed integer calculation](../scripts/r940_bound_the_whole_time_mean_curvature_of_the_degree_eighteen_sphere_by_a_degree_45_schlafli_primitive.mjs) gives uniformly on all shifts
\[
  \frac1{108}\sum_j|V(\varphi-\varphi_j)|<2.105368,\qquad
  \frac1{108}\sum_jd(\varphi,\varphi_j)|V(\varphi-\varphi_j)|<.319097 .
\]
It evaluates 4,097 shifts in the fundamental half-grid interval. Discrete Parseval bounds the two off-grid Lipschitz constants by 273 and 869. In particular the temporal nonpolynomial remainder costs less than .000170. The same script accepts the three extracted directories of directed physical clocks, checks unique indices and full angular coverage, and evaluates the fitted trigonometric polynomial on the complete interval with a derivative remainder.

The 18 existing complete directed clocks come from run 48990536191. The other ten even clocks are requested by run 48997741101, and the 27 odd clocks by run 49005741169. Only the kernel constants and the conditional physical bounds above are claimed here until the complete returned spatial integrals and the global interval pricing have been checked.

## Transfer of a fixed smooth metric refinement

There is also a fixed-input implication. Suppose a sequence of smooth three-mirror movies has a single fixed smooth comparison \(W\), errors \(e\to0\), and a uniform positive lower reach, bounded initial diameter and area, and strict room in the reach-to-diameter and marked-motion tests. Assume the two perimeter slopes have opposite signs with uniform strict bounds, the corresponding perimeters and means stay bounded, and the areas have a positive lower bound. Let
\[
 T_t=\sqrt{\det G_t/\det W}\,[(\operatorname{tr}S_t)G_t^{-1}-b_t^\sharp]
\]
be the contravariant Newton tensor density relative to \(dA_W\); raise both indices of \(b\) with \(G_t\). For a smooth time path put \(B=\operatorname{Var}_{t}(T;L^1(dA_W,\|\cdot\|_{*,W}))\), with the nuclear norm in a \(W\)-orthonormal frame. Schläfli and integration by parts in time against the static \(W\) give
\[
 |M_t-M_0|\le\frac e4\left(\|T_t\|_{L^1}+\|T_0\|_{L^1}+B\right).
\]
The endpoint norms are uniformly bounded by the reach, area and relative metric bounds. Indeed \(4(M_t-M_0)=\int_0^t\int T_s:\partial_s(G_s-W)\,dA_W\,ds\). Move the time derivative onto \(T_s\), retain both endpoints, and use the primal operator bound \(e\) on \(G_s-W\). Piecewise smooth time paths satisfy the same argument with one-sided traces.

With uniform \(B\), all variations of \(A,M,P_i\) are \(O(e)\). The two signed slopes of \(Q_j\) now give extra physical widths \(O(e)\) and the final common-area scale is \(1+O(e)\). For a degree-\(d\) trigonometric physical position in a common time circle satisfying the same metric bound there, Bernstein's inequality directly gives \(|M_t-M_0|=O(de)\) instead. This yields refinement whenever \(de\to0\), with no uniform Newton-stress variation assumption in that case.

For a *fixed smooth* target set the two positive preparatory widths to \(O(e)\) (or \(O(de)\) in the latter case). Apply the Fermi registration successively to those two widths and then to the extra active mirror, comparing each step with its actual initial metric on the same labeled sphere. Its signed reach gives the same lower Fermi radius. Each new initial metric and each registered movie is within a factor \(1+O(e)\), respectively \(1+O(de)\), of the **original** \(W\). Choose the smooth cylindrical preparations, positional registrations and their integral costs smaller than the stated order, using strict slack for each member. Both integrals are then exactly constant in time and the entire motion still refines on the one fixed smooth \(W\). If the original volume or other unmarked witness has uniform positive room, its persistence follows from uniform positional closeness. A witness produced only by a width tending to zero has no such guaranteed uniform lower bound. Keeping a fixed positive base width generally gives a natural \(C^{1,1}\) glued metric at the ends of the strips; a single fixed *smooth* glued target is justified directly when \(W\) has a genuine flat mirror collar.

This implication requires a refining family to start with. The measured T18 movie uses the finite bounds in the preceding sections.
