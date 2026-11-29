# R954. Each complete R953 terminal shoulder requires a nonaxisymmetric tangent component larger than ten percent

Use the actual fixed preloaded metric \(g_\epsilon\), the two complete cylindrical disks and the whole cylindrical middle annulus of R953. Fix any \(0<\epsilon\le10^{-4}\) in the analytic range of R953. Let a putative \(C^2\) closed embedded terminal field have those registered boundary data, reach at least \(.03D\), and induced metric within relative operator error \(10^{-6}\) of \(g_\epsilon\). On **each** of the two shoulders the following two assertions hold.

* Some material circle has either an angular tangent RMS outside the registered rotational component greater than \(.10r_0(u)\), or a meridional tangent RMS outside that component greater than \(.10\).
* The maximum positional distance from its own rotational average exceeds \(10^{-4}\) somewhere on the shoulder.

These are necessary estimates for actual Cartesian fields on the full angular circle, without assumptions on derivatives of the metric error. They apply to exact isometries as well. They do not establish unique continuation of every nonaxisymmetric Cauchy field across the shoulder. The second assertion is a separate zeroth-order estimate; large derivatives on their own need not imply a large positional deviation.

## Registration and the variable-curvature meridians

In coordinates of R953 let \(Q_s\) be the rotation increasing the material angle in the horizontal \(XZ\) plane, so it fixes \(e_Y\), and \(J=(d/ds)Q_s|_{s=0}\). Write \(\langle\cdot\rangle=(2\pi)^{-1}\int_0^{2\pi}\cdot\,ds\), use the associated RMS norm, and set
\[
 V(u)=\langle Q_{-s}F(s,u)\rangle,\quad
 P(s,u)=Q_sV(u),\quad R(u)=|V(u)-(V(u)\cdot e_Y)e_Y|,\quad Y(u)=V(u)\cdot e_Y .
\]
The two tangent residuals are \(F_s-Q_sJV\) and \(F_u-Q_sV'\). These are derivatives of the same averaged Cartesian map. All rotations here use the fixed material angular labels and the specified grip coordinates.

For completeness the undeveloped R953 reference has metric \(g_{\rm rot}=du^2+r_0(u)^2ds^2\), where \(u\) is actual meridional arclength and \(p'_0=\cos\theta_0,\ r'_0=\sin\theta_0\). The initial map uses \((f_\epsilon(X),Y+G_\epsilon(X),Z)\) with \(f_\epsilon'=\cos(\epsilon w),G_\epsilon'=\sin(\epsilon w)\), \(X=r_0\cos s\), \(w=S_5((|X|-.04)/10)\) even with values in \([0,1]\). Thus the true \(g_\epsilon=g_{\rm rot}+2\sin(\epsilon w)dX\,dp_0\), with the product interpreted as the quadratic form. Since \(dX,dp_0\) are restrictions of orthonormal Cartesian covectors, their cross term is bounded in relative norm by \(\sin\epsilon\). Its \(ss\) entry is zero; its mixed and \(uu\) entries have zero angular mean. This follows respectively by oddness in \(\sin s\) and by changing \(\cos s\) to \(-\cos s\). Consequently
\[
 g_{\epsilon,ss}=r_0^2,\qquad \langle g_{\epsilon,su}\rangle=0,\qquad
                  \langle g_{\epsilon,uu}\rangle=1 .
\]
Let \(g_F\) be the actual metric and \(\eta=10^{-6}\). Its length and intrinsic distance distortions from \(g_{\rm rot}\) lie in \([1-e,1+e]\) with \(e=.00012\), by multiplying the two relative metric factors and taking square roots. In addition \(|\langle(g_F)_{su}\rangle|\le2\eta r_0\), by polarizing the operator bound relative to \(g_\epsilon\) and using its two diagonal entries.

The initial disk-center separation gives \(D\ge2\ell(.20)>25.56\), even after the common initial development. Use \(\rho=.75<.03D\). Along either shoulder the reference radius satisfies \(1.66<r_0<9\). The shoulder in increasing \(u\) consists of a quarter with curve length \(Q=1.24\pi/2\), two full pulses of total length 10.6, and another quarter of length \(Q\). Its terminal physical level difference is
\[
                         |Y(u_{\rm right})-Y(u_{\rm left})|=\ell(1.32)<8.42 .
\]
Indeed on all three actual levels \(F_Y=G_{\alpha_1}(r\cos s)-j\ell(1.32)\) and \(G_{\alpha_1}\) is odd, so its circle mean is exactly zero. The inequality follows from \(b<1.28,\ J(1.32)<2.93,\ \ell=2b+2J\) in R953. On the pulse pair \(|r'_0|\le\sin .20<.199\). On the interval \(I\) obtained by removing the outermost half of each quarter from the shoulder one has \(|r'_0|\le1/\sqrt2<.708\), because the eased angular clock passes through \(\pi/4\) at its midpoint. The two omitted pieces have total length \(Q<1.949\).

## A finite-chord estimate for the actual competing surface

If two marks have intrinsic \(g_{\rm rot}\)-distance \(d\le D_*\) with \((1+e)D_*<\pi\rho\), their physical chord \(l\) obeys
\[
 (1-e)\left(1-\frac{(1+e)^2D_*^2}{24\rho^2}\right)d
                   \ \le l\ \le(1+e)d .                         \tag{1}
\]
For the lower bound take a minimizing geodesic on the actual closed surface, with length \(L\in[(1-e)d,(1+e)d]\). A \(C^2\) regular surface has continuous Christoffel coefficients; local minimizers satisfy the geodesic equation and are \(C^2\), as follows in a coordinate neighborhood from the Euler equation for the minimizing constant-speed energy curve. In detail the weak equation makes the momentum \(g_{ij}\dot x^j\) Lipschitz for a unit-speed local minimizer, so \(\dot x\) is continuous and the equation then gives continuous second derivatives. Reach bounds both principal curvatures in absolute value by \(1/\rho\): the tangent normal balls of every smaller radius, tested to second order on either side at a point, give this inequality. The unit spatial tangent of the minimizing geodesic therefore turns at speed at most \(1/\rho\). Project its chord on the tangent at the midpoint; on each side at arclength \(v\) from the midpoint the projection of the tangent is at least \(\cos(v/\rho)\). Hence \(l\ge2\rho\sin(L/(2\rho))\ge L[1-L^2/(24\rho^2)]\), yielding (1).

Two marks with equal \(s\) and radial difference \(h\) have \(d=h\). The constant-\(s\) path attains this length and any other material path has length at least the absolute difference of the global meridian coordinate. This last inequality persists through the poles by continuity, or by using a short polar cap chart. Along a circle at \(u\) with angular displacement \(k\in[0,\pi]\), one has \(2r_0\sin(k/2)\le d\le r_0 k\). The lower estimate is the actual Euclidean chord of the rotational reference immersion and the upper is the circular arc. For diagonal pairs \((0,u),(k,u+h)\) and \((0,u),(-k,u+h)\), the two values of \(d\) agree by the reflection isometry of \(g_{\rm rot}\). One can first traverse the radius-\(r_0(u)\) circle then follow the material meridian, giving \(d\le r_0(u)k+h\). The reflection is used solely for \(g_{\rm rot}\), not attributed to the actual immersed field.

## A ten-percent bound on the two actual tangent residuals

Suppose on one entire shoulder both RMS residuals are bounded respectively by \(.10r_0\) and \(.10\). Periodicity and integration by parts give \(\langle Q_{-s}F_s\rangle=JV\); also \(\langle Q_{-s}F_u\rangle=V'\). Orthogonality to the constant mean in the rotating frames implies
\[
 R^2=\langle |F_s|^2\rangle-\langle |F_s-Q_sJV|^2\rangle,\qquad
 \langle F_s\cdot F_u\rangle=JV\cdot V'
     +\langle(F_s-Q_sJV)\cdot(F_u-Q_sV')\rangle .
\]
The first identity bounds \(R/r_0\) between \(\sqrt{.99-\eta}\) and \(\sqrt{1+\eta}\). In particular the interval of possible values of \(R-r_0\) has total width less than .0453, uniformly using \(r_0<9\). The second identity, Cauchy-Schwarz and the preceding mean mixed estimate give
\[
                 R|\omega'|=|JV\cdot V'|/R<.0102 ,
\]
where \(\omega(u)\) is the horizontal azimuth of \(V\). It has a continuous lift since \(R>1.64\). For \(h\in[.320,.326]\), with here and below \(u,u+h\) in \(I\), let \(T=R(u+h)|\sin(\omega(u+h)-\omega(u))|\). The last bound yields \(T<.057h\), using \(R_{\max}/R_{\min}<9.01/1.64\). The cosine of the angle difference is positive by the same integration. In terms of the old radial direction at \(u\), the horizontal displacement of \(V\) has one component of magnitude \(T\); the other is bounded by
\[
    |r_0(u+h)-r_0(u)|+.0453+T^2/R(u+h).
\]
Here \(R_1(1-\cos\Delta\omega)=T^2/[R_1(1+\cos\Delta\omega)]\). Dividing by \(h\), the two components therefore have respective bounds .057 and .342 on the pulse pair, and .057 and .851 on all of \(I\).

Jensen's inequality along the short meridian and the RMS radial hypothesis imply
\[
 \big\|[Q_{-s}F(s,u+h)-V(u+h)]-[Q_{-s}F(s,u)-V(u)]\big\|_{L^2(ds/2\pi)}
                            \le.10h .
\]
Every individual meridional spatial chord has length at least \((1-e)[1-(1+e)^2h^2/(24\rho^2)]h>.9919h\) by (1). The squared RMS of that chord is the squared mean chord \(|\Delta V|^2\) plus the squared RMS of its mean-zero difference. Thus \(|\Delta V|>.986h\). The horizontal component estimates imply \(|\Delta Y|>.921h\) on intervals wholly in the pulse pair, and \(>.493h\) on every such interval in \(I\); the conservative choices follow by squaring .986 and subtracting the two corresponding squared bounds. In particular the sign of \(\Delta Y\) is constant on the whole connected set \(\{(u,h):.320\le h\le .326,\ [u,u+h]\subset I\}\). This is a sign statement for the true mean vertical displacement, not an assumed monotonicity of the immersion.

Split the 10.6-long pair into 33 equal intervals and each retained half quarter into three equal intervals. All the step lengths belong to \([.320,.326]\). The omitted portions at the two ends can change the mean height by at most \((1+e)Q\), using the actual length bound on each meridian and averaging. The triangle inequality with the common sign gives an absolute total terminal height difference greater than
\[
             .921(10.6)+.493Q-(1+e)Q>8.75.
\]
This contradicts the actual terminal \(\ell(1.32)<8.42\), proving the first assertion separately on each shoulder.

## Independent positional bound

Suppose \( |F-P|\le\xi=10^{-4}\) on one full shoulder. For two material marks, the chord for \(P\) differs from the chord for \(F\) by at most \(2\xi\). Use \(k=.015\) and the same-\(u\) pair above. The \(P\)-chord has length \(2R\sin(k/2)\). The bounds (1) and \(r_0<9,\ D_*=9k=.135\) give
\[
 r_0(1-e)\left(1-\frac{(1+e)^2(.135)^2}{13.5}\right)
       -\frac{\xi}{\sin(k/2)}
 \le R\le
 r_0(1+e)\frac{k}{2\sin(k/2)}+\frac{\xi}{\sin(k/2)} .
\]
Here \(24\rho^2=13.5\). It follows that \(|R-r_0|<.027\), in particular \(R>1.633\). For a radial step \(h\in[.320,.326]\), put \(k=h/r_0(u)\), and denote the two diagonal chord lengths of \(P\) by \(L_\pm\). From (1) with their common \(d\le2h\),
\[
 \begin{split}
 L_++L_-&\le4(1+e)h+4\xi,\\
 |L_+-L_-|&\le
      [2e+(1+e)^2(2h)^2/13.5]\,2h+4\xi .
 \end{split}
\]
The difference of their squared lengths has magnitude \(4R(u)R(u+h)|\sin\Delta\omega|\sin k\) by the planar cosine rule. The denominator \(4R(u)\sin k\) is greater than \(3.90h\), using \(r_0>1.66\), the above radius error and \(\sin k/k\ge1-k^2/6\). Multiplying the preceding bounds and dividing gives \(T=R(u+h)|\sin\Delta\omega|<.067h\): after dividing by \(h\) the numerical upper bound is
\[
 \frac{4(1+e)+4\xi/.320}{3.90}
 [2(2e+(1+e)^2(.652)^2/13.5)+4\xi/.320]<.067 .
\]
The upper bound on a radial \(P\)-chord is \((1+e)h+2\xi<.327\). As both endpoint radii exceed 1.633, \(\cos\Delta\omega>0\). Therefore its horizontal radial component divided by \(h\) is at most \(|\Delta r_0|/h+2(.027)/.320+.067^2(.326)/1.633\), which is below .370 on the pulse pair and below .878 on all of \(I\). The transverse horizontal component is less than .067. Equation (1) for that radial chord before subtracting \(2\xi\) gives \(|\Delta V|>.991h\). It follows that \(|\Delta Y|>.916h\) on the pulses and \(>.450h\) on \(I\). The connected sign and the same actual partition give a total height difference greater than
\[
                  .916(10.6)+.450Q-(1+e)Q>8.63 ,
\]
again a contradiction.

For arbitrarily small fixed positive \(\epsilon\) all three specified level traces tend in \(C^2\) to registered horizontal rotational traces, and the actual R953 arclength-shot comparison tends uniformly to a surface of revolution through the full macroscopic phase. In particular for sufficiently small \(\epsilon\) the large tangential residuals required above must develop on the interior of both shoulders. Merely continuing the registered lowest angular mode, or correcting its position in a \(10^{-4}\) tube around the averaged circles, cannot furnish a qualifying terminal surface. The estimates leave higher angular modes and interacting mixed-sign regions available. They do not prove that the whole radial boundary forces the original surface, and make no restriction on unspecified cap placements in another input.
