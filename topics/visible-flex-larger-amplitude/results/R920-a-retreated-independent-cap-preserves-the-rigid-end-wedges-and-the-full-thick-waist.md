# R920. A cap with shorter support respects the two rigid Cauchy wedges and supports an exact thick closed waist

On the original R915 sphere keep its full middle, its initial metric and both prescribed end chambers. Replace the two cap disks by a single new symmetric arch. The entire angular domain determined from either end by R918's two-sided Cauchy propagation now lies outside the support of the new cap. The Euclidean distance from **every** point of that domain to **every** point of either new cap on the corresponding half is no greater than its original distance. The statement also holds across the two halves, as specified below. The new cap and the old middle bound a complete closed product waist with all three original metric entries and normal radius one. R921 gives the complementary global transverse solution on this same physical input. Two remaining equations in each general shoulder still have to be solved.

## A single independent arch at all phases

Use the notation and units of R915 and R918. On the positive upper arm \(x=x_0(s)\) denotes the original central horizontal coordinate, \(X=x+d(u)\sin\theta_0(s)\) the actual horizontal coordinate inside the original shoulder, \(p_r'=\cos\alpha,\ d'=\sin\alpha\), and \(p=p_r(L),d=d(L)\). The true radial length is \(L=8.24+1.02\pi/2+10^{-6}\). The metric is \(du^2+H^2ds^2,\ H=1+k(s)d(u)\) on the concave arms, \(k=|\kappa_0|\). The other signs are geometric reflections. Write \(\beta=1.22,\gamma=1.16,\ p_i=.08,p_o=.16,\ P=4.5,\ B=.025,\ Z=9.68\). The material radius and diameter results at time zero are the R915 results, \(r_0\ge1,\ D_0<32.78\). The right open grip has diameter greater than 18. The end chambers, mouth and fixed metric are the actual ones of R915.

Let \(X_0=.012,\ X_2=X_0+(\sin(.08)+1.16)/.999+4.5,\ X_3=X_2+(\sin\beta-\sin(.16)+1.16)/.999\). Take a symmetric rounded tent \(\eta\) supported in \([X_0,X_2]\), of height \(V=1.565\), two ramp widths \(a=V/(1-e_c)\), \(e_c=.0001\), and plateau length \(P_c=X_2-X_0-2a\), with \(2.609<P_c<2.612\). On the ascending ramp \(0\le v\le a\) its derivative equals \(S_5(v/(e_ca))\) on the first \(e_ca\), is one on the middle and equals \(S_5((a-v)/(e_ca))\) on the last \(e_ca\). Here \(S_5(z)=10z^3-15z^4+6z^5\); integration from zero ends exactly at \(V\). Reflect this ramp at the other end. In particular \(0\le\eta\le V,\ |\eta'|\le1\), and all joins have the derivatives used by the surface.

Use the actual middle phase \(\tau=S_5(t/.9)\) with constant continuation outside the time ramp. Its true half shortening is \(D_m(\tau)=\int_0^{X_e}(1-\cos(\tau\psi(X)))dX\), where \(\psi\) is precisely R915's stopped clock, and \(X_e=X_3+.012\). Select the cap scale by
\[
  \int_0^{X_2}(1-\cos(\lambda\eta))\,dX=D_m(\tau).
                                                               \tag{1}
\]
There is one such \(\lambda\in[0,1)\) for every \(\tau\). To check the actual budgets, the two R915 ideal angular transitions have measure \(dX_*=|d\sin\theta_0|+|d\psi|\); their total extra width from the clock is less than .0033. Thus
\[
  D_m(1)\le P(1-\cos\gamma)+2(\gamma-\sin\gamma)
       +(\sin\beta+\sin p_i-\sin p_o)(1-\cos\gamma)+.0033<3.71.
\]
Also \(D_m(1)>3.445\) from the actual full displacement in R915. On the new ramps \(dX\ge d\eta\) and the plateau is genuine. At unit scale the left side of (1) is at least \(P_c(1-\cos V)+2(V-\sin V)>3.72\). It is strictly increasing for positive scale. Its analytic function of \(\lambda^2\) has strictly positive derivative on \([0,1]\), including at zero. The same representation applies on the right in \(\tau^2\). Hence the nonnegative root is continuous at zero, with a smooth positive factor in \(\lambda/\tau\) there, and no cap data can be adjusted independently at another phase.

We record conservative phase-uniform bounds. From \(\sin(\tau z/2)\ge\tau\sin(z/2)\) one has \(D_m(\tau)\ge3.445\tau^2\). By contrast the left side of (1) is at most \(\lambda^2\int\eta^2/2\). On each ramp the pushforward \(dX-d\eta\) is nonnegative of mass \(a-V<.000157\). Therefore \(\int\eta^2/2\le P_c V^2/2+V^3/3+(a-V)V^2<4.50\); in particular \(\lambda\ge .83\tau\). With \(G(X)=\int_{|X|}^{X_e}\sin(\lambda\eta(q))\,dq\) on the main range and zero outside the outer support, put \(G=G(0)\). Then
\[
  G\le P_c\sin V+2(1-\cos V)+2(a-V)<4.64 .
\]
Let \(A=J_\tau-J_0\) be the *actual waist depth increase of the original moving middle*. In R915 \(0\le A\le G_{\rm old}<6.119\), with \(G_{\rm old}\le \tau\int\psi\,dX<7.58\tau\). For the last inequality use \(P\gamma+\gamma^2+\gamma(\sin\beta+\sin p_i-\sin p_o)+.0033\gamma<7.58\). The new \(G\) at \(\lambda=.7\) is at least \(P_c\sin(.7V)+2(1-\cos(.7V))/.7>3.85\). On \([0,.7]\) concavity of sine gives \(G\ge(3.85/.7)\lambda\). On \([.7,1]\) use monotonicity. In both cases
\[
                 0\le A\le\min(1.67G,6.119).                  \tag{2}
\]
The strict decimal bounds here and below may be obtained from the alternating sine and cosine series through degrees 13 and 14 (and the next-term error) on the indicated arguments.

On the positive half, right-normalized \(f_c(X)=X+\int_X^{X_e}(1-\cos(\lambda\eta))\,dq\). The negative half is obtained by reflection about the moving waist plane \(x=D_m\); outside the support the left chamber translates by \(2D_m\) and the right is fixed. The two actual *complete disk maps*, on their original plane domains, are
\[
           (X,z)\longmapsto (f_c(X),\,\sigma[B+p-G(X)],\,z),
                          \quad \sigma=\pm1 .
\]
Their true first column has length one and their second is \(e_z\), so each disk is exactly isometric and its nonzero curvature has magnitude at most one. At a shoulder label \(s\) their argument is \(E_L=x_0(s)+d\sin\theta_0(s)\), not \(x_0(s)\). All four end poses and the complete middle waist horizontal pose match by (1). Within either disk the signed normal parallels for \(|h|<1\) are disjoint: the generating arch is a graph with tangent angle of absolute value bounded by \(V<\pi/2\); each offset has positive tangential multiplier and at fixed horizontal coordinate moves monotonically in its signed normal direction. Extend the graph horizontally through its constant tangent ends before restricting to the disk. The two disks stay apart in signed axial coordinates since \(p-G>9.246-4.64>4.60\). Cap-to-middle normal-center or ball comparisons also follow by axial separation of their positions by more than 4.60, allowing the full unit offsets on both. Within-middle and initial closed-sphere comparisons remain the actual R915 ones.

## Where the true rigid end Cauchy data can reach

Use the radial characteristic coordinate \(\zeta(u)=\int_0^u\sqrt{\alpha'/\cos\alpha}\,dv\). The R918 \(C^2\) argument at the stopped angular guard supplies the actual end pose in its reference Cauchy domain, followed by ordinary strictly hyperbolic uniqueness on each interior compact cone. Here we bound that *entire two-sided domain before either radial boundary supplies data*. Its two side characteristics move inward from radial ends, with absolute coordinate speed \(\sqrt{kH}\ge\sqrt k\). Their initial separation is \(\zeta(L)\). Therefore, if \(\int_{\rm outer\ guard}^{s}\sqrt k\,ds>\zeta(L)/2\), the two inward sides have met before \(s\). This statement concerns the domain determined by the radial end alone. Agreement from new independent data may of course give further agreement. The improper sides at the radial ends may equivalently be approached from compactly truncated intervals, as in R918.

First, \(\zeta(L)<2.97\). On \(0\le u\le U=8.24\) the shallow angle is \(\varepsilon S_5(u/L)\), \(\varepsilon=.008\). Bounding its cosine below by \(\cos\varepsilon\) and integrating \(\sqrt{S'_5(z)}=\sqrt{30}z(1-z)\) bounds this part by \(\sqrt{30\varepsilon L/\cos\varepsilon}/6<.257\). The initial \(10^{-6}\) easing of the second turn adds less than .000002 since \(\alpha'\le1\) and \(\cos\alpha>.99\) there. The regular quarter until its final \(10^{-6}\) has \(\alpha'\ge(1-2\varepsilon/\pi)/1.02>.975\). Changing variables to \(\alpha\), its contribution is at most
\[
 (1/\sqrt{.975})\int_0^{\pi/2}\frac{dz}{\sqrt{\sin z}}<2.70 .
\]
Indeed \(\sin z\ge z(1-z^2/6)\); on \(0\le w\le.412\), \((1-w)^{-1/2}\le1+.75w\) by the secant bound. The resulting integral is bounded by \(2\sqrt{\pi/2}\,[1+.75(\pi/2)^2/30]\). For the last easing write \(z=L-u,\ D(z)=\pi/2-\alpha(L-z)\). On \(0<z\le e=10^{-6}\) it is the sum of \(\varepsilon S_5(z/L)\) and a positive multiple of \((z/e)^4(2.5-3z/e+(z/e)^2)\). Each term satisfies \(zD_i'\le4D_i\); the polynomial factor after the fourth power decreases, and \(S_5(w)/w^3\) decreases. As \(0<D\le z\le e,\ \sin D>.999999D\). Integrating \(\sqrt{D'/\sin D}\) bounds this final piece by \(4\sqrt{e/.999999}<.0041\). These four parts give the claimed bound, without replacing the true stopped quarter by a sharp one.

On the real outer transition let \(\theta=\theta_0(\psi)\); as \(\psi\) increases from 0 to \(\gamma\) inward, \(q=-d\theta/d\psi>0\). From \(dX\ge d\psi-d\sin\theta\) one obtains \(ds\ge(\sec\theta+q)d\psi\). Hence the whole outer transition has
\[
 \int\sqrt k\,ds\ge\int_0^\gamma\sqrt{q(q+\sec\theta)}\,d\psi
 =\beta-p_o+\int_0^\gamma
      \frac{\sec\theta}{1+\sqrt{1+\sec\theta/q}}\,d\psi>1.50.        \tag{3}
\]
Here the exact input gives \(q=C\sin\psi\cos\psi/[(1-C\sin^2\psi)\tan\theta]\) with \(C=(1-\cos^2\beta/\cos^2 p_o)/\sin^2\gamma>1\). For a check on the last strict bound, on the successive closed intervals \([.05,.2],[.2,.45],[.45,.7],[.7,.95],[.95,1.16]\), lower bounds for the last integrand are respectively \(.20,.36,.47,.48,.40\). They follow by using the smaller endpoint product \(\sin\psi\cos\psi\), the larger endpoint denominator factors, and the smaller endpoint \(\sec\theta\); the resulting function is increasing separately in \(q\) and \(\sec\theta\). Together with \(\beta-p_o=1.06\) their sum weighted by the five interval lengths exceeds 1.50. Thus the two real sides meet strictly before the inner end of that transition. Every point of the end-determined wedge has original horizontal coordinate \(x_0(s)\ge X_2\), and in the right upper/lower shoulders its actual original \(X=x_0+d(u)\sin\theta_0\ge X_2\). The unchanged guards and exterior chamber lie outside the active support, with reflected conclusions on the left.

## The physical all-pairs chord, including the opposite half

Take any fixed right-wedge mark with world coordinates \((X_w,Y_w,Z_w)\). We just proved \(X_w\ge X_2\); also \(|Y_w|\le B+p\). The same inequalities apply to right rigid chamber marks. A cap material mark \((X,z)\) has original position \((X,\sigma(B+p),z)\). Marks with \(X\ge X_2\) do not move. Otherwise put \(a=X_2-X,\ F=f_c(X)-X\). The whole cap generator from \(X\) to \(X_2\) has true length \(a\), including when it traverses the opposite pulse. Since \(f_c'\le1\), \(F\ge0\); its endpoint chord satisfies
\[
                       (a-F)^2+G(X)^2\le a^2 .
\]
Consequently the difference of squared world distances from the given wedge point to the given cap point is
\[
 [(a-F)^2+G(X)^2-a^2]-2(X_w-X_2)F
                        -2(B+p-\sigma Y_w)G(X)\le0 .                \tag{4}
\]
There is no restriction on \(z,Z_w\) or on the upper/lower choice at either point. For the left end first reflect the initial positions about its initial midplane and the deformed positions about \(x=D_m\); the true common left translation then reduces the comparison to (4). This includes the full range of cap positions including the other chamber. In particular a material radial terminal segment from any mark in the locked wedge no longer has an overlong cap chord. This proof concerns lengths; normal directions and new arbitrary shoulder pairs require their own bounds.

At \(t=.9\), a cap plateau patch and a rigid cap patch make an unoriented tangent-plane angle \(\lambda(1)V\in(1.29,\pi/2)\). No two original planar open pieces make such an angle: the caps have the same normal line, the vertical middle planar pieces come from section tangent angles \(0,\pm\beta,\pi/2\), and the nonconstant-angle middle and shoulders have no further open plane directions. For the latter on the radial interiors \(\alpha'>0\) and on a cylindrical angular guard the meridian still has nonzero curvature. The smooth round chamber surfaces outside the listed true planes likewise have no planar interior. The original unoriented angle list is contained in \(0,\beta,\pi-2\beta,\pi/2-\beta,\pi/2\). An open plane piece of the terminal complete surface would have to be covered by the original planar pieces under any equality of unmarked images; for an embedded original surface this follows from the common local surface charts (or invariance of domain at an open disk). The two terminal cap patches are already present regardless of the shoulder interior. Compactness modulo bounded translations and the compact orthogonal group upgrades lack of equality to strictly positive unmarked rigid-shape distance, including reflections. The full-image held distance uses a different witness: the true left chamber translates horizontally by \(2D_m(1)>6.89>.2D_0\). Whenever the filled-in shoulders have horizontal coordinates between their real endpoint extrema and the leftmost mark of the entire initial image is the original left chamber extremum, that mark is at least \(2D_m(1)\) from the entire terminal image. The actual R921 same-abscissa curves have precisely this property by their constant-sign longitudinal derivative; the prescribed pieces do too. The new arch does not increase the initial diameter.

## Realizing both new end values on a thick complete closed waist

On \(|X|<.012\) the middle and cap are both flat guard products. The upper, positive-side shoulder in the transverse plane must now join its *true* two ends with unit speed, displacement \(D=(p-G,A-d)\), initial tangent \((1,0)\), final tangent \((0,-1)\) and zero end curvatures. Use the real R916 itinerary with \(\phi=\min(\pi/2,G/1.1)\) and reserve unit turning radius throughout. Its total reserved arclength and moment are
\[
 S=\pi/2+2\phi,\qquad M=(1+2\sin\phi,\ 1-2\cos\phi).
\]
Put \(\ell=L-S,\ R=D-M,\ \ell_0=L-\pi/2,\ E=\ell_0-p+1,\ z_0=1-d\). The original radial profile is unchanged. In particular R916's actual bounds give \(9.246<p<9.261,\ 1<d<1.101,\ .009<E<.026,\ -.101<z_0<0,\ E+z_0<0\). The last sign is also obtained directly by integrating \((1-\alpha')(\cos\alpha+\sin\alpha)>1-\alpha'\) on the original positive-angle portion. The residual mass \(\ell\) has to have its normalized moment strictly inside the convex hull of the unit directions between \(-\pi/2\) and \(\phi\). Its two genuine conditions are
\[
 |R|<\ell,\qquad R_y>t_\phi(\ell+R_z),\qquad
 t_\phi=\tan((\pi/2-\phi)/2).                                     \tag{5}
\]

First let \(G=1.1\phi,\ 0\le\phi\le\pi/2\). For \(H_*=\ell-R_y\), \(H_*=E+1.1\phi-2(\phi-\sin\phi)\ge E+.373\phi\), \(H_*<1.755,\ \ell>5.129,\ 2\ell-H_*>8.50\). Here \(R_z=z_0+A-2(1-\cos\phi)\). On the negative side \(-R_z<.101+1.274\phi\) since \(1-\cos\phi\le2\phi/\pi\). On its positive side (2) gives \(R_z\le1.837\phi-8\phi^2/\pi^2\). The latter bound follows from \(\sin(\phi/2)\ge\sqrt2\,\phi/\pi\). The maximum of \(v(c-hv)^2\) on \(0\le v\le\pi/2\) for \(c=1.837,\ h=8/\pi^2\) is less than 1.14 (the interior maximum is \(4c^3/(27h)\)). Squaring on both sides gives \(R_z^2<.011+2.81\phi<8.50(.009+.373\phi)\), proving the circle condition. For the straight side \(2\phi/\pi\le1-t_\phi\le\phi\) by concavity. Combining (2) and \(E+z_0<0\) gives \(H_*+t_\phi R_z\le E+z_0+(1.1+1.837+.101)\phi\). For \(\phi>0\) this is less than \((1-t_\phi)\ell\), since the last quantity exceeds \(3.26\phi\); at zero the strict initial sign proves it directly.

Now \(g_1=1.1\pi/2\le G<4.64\). One has \(\ell=L-3\pi/2>5.129,\ R_y=p-G-3>1.606\). To bound \(R_y^2+R_z^2\), maximize the convex quadratic \((p-G-3)^2+(A-d-1)^2\) over the closed polygon \(g_1\le G\le4.64,\ 0\le A\le\min(1.67G,6.119)\). At \(G=g_1\) its absolute components are below \(4.54,2.101\); at \(G=6.119/1.67\) they are below \(2.60,4.119\); at \(G=4.64\) they are below \(1.622,4.119\). Each squared sum is below \(5.129^2\). This verifies every vertex and completes (5).

For clarity (5) produces actual continuously varying material curves by the following construction. On an auxiliary variable \(v\in[0,L]\), rise from angle zero to \(\phi\) as \(\phi S_5(v/b)\) in width \(b=\min(L/4,\sqrt{\phi})\), then use
\(\Theta=\phi-(1+2\phi/\pi)\alpha(L(v-b)/(L-b))\).
At zero use \(\Theta=-\alpha\). This is a \(C^1\) angle, continuous in \(C^1\) even at zero because \(\phi/b\to0\), with stationary endpoints. Write \(T=(\cos\Theta,\sin\Theta)\). For the base density \(w=1-\alpha'>0\), the function
\(\log\int w e^{a\cdot T}\,dv-a\cdot R/\ell\) is coercive by the strict interior (5) and compactness of directions. Its Hessian is the positive definite covariance of the full unit arc. Its unique minimizer varies continuously, and at the initial phase equals zero. Use physical arclength \(u\) with density \(du/dv=|\Theta'|+\ell w e^{a\cdot T}/\int w e^{a\cdot T}\). Then integration of \(T(v(u))\) hits the two true ends, is strictly unit speed and has curvature \(\Theta'/(du/dv)\) uniformly of magnitude less than one. At zero the arclength change is exactly the identity and the curve is the original one. The actual spatial second derivatives vary continuously. No differentiability of the phase saturation is needed.

Reflect these four quarters, join their two middle and two cap chords in the true waist plane, and take their product with the longitudinal guard. Each upper quarter is increasing in signed axial coordinate, apart from isolated vertical tangencies; its height stays above the minimum endpoint height. The middle height is \(Z-J_\tau>1.22\), the cap height \(Z-J_0-d>3.57\) by R916's initial-depth bound; reflected lower pieces stay strictly below \(-1.22\). All physical joins have the true first and second derivatives. The R916 signed-offset proof applies to *these curves*: for each \(|h|<1\) the multiplier \(1-h\kappa\) is positive, the upper and lower offset graphs retain their axial monotonicity, and at a fixed axial coordinate their vertical motions with depth have respective fixed strict signs. This ordering extends across isolated vertical tangencies by continuity and strict order on the adjacent graph intervals. The parallel cap chords move monotonically at their respective axial extrema. Consequently the closed levels are disjoint, including their joining cap chords, and the normal tube is injective. Product with the longitudinal line preserves signed distance and all tangent-ball comparisons; restriction gives the radius-one inequalities for every pair in this complete waist substrip. R921 integrates this precise waist into its four full unit-speed transfers on a smaller positive-width guard, leaving the same whole-image witness. None of these within-waist comparisons is a claim about a general shoulder point outside it.

## The remaining two-ended surface equations

A convenient way to state precisely the remaining problem is on the material rectangle \((u,s)\) of each concave shoulder. Write \(l=II_{uu},m=II_{us},n=II_{ss}\) with \(T=F_u,\ E=F_s/H,\ N=E\times T\) for the upper positive branch, and use reflected frames on the other three. The fixed R915 metric has exactly the Gauss and Codazzi equations
\[
 ln-m^2=-HH_{uu},\qquad
 l_s=m_u+(H_u/H)m,\qquad
 m_s=n_u-(H_u/H)n-HH_u l+(H_s/H)m.                                \tag{6}
\]
Indeed \(\Gamma^u_{ss}=-HH_u,\ \Gamma^s_{us}=H_u/H,\ \Gamma^s_{ss}=H_s/H\). The actual complete middle has at \(u=0\) the data \(l=m=0,\ n=\theta_\tau'(s)\) on this branch. At \(u=L\) put \(\Phi(X)=\lambda\eta(X)\) on the positive half, with the signed reflected angle on the other, and evaluate all cap quantities at \(X=E_L(s)\). Because \(d'(L)=1,\ p'_r(L)=0\), the material cap frame is
\[
 T=\sin\theta_0\,(\cos\Phi,\sin\Phi,0)-\cos\theta_0 e_z,\qquad
 E=\cos\theta_0\,(\cos\Phi,\sin\Phi,0)+\sin\theta_0 e_z.
\]
Its normal is \((-\sin\Phi,\cos\Phi,0)\); thus its full physical terminal second form is
\[
 (l,m,n)=\Phi'(E_L)
 \big(\sin^2\theta_0,\ H_L\sin\theta_0\cos\theta_0,\
                      H_L^2\cos^2\theta_0\big).                     \tag{7}
\]
In particular (7) vanishes on all the new planar portions. At the end Cauchy wedge the actual data are \(l=-\alpha',m=0,n=H k\cos\alpha\), and both position and frame have their true prescribed end pose. In the thick waist \(l\) is the physical signed derivative of its new angle with respect to \(u\), while \(m=n=0\). The initial condition everywhere is the actual original immersion.

For sufficiently regular solutions of (6), the moving frames integrate via \(T_u=lN,\ E_u=(m/H)N,\ T_s=H_u E+mN,\ E_s=-H_u T+(n/H)N\) and the corresponding derivatives of the unit normal. Fix one actual boundary pose. The Cartesian form \(T\,du+HE\,ds\) is closed by these equations. Its integrated position and the integrated frame still have to reach the other actual edge, both rigid overlaps and the full angular period with their correct translations and rotations. For a globally \(C^2\) field the Codazzi equations have their distributional meaning; no lower smoothness sufficiency beyond a justified integration is assumed here. The data (7) through the stopped joins and the \(C^2\) fit of the complete surfaces are part of the problem. The signed-curvature relation in (6) changes rank on the real zero-curvature seams. Unit speed along R921's fixed-abscissa lines and exactness on the full waist do not by themselves solve either remaining angular metric component or prove reach for the remaining general shoulder pairs.

The finite implementation in `scripts/resume_20261126/r920_retreated_cap_arch.py` (Git `a93c1747f507badba2859e5abdb748198887ac26`) uses the actual original finite middle shortening at the same phase and the same fixed model at every refinement. Its quartic Bernstein velocity on each cell matches both endpoint values and slopes and the eight-node positive quadrature mean; its position is the integral of that velocity. Both derivatives are those of that position. It reports the resulting continuous polynomial speed-squared bound on the identity Cartesian baseline separately from the exact arch proof and from the actual composed closed-surface measurements. This file contains the physical cap source. It is not an execution or a whole-surface tolerance certificate.
