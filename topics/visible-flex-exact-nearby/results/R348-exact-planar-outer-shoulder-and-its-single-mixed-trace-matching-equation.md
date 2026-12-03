# R348. A true planar noncircular geodesic shoulder and its single nonlinear matching function at a Hu cone

**Result.** There are actual embedded, exactly rotational-metric outer shoulders with a completely planar, strictly convex, noncircular outer geodesic and a \(C^2\) equatorial reflection. The inner-edge angular second form can be chosen to agree, except for a scalar \(O(q^4)\), with the true fixed-grip Hu cap in the finite-shoulder construction. The full mixed-form discrepancy at that same material edge is \(O(q^2)\). These are trace estimates before attaching. The original cap and this shoulder sew exactly if the one inward odd mixed-form discrepancy vanishes. Periodic frame holonomy then automatically makes the scalar zero. The sole second-order coefficient of the mismatch is a calculated, positive multiple of the fourth height harmonic. The linearized influence of any positive-curvature terminal geometry on the incoming height Dirichlet-to-Neumann map across a positive right-cone buffer of log length \(A\) is at most \(2j/\sinh(2jA)\) in each nonconstant harmonic \(j\ge2\), for the normalized log derivative. No nonlinear inverse across a long cone or absolute size of the perturbation is asserted.
This uses the exact fixed-grip disk and actual trigger of [R346](R346-fixed-width-geodesic-shoulder-and-normal-ball-margin-for-an-exact-polar-disk.md), extending [R344](R344-exact-gripped-polar-disk-with-a-full-nonradial-outer-rim.md). The new shoulder has its own complete periodic Euclidean realization; it is not yet attached to that disk. Its reflection is a doubled annulus, still with the two inner boundary circles.


### Strict positivity can hold on the whole outward domain

Start with the finite-width construction and its low and high trigger sign margins. Make the reference meridians on the interval from the actual unit right-cone cut to their terminal geodesic strictly positively curved, including the outer edge. This is a fixed small \(C^1\) change of the angle \(\beta(s)\), leaving the incoming cone germ and terminal angle \(\pi/2\) exactly fixed. One explicit method on each interval \([0,L]\), in meridian arclength from the cut, is to replace \(\beta_s\ge0\) by \(\beta_s+\epsilon b_+-\epsilon b_-\). Here \(b_+\) is zero on a short initial cone germ and positive on the compact zero set of \(\beta_s\), including the terminal endpoint and former flat cone interior; \(b_-\) is a nonnegative smooth bump supported inside a common relative subinterval of the old substantial last turn where \(\beta_s\) has a positive lower bound, with the same integral as \(b_+\). Such cutoffs vary smoothly over the compact trigger range (use the original cone and turn clocks). Small \(\epsilon>0\) gives \(\beta_s\ge k_0>0\) throughout, matching the initial cone derivatives. Define \(a'= \cos\beta,\ z'=\sin\beta\) with the original initial values. The endpoint remains geodesic. The regular two-component first-variation ODE in finite-turn Section 3 and compactness preserve the two strict trigger endpoint signs. The nonlinear angular-strip continuation of that note still applies. Thus a continuous family of actual full disks exists and has a trigger with exactly zero second height, end \(z-\bar z=O(q^2)\) in every required finite derivative, and nonzero second harmonic of horizontal support of order \(|q|\). The metric \(a\) on the outward interval is now strictly positively curved. The near-convex tubular geometry can keep its strict margins by taking \(\epsilon\) small. In what follows use this choice and this true trigger; all constants are uniform over the trigger interval for small \(q\).

### A nonlinear mixed elliptic boundary problem for the second form

Put \(c=b_{\theta\theta}/a,\ m=b_{s\theta},\ u=(c^2-\sin^2\beta)/2,\ v=am\), oriented with \(c>0\). The exact Gauss–Codazzi system, with \(c=(\sin^2\beta+2u)^{1/2}\), is
\[
 u_s={c\over a^2}v_\theta+{a'\over a^3}v^2,\qquad
 v_s=\partial_\theta\!\left({v^2\over a^2c}+{a\sin\beta\,\beta_s\over c}\right).
\]
At the radial solution it linearizes to
\[
 u_s=p v_\theta,\qquad v_s=-k u_\theta,\qquad
 p={\sin\beta\over a^2}>0,\quad k={a\beta_s\over\sin^2\beta}>0 .
\]
On the complete finite material cylinder prescribe \(u(0,\theta)=u_0(\theta)\) and \(v(L,\theta)=v_E(\theta)\). The linearized boundary-value operator is invertible from ordinary \(H^h\) pairs to interior \(H^{h-1}\) pairs and boundary traces in \(H^{h-1/2}\), for integer \(h\) sufficiently large, with smooth coefficients. For smoothness of the radial coefficients within this statement one may smooth the previous piecewise radial profiles inside the new strictly positive zone while keeping the incoming germ, terminal angle and sign margins; smooth joining of the constant-slope portion is no longer required. To verify invertibility for inhomogeneous interior entries \(f,g\), eliminate \(v\):
\[
 (p^{-1}u_s)_s+k u_{\theta\theta}=(f/p)_s+g_\theta,\quad
 u(0)=u_0,\quad (u_s-f)(L)=p(L)\partial_\theta v_E .
\]
The weak divergence-form problem is coercive by uniform positivity and the Dirichlet value at the inward circle. Smooth mixed conditions are on distinct boundary components, so tangential difference quotients and solving the equation for the second normal derivative give ordinary higher Sobolev regularity. Equivalently apply the energy estimate to tangential derivatives in its weak divergence form, with trace lifts first. Recover \(v\) by integrating \(v_s=g-ku_\theta\) inward from \(v_E\); the second equation and outer trace in the scalar equation recover \(v_\theta=(u_s-f)/p\). These together give the stated \(H^h\) bound for \(v\), including its mean fixed at the outer end. The nonlinear map is analytic \(H^h\to H^{h-1}\) for large \(h\), so the Banach implicit function theorem solves the full system uniquely for all sufficiently small independent traces \((u_0,v_E)\), with a smooth response in the same norms. Even, \(\pi\)-periodic \(u\) and odd, \(\pi\)-periodic \(v\) persist by uniqueness for the Hu symmetries. Compact trigger choices give uniform constants by rescaling the meridian interval if necessary.

### Periodic realization and the actual trace discrepancy

At a geodesic rim \(a'=0\), \(v_E=0\) is precisely the planar-geodesic local condition: \(X_{s\theta}=mN\), so the conormal is a single constant vector. For a periodic Euclidean realization one must additionally require \(\langle c_E\rangle=1\). With these conditions, form a planar curve by integrating its unit tangent of turning angle \(\lambda(\theta)=\int_0^\theta c_E(t)\,dt\), at speed \(a_E\). Because \(c_E>0\) is \(\pi\)-periodic of mean 1, the tangent at \(\theta+\pi\) is its negative, giving zero translational period. The resulting curve is embedded convex and has turning number one. Set the meridional conormal equal to the constant unit vertical, choose its frame orientation to give second form \(ac_E\), and integrate Gauss–Weingarten inward. Compatibility and periodic data give a genuine periodic Euclidean immersion on the complete shoulder. It is embedded by small \(C^2\) perturbation of the reference. Reflecting through the waist plane gives a \(C^2\) exact doubled annulus, since the geodesic has nonzero curvature and zero mixed entry; no vanishing of \(\beta_s\) at the waist is needed for \(C^2\) doubling.

Choose first \(u_0\) equal to the actual Hu disk's incoming value. Its original true terminal \(v_E^H=O(q^2)\). Indeed \(T=X_\theta/a_E\) has vertical component \(z_\theta/a_E=O(q^2)\), and its normal \(N=T_\theta/c_E\) has vertical component \(O(q^2)\); the conormal \(X_s\) thus equals a signed vertical plus \(O(q^2)\) in enough angular derivatives. The identity \(X_{s\theta}=mN\) gives the claimed bound. Compare the two mixed-boundary solutions with this common \(u_0\) and outer data \(v_E^H\) and 0. The first is the actual Hu continuation by uniqueness. The second differs from it by \(O(q^2)\) in the full \(H^h\) solution norm. The original small-\(q\) branch and wide strip supply any fixed extra finite derivatives needed here.

The zero-\(v_E\) solution has \(\langle c_E\rangle=1+O(q^3)\). First, for the actual Hu disk the stronger \(\langle c_E^H\rangle=1+O(q^4)\) follows by writing its unit tangent \(T=(\sqrt{1-h^2}\cos\psi,\sqrt{1-h^2}\sin\psi,h)\). Here \(h=O(q^2)\) in \(C^1\), \(\psi'\) is uniformly positive with integral \(2\pi\), and \(c_E^H=|T_\theta|\) by the geodesic condition. Squaring the derivative norm gives \((c_E^H)^2=(1-h^2)(\psi')^2+h_\theta^2/(1-h^2)\), as claimed. Second, the angular average of the exact first equation for the new shoulder reads
\[
 \langle u\rangle_s=-\langle c_\theta v\rangle/a^2+a'\langle v^2\rangle/a^3.
\]
The two solutions are \(O(q)\) about the radial state and differ by \(O(q^2)\), so the difference of the right sides is \(O(q^3)\). They have the same inner \(u_0\), giving a terminal mean \(u\) difference \(O(q^3)\). Conversion by \(c_E=\sqrt{1+2u_E}\) changes the difference of means by another \(O(q^3)\). This proves the assertion.

Add a scalar \(t\) to \(u_0\) in the \(v_E=0\) solve. At the radial solution the derivative of \(\langle c_E\rangle\) in \(t\) equals one, since the constant linear response is \(u=t,\ v=0\). The scalar implicit function theorem gives a genuine \(t=O(q^3)\) such that \(\langle c_E\rangle=1\). For the resulting spatial shoulder the inward-edge \(u\) differs from the desired incoming value by this constant and the mixed form differs by \(O(q^2)\). The outgoing noncircularity persists: its \(c_E\) differs from the Hu terminal curvature only by \(O(q^2)\). In a circle's radial first variation with horizontal displacement \(U\cos2\theta,V\sin2\theta\), the arclength-preserving condition gives \(V=-U/2\). Differentiating \(T=X_\theta/a_E\) gives first variation of \(c_E=|T_\theta|\) equal to \(3U\cos2\theta/a_E\) (up to orientation), with no contribution from the vertical perturbation at this order. The finite-width construction has \(|U|\) bounded below at the chosen trigger. Hence the realized planar waist has a nonconstant second curvature coefficient of order \(|q|\) and is geometrically noncircular. For an actual joining along the inner parallel the entire mixed-form mismatch must still be killed; the holonomy argument below then removes the scalar automatically. Once those vanish the two Cauchy forms and metric agree and the inner-rim Frenet/frame ODE fixes the Euclidean motion and position, including all two-jets by Gauss.

### Linear cone shielding for the planar shoulder

For a nonconstant even harmonic \(j\ge2\), the first-order terminal condition is height \(f(L)=0\), equivalently planar-geodesic torsion zero in that mode, since Euclidean plane tilts have only first harmonics. At radial points before the terminal geodesic the height equation \((w f_r)_r=j^2(w'/r)f\) with \(w=\tan\beta\) becomes
\[
 (P f_s)_s=j^2 Q f,\quad P={\sin\beta\over\cos^2\beta},\qquad
 Q={\beta_s\over a\cos^2\beta}.
\]
Both are positive. The regular mixed geometric linearization is
\[
 aU_s=-(j^2-1)a'U-j^2z'f,\qquad z'f_s=-a'U_s .
\]
Thus a regular solution vanishing at the terminal geodesic is parametrized by its real terminal \(U\); if \(U>0\), then just inside the endpoint \(f<0\), since for \(\tau=L-s\) one has \(a'=\beta_s(L)\tau+O(\tau^2)\), \(f_s=(j^2-1)\beta_s(L)^2 U\,\tau^2/a_E+O(\tau^3)\). This also shows \(P f_s\) has a finite limit and eliminates the singular endpoint term \(fP f_s\) when integrating the energy. For any inward right-cone interface \(s_0<L\), integrating gives
\[
 - f(s_0)P(s_0)f_s(s_0)
   =\int_{s_0}^L(P f_s^2+j^2 Q f^2)\,ds>0
\]
for every nontrivial terminal-zero solution. In particular \(f(s_0)\ne0\) and the logarithmic impedance \(\eta=-f_t/f\) at the interface \(t=\log r\) is positive.

Insert an exact right cone \(w=cr\) of log length \(A\) just inside that interface. Its equation is \(f_{tt}=j^2 f\). Seen from its inner end, the modified Dirichlet-to-Neumann multiplier is
\[
 -{f_t\over f}
   =j\,{\tanh(jA)+\eta/j\over 1+(\eta/j)\tanh(jA)} .
\]
It lies between \(j\tanh(jA)\) and \(j\coth(jA)\), independently of the entire positive outer shoulder. The width of this interval is \(2j/\sinh(2jA)\). Thus two convex outer closures affect the inner linear trace by a uniformly exponentially smoothing operator (Fourier diagonal). This calculation does not prove that the nonlinear Hu right tail can be replaced without changing its singular inner solution, nor that its input mismatch has an exact zero.


### Periodic frame holonomy removes the extra scalar sewing condition

At the inner parallel set \(E_1=X_s,\ E_2=X_\theta/a\) and use oriented column frame \((E_1,E_2,N)\). Its body angular velocity in the angular clock is
\[
 \omega(\theta)=(c(\theta),-m(\theta),a'),\qquad
 E_{1\theta}=a'E_2+mN,\quad E_{2\theta}=-a'E_1+cN.
\]
Let \(M\) be the full \(2\pi\) frame evolution from the identity, and let \(H=\omega_0\cdot\operatorname{axial}(\log M)\) near the identity, with \(\omega_0=(\sin\beta,0,\cos\beta)\) the fixed unit radial axis in initial body coordinates. Both actual embedded pieces have \(M=I\), so both have \(H=0\). When \(c=\sqrt{c_H^2+2t}\) and \(m=m_H+\delta m\), smooth frame ODE dependence gives at radial data
\[
 \partial_t H=2\pi,\qquad D_m H[\delta m]=0\quad\text{for every }\delta m.
\]
Indeed, the linearized logarithm is the integral of the infinitesimal velocity rotated by the radial frame; projection on its fixed axis removes the rotation. For \(t\) that projected variation is \(\omega_{0,1}/c_0=1\) at every angle. For \(m\) it vanishes since \(\omega_{0,2}=0\). Thus \(\partial_t H>\pi\) on a common small neighborhood. Comparing the two zero values of \(H\) also yields
\[
 |t|\le C\big(\|c_H-c_0\|+\|m_H\|+\|\delta m\|\big)\|\delta m\|
       \le C'|q|\|\delta m\|,
\]
in any fixed controlling real norm, by bounded second derivatives and the already established proximity. In particular \(\delta m=0\) forces \(t=0\) exactly. Matching this one odd angular function suffices, with no second independent scalar condition. The common inner frame ODE then fixes both frame and position up to one proper Euclidean motion; Gauss gives equality of the missing second radial derivative.

### Explicit second-order residual is solely the fourth harmonic

There is a uniform refinement at the selected true trigger. Write
\[
 z_E-\langle z_E\rangle=q^2 f_4(r_t)\cos4\theta+O(q^3)
\]
in any fixed finite number of angular derivatives. The absence of the second harmonic here is exact by the actual trigger choice. The absence of harmonics above four through second order follows from the realization, not an angular truncation: Hu §10.3 differentiates the branch equation, obtaining \(\dot\kappa_0=\dot\nu_0=0\) and a forcing with only modes zero and four. The radial reference inverse in every even harmonic \(j\ge6\) has zero kernel by Proposition 4.2; hence the second-order height contains no such harmonic on the initial cone. Algebraic formation of the second form and the linearized radial propagation preserve the same frequency bound, while quadratic terms of the first-order second harmonic produce only zero and four. Integration of the displacement in the moving cylindrical frame has the same angular equivariance. The shoulder coefficients are smooth in the trigger on a compact interval, the prior analytic estimates allow the finite third Taylor remainder after one more reserve of strip, and all expansions are evaluated at the actual trigger without differentiating its choice in \(q\).

There is also a direct nonsingular identity on any actual terminal geodesic. With \(h=(T)_z=z_\theta/a_E\) and chosen positive vertical conormal, \(N_z=h_\theta/c_E\) and \(N_\theta=-mE_1-c_E T\). Thus
\[
 v_E=-{a_E\over (E_1)_z}\big[(h_\theta/c_E)_\theta+c_Eh\big]
     =-60q^2 f_4(r_t)\sin4\theta+O(q^3).
\]
In the second equality \(c_E=1+O(q)\) and \((E_1)_z=1+O(q^2)\) suffice. Compare the planar solve to the true disk using identical inner \(u_0\). Through order \(q^2\) their difference is the radial linear mixed boundary response to outer \(v_E=+60q^2 f_4(r_t)\sin4\theta\), since nonlinear-coefficient changes are \(O(q)\) multiplying an \(O(q^2)\) perturbation. For mode \(j\) write \(u=U\cos j\theta,\ v=V\sin j\theta\). Then \(U'=jpV,\ V'=jkU\). Let \(P_j=V(L)\) for \(U(0)=0,\ V(0)=1\). Positivity implies \(1<P_j<\infty\), uniformly bounded above on our fixed compact family for fixed \(j\). Hence the planar-minus-Hu inward mixed form obeys
\[
 \delta m(\theta)={60q^2 f_4(r_t)\over a(0)P_4}\sin4\theta+O(q^3).
\]
The scalar normalization does not change this formula. In fact it costs only \(t=O(q^4)\): before this normalization the two \(O(q)\) first-order states have only nonconstant mode two (possible constant terms do not contribute against mode four), while their \(O(q^2)\) differences have only mode four. In the averaged flux and the conversion \(c_E=\sqrt{1+2u_E}\), all nominally cubic products consequently have zero mean by Fourier orthogonality. This improves the earlier \(O(q^3)\) terminal mean difference to \(O(q^4)\). The original Hu total-curvature excess was already \(O(q^4)\). Normalization adds an order-four change to the solution. Consequently the only second-order obstruction is the explicit scalar \(f_4(r_t)\), with a nonzero transfer factor. Neither its sign nor a zero for an additional metric parameter is established here.


## Sources and remaining full equation

The Hu input is [*Smooth isometric bending of a closed sphere*, 2611.00534v1](https://hexagonmath.org/pdf/2611.00534v1), Proposition 4.2, §10.3 (the derivative of the branch equation and its zero/four angular frequencies), and Theorem 10.3. The arbitrary positive-cone buffers and exact metric germs are those checked in R346. The elliptic boundary problem, periodic spatial realization, scalar elimination and explicit leading fourth-mode discrepancy above are full nonlinear statements or explicitly labeled linearizations; none is a Fourier truncation of a proposed solution.

The missing equation is the whole odd function $\delta m=0$ at the same material inner circle. The transfer factor shows only its order-two term; canceling that one coefficient would still leave all higher orders and harmonics. Neither the small-parameter existence of this shoulder nor its exponential linear shielding proves this missing nonlinear matching or a fixed macroscopic held/D lower bound. No previous numerical target was rerun.
