# R1329. A compulsory bend and its explicit first Gram correction at a straight ruling

This concerns the specific metric and true two-roll polar disk of [R1324](R1324-an-exact-extended-flat-polar-collar-on-a-certified-macroscopic-thick-movie.md). It gives a quantitative condition on any exact \(C^2\) continuation at the four axis points, excludes \(C^4\) continuation there, and constructs a \(C^2\) correction of the actual new metric through its entire leading Gram term on each single-roll axis sector. The four intersections of the two roll thresholds and the rest of the closed shoulder are outside this construction.

## The sign and order at the true new seam

Use \(x=1-v,\ e=1/500,\ d=7/2000-e,\ R_*=R(e)\) and the meridian arclength \(s=R(x)-R_*\), increasing away from the cap. Write \(r_0=R_*+s\), where \(R(x)=\rho+Lx+Cx^4/4\). The fixed 58e last spline span has \(r_{58}=\rho+Lx+Bx^3,\ A=L+Cx^3\). The exact cubic coefficients, from the specified binary64 spline words, are
\[
 B=\frac{131767909691487530634544045009752031232}{57792666533282501994293943584010381093},
 \qquad C=\frac{2847855834916073817802912168618535944192}{19264222177760833998097981194670127031}.
\]
On the changed span \(e\le x\le e+d\), the fixed R1324 metric has
\[
 r(s)=r_0+(Bx^3-Cx^4/4)P((x-e)/d),\quad
 P(t)=126t^5-420t^6+540t^7-315t^8+70t^9.
\]
Here \(B-Ce/4>2\), \(A(e)>0\), so
\[
 r-r_0=a s^5+O(s^6),\qquad
 a=\frac{126e^3(B-Ce/4)}{d^5 A(e)^5}>0.
\]
The metric is \(ds^2+r^2du^2\), with \(-rr''=-20R_*a s^3+O(s^4)\) as \(s\downarrow0\). On \(s\le0\), \(r=r_0\) and the given rolled disk is exact.

## A lower bound on the change of the second fundamental form

Fix a rolled axis and put \(u=0\) there. Extend its smooth unit-speed cylinder \(Y\) past the old edge using \(r_0\). In the coordinates \((s,u)\), write its second fundamental form as \((\bar L,\bar M,\bar N)\). The rolled developed coordinate is \(z=r_0\cos u\); its normal curvature tensor is \(\kappa(z)\,dz^2\) with \(\kappa\ne0\) near the axis. Thus \(\bar N=O(u^2)\), \(\bar M=O(u)\), and \(\bar L(0,0)\ne0\). Choose compatible unit normals. For any exact \(C^2\) immersion agreeing with the true cap for \(s\le0\), let \((l,m,n)=(L-\bar L,M-\bar M,N-\bar N)\). Define
\[
 E(h)=\sup_{\ 0\le s\le h,\ |u|\le\sqrt h}\max\{|l|,|m|,|n|\}.
\]
There are \(c,h_0>0\), locally depending on the reference and immersion, such that \(E(h)\ge c h^2\) for all \(0<h<h_0\).

Indeed the Codazzi equations for the true immersion and the comparison cylinder give
\[
 m_s=l_u-\alpha m+O(s^4),\qquad n_s=m_u+\beta l+\alpha n+O(s^4),\qquad
 \alpha=r'/r,\quad \beta=rr'.
\]
The remainder bounds follow from \(r-r_0=O(s^5)\) and \(r'-r'_0=O(s^4)\), multiplied by bounded reference coefficients. The equations hold distributionally for a \(C^2\) immersion. To see this at this regularity, take the distributional exterior derivative of \(\langle n_X,dX_i\rangle\), where \(n_X\) is the \(C^1\) unit normal and \(X_i=\partial_i X\) is \(C^1\). The resulting wedge products give Codazzi via the classical Gauss–Weingarten formulas. The same differentiation of the first-form connection gives Gauss, whose two sides are continuous.

Set \(w=\sqrt h\), and use a nonnegative unit-mass smooth test \(\phi_w(u)=w^{-1}\phi(u/w)\) supported in \((-w,w)\). The dual estimates obtained by solving the two radial equations consecutively, using \(m=n=0\) at \(s=0\), are
\[
 |\langle m(h),\psi\rangle|\le C h(E\|\psi'\|_1+h^4\|\psi\|_1),
\]
\[
 |\langle n(h),\psi\rangle|\le C\{h^2E\|\psi''\|_1+
 h E\|\psi\|_1+h^6\|\psi'\|_1+h^5\|\psi\|_1\}.
\]
The integrating factors depend only on \(s\). These bounds follow by transferring one angular derivative to the test in each radial integration. Taking \(\psi=\bar M(h,\cdot)\phi_w\) in the first gives \(\|\psi'\|_1=O(1)\); taking \(\psi=\bar L(h,\cdot)\phi_w\) in the second gives \(\|\psi''\|_1=O(w^{-2})\). Also \(|\langle\bar Nl,\phi_w\rangle|\le Cw^2E\). The pointwise quadratic remainder \(ln-m^2\) is bounded by \(2E^2\). Testing the difference of the two Gauss determinants now gives
\[
 c_0h^3\le C\bigl(hE(h)+E(h)^2+h^4\bigr).
\]
If \(E(h)\ge h\) the conclusion already holds; otherwise \(E(h)^2\le hE(h)\). This proves the claim. A \(C^4\) continuation would give \(E(h)=o(h^2)\) by matching two derivatives of the second form with the smooth true cylinder on the cap. The result permits \(C^2\) continuation.

For the particular R1324 initial physical interpolation \(\Delta X=X-Y\), its angular derivatives through order two are \(O(s^5)\), its first radial and mixed derivatives \(O(s^4)\), and its second radial derivative \(O(s^3)\), since the beta gate has fifth-order contact. Consequently the actual Gaussian curvature satisfies
\[
 |K_X(s,u)|\le C(s^3u^2+s^4).
\]
This follows by expanding its determinant against \(\bar N=O(u^2),\bar M=O(u)\), with the unit-normal difference \(O(s^4)\). Along any \(C^1\) curve passing through this axis point with parameter \(h\), both \(s,u=O(h)\). A regular \(C^1\) material change preserving the rim as a set therefore cannot make this unchanged physical patch isometric to the fixed target: its curvature along a transverse material meridian is \(O(h^4)\) while the target has a nonzero cubic coefficient. This assertion uses the observed cap as the reference and a regular material correspondence; it imposes no such curvature bound on a physically changed patch.

## An explicit change of physical surface

In developed Cartesian coordinates \((z,y)\), take the axis cylinder \(Y(z,y)=\gamma(z)+y e_y\) with \(T=\gamma'\), \(T'=\kappa n\), \(n'=-\kappa T\) and \(|\kappa|\) bounded away from zero. The true reference metric differs from the Euclidean metric by the tensor
\[
 H=(r^2/r_0^2-1)e_\theta\otimes e_\theta,\quad
 r_0=\sqrt{z^2+y^2},\quad e_\theta=(-y,z)/r_0 .
\]
Extend \(H=0\) inside the cap. Along each straight ruling put
\[
 V=\tfrac12\int_0^y H_{yy}(z,t)\,dt,\quad
 U=\int_0^y\{H_{zy}(z,t)-V_z(z,t)\}\,dt,\quad
 W=(U_z-H_{zz}/2)/\kappa.
\]
The true displacement \(\Delta X=UT+Ve_y+Wn\) has zero two-jet on the cap. Indeed \(H=O(s_+^5)\) is \(C^4\) across the rim, and the formulas use at most two derivatives in \(z\) to produce the displacement. These definitions may be used on any sufficiently small axis sector avoiding the other roll and the flat threshold, including each nonzero-curvature axis itself. For any point of a ruling inside the cap, its full integration segment stays inside the cap.

The linearized metric of \(\Delta X\) in these coordinates is exactly \(H\), since \(2(U_z-\kappa W)=H_{zz}\), \(V_z+U_y=H_{zy}\), \(2V_y=H_{yy}\). Thus the full nonlinear first form of \(Y+\Delta X\) minus the specified fixed metric is exactly the positive semidefinite matrix \((D\Delta X)^TD\Delta X\), with the Jacobian written in ambient-by-material order. The active part of each integration chord has length at most \(C\sqrt s\): its squared length is bounded by \(r_0^2-R_*^2\), both when the chord starts inside the reference circle and when its entire segment is outside. Also \(\partial_z^j H=O(s^{5-j})\) for \(0\le j\le4\). The formulas give \(W=O(s^4)\), \(W_z=O(s^3)\), and all first displacement derivatives \(O(s^3)\). The actual Gram error is therefore uniformly \(O(s^6)\) on the sector, whereas the pure cylinder has a nonzero fifth-order Gram term. At the axis itself the only nonzero first displacement component is \(V_y=H_{yy}/2\), and the exact residual has norm \(H_{yy}^2/4\). At the four intersections of the roll thresholds, \(\kappa=0\) and this formula does not apply.

For comparison, on any compact angular subarc where its cap traces are analytic and \(N\ne0\), the complete Gauss–Codazzi system has the analytic noncharacteristic form
\[
 L=(M^2-rr'')/N,\qquad M_s=L_u-(r'/r)M,\qquad
 N_s=M_u+rr'L+(r'/r)N.
\]
Analytic Cauchy existence on the shoulder side, followed by Gauss–Weingarten integration with the actual boundary frame and position, gives a local exact \(C^2\) continuation over the subarc. Compactness yields a width depending on that subarc. The axis correction above concerns a different part of the rim, where this division by \(N\) fails.

## Size in this actual metric

[The first-variation implementation](../computations/199e704e_construction_axis_chord.py) differentiates the fixed spline/beta formula through third order and splits the radial quadrature where the ruling enters the active region. Its output evaluates the stable Gram-remainder identity rather than subtracting nearly equal physical unit metrics. The size is strongly scale dependent. For the 81-angle grid at \(s=10^{-4}\), pure-cylinder error was \(3.39213\times10^{-12}\), whereas the new first-step peaks were \(7.61334\times10^{-8}\) and \(1.63912\times10^{-6}\) for \(|\kappa|=.58\) and \(.125\). This step worsens the measured residual there.

On the independent 33-angle grazing grid at \(s=10^{-10}\), the pure-cylinder error was \(3.54905\times10^{-42}\); the first-step residuals from the factored formula were \(8.55208\times10^{-44}\) and \(1.84123\times10^{-42}\). [An additional numerical evaluation](../computations/199e704e_construction_axis_iterate.py) applies the same three integrations to the negative first-step Gram remainder. It uses finite differences for derivatives of that tensor. At \(s=10^{-7}\) the pure error was \(3.54890\times10^{-27}\); the respective first corrections gave \(8.55116\times10^{-26}\) and \(1.84103\times10^{-24}\). The second polarized estimates on two differencing/quadrature settings were \(8.55\times10^{-31},8.68\times10^{-31}\) and \(3.96\times10^{-28},4.02\times10^{-28}\). These last four values are numerical diagnostics. No convergence theorem for repeated application, global extension across the threshold intersections, full closed-surface Gram bound or new reach certificate follows from this sector calculation.

The first check can be repeated using the restored R1324 input directory with
`python 199e704e_construction_axis_chord.py INPUTS`. The independent second-iteration diagnostic uses only NumPy and the first module, through `python 199e704e_construction_axis_iterate.py`. Last digits at these scales depend on the implementations of the elementary functions and finite differences.
