# Two retained longitudinal arcs force a change of at least 9.96 percent in the back sheet's relative axial widths

On the revised screw, a thin parallel copy yields a closed torus with small complete metric error and insufficient reach. Consider a more flexible copy. Its depth can vary with both latitude and time, its material clock can vary independently along each of the two tested longitudinal intervals, and the lengths of the intervals in screw coordinates can change. Suppose the two tested companion latitudes have the same depth at a given time. If the completed motion has reach at least a tenth of its own initial diameter and has a one-ppm common metric, the ratio of the two axial interval widths must change by a factor greater than **1.09969793** between the physical endpoints. Preserving that ratio forces the common-metric error above **.04748303**. A replacement disk that moves its latitude labels or puts the two depths under independent control has additional degrees of freedom. [Rolling punctured torus and its existing thin closed completion](R940-a-complete-rolling-meridian-on-the-moving-screw-forms-a-punctured-torus-with-an-embedded-compressing-disk.md)

## Four material stations on the actual revised meridian

Use the physical pitches \(h_0=-.245,\ h_1=1.557\), frequencies \(\omega_0\in(1.00422877021,1.00422877025)\), \(\omega_1\in(1.26149356715,1.26149356733)\), and the original longitudinal coordinate \(s\). The common front metric gives \(|X_s|=j(w)\). Choose one zero of \(j'\) between 1.67162175 and 1.67162177, and another between 4.61156354 and 4.61156356. Their radii \(j_H,j_L\) lie in \((3.67607195,3.67607198)\) and \((1.67192802,1.67192805)\). These stations and their translates by \(2\pi\) avoid the modification at \(121\cdot4\pi/192\) and the separate arm. Keep the corresponding front material strips, however narrow.

At either extremum the two front normals are opposite choices of the cylindrical radial direction at their respective physical angles. The signed choice is fixed at both endpoint pitches. For a rear interval at normal depth \(\ell_t>0\), constant along that interval, put \(u_t=\omega_t\ell_t\), \(a_{it}=\sqrt{j_i^2-h_t^2}\). Its true squared speed in physical screw coordinates is
\[
 H_{it}^{\pm}=j_i^2+u_t^2\pm2u_t a_{it}.
\]
This identity follows by writing the horizontal radius of the rear helix as \(a_{it}/\omega_t\pm\ell_t\). All comparisons below involve actual points of the front and rear. The interpolating normal segments need no material assignment.

If a common metric has relative error \(e\), a fixed material arc of static length \(L_g\) has physical length in \([\sqrt{1-e},\sqrt{1+e}]L_g\) at both times. This estimate applies to the entirety of each longitudinal interval and therefore permits any positive reparametrization inside it. The hypotheses about endpoints concern which physical intervals those material arcs cover.

## Necessary changes of the longitudinal endpoints

The initial material foot \(w=.12\) has a principal curvature of absolute value exceeding one. The evaluator checks this by using \(k=K_{\rm Gauss}\), \(J=j^2\), \(v=j'^2/K_{\rm meridian}\), \(y=\omega_0^2\). The squared trace is \((Jk-v+y)^2/[y(J-h_0^2)-Jv]\). The denominator is positive, \(1+k>0\), and \((1+k)^2[y(J-h_0^2)-Jv]-(Jk-v+y)^2<-.0052084741\). Thus a closed front containing this foot has reach below one. Initial normalized reach forces \(D_0<10\).

Use the low pair \(i=L\) and allow \(\ell_t\) to vary otherwise freely with latitude. At the initial time the two front radii differ between the high and low latitudes by more than 2.00553782. Hence \(D_0>2.00553782\). A chord from a front foot to its retained rear normal mate has length \(\ell_0\). The ordered rolling-ball inequality at that front foot gives \(\ell_0\ge 2R\ge D_0/5\). Here the rear intervals project into retained front strips.

Let \(e_+,e_-\) be the two initial radial unit vectors of the low pair, at any of the retained screw coordinates in \([-.046,.046]\). The horizontal difference of their rear points is
\[
 \frac{a_{L0}}{\omega_0}(e_+-e_-)\ \pm\ \ell_0(e_++e_-).
\]
The two terms are orthogonal. Direct interval integration of the original meridian on 4096 cells from the low extremum to its companion encloses their angular difference in \((-1.558214,-1.370494)\), including the entire uncertainty of the longitudinal coordinates. Thus \(|e_++e_-|>1.42294228\), and \(D_0<10\) gives
\[
 .40110756<\ell_0<7.027692 .
\]

Write \(c_t=2u_t a_{Lt}/(j_L^2+u_t^2)\). The initial contrast is bounded below by taking the smaller of its two values at the ends of the preceding depth interval, since the positive function has one interior maximum. At the terminal time \(c_1\le a_{L1}/j_L\) for every positive depth. Consequently
\[
 F=\sqrt{\frac{(1+c_0)(1-c_1)}{(1-c_0)(1+c_1)}}>1.09970013 .
\]
For physical coordinate widths \(b^\pm_t\), the two real arc lengths are \(b^\pm_t\sqrt{H^\pm_{Lt}}\). The ratio of these lengths can change across the two times by a factor at most \((1+e)/(1-e)\). With the signs chosen as above this implies
\[
 \frac{b^+_1/b^-_1}{b^+_0/b^-_0}\ \ge F\frac{1-e}{1+e}.
\]
It proves both numerical conclusions in the opening paragraph. At \(e=10^{-6}\), at least one of the two individual widths must change by a factor at least \(\sqrt{1.09969793}>1.0486\), counting a contraction by its inverse. [Reproducible interval computation](../scripts/r940_test_two_paired_rulings_of_any_axial_back_sheet_on_the_second_physical_screw.js)

## Quantitative bounds for fixed axial intervals

Now suppose that each of the two longitudinal material intervals retains its own physical coordinate width through time. Comparing their squared lengths removes the clocks entirely. Put \(C_i=j_i^2+(u_0^2+u_1^2)/2\). Adding and subtracting the two inequalities \(|H_{i1}^\pm-H_{i0}^\pm|\le e(H_{i1}^\pm+H_{i0}^\pm)\) gives
\[
 |u_1 a_{i1}-u_0 a_{i0}|\le e C_i,\qquad |u_1^2-u_0^2|\le2e C_i .
\]
For the low pair the identity
\[
 u_0^2(h_1^2-h_0^2)=(a_{L0}u_0-a_{L1}u_1)(a_{L0}u_0+a_{L1}u_1)
                         +a_{L1}^2(u_1^2-u_0^2)
\]
bounds \(\ell_0<.000935,\ \ell_1<.002017\) at one ppm if the initial diameter is below 10. The fixed-width conclusion needs equal depths only between the two companions and allows different depths at other latitudes.

If the depths are also common to the high and low pairs, then the two first inequalities form a \(2\times2\) system for \(u_0,u_1\) with determinant exceeding 3.27311530. A first bound starts with \(u_0<10\omega_0\) and uses the second inequality at the high pair. Iterating the two linear bounds with their improved \(C_i\) gives
\[
 \ell_0<.000005337,\qquad\ell_1<.000007897.
\]
In particular the small fixed depth of the existing thin compression cannot be increased to macroscopic size by letting a single parallel control vary through time. These last two estimates use the initial diameter bound and the endpoint metric window alone. The stronger width-ratio estimate uses the normalized reach requirement as well.
