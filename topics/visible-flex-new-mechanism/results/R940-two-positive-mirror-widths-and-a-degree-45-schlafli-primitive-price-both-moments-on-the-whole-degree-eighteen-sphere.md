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


## Two strictly positive widths retain the full physical radius without a time-dependent scale

The degree-eighteen sphere admits a second construction under the same continuous integral windows. Take initial half-width \(b=.0006\) on each of the \(y,z\) mirrors and preserve the original spatial scale. Equivariantly prepare the two mirrors with cylindrical collars; all strict margins below allow arbitrarily small preparation error. Make the preparation with the endpoint quarter exchange. Write \(P_y,P_z\) for the original mirror perimeters. Fix once and for all
\[
 M_*=M_0+4\pi b,\qquad A_*=A_0+2b(P_{y,0}+P_{z,0})+8b^2.
\]
For a given time prescribe the sum \(S=w_y+w_z=2b-(M_t-M_0)/(2\pi)\). The total mean curvature is then exactly \(M_*\). The area for \(w=w_y\) is
\[
 A_t+2P_zS+2(P_y-P_z)w+8w(S-w).
\]
The last term comes from the two rectangles at the two mirror intersections. Both strips are present in the same physical surface.

Suppose the area and curvature windows displayed above hold. Then \(.00105198<S<.001391\) and \(.01850688<A_*-A_0<.01860288\). At \(w=0\) the displayed area is below \(A_*\) by more than .0001424. At \(w=S\) it exceeds \(A_*\) by more than .0001483. These estimates use only \(6.27<P_z<6.31,\ 9.15<P_y<9.19\) and the two signed integral windows. The derivative in \(w\) lies between 5.668 and 5.852. A unique continuous root exists at every time, and both actual half-widths exceed .000024 after preparation. On raising regularity in time, these same bounds give the usual implicit derivative with a nonvanishing denominator.

Positive insertions on the two orthogonal mirrors preserve both signed ball inequalities. The old tube .29902 gives the complete changed movie a tube greater than .29901999 with preparation. Its own initial diameter is \(<2.98824+2\sqrt{2}\,b+10^{-8}<2.989938\). The two \(x\)-axis material points can be kept at the centers of the rectangles created in \(y,z\). Their half-chord still changes by more than .897115, which gives simultaneous marked displacement \(>.30004D_0^{\rm new}\) for both alignment signs. A single global material registration is obtained by the mirror Fermi construction above, sequentially on the two mirrors, preserving the other reflection. With \(h=.46\), both steps use the fixed initial reference and its preserved material reflections. The product of the two extra length factors is at most \((1+S/(2h))^2\). Starting from \(k=\sqrt{1.000610001/.999389999}\) gives full relative metric error below .00730 after material smoothing. A Fermi chart for the second mirror is taken on the same original material surface; its edge speeds on the current physical image are already bounded by the first step, which is sufficient for the second pullback estimate.

For the unmarked terminal witness write \(B_i\) for the planar areas of the bounded body sections and \(L_{yz}\) for its length along the \(x\)-axis. At the endpoint \(S=2b\) exactly, and \(P_z\) is the same as initially. The derivative bound above and \(|\Delta P_y|<.01032\) imply \(|w_y(T)-b|=|w_z(T)-b|<.0000022\). The original mirror lengths obey the stated difference by comparing lengths of the same material curves through the fixed 610 ppm tensor. Inserting the two initial widths at both endpoints gives volume difference of magnitude greater than
\[
  2b(2.2569)-4b^2(3)
\]
by the [directed physical section calculation](R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md#one-specified-terminal-volume-witness-on-the-whole-610-ppm-motion), the quarter exchange and \(\Delta B_z=0\). Changing the terminal pair to \(b+\delta,b-\delta\) costs at most \(2|\delta|(B_y+B_z)+4\delta^2 L_{yz}\) in volume. The endpoint surfaces fit in the same ball of radius \(<1.495\), so \(B_i<7.03,\ L_{yz}<3\). The prepared movie therefore has terminal volume separation \(>.00263\). With \(A_*<23.570,\ M_*<18.118\), the one-sided parallel volume bound for Hausdorff distance .000111 gives \(23.570(.000111)+18.118(.000111)^2+4\pi(.000111)^3/3<.00263\). Hence \(\delta_E>.000111\) in physical length, at the same endpoint as the two marked estimates.

Thus the remaining original sphere integral windows would simultaneously produce exact constancy of both moments, all-time reach greater than a tenth of the changed initial diameter, the indicated terminal witnesses and a global .00730 tensor bound. The two directed time quadratures still in progress are needed to turn this numerical conditional into an unconditional T18 statement. Neither the two moments nor this fixed tensor bound supplies uniform one ppm.


## Holding one whole meridian as well as the two surface integrals

Three positive insertions can retain a specified vertical mirror length without any change of scale. All three initial widths can be chosen below the certified diameter budget. In the order \(x,y,z\), take
\[
 (a,b,c)=(.00035,.00072,.00046),\qquad P_x^*=P_{x,0}+4(b+c).
\]
Set \(m=-\Delta M/(2\pi),\ p=\Delta P_x/4,\ w_x=a+m+p,\ T=b+c-p\). Insert \(w_y+w_z=T\) first. This produces the exact mirror length \(P_x^*\). Inserting \(w_x\) on that mirror then adds \(2P_x^*w_x\) to the actual area, and the three widths together set the total mean curvature to \(M_0+2\pi(a+b+c)\). At zero time the target area is
\[
 A_*=A_0+2P_x^*a+2P_{y,0}b+2P_{z,0}c+8bc .
\]
It remains to solve the strictly increasing scalar equation
\[
 A_t+2P_x^*w_x+2P_zT+2(P_y-P_z)w_y+8w_y(T-w_y)=A_* .
\]

The following tighter whole-time input windows suffice on the actual degree-eighteen motion:
\[
\begin{split}
 -.00016<\Delta A<.00064,&\qquad -.00093<\Delta M<.00079,\\
 -.00076<\Delta P_x<.00041,&\qquad -.00066<\Delta P_y<.00051,\qquad
 |P_{x,0}-P_{y,0}|<.00020 .
\end{split}
\]
Use the same absolute perimeter and initial moment windows as in the two-width calculation. The certified 610 ppm metric gives \(|\Delta P_z|<.00390\). Write \(D=P_{y,0}-P_{z,0}>2.84\). The gaps below and above target at \(w_y=0,T\) are exactly
\[
\begin{aligned}
  L&=2bD+8bc-\Delta A-2P_x^*m-2p(P_x^*-P_z)-2(b+c)\Delta P_z,\\
  U&=2cD-8bc+\Delta A+2P_x^*m+2p(P_x^*-P_y)+2(b+c)\Delta P_y .
\end{aligned}
\]
The input windows give \(L>.000121,\ U>.000119,\ w_x>.0000342\). Here \(P_x^*<9.195,\ 0<P_x^*-P_z<2.925,\ |P_x^*-P_y|<.045\). Both residual widths are strictly positive uniformly in time. All three complete integral quantities are exactly constant by construction. The initial diameter is below \(2.98824+2\sqrt{a^2+b^2+c^2}+10^{-8}<2.990087\); the transferred signed tube is greater than .29901999. The three-step material Fermi map has extra length factor at most \((1+S/(3h))^3\), where \(S=a+b+c+m<.001679,\ h=.46\). The complete tensor error is below .00857 against one fixed metric after an arbitrarily small equivariant preparation and smoothing.

The terminal widths equal \(a+p,b-p,c\) exactly, with \(p=(P_{y,0}-P_{x,0})/4\). The first and second vertical periods are exchanged on the underlying sphere and the horizontal period is unchanged. Substitution in the area equation gives zero residual for these three widths, and monotonicity gives uniqueness. In fact **all five** quantities agree between the two ends. The initial horizontal half-chord gap loses at most \(|p|<.00005\); it still gives terminal marked displacement \(>.300012D_0^{\rm new}\) for either sign of a rigid alignment. With all \(B_i,L_{ij}\) referring to the original initial body, the exact signed terminal volume difference factors as
\[
  (a+p-b)
   \bigl[2(B_y-B_x)-4p L_{xy}+4c(L_{yz}-L_{xz})-8cp\bigr].
\]
This follows by the mirror exchange in the three-width volume formula, including its triple term. The true section separation \(B_y-B_x>2.2569\), the length bound \(L_{ij}<3\) and the width margin \(|a+p-b|>.00032\) give \(|\Delta V|>.00144\) after a sufficiently small preparation. The one-sided parallel volume estimate gives \(\delta_E>.000060\) at this same terminal time. Continuous spatial and time interval coverage for the tighter input remains necessary.

For these two new meridian input windows use each individual true mirror curve \(C_t\) with the original material parameter \(u\). With \(k=\sqrt{1.000610/.999390}\), the degree-36 cosine polynomial
\[
        Q_t=\tfrac12\int\left(|C_t'|^2/|C_0'|+|C_0'|\right)\,du
\]
lies in \([P_t,P_t+\tfrac12(k-1)^2P_0]\). Reconstruct from 55 directed arclengths on each mirror at angles \(j\pi/108,\ j=0,\ldots,54\). Exchange the two **physical lengths** on the second half of the movie and make the full even extension to 216 nodes. The kernel \((108F_{108}-36F_{36})/72\) reproduces the energy polynomial without aliasing and has discrete absolute mean at most two. Centering the one-sided energy difference leaves at most \(3(k-1)^2P_0/4\), in addition to twice the directed node radius and the initial node error. The [position-based checker](../scripts/r940_enclose_both_complete_vertical_mirror_perimeters_at_every_time_of_the_degree_eighteen_sphere.py) prices each true quintic radial curve between its subdivided chords and control polygon. It then encloses the continuous trigonometric reconstruction and its derivative remainder. This argument does not require the energy polynomial for one mirror to coincide with the reflected polynomial for the other mirror.

## Four quantities under three positive widths and a homothety

On either input movie write \(P=(P_x,P_y,P_z)\), \(B=4(\mathbf1\mathbf1^T-I)\), and form
\[
 \eta=(M/(2\pi)-P_x/4,\ M/(2\pi)-P_y/4,\ (P_x+P_y)/4-M/(2\pi)).
\]
The change in \((M,P_x,P_y)\) from inserting widths \(w\) is the invertible linear map sending \(\eta\) to \((M,P_x,P_y)\). If \(b\) is the initial triple of widths and \(h=b+\eta_0\), first scaling by \(d>0\) and then inserting \(w=h-d\eta\) sets these three quantities to their respective initial targets. Because \(P-B\eta=(0,0,Z)\), \(Z=\sum P_i-4M/\pi\), the area requirement reduces to
\[
 d^2 C_t+2d h_z Z_t=C_0+2h_z Z_0,\qquad C=A-2P\cdot\eta+\eta^TB\eta .
\]
The coefficients are true functionals of the physical input. A positive simple root near one gives the fourth complete quantity. The horizontal initial widths do not affect the root and may be raised afterwards to make their minima strictly positive. Each candidate requires a positive third width, its own initial diameter and the time-scaled tube. The terminal transfer and volume factor above also apply if the simple scale branch returns to \(d=1\) at the exchanged endpoint. The unmeasured fifth quantity on the interior is the horizontal mirror perimeter. Finite evaluations alone do not certify the continuum root or the continuous geometric budgets.

The two independent 649-clock arrays for each actual film have now been evaluated in [run 49012505638](https://github.com/Rogerhu12/math-research-public/actions/runs/49012505638), job 150754899585. On both finer arrays the four integral formulas agreed to (<3.6\,10^{-14}) at every sampled clock. Testing 1201 initial vertical widths between zero and .003 gave no candidate passing both transferred whole-radius and marked budgets with the stated initial diameter upper bound. The best joint margins were about (-.00028771) for T18 and (-.00044311) for JT54. The corresponding finer T18 candidate had scale range [.99927548,1.00071547], transferred minimum radius .29880335, and initial diameter upper enclosure 2.990911. This failure is confined to these budgets and the finite width search. The independent physical meridian enclosure in the same job returned nonfinite values at all 55 clocks and supplies no period bound. The replacement source uses the actual directed Cartesian disk endpoints, carries interval velocities in Bernstein subdivision, and rejects any nonfinite input or result.




The [stronger signed T18 proof](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#a-stronger-signed-tube-and-an-entire-sphere-with-exactly-constant-area-and-waist-length) restores sufficient sampled margins on the same four-quantity trial without altering its fitted roots. Apply a common inner parallel of .001 **after** all the positive insertions. Each end and intermediate trial still has the same four values because parallel area is determined by the old area and integrated mean, the parallel integrated mean is determined by the old mean, and both selected mirror lengths decrease by \(2\pi(.001)\). With endpoint equality of area and integrated mean, the endpoint volume difference is unchanged. Both opposite axis positions move inward by .001, leaving their initial-to-terminal half-chord differences unchanged. The initial diameter decreases by exactly .002 from its old value: throughout the valid normal tube the support of each regular parallel is the old support plus that signed offset, also for inward offsets by the enclosed tangent ball. The finer 649-clock T18 quantities consequently give diameter below 2.988911, transferred radius above \(.30075(.9992754)-.001>.29953\), marked gain above .89714 and sampled volume separation above \(4.50\,10^{-6}\). The time-node integral values, fitted scales and positivity of the three widths remain numerical inputs at this stage. A mathematical fit based on continuous directed ranges of the **same** integrals must still pay those ranges; the old failed arclength output does not supply them.

## A complete exactly equal-area sphere with a second exact moment on 55 certified time neighborhoods

**Proved on the actual T18 images.** There is a changed closed motion with exact common area, a fixed metric with whole-spectrum error below .00730, its own initial diameter below 2.989938 and whole-time reach greater than .29901999. Its terminal marked displacement exceeds \(.30004D_0\) for both alignment signs and its unmarked discrepancy exceeds .000111 in physical length. At **55 distinct physical times and throughout an explicit neighborhood of each**, the total mean curvature is also exactly its initial value.

The ten Lobatto clocks of [run 48997741101](https://github.com/Rogerhu12/math-research-public/actions/runs/48997741101), job 150706878464, completed all ten full spatial integrations. The later assertion for a different coarse quadratic comparison failed. The ten complete area and mean-curvature enclosures were already recorded in the job log and in artifact 16630459888, SHA-256 `f1c28acbcda0db5e0e6c0e6e322f2b0e9586287192490b396641d15fd481b304`. Together with the 18 other directed clocks of [run 48990536191](https://github.com/Rogerhu12/math-research-public/actions/runs/48990536191), these give every even index from 0 through 54, and all 54 nodes on the full \(\varphi=2\theta\) circle by reflection. The two initial integrals satisfy
\[
 23.548645811\le A_0\le23.548646189,\qquad
 18.1068482\le M_0\le18.1069518 .
\]

Area minus the degree-18 trace energy lies in \([-.00000439,0]\). Reconstruct the energy with \(V=(27F_{27}-18F_{18})/9\). The discrete absolute mean is at most five, and \(18+26<54\) gives exact reproduction. Center the bounded discrepancy in its interval. Adding its contribution \(3(.00000439)\), five times the worst input radius, the initial node radius and the off-grid derivative remainder gives the signed bounds
\[
                 -.00015682850813<A_t-A_0<.00063412755872
\]
on the full continuum. The largest input radius on area was .000000560. The [directed integer replay](../scripts/r940_bound_the_whole_time_mean_curvature_of_the_degree_eighteen_sphere_by_a_degree_45_schlafli_primitive.mjs) accepts both extracted directories without the odd-node run. Only its 55-node mode uses the degree-45 mean-curvature reconstruction.

For the new movie take the two half-widths of the preceding construction, still with \(b=.0006\) on each mirror at the initial time. Set
\[
 c_t=\max(-.0012,\min(.00093,M_t-M_0)),\qquad
 S=w_y+w_z=2b-c_t/(2\pi).
\]
Choose \(w_y\) by the exact area equation and put \(w_z=S-w_y\). The signed differences at the two bounding widths are
\[
\begin{aligned}
 A_*-(A_t+2P_z S)
  &=2b(P_{y,0}-P_{z,0})+8b^2-\Delta A-4b\Delta P_z+P_zc_t/\pi,\\
 (A_t+2P_y S)-A_*
  &=2b(P_{y,0}-P_{z,0})-8b^2+\Delta A+4b\Delta P_y-P_yc_t/\pi .
\end{aligned}
\]
The [true initial vertical section](R940-a-physical-change-on-six-planar-vertices-and-twelve-cylindrical-edges-gives-a-common-flat-neighborhood-throughout-a-closed-thick-motion.md#one-specified-terminal-volume-witness-on-the-whole-610-ppm-motion) has area \(>6.5828\); the planar isoperimetric inequality gives \(P_{y,0}>9.09\). The [old whole-area proof](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#a-complete-exactly-equal-area-thick-sphere-movie-from-one-sided-time-interpolation) gives \(P_{y,0}<16.898\). The horizontal perimeter starts at \(2\pi(1.0477)\exp(x_0)\in(6.29,6.30)\) by the uniform physical waist speed. Every old mirror length stays between its initial value times \(1/k\) and \(k\), where \(k<1.000611\) from the proved original tensor window. The first endpoint margin is \(>.00027\). For the second keep the common initial vertical period in the coefficient \(2b-4b(1-1/k)-k(.00093)/\pi>.00090\), then use \(P_{y,0}>9.09\). This gives a strictly positive margin even with the coarse upper bound on \(P_{y,0}\). Both positive widths therefore exist uniquely and continuously on the whole physical movie. The area is exactly \(A_*\). The total mean curvature minus its initial value equals \(\Delta M-c_t\).

Across the 28 directed first-half nodes the changes in total mean curvature lie between -.00082751 and .00061489, including error at both clocks. The Schläfli derivative estimate gives \(|\partial_\varphi M|<.434\), using \(9(.000610)(23.58)/[.29902(1-.000610)]\). Consequently the clipping has no effect whenever the \(\varphi\)-distance to any of the 55 full physical nodes is at most .00070. These are closed one-sided neighborhoods at the two endpoints and two-sided neighborhoods elsewhere, with uniform positive slack for the arbitrarily small equivariant preparation. The preparation can be made before the two exact integral equations, and its mean and area changes converge uniformly in time by the bounded second forms on the shrinking mirror collars.

The physical radius, marked half-chord, and material Fermi map estimates above use only the bound on \(S\) and the initial widths. The terminal total mean curvature and area of the old input are exchanged exactly, so the two-width volume separation \(>.00263\) also applies. The enlarged coarse initial perimeter bound still gives \(A_*<23.579\); at distance .000111 the one-sided tube volume bound stays below .00263. Arbitrary independent material re-registration and the desired global one-ppm price remain open.


### A signed kernel for the remaining all-time second integral

Write \(\gamma_j=V(s-j\Delta)/108,\ \Delta=2\pi/108\), with the degree-45 reproducing kernel above. For a Lipschitz remainder \(E\), the quadrature difference pairs \(E\) with the zero-mass signed measure \(\delta_s-\sum\gamma_j\delta_{j\Delta}\). Cut the circle at the antipode of \(s\) and integrate its cumulative mass against \(E'\). For \(0\le s\le\Delta/2\) its absolute integral is bounded by the sum over \(j=-53,\ldots,0\) of \(\big|\sum_{k=-53}^j\gamma_k\big|\) times \(\Delta\) except for the final length \(s\), plus the sum over \(j=54,\ldots,1\) in reverse order of \(\big|\sum_{k=j}^{54}\gamma_k\big|\) times \(\Delta\) except for the final length \(\Delta-s\). This upper bound also holds at the endpoints by continuity. It accounts for cancellation between the oscillating weights on each side of the evaluation point.

In carrying the certificate off each evaluated shift, use the Lipschitz-dual norm of the actual signed measure. The point mass costs one per unit of shift. The differentiated kernel has total mass zero and discrete absolute mean at most 273 by the same Parseval estimate, so its action on a unit Lipschitz function costs at most \(273\pi\) per unit of shift. This bounds the dual norm at the intermediate shift directly even if the chosen cut has moved. The directed 4,097-shift calculation gives a uniform dual norm \(<.064316\). The maximum sum of absolute weights on each one of the six residue classes is \(<1.000970\), including the same \(273\)-Lipschitz off-grid allowance. Thus the temporal contribution with \({\rm Lip}(E)<.000530\) is below .00003409. For the physical integral radii use the finer-node maximum times \(2.105368\), plus the excess of the coarse maximum times \(1.000970\). This distinguishes the ten coarser Lobatto disks from the other 45 first-half clocks. The [integer implementation](../scripts/r940_bound_the_whole_time_mean_curvature_of_the_degree_eighteen_sphere_by_a_degree_45_schlafli_primitive.mjs) also retains the previous unsigned-distance constants and the independent 28-node area reconstruction.


### Both physical moments are exactly constant throughout the entire closed motion

The 27 odd-indexed clocks in [run 49005741169, job 150732768483](https://github.com/Rogerhu12/math-research-public/actions/runs/49005741169/job/150732768483) completed successfully. At each \(j=1,3,\ldots,53\) the output uses the actual physical index \(j\), zero segment fraction and the full angular range \(0,\ldots,120\) with five-point Gaussian rules and directed spatial remainders. Artifact 16636913577 has archive SHA-256 1ef07a6801e77ecb373860150d6eda333856eff2869eb662c5c97cba0f5a00c0. These records join the ten full Lobatto clocks of run 48997741101 and the eighteen other even clocks of run 48990536191. The 55 distinct first-half values supply all 108 vertices of the periodic reconstruction by reflection in \(\varphi=2\theta\). The constant common calibration in the quadrature records restores the original T18 physical units.

Replaying the [outward integer time kernel](../scripts/r940_bound_the_whole_time_mean_curvature_of_the_degree_eighteen_sphere_by_a_degree_45_schlafli_primitive.mjs) on these exact input balls gives, on the **whole time continuum**,
\[
 -.000148625833 < A_t-A_0 < .000625892715,\qquad
 -.000902687379 < M_t-M_0 < .000745244050 .
\]
The largest input radii were \(5.60\,10^{-7}\) for area and \(8.13\,10^{-5}\) for integrated mean curvature. In the latter reconstruction the directed kernel norm was below 2.105368, its signed primitive below .064316, and its maximal single residue class norm below 1.000970. The derivative bound for the remainder, deduced above from the whole T18 metric and the signed tube, is .000530. All integer output endpoints before outward decimal rounding are available by direct replay on the three extracted directories.

The clipping interval in the positive two-width construction is \([-.0012,.00093]\). These certified mean-curvature bounds leave margins exceeding .0002973 and .0001847 respectively. Choose the equivariant preparation within these strict margins, as well as the previous area, terminal and tube budgets. The clipped difference then equals the actual prepared difference at every time. Consequently **this single closed spatially \(C^2\) movie has exactly constant physical area and exactly constant integrated mean curvature throughout**, with \(D_0<2.989938\) and reach \(>.29901999>D_0/10\) throughout. Its terminal displacement is \(>.30004D_0\) for both marking signs, and its terminal unmarked rigid discrepancy is \(>.000111\) in the original physical units by its own nonzero volume difference. Its one static metric has whole-material, whole-time relative error below .00730. Volume changes along this construction. Closing the full fixed-tensor one-ppm gap is a separate requirement.

The actual \(\Delta A,\Delta M\) intervals also satisfy the stricter two moment hypotheses in the three-width construction earlier in this paper. The two true mirror-perimeter bounds have since been enclosed across the whole time continuum. They certify the three-quantity construction above and a further closed thick motion holding both vertical lengths as well as the two surface integrals. [Four exact integral quantities on one movie](R940-a-closed-thick-sphere-movie-holds-area-total-mean-curvature-and-both-vertical-mirror-perimeters-exactly.md)
