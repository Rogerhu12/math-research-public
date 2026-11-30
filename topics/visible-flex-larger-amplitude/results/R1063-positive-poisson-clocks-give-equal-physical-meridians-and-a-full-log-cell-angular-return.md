# R1063. An equal-length Bishop annulus with positive physical density, and exact angular return over a complete log-radius cell

We construct a new finite input. In the first version every physical marked meridian has exactly the same length. A genuine material diffeomorphism retains that meridian's complete initial speed at all group phases. The full relative three-entry operator is below .143 on an explicit closed sphere with reach at least .48. In a second version a finite log-radius cell has identity angular return on the entire circle. Composing cells gives explicit uniform bounds on the other two entries, and also an actual curvature cost. These versions have different speed words. Neither imports the macroscopic held estimate of R1053.

## A disc with a killed Poisson kernel and the physical measure

Use \(e=(\cos s,\sin s,0)\) and identify a horizontal vector with a complex number. Define
\[
 v_s(U)=U_x\sin s-U_y\cos s,\qquad f_s(U)=\sqrt{1+v_s(U)^2}.
\]
A subscript \(s\) on \(f_s\) denotes the angular label. Actual angular differentiation below is written \(\partial_s\). On a true unit parameter disk let
\[
 w(\xi)=\tfrac m4(1+\xi)^2,\quad z=w^2,\quad
 U=\frac{2w}{1-|w|^2},\quad l(w)=\sqrt{\frac{1+|w|^2}{1-|w|^2}},
 \qquad 0<m\le .20 .
\]
The analytic map to the parameter \(w\) is one-to-one in the open disk: the square is injective on \(\Re(1+\xi)>0\). Its boundary cusp at \(-1\) is traversed with zero velocity, and \(U=0\) there. The following identities require no inverse map at the cusp:
\[
 \frac{f_s(U)}{l(w)}=\frac{|1-ze^{-2is}|}{\sqrt{1-|z|^2}},\qquad
 \frac{U}{l(w)}=\frac{2w}{\sqrt{1-|z|^2}}.                            \tag{1}
\]
Squaring gives the first identity directly. In the \(z\)-disk write \(h=|1-ze^{-2is}|/\sqrt{1-|z|^2}\). Then
\(\Delta\log h=2/(1-|z|^2)^2\) and \(|\nabla\log h|=1/(1-|z|^2)\), by differentiation. Also \(z^{1/2}/\sqrt{1-|z|^2}\) on either local branch has Laplacian \(3z^{1/2}/(1-|z|^2)^{5/2}\). Indeed for holomorphic \(g\) and \(j=j(|z|^2)\) the Laplacian of \(gj\) is \(4[(g+zg')j'+g|z|^2j'']\). Pulling back by \(z=w(\xi)^2\), both sides of (1), including both real components of the second expression, solve
\[
 (\Delta_\xi-V)h=0,\qquad V=\frac{3|(w^2)'|^2}{(1-|w|^4)^2},
 \qquad 0\le V\le v_*:=\frac{12m^4}{(1-m^4)^2}.                       \tag{2}
\]
All coefficients and solutions are smooth on the *closed parameter disk*, with the ordinary positive definite Laplacian as principal part. The cusp does not lead to a zero principal coefficient or a singular inverse derivative.

Write \(P(x,\theta)=(1-|x|^2)/(2\pi|e^{i\theta}-x|^2)\) for the usual disk Poisson density against \(d\theta\), \(G=(-\Delta_D)^{-1}\) for zero boundary values, and \(P_V\) for (2). For interior \(x\),
\[
                 (1-v_*)P(x,\theta)\le P_V(x,\theta)\le P(x,\theta).
                                                                         \tag{3}
\]
For bounded continuous boundary data the integral equation \(h=P[h_\partial]-G(Vh)\) is uniquely solvable since \(\|G\|_{\infty\to\infty}=1/4\); compare the solution to \( -\Delta u=1\). The maximum principle and positive boundary data first give the upper comparison, and then the lower comparison with \(P-G(VP)\). Pointwise \(GP/P\le1\): the Fourier series for the disk Poisson kernel gives
\[
 GP(x,\theta)=\tfrac14(1-|x|^2)\int_0^1P(tx,\theta)\,dt .
\]
This also follows by applying \(-\Delta\) to each harmonic monomial times \(1-|x|^2\). In the ratio use \(1-|tx|^2\le1\) and \(|e^{i\theta}-x|\le 2|e^{i\theta}-tx|\), since the latter distance is at least \((1-t)|x|\). Approximation by nonnegative smooth boundary data gives (3). For use as a physical density one can obtain the ordinary smooth kernel on the boundary by taking the outward normal derivative of the Dirichlet Green function with fixed interior pole, locally away from that pole. Here the disk boundary and \(V\) are smooth and the poles below lie in a fixed compact interior set. Equivalently angular derivatives can be obtained by rotating the disk in the integral equation: derivatives of the Dirichlet solution for rotated smooth coefficients have the same uniformly invertible \(I+G V\), and Green's formula gives the boundary kernel. No singular pole approaches the cusp.

Fix \(\lambda=.36,\ q=2\sqrt\lambda=1.2\), and evaluate (2) at
\[
 x_\varphi=-1+q e^{i\varphi/2},\qquad -\pi/2\le\varphi\le\pi/2 .
\]
These are strictly interior since \(q<2\cos(\varphi/2)\). Their actual velocity vectors have constant modulus \(d=2\lambda m/(1-\lambda^2m^2)\) and directions \(e^{i\varphi}\). Put \(\bar P_V=\pi^{-1}\int P_V(x_\varphi,\theta)d\varphi\) and define
\[
 d\mu(\theta)=\frac{l(\lambda m)}{l(w(e^{i\theta}))}\bar P_V(\theta)d\theta,
 \qquad M_0=\int d\mu,\qquad B(\theta)d\theta=d\mu/M_0.                \tag{4}
\]
The data, operator and source set are conjugation-symmetric; \(B\) is positive, even and smooth across the endpoints of \([-\pi,\pi]\). Its exact unnormalized mass is strictly less than one. Indeed \(1/l(w)=(1-h)/\sqrt{1-h^2}\) with \(h=|z|\). Applying \(\Delta_z-3/(1-h^2)^2\) gives the strictly negative quantity \((h+1)^2(h-1)/[h(1-h^2)^{5/2}]\) on \(0<h<1\). After analytic pullback, \(1/l(w)\) is smooth even at the tip. By the strict maximum principle the solution with its boundary data is strictly smaller in the interior. Multiply its evaluation by \(l(\lambda m)\) and average to obtain \(0<M_0<1\). The lower bound \(M_0\ge(1-v_*)l(\lambda m)/l(m)>0\) follows from (3).

Equations (1)–(4) now give simultaneous *exact* physical means:
\[
 \int f_s(U(\theta)) B(\theta)\,d\theta=
   \frac1{\pi M_0}\int_{-\pi/2}^{\pi/2}\sqrt{1+d^2\sin^2(s-\varphi)}\,d\varphi
   =:F_*,\qquad
 \int U(\theta)B(\theta)\,d\theta=\frac{2d}{\pi M_0}\,e_x .             \tag{5}
\]
The first integral on the right has one full period of its integrand. The vector identity has nonzero sign because the source is a semicircle, not a complete vector circle. The normalizing mass \(M_0\) is included in both results.

For derivative estimates, let \(C=2\sqrt2/\pi\) be the mean of \(\cos(\varphi/2)\). Pair the usual kernels at the conjugate source points. Convexity of reciprocal on positive numbers bounds that pair below using the average of its denominators. The resulting ratio (without \(2\pi\)) is
\[
 \frac{2q c-q^2}{q^2+2(1-qc)(1+\cos\theta)},\qquad c=\cos(\varphi/2).
\]
It is an increasing convex function of \(c\) on the source interval, as is seen by differentiating the ratio of these affine functions. Substitute \(C\) by Jensen. Writing \(p=\cos(\theta/2)\ge0\) gives
\[
 \frac p{\bar P(\theta)}\le
 2\pi\max_{0\le u\le1}\frac{u[q^2+4(1-qC)u^2]}{2qC-q^2}<9.8 .
\]
The derivative in the numerator is at least \(q^2+12(1-qC)>0\), so the maximum is at one. Combining with (3),(4), for all allowed \(m\) we have \(B\ge .94\bar P\); for \(m\le.07\) the factor is \(>.994\). Also
\[
 M:=\max|U|=\frac{2m}{1-m^2},\qquad |dU/d\theta|\le
 \frac{2m(1+m^2)}{(1-m^2)^2}\,p .                                    \tag{6}
\]
Indeed \(|w_\theta|=mp\) and the largest real derivative of \(2w/(1-|w|^2)\) on this disk is the radial one. These estimates control the real physical speed through the cusp; the conversion never divides by \(w_\theta\).

## A fixed physical clock, exact radial Gram and a complete embedded sphere

Take \(a=1.65,b=4.65,W=b-a=3,m=.20\). Define the actual physical radius by \(dr=W B(\theta)d\theta,\ r(-\pi)=a\); this is strictly increasing through the whole closed interval. Integrate \(S_r=S[U/r]_\times,\ S(b)=I\), extend constantly to the two ends, and form \(F(r,s)=rS(r)e(s)\). In the exterior frame the moving annulus before re-registration is \(Q_\alpha F(r,s-\alpha)\) for \(0\le\alpha\le\pi\), \(Q\) a rotation about \(e_z\). As in R1036 the rigid held-frame map is \(S(a)(Q_\alpha S(a)Q_{-\alpha})^{-1}\). Its inner disk is pointwise fixed. The true initial metric on the annulus is \(\operatorname{diag}(f_s(U(r))^2,r^2)\). The two cap seams are genuinely planar to second order since \(U=U_r=0\) at both ends.

Let \(I(r,s)=\int_a^r f_s(U(y))dy\). At \(b\) this is \(W F_*\), independent of \(s\), exactly. Define \(R\) by
\[
 I(R,s-\alpha)=I(r,s)
\]
and use the actual world position \(Q_\alpha R S(R)e(s-\alpha)\), with the same held-frame transform. The strictly positive derivatives in the two radii furnish a genuine degree-one global material map. Its boundary values are \(R=r,\ R_r=1,\ R_s=0\), and each second derivative agrees there with that of the identity. This follows by differentiating the two genuine boundary constants of \(I\), \(f_s=1\) at the cuffs and \(\partial_r f_s=\partial_s f_s=0\) there. Thus extension by the identity across the *actual* caps is \(C^2\); the unsuffixed \(f_s\) in these statements still denotes the speed, not an angular derivative.

With \(p=s-\alpha,\ P=I_s(r,s)-I_s(R,p)\) (ordinary angular derivatives of \(I\)), the physical relative Gram, in the initial orthonormal frame, is
\[
        \begin{pmatrix}1&P/r\\ P/r&(R/r)^2+(P/r)^2\end{pmatrix}.       \tag{7}
\]
In particular the radial speed equals that at the same true initial label throughout. For \(h=\min(r-a,b-r)\) put \(\delta=\sqrt{1+M^2}-1\). Since both pairs of endpoint integrals are constant, \(|R-r|\le\delta h\). The formula \(|\partial_s f_s|\le M^2/2\) follows from the product of the two orthogonal components of \(U\). Thus \(|P|\le (M^2/2)(2+\delta)h\), also using \(\min(R-a,b-R)\le(1+\delta)h\). Here \(M=5/12,\ \delta=1/12,\ h/r\le3/6.3\), so \(|P/r|<.0862\). The absolute lower-right error in (7) is at most \(2\delta(3/6.3)+[\delta(3/6.3)]^2+.0862^2<.0885\). The absolute eigenvalue bound is \((.0885+\sqrt{.0885^2+4(.0862)^2})/2<.143\) for every radius, angle and phase. The rigid portions have zero error.

Use precisely the rigid ellipse, floor markers, rim clearance and .55 offset of R1036. We verify the changed moving part, rather than assuming its old thickness. Equations (4),(6) give \(|U_r|<[2(.20)(1+.20^2)/(1-.20^2)^2]9.8/(3\cdot .94)<1.570\) globally. For \(n(r)=S(r)e_z\), the R1036 ambient level function \(n(|X|)\cdot X\) has gradient of norm at least one on its entire zero set. Its Hessian bound in the full ambient space, including chords that leave the surface, is
\[
 \max\{\sqrt{(|U_r|+M/a)^2+M^4/a^2},M/a\}+M/a<2.08.                  \tag{8}
\]
Its Taylor estimate gives the inverse ordered normal-chord bound 2.08 for every pair on the upper roof (disk and annulus included). Every active height is at most \(r M\log(b/r)\le bM/e<.714\), with the bound at \(a\) also valid inside the held disk. As in R1036 the curved side projects outside the radius-5.75 disk, so its distance to the changed part is at least 1.10. The marked floor stays more than 1.48 below the changed part. The remaining ordered pairs obey the original rigid body's .549 signed-ball bound. The whole sewn sphere is embedded: radius is a single actual spherical radius on the unregistered active part, the roof exterior is outside it, and the floor is separate. The re-registration is a bijection on each annulus. All phases consequently have reach at least .48; \(D_0<15.73,\ .48>.03D_0\), and the pointwise fixed open grip has diameter \(3.30>.20D_0\).

The active end planes have genuinely distinct orientations. In physical radius put \(r_m=3.15,\ c=W/(2r_m)\). Symmetry of \(B\) makes \(U_x\) even about \(r_m\). Its negative part is at most \(M/8\), since \(w=m p^2e^{i\theta}\) and \(\max_{0\le z\le1/2}z(1-2z)=1/8\). Pair the weights \(1/r\) about the midpoint. The resulting average factor in units of \(1/r_m\) is \(1/(1-c^2 t^2)\), with \(-1\le t\le1\) the centered fractional position. Therefore
\[
 J_x=\int_a^b U_x/r\,dr\ \ge\ \frac W{r_m}\left[\frac{2d}{\pi M_0}
                    -\frac{M c^2}{8(1-c^2)}\right]>.072 .
\]
The complete angular variation is \(T_U\le M\log(b/a)<.433\). In the unit quaternion for the physical end rotation, the horizontal components differ by at most \(T_U^3/24\) from the signed vector primitive divided by two (R1036's direct quaternion differential estimate). The inclination \(\vartheta\) obeys \(\sin(\vartheta/2)=|q_H|\), regardless of a vertical spin. Thus \(\vartheta\ge J_x-T_U^3/12>.065\) and \(\vartheta\le T_U\). Orient the ellipse's axis toward the lifted tip as in R1036. The held-frame displacement of the whole image is at least \(8.5\sin(2\vartheta)-.714>.38\). The four distinct extrinsic floor marks still fix every possible reflection-allowed congruence pointwise; the two true central disk planes differ at phase \(\pi\), giving \(\delta_E>0\). All statements refer to this one closed sphere. The proved held displacement is positive and is below the required macroscopic threshold as a *lower bound*.

## A log-radius clock with identity angular holonomy

Here replace the physical clock, once per input. Put \(x=\log(r/a),\ T=\log(b/a)\), take \(N\) equal log cells of length \(\ell=T/N\), and in each cell traverse the above velocity boundary with \(dx=(\ell/2)B(\theta)d\theta\) on the first half, in increasing \(\theta\) from \(-\pi\) to \(\pi\). Replay it backwards on the second half. At every reversal and cell join \(U=U_x=0\). This gives a \(C^1\) velocity and a \(C^2\) actual annulus and terminal plane jet. Again \(S_x=S[U]_\times,\ S(T)=I\), exactly. For each fixed \(s\) the speed \(f(x,s)=f_s(U(x))\) is even about the center of each cell and its integral in that cell is \(\ell F_*\). The physical \(dr\)-length is not being asserted constant for this changed clock.

In local cell coordinates \(0\le y\le\ell\), write \(I(y,s)=\int_0^y f(u,s)du\). For a provisional angular label \(s\), define \(X(y,s)\) by \(I(X,s-\alpha)=I(y,s)\); use the same cell offset when returning to global log radius. Define \(P=I_s(y,s)-I_s(X,s-\alpha)\), so that \(f(X,s-\alpha)X_s=P\). The unregistered near-cap world position has radius \(a\exp(X+\text{cell offset})\). Its actual first form in these coordinates is
\[
 a^2 e^{2(X+\mathrm{offset})}\{(f(y,s)dy+P\,ds)^2+ds^2\}.
\]
The reflection identities, including the derivative in the label, are
\[
 X(\ell-y,s)=\ell-X(y,s),\qquad P(\ell-y,s)=-P(y,s).
\]
The second uses \(I_s(\ell,s)=0\). Now solve the true periodic ordinary differential equation
\[
 s_y=-f(y,s)P(y,s)/(1+P(y,s)^2)=:\mathcal B(y,s),
 \qquad s(0,\eta)=\eta .
\]
The vector field is smooth in the circle variable, periodic, and odd in the reflected time. The second half flow is exactly the inverse of the first half flow: \(s(\ell-y,\eta)\) and \(s(y,\eta)\) have the same midpoint data and solve the same equation. In particular \(s(\ell,\eta)=\eta\) as lifted real angular labels. The Jacobian is positive, \(s_\eta=\exp\int\mathcal B_s\,dy\); combined with \(X_y|_s=f(y,s)/f(X,s-\alpha)>0\) this proves the true full registration has positive determinant, degree one, and an actual inverse. At the two cuffs \(\mathcal B=\partial_y\mathcal B=\partial_s\mathcal B=0\) because \(P=0,\partial_s f=0\) there. The angular flow and \(X\) both have identity second jets at the cuffs. Composition over all \(N\) cells really returns every rim label and each required cap jet. Dependence on phase is strong \(C^2\) on the real joined sphere.

The phase-zero map is the identity. Relative to its true orthonormal frame the entire measured Gram is now *diagonal*, with entries
\[
 D_x=e^{2(X-y)}\frac{f(y,s)^2}{f(y,\eta)^2(1+P^2)},\qquad
 D_\eta=e^{2(X-y)}(1+P^2)s_\eta^2.                                    \tag{9}
\]
In particular the mixed entry vanishes on the entire annulus. The physical exponential, angular Jacobian and change of initial label in \(f\) are all essential.

Here are bounds with no unspecified large-frequency constant. Set \(F=\sqrt{1+M^2},\ C_1=M^2/2,\ C_2=M^2+M^4/4\), so that \(|f_s|\le C_1,\ |f_{ss}|\le C_2\) when subscripts denote differentiation in this paragraph. By the two exact boundary constants,
\[
 |X-y|\le(F-1)\ell/2,\quad |P|\le2C_1\ell,\quad
 |\partial_s P|\le(2C_2+2C_1^2)\ell .
\]
Here \(|X_s|\le |P|\) in differentiating the second primitive. Consequently
\[
 |s-\eta|\le2FC_1\ell^2,\quad |\log s_\eta|\le C_3\ell^2,\qquad
 C_3=2C_1^2+F(2C_2+2C_1^2).
\]
The bound for the variational equation uses \(|(z/(1+z^2))'|\le1\). There is no accumulation over cells, because each complete endpoint map is the identity. The two logarithms in (9) are bounded in absolute value by
\[
 (F-1)\ell+
 \max\{4FC_1^2+4C_1^2,\ 4C_1^2+2C_3\}\ell^2 .                       \tag{10}
\]
Its exponential minus one bounds the entire relative tensor in operator norm for all angles, radii and phases.

There is a physical, finite-rotation benefit to the symmetric replay too. The quaternion anti-involution \((q_0,q_x,q_y,q_z)\mapsto(q_0,q_x,q_y,-q_z)\) reverses the order of products and fixes every exponential of a horizontal infinitesimal rotation. Approximate the ODE by finite products on reflected subdivisions and pass to the limit. Each palindromic cell rotation has zero quaternion \(z\)-component; the same is true of its inverse. Equal cells compose as powers of a single rotation. Whenever \(TM<\pi\), the total inclination is \(N\) times the individual inclination, in \([0,\pi)\), since the axis is horizontal and the total angle is at most \(TM\). Equation (5) and the quaternion estimate on *one* cell give
\[
 \vartheta\ \ge\ T\frac{2d}{\pi M_0}-\frac{(TM)^3}{12N^2}.            \tag{11}
\]
This is a return for actual spatial frames in one word, not a formal integral of noncommuting angular velocities.

For example \(m=.07,\ N=1\) on the same rigid R1036 exterior has \(M<.141,\ 1.03<T<1.04\). Equations (4),(6) in the doubled traversal give
\[
 |U_r|\le
 \frac{2\,[2m(1+m^2)/(1-m^2)^2]\,9.8}{aT(.994)}<1.67.
\]
The entire ambient bound (8) is below 1.85. The active height is below \(b(.141)/e<.242\) and the complete ordered-pair, fixed grip, \(\delta_E>0\), diameter and reach proof above applies, here with \(\vartheta>.032\) from (11). Equations (9)–(10) hold on that same nonzero finite input.

Finally the \(N\to\infty\) metric improvement in (10) has an incompatible curvature cost if interpreted as one thick limiting construction. On each initial half traversal \(U_x^{\rm hor}\), the Cartesian horizontal component of \(U\) along \(e_x\), goes from zero to \(M\) in exactly one quarter of the log cell (evenness of \(B\)). At some actual station \(\partial_x U_x^{\rm hor}\ge4M/\ell\). At material angle \(s=\pi/2\) set \(v=U_x^{\rm hor}\); the normal curvature along the actual marked radial direction on the static surface is
\[
 \frac{\partial_x v+v(1+v^2)}{r(1+v^2)^{3/2}} .
\]
This follows by differentiating \(F_r=S(e+ve_z)\) and using the unit normal \(S(e_z-ve)/\sqrt{1+v^2}\). For \(4M/\ell>M(1+M^2)\) its absolute value somewhere is at least
\[
 \frac{4M/\ell-M(1+M^2)}{b(1+M^2)^{3/2}}.
\]
Thus the reach upper bound of these real compact smooth-on-the-open-cells surfaces tends to zero for fixed \(m>0\), whatever material registration is used. The curvature bound for reach follows also from the infinitesimal limit of the two ordered normal-ball inequalities. The physical clocks and initial metrics change with \(N\); the construction gives neither same-input refinement nor all requirements of the problem simultaneously. A thickness-preserving physical compensation or a different finite layout is still required.
