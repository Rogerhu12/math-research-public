# R1114. The first full turn of the two recessed collars excludes their exact finite-stroke continuation at sufficiently small positive band curvature

Fix the full R1111 clock, including one admissible positive weak-start multiplier \(\sigma\) and its smoothing choices. The band parameter \(e\) below is the genuine R1104 parameter. The comparison and its geometric bounds in R1111 are unchanged. There exists \(e_*(\sigma,\mathrm{clock})>0\) such that, if \(0<e<e_*\), there is no strongly space-\(C^2\)-continuous path of **exact** isometries of this whole initial metric that follows the prescribed finite annulus through the R1104 stroke and has the required reach throughout. The same exclusion uses a fixed positive lower bound for the reach at the terminal phase alone. The other phases enter through their orientation on the positive-curvature regions. Even arbitrary spatial angular curves and arbitrary data at the central grip cannot fix this turn. For the exactly limiting annulus, an exact path cannot start changing its oval in the prescribed manner, regardless of its reach. There is no numerical value of \(e_*\) here and no fixed \(10^{-6}\) strain exclusion.

The limiting obstruction uses a complete angular Codazzi identity with a sign, the actual early flat opening, and the actual constant-angle interval inside the turn. The finite-parameter conclusion uses the metric on the original material charts, including the true attaching bridge. No pointwise convergence of second fundamental forms is used.

## 1. The fixed incoming data and the first turn

Write \(s\in\mathbb R/(2\pi\mathbb Z)\), \(u\) for outgoing material arclength, \(t_0=.15\), \(t_1=-.32\). The limiting incoming band is a product cylinder over the convex unit-speed plane oval
\[
 c_t(s)=(\sin s+t\sin^3s,Z_t(\cos s)),\quad
 Z_t(0)=0,\qquad
 Z'_t(\eta)=\sqrt{1-6t\eta^2-9t^2\eta^2(1-\eta^2)}.
\]
Let \(k=k_{t_0}>0\) be its initial curvature, \(k_t>0\) the curvature at time \(t\). The actual initial and terminal chords between \(s=\pi/2\) and \(s=3\pi/2\) have lengths \(2.30\) and \(1.36\) in the limit, because \(Z_t(0)=0\). Each curvature integrates to \(2\pi\).

In the limiting initial cap the material immersion is
\[
       (X(u),\,c_{t_0}(s)-h(u)N_{t_0}(s)),\quad
       X'=\cos\theta,\quad h'=\sin\theta,\quad
       g=du^2+r^2ds^2,\quad r=1-hk>0,\quad K=h'' k/r.                 \tag{1}
\]
It suffices to treat the positive cap. The first \(u_*\) for which \(\theta=\pi/2\) lies on the increasing fast turn of radius .078. On \([0,u_*]\), \(\theta\) is nondecreasing. Following the true R1111 convolution of radius \(\delta<10^{-6}\) and delay \(2\delta\), there is a flat product opening ending at \(u_b\le3\delta\), a first open interval of \(h''>0\), one constant-angle gap with \(\theta=.60\), and a second interval of \(h''>0\) up to \(u_*\). A smooth positive weak-clock transition and the polynomial joins do not produce intervening open intervals of zero curvature. For example \(\theta_B=u-u(1-u/.18)^3\) is strictly increasing for \(0<u<.18\). A nonnegative smoothing kernel of positive mass preserves strict increase on the relevant interiors; its closed support endpoints only change the ends of the constant intervals. We may equivalently use a kernel positive in its support interval, as expressly allowed in R1111. The result concerns these actual clocks, with the stated signed components. Throughout the open constant-angle gap \(r_u=-k\sin .60<0\). At \(u_*\), \(h'=1\).

Choose the unit normal so the initial eigenvalues on \(h''>0\) are positive. On a whole continuous path starting at the initial immersion, both signs remain positive at every fixed material point with positive intrinsic curvature. This uses spatial \(C^2\) continuity in the path parameter and the scalar Gauss equation. It requires no time derivative and allows different positive components separated by zero or negative curvature.

## 2. Unsigned curvature cannot be inserted into the intervening flat gap with the opposite sign

Here and below a zero principal curvature on a flat region is allowed. Where a \(C^2\) isometry of a plane metric is nonplanar at a point, its nonzero principal curvature has constant sign along the straight null line through that point, up to the boundary of a developed chart. More precisely, in coordinates parallel along that line its nonzero value is the reciprocal of an affine function of Euclidean arclength. Here is an elementary proof at this regularity. On a simply connected developed patch, the distributional Codazzi equations give \(II=D^2 f\) for a \(C^2\) scalar potential, by integrating its continuous rows. Rotate the developed Cartesian axes so that the null line at the starting point has \(x\) direction, and \(f_{yy}\ne0\). Invert \(p=f_y(x,y)\) locally as \(y=Y(x,p)\). The identity
\[
    \partial_x[f_x(x,Y(x,p))]=f_{xx}-f_{xy}^2/f_{yy}=0
\]
gives \(f_x=B(p)\), with \(B\in C^1\). Consequently \(Y_x=-B'(p)\) and \(Y=v(p)+x d(p)\). Taking two nearby values of \(x\) shows that \(d\) is \(C^1\), even though the initial formula only gives a continuous \(B'\). At the selected \(p\), \(d=0\) in the chosen axes. Thus \(f_{yy}=1/(v'+x d')\), while \(f_{xy}=f_{xx}=0\) along this straight line. Flat charts continue the same parallel axes and the same affine reciprocal on overlaps. On a finite-length segment of a compact regular \(C^2\) surface, the principal curvature cannot blow up, and it cannot tend to zero at a finite value of \(x\) by that affine formula. This proves extension of a nonflat null line through every interior point of such a segment and gives a nonzero curvature of the same sign at a finite boundary endpoint.

Suppose some terminal or intermediate phase has negative curvature in the sense of a negative nonzero eigenvalue of \(II\) at a point of the constant-angle gap. Follow this ruling in its intrinsic geodesic parameter \(l\), choosing \(\dot u\le0\). The geodesic equation is
\[
       \ddot u=r r_u\dot s^2\le0 .
\]
A strictly negative \(\dot u\) reaches the lower boundary in finite length. At an initially zero \(\dot u\) the unit speed forces \(\dot s\ne0\), and \(\ddot u<0\) immediately. The periodic angular coordinate poses no obstruction to this argument on the lifted strip. The preceding affine formula sends a negative eigenvalue to the boundary. That boundary instead has positive semidefinite \(II\) by continuity from the genuine positive-\(K\) interval on its incoming side. Thus \(II\succeq0\) throughout this flat gap at all phases. This proof needs no derivative of \(II\). For the sufficiently small initial part of a path there is also a simpler reason: the initial angular curvature is strictly positive throughout this compact gap, so \(a>0\) persists there by strong \(C^2\) continuity, and \(ac=b^2\).

## 3. A saturated budget on the complete angular circle

Use the orthonormal components \(a=II_{ss}/r^2,\ b=II_{us}/r,\ c=II_{uu}\). Codazzi and Gauss give
\[
 (ra)_u=b_s+r_uc,\qquad b_u=c_s/r-2(r_u/r)b,\qquad
                    ac-b^2=h''k/r .                                      \tag{2}
\]
The formula keeps the angular derivative of \(r(s,u)\) in the coordinate calculation; its two occurrences cancel in the first equation. Integrating over the genuine period, define
\[
     A(u)=\int ra\,ds,\qquad A'=-h'\int k c\,ds .
\]
The equality holds distributionally even for bounded measurable second forms of a \(C^{1,1}\) isometry when Codazzi is imposed in the distributional sense; \(A\) then has a Lipschitz representative. On an interior subinterval where \(K>0\) and \(II\) is positive definite, elimination of \(c\) gives the exact identity
\[
 -\tfrac12\left[A^2+(2\pi h')^2\right]'
  =h'h''\left[A\int {k^2\over ra}\,ds-(2\pi)^2\right]
       +h'A\int {k b^2\over a}\,ds .                                    \tag{3}
\]
Both terms are nonnegative, the first by Cauchy–Schwarz and \(\int k=2\pi\). The formula can be used on compact subintervals on which the curvature is bounded below and the second form is bounded. On the constant-angle gap \(h''=0\), positivity from §2 gives \(A\ge0,c\ge0\), so the same quantity cannot increase there, with no division at a possible zero eigenvalue. On the initial flat opening \(A'=0,\ h'=0\).

At the outer rim the actual cylinder has \(a=k_t,b=c=0\) and \(A=2\pi\). At the first complete turn \(h'=1\), so \(A^2+(2\pi h')^2\ge (2\pi)^2\). It follows that this quantity is constant on the whole interval, with equality in both terms of (3). In particular on the first positive open interval
\[
  b=0,\quad ra=k\cos\theta,\quad c=\theta'.                             \tag{4}
\]
Indeed equality of the Cauchy–Schwarz factors makes \(ra\) proportional to \(k\) as a function of \(s\); \(A=2\pi\cos\theta>0\) fixes the proportionality. The Gauss equation then gives \(c\). Thus the *complete* second form on that interval is the reference one, regardless of whether the varied angular curves were planar or parallel. The first and second forms identify its Cartesian position up to one rigid motion on that connected open band. For a \(C^{1,1}\) isometry satisfying the conclusion almost everywhere, the same assertion holds: its Lipschitz orthonormal Cartesian frame and the reference frame satisfy the same first-order frame equations almost everywhere. The weak derivative of their relative rotation vanishes; integration also fixes the translation.

For the ideal incoming cylinder, an arbitrarily short nonzero strong-\(C^2\) phase departure is excluded without making \(u_b\) vanish. On the flat opening the initial angular curvature has a positive uniform minimum. At nearby phases \(a\) is still uniformly positive there. The flat equations are \(a_u=b_s,\ b_u=(b^2/a)_s\). On the lifted circle define the \(C^1\) increasing mass angle \(\xi\) by \(\xi_s=a,\xi_u=b\), which is possible from the first equation (its period is \(A=2\pi\)). In the weak form of the second equation use a test function \(\varphi(u,\xi(u,s))\); the terms involving \(\varphi_\xi\) cancel identically, leaving \(\int(b/a)\varphi_u\,d\xi\,du=0\). The substitution uses an ordinary \(C^1\) diffeomorphism; \(C^1\) tests are obtained by smooth approximation. Since \(b=0\) at the incoming rim, the velocity \(b/a\) vanishes on the strip. Hence \(a=k_t\) there, whereas (4) gives \(a=k\) at its far edge. Equality of the whole arclength curvature functions identifies the two convex ovals with the same material labeling up to rigid motion. The two displayed marked chord lengths already differ whenever \(t\ne t_0\). Thus the limiting metric has no such strong-\(C^2\) start. This argument does not assume a time derivative or analyticity of the varied sheet.

## 4. Robustness for the genuinely nonzero R1104 parameter under a fixed reach floor

Fix the weak clock first and suppose to the contrary that admissible \(e_j>0\) tending to zero give full exact paths including both prescribed ends and with terminal reach bounded below. Condition \({\rm reach}\ge .03D_0\) supplies a fixed positive bound, since even two band points are approximately 2.30 apart initially. Work on the original material charts. R1111 finally uses true initial Fermi charts as material identifications. Pull the exact immersions back to the pre-registration **initial** raw chart: this is a coordinate choice shared by all phases of any one claimed exact solution, preserving its equations and prescribed band data.

The initial metrics \(g_j\) are smooth on each open smooth constitutive piece. On every compact of the outgoing collar and its band extension their coefficients and first derivatives converge uniformly to those of (1). On compact subintervals of any strictly positive-\(K\) piece their Gaussian curvatures converge to that of (1). These claims here use more than the statement that two positions have matching six-jets at an interface. In the raw coordinates the R1111 initial map is the limiting explicit collar plus the supported cutoff of the actual R1104 extension minus its product-cylinder limit. At initial phase the exact Cauchy lift is the original initial map; the subsequent spatial interpolation has zero difference there. For the fixed clock its limiting collar is smooth. The true band extension has analytic spatial derivatives converging on smaller compact sets to its product limit (R1104 and the displayed raw construction in R1111). The two spatial derivatives already suffice for \(C^1\) metric convergence and Gaussian-curvature convergence by the ordinary Gauss formula on each open piece. Outside the short attaching cutoff the raw field is exactly (1). In particular the whole constant-angle gap and its immediately adjacent positive pieces have precisely the stated raw metric, not a merely small perturbation of a flat annulus. These arguments require no assertion that \(C^2\) matching positions always give a globally \(C^2\) metric.

Fix the terminal rigid frame by the actual incident band. The true physical curvature of an embedded \(C^2\) surface with reach at least \(d>0\) has absolute principal values at most \(1/d\). The Gauss formula
\[
   F_{j,il}=\Gamma(g_j)^m_{il}F_{j,m}+II_{j,il}\nu_j
\]
and exact isometry now bound the full raw Cartesian \(W^{2,\infty}\) norms uniformly on these charts. Here the Christoffels are bounded by the actual initial metrics and their uniform nondegeneracy; a reach bound alone would not bound a raw parametrization. Pass to a subsequence with \(F_j\to F\) and \(dF_j\to dF\) uniformly, and with second derivatives and second forms converging weak star in \(L^\infty\). Unit normals converge uniformly with compatible orientations. The limit is a \(C^{1,1}\) isometry of (1), with the actual terminal product band on its inward side.

For clarity, the weak Gauss–Codazzi equations of this limit do not require taking an algebraic determinant through a weak limit. In a smooth chart for the fixed limiting metric choose its smooth oriented orthonormal coframe and let \((E_1,E_2,\nu)\) be its pushed-forward Lipschitz Cartesian frame. Its skew connection entries are bounded one-forms; the tangent connection is the actual smooth Levi-Civita form by differentiating the metric and using commuting mixed derivatives. The Maurer–Cartan identity in distributions follows directly by the Sobolev product rule for this frame: \(d(Q^T dQ)=dQ^T\wedge dQ=-(Q^T dQ)\wedge(Q^T dQ)\). One can first smooth \(Q\) on chart interiors to obtain the product rule, passing by strong local \(W^{1,p}\) convergence of mollifications for finite \(p\), then use \(Q^TQ=I\) for the last equality. Its three components give Gauss almost everywhere and Codazzi in distributions for the actual limiting second form. Thus there is no unestimated defect measure.

At each compact positive-\(K\) subregion of the limiting initial collar the finite initial surfaces for sufficiently large \(j\) have strictly positive second form with the chosen normal. Since each varied metric equals the corresponding \(g_j\) on its entire path, sign continuity at each of these positive-curvature material points gives positive terminal forms there. Positivity passes weakly to the limit, and the actual positive limiting determinant gives positive definiteness almost everywhere. On the full open constant-angle gap §2 applies directly to each \(C^2\) terminal field \(F_j\), because the raw metric is exactly the original flat one there, with a positive-\(K\) incoming neighbor. Thus its limiting form is also positive semidefinite there. No assignment of traces or signs to weakly convergent curvatures at a change of type was made.

The initial value of the Lipschitz version of \(A\) is \(2\pi\). For example, along almost every \(u\downarrow0\) compute it as \(\int F_{ss}\cdot\nu/r\,ds\). The uniformly bounded \(F_{ss}\) allows replacement of \(\nu(u)/r(u)\) by the smooth boundary function \(\nu(0)/r(0)\) with a vanishing integral error. One angular integration by parts against this fixed function and uniform convergence of \(F_s(u)\to F_s(0)\) identify the limit with the terminal oval's total curvature. The initial flat strip has \(A'=0\) with no sign requirement. All hypotheses for the saturated budget on the remaining limiting collar are now proved. Equation (4) consequently identifies the whole first positive interval up to one rigid motion.

At its beginning \(u_b\le3\delta\) the marked diameter chord for the pair of labels \(\pi/2,3\pi/2\) has length 2.30, since \(h(u_b)=0\) and the rigid motion preserves distances. This statement at the boundary follows by limit from the open positive piece even without an angular second-derivative trace there. At the actual terminal band rim it has length 1.36. In the limiting metric each of the two fixed-label paths crossing the initial flat opening has length \(u_b\). The triangle inequality gives \(|2.30-1.36|\le2u_b<6\cdot10^{-6}\), a contradiction. This yields the claimed sufficiently-small-\(e\) exclusion on the original input. It does not require keeping the R1111 exact \(u=.020\) spatial prefix fixed on a putative return.

The terminal reach lower bound was used to extract this genuine limiting exact isometry. The exactness of the finite metrics was used both in their curvature sign constraint at every phase and in the raw \(W^{2,\infty}\) bounds. In particular this proof does not replace those hypotheses by a pointwise \(10^{-6}\) error in the metric coefficients. The two genuine small-band results of R1104 and R1111 and their geometric comparisons keep their original scopes.
