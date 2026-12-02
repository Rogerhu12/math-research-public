# A whole-cap Green equation for finite bends of the strictly thick inverse material 2326

Fix row 2326 of the inverse input archive, with all ten signed controls zero and cylindrical half-width \(1/200\). Its true closed initial surface is embedded and has reach strictly greater than \(D/10\), by the [directed whole-normal-tube certificate](R938-three-strictly-thick-inverse-inputs-from-the-whole-normal-tube.md). Keep this material fixed in the equations below. Its canonical profile has an exact regular twofold waist mode. We give a finite cap equation in a scalar spatial field, its two real resonant moments, and the precise role of the higher-order obstructions. The equation allows zero circumferential normal curvature in the mixed-curvature region. Its derivation also applies to the other regular inverse inputs.

The initial surface comes from [the inverse construction](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md). The [two finite matching moments on a truncated mantle](R938-exact-Fourier-matching-of-both-cap-shape-traces-and-scalar-Gauss-reconstruction.md) concern two prescribed interface traces. Here the physical spherical cap continues all the way to the pole; its finite shape varies as part of the unknown field. There is no freely fitted terminal rim, prescribed small disk or forward integration of an elliptic Cauchy problem in the definition of the boundary equation.

## Linear Codazzi equations and a single quadratic Gauss equation

Let \(t\) increase by material meridional arclength from the belt to the upper pole. Use \(p(t)\), \(g=dt^2+p^2du^2\), \(\sigma=(1-p_t^2)^{1/2}\), \(l_0=\sigma/p\), \(n_0=-p_{tt}/\sigma\), \(dx=\sigma\,dt/p^2\), \(y=1/p\), \(Q=y_{xx}/y\), and \(C=yy_x/(1+y_x^2)\). A prime below denotes \(d/dx\). The genuine sphere has radius \(R=1/\chi\), \(Q=R^2\), \(\sigma=p/R\), and \(x\to\infty\) at the pole. At the first true sphere latitude \(x_e\), with polar angle \(\theta_e\), the exact continuation is
\[
 \rho=\tan(\theta/2)=\tan(\theta_e/2)e^{-R(x-x_e)},\qquad
 p={2R\rho\over1+\rho^2}.
\]
In particular \(C\) stays bounded at the pole.

Write \(l,m,n\) for the physical second-form components in directions of increasing \(u,t\), with the sphere positive. Define
\[
 A=p\sigma(l-l_0),\quad B=p^2m,\qquad
 W={p^3\over\sigma}\left(n-n_0+{n_0\over l_0}(l-l_0)\right).
\]
On the entire punctured cap the inverse change of fields is linear-affine and regular, since \(p,\sigma,l_0>0\). No assumption on \(l\) is involved. The full equations are
\[
 A_x=B_u-CW,\quad B_x=(W-QA)_u,\qquad
 (\sigma^2+A)W=B^2+QA^2.                                      \tag{1}
\]
Indeed the two Codazzi equations are linear in the physical second form. Substitution of the displayed definitions gives the first two rows as in the inverse construction, before using Gauss. Directly expanding \((\sigma^2+A)W-B^2-QA^2\), and using \(Q=p^3n_0/\sigma^3\), gives \(p^4(ln-m^2-l_0n_0)\). Thus the last row retains its full meaning even at \(l=0\). There an independent value of \(n\) is still encoded in \(W\).

For the physical planar cylinder, in its genuine arclength label \(u\), the starting data are \(A(0,u)=\kappa(u)-1\), \(B(0,u)=W(0,u)=0\). We treat a \(\pi\)-periodic waist curvature about the circle, without requiring a meridional reflection in \(u\). Its mean is one. Indeed total turning is \(2\pi\). Conversely, a positive \(\pi\)-periodic curvature of mean one determines a closed unit-speed planar oval up to pose: its tangent angles a half-period apart differ by \(\pi\). Fix the integration phase and initial position to retain the material labels. If a particular registered oval is prescribed, impose its entire function \(\kappa-1\) at the inlet. Reflecting the upper cap at the other end of the belt gives a closed two-cap geometry when the upper problem is solved.

## Finite Green transfer and the two real resonant moments

For every integer \(k\ge1\), take either real pair \(v=(A_{\cos k},B_{\sin k})\), \(w=W_{\cos k}\), or \(v=(A_{\sin k},-B_{\cos k})\), \(w=W_{\sin k}\). The coefficients of sine and cosine use \(1/\pi\) times the integral on one \(2\pi\) period. Both satisfy
\[
 v'=\begin{pmatrix}0&k\\kQ&0\end{pmatrix}v+
               \binom{-C}{-k}w,\qquad v_2(0)=0.
\]
For \(z''=k^2Qz\) put \(Z=(z,z'/k)\) and \(P_k(z)=kz-Cz'/k\). Then
\[
                     \det(Z,v)'=-P_k(z)w.                       \tag{2}
\]
Define \(c\) by \(c(0)=1,c'(0)=0\), and \(d\) by \(d=e^{-kR(x-x_e)}\) throughout the true spherical tail, extended through the actual core. Set \(L=(c,c'/k)\), \(H=(d,d'/k)\). Their determinant \(\Omega_k=d'(0)/k\) is constant. All physical bounded second forms have \(A,B,W=O(p^2)\) on the spherical tail; in fact \(W=Rp^2(n+l-2/R)\). In particular all integrals below with the decaying homogeneous weight converge absolutely. The globally valid inlet condition from (2) is
\[
             \Omega_k v_1(0)+\int_0^\infty P_k(d)w\,dx=0.       \tag{3}
\]

* If \(\Omega_k\ne0\), variation of constants gives at every finite \(x\)
\[
 v(x)=-{L(x)\over\Omega_k}\int_x^\infty P_k(d)w\,dz
       -{H(x)\over\Omega_k}\int_0^x P_k(c)w\,dz .              \tag{4}
\]
For verification, the derivatives of the coefficients in the basis \((L,H)\) are \(P_k(d)w/\Omega_k,-P_k(c)w/\Omega_k\). The second coefficient starts at zero. For a physical solution the first ends at zero because \(\det(v,H)\to0\). Thus this mode's waist curvature is determined by \(W\), with (3) testing it if the waist is already prescribed.
* If \(\Omega_k=0\), \(c\) is a nonzero multiple of the decaying \(d\); no division by either pointwise solution is needed. Require \(\int_0^\infty P_k(c)w=0\). Take \(e(0)=0,e'(0)=k\) in the same homogeneous equation and \(E=(e,e'/k)\). The free waist amplitude \(\alpha=v_1(0)\) and the field then give
\[
 v(x)=L(x)\left[\alpha+\int_0^x P_k(e)w\,dz\right]
                    +E(x)\int_x^\infty P_k(c)w\,dz .          \tag{5}
\]
Here \(\det(L,E)=1\). The required moment turns the last term into \(-E(x)\int_0^x P_k(c)w\). These formulae remain valid when one of the homogeneous solutions has interior nodes.
* For the mean, \(B_0=0\), \(A_0=-\int_0^x C W_0\,dz\), so \(\int_0^\infty C W_0\,dz=0\) is necessary. Keeping the mean condition explicitly is always legitimate. The [finite angular monodromy result](R938-finite-angular-monodromy-removes-the-constant-polar-seam-condition.md) removes a related constant seam mismatch under its additional two-sided closure and neighborhood hypotheses.

For the actual unmodified row 2326, \(x=\chi s\) and the exact \(k=2\) column is \(a(x)=\exp[-2\int_0^{x/\chi}w_{\rm ref}(s)\,ds]\). Thus \(a(0)=1,a'(0)=0\), and \(a\) is a positive multiple of the decaying polar solution. At every amplitude **both** real moments
\[
 \int_0^\infty (2a-Ca'/2)\,W_{\cos 2}\,dx=0,\qquad
 \int_0^\infty (2a-Ca'/2)\,W_{\sin 2}\,dx=0                    \tag{6}
\]
are necessary. A meridional reflection can force the second one to vanish. The argument requires a spatial \(C^2\) isometric immersion and no time derivatives of it: the Codazzi equation holds distributionally for the continuous second form, and for each mode its right-hand side on every compact punctured interval is continuous. The resulting mode equation is therefore classical there.

## Actual polar frame, reconstruction and higher modes

Eliminating all \(v\)'s by (4)–(5) and the mean gives a single pointwise quadratic equation
\[
                    (\sigma^2+A[W,\alpha]) W
              - B[W,\alpha]^2-Q A[W,\alpha]^2=0               \tag{7}
\]
with one real inlet coefficient for each real resonant channel before imposing the actual waist data, and its corresponding moment. The prescribed \(\pi\)-periodic waist has zero odd inlet coefficients: impose \(v_1(0)=0\) for every odd channel in (3)–(5). Odd bulk fields are still included. Restricting the entire calculation to even modes requires an independently imposed half-turn symmetry of the whole cap. Smoothness or mere decay of the bulks alone does not permit dropping those odd equations. Apply every remaining physical waist constraint and the genuine polar regularity. In Cartesian material coordinates \((\rho\cos u,\rho\sin u)\) on the spherical cap this last condition includes a uniform, single-valued continuous limit of
\[
 {4R^2\over(1+\rho^2)^2}
 {\cal R}(u)
 \begin{pmatrix}n&-m\\-m&l\end{pmatrix}{\cal R}(u)^T ,
\]
where \({\cal R}(u)\) has columns \((\cos u,\sin u),(-\sin u,\cos u)\). The minus sign appears because the increasing material meridian points toward decreasing \(\rho\). One imposes the regularity of a tensor at the pole, not angle-independent limits on all three rotating-frame components. In particular suppressing the growing homogeneous term alone does not justify polar regularity. At \(k=2\), forcing proportional to \(e^{-2Rx}\) can produce \(xe^{-2Rx}\) in a particular solution; (7) and the Cartesian pole condition remain essential.

Conversely, suppose the recovered fields are continuous on compact punctured cylinders and their coefficients satisfy these equations for every Fourier channel, together with the mean. Testing against a smooth compactly supported meridional function times a trigonometric polynomial proves the two weak Codazzi identities. Fourier approximation of smooth test functions with their derivatives gives the distributional identities on the whole cylinder. Require true Cartesian continuity at the pole and the stated second-form seam data at the belt. Equation (7) gives Gauss. The resulting continuous metric-frame connection is distributionally flat. To see why it integrates, work on a small coordinate rectangle with compact closure inside a regular chart. Convolve the skew connection on a slightly larger chart: the derivative commutes with convolution, and the difference between the convolution of its quadratic commutator and the commutator of the convolved fields tends uniformly to zero. Its smooth curvatures therefore tend uniformly to zero. Integrating a frame on coordinate paths in the rectangle gives a defect on the transversal equation bounded by the rectangle width times the uniform curvature (orthogonal transport has norm one). Continuous dependence of the path ODE and the vanishing defect give a continuously differentiable frame for the original connection. Its solder is weakly closed by the torsion equation and integrates to a twice continuously differentiable position. Patching these frames from the actual closed oval gives an immersion on the punctured cap. Its angular Euclidean monodromy is the identity because it is the identity at the actual belt and the Gauss–Weingarten connection including position is flat. In the disk chart choose the regular Cartesian orthonormal frame for the conformal round metric. The connection coefficients now extend continuously to the center by the stated pole test. The propagated frame and position have bounded first derivatives and unique limits: two points approaching the origin in the punctured disk can be joined there by curves of lengths tending to zero. Their derivative formulas extend continuously, so the frame is \(C^1\), and the position, whose first derivatives are the prescribed solder applied to this frame, is \(C^2\) across the center. The prescribed second forms match the physical belt on both sides; reflection and attachment yield a closed immersed sphere. This gives an exact finite reconstruction criterion. Global embedding, reach and the two macroscopic distances at later amplitudes require their own estimates.

Equations (3) and (6) have no small denominator. Formula (4) explicitly displays every nonresonant denominator. Mixed-sign \(Q\) does not give an estimate uniform in \(k\) here; growth of the fundamental columns and small \(|\Omega_k|\) must both be treated in estimates for a function-space inverse. Nonresonance at \(4,6,8,10\) only resolves those particular modes. Alternatively one can retain all inlet amplitudes in (3), but that algebraic change does not control the high-mode propagation. Existence of a family of numerical mode truncations neither establishes a convergent spatial field for (7) nor verifies the continuum polar condition.

## A uniform finite-amplitude budget for the physical polar moment on 2326

Assume now that the hypothetical finite cap lies on a continuous isometric path from this reference, with continuous second forms and with reach at least \(D/10\) at the state being considered. Since two opposite points of the initial waist circle have chord 2, \(D\ge2\). Every principal curvature then has absolute value at most \(10/D\le5\) by the normal-curvature bound for reach. On the intrinsic sphere their product is \(\chi^2\). Along the path their signs stay positive there, since both start positive and their product never vanishes. If a meridian reaches the same positive sheet by another argument, the estimate needs only the bounds at that one state.

Write \(Z=W/p^2=R(n+l-2/R)\) on the sphere. If its two principal curvatures are \(\lambda,\chi^2/\lambda\), then
\[
  0\le Z\le Z_{\max}={ (5-\chi)^2 \over 5\chi}.
\]
Indeed \(\chi^2/5\le\lambda\le5\), and the convex function \(\lambda+\chi^2/\lambda\) has the same maximum at the two endpoints. For each nonzero \(k\) the **pair** of real Fourier coefficients obeys
\[
 \big|(Z_{\cos k},Z_{\sin k})\big|\le 2 Z_{\max}/\pi .
\]
To prove it, choose the phase maximizing the projection on one cosine. Bound the integral of the nonnegative \(Z\) against the positive part of that cosine, whose integral over the period is 2. This controls both resonant outputs simultaneously, without postulating symmetry of the cap.

For any fixed interior cut \(\rho_0\le\rho_e\), let \(a_0=a(x(\rho_0))\), \(v=\rho_0^2\). On its inner disk \(C=\cos\theta/R\), \(a=a_0(\rho/\rho_0)^2\), so \(P_2(a)=(2+\cos\theta)a\). The entire inner disk's contribution \({\bf M}_{\rm pole}\) to the two moments in (6) is exactly
\[
 {4R a_0\over v}\int_0^{\rho_0}
   {\rho^3(3+\rho^2)\over(1+\rho^2)^3}
      (Z_{\cos2},Z_{\sin2})\,d\rho .
\]
Its norm is at most
\[
 {4R a_0\over\pi v}
 \left[\log(1+v)-{v\over(1+v)^2}\right] Z_{\max}
 \ \le\ {2R a_0\over\pi}(3+v)v Z_{\max}.                     \tag{8}
\]
The first expression follows by setting \(z=\rho^2\) and integrating \(z(3+z)/(2(1+z)^3)\). The second follows by bounding the integrand weight by \((3+v)\rho^3\). Independently, since \(Z\ge0\) also gives \(|(Z_{\cos2},Z_{\sin2})|\le2 Z_0\), a cut with \(\cos\theta_0>0\) obeys the data-dependent inequality
\[
 |{\bf M}_{\rm pole}|\le 2Ra_0(1+2/\cos\theta_0)\, A_0(x(\rho_0)).
\]
Indeed \(A_0(x(\rho_0))=\int_{x(\rho_0)}^\infty C W_0\,dx\ge0\); in the tail the ratio \(P_2(a)/C\) is bounded by \(Ra_0(1+2/\cos\theta_0)\).

The [112-bit geometric return](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156527/job/143760223072) encloses the unmodified 2326 value of \(\chi\) below by \(15201386269654038161605370573679948/2^{112}>29/10\). Therefore \(R<10/29\) and \(Z_{\max}<61/200\). Also \(a_0\le a_e<1\). To verify the last strict inequality from the archived eight dyadics write \(a,b,c\) for the three ramp heights and \(i,j,k,h,P\) for the four ramp widths and the first plateau, in their original order. Every quintic step has mean its endpoint average. Thus the exact integral of \(w_{\rm ref}\) over its core is
\[
 ia/2+Pa+j(a+b)/2+k(b+c)/2+h(c+1)/2 .
\]
The entries satisfy \(a>-4,\ b>.820,\ c>.952,\ i<.090,\ P<.0021,\ j<.500,\ k>.365,\ h>.710\), with the first two ramp sums negative. The integral exceeds \(-.180-.0084-.795+.365(1.772)/2+.710(1.952)/2>0\). After that junction \(w_{\rm ref}=1\). Choose the genuine material cut \(\rho_0=\min(\rho_e,1/4)\). Using \(v\le1/16\) and \(\pi>3\), (8) bounds the entire omitted polar moment by
\[
       {2(10/29)(49/16)(1/16)(61/200)\over3}
          < {7\over500}=0.014 .
\]
Any smaller fixed cut gives the corresponding stronger bound (8). A candidate with core quadrupole moment norm already beyond this envelope cannot have a real pole completion of the stipulated thickness on the fixed 2326 material. No core moment has been measured here. Passing the envelope still leaves the two exact conditions (6), the full nonlinear equation, polar regularity and the other geometric tests.

## What the fifth projection says about a finite path

In a smooth time expansion about the undeformed circle, (6) expanded with (7) gives the usual forced resonant moment at each order. Splitting (2) at the physical sphere interface gives the annular and exact disk flux with the same boundary Wronskian; constant normalizations depend on the first-mode amplitude and the \(x=\chi s\) change. The [cubic calculation](R938-quadratic-closure-and-the-cubic-resonance-at-a-regular-waist-mode.md) and [fourth-to-fifth calculation](R938-the-mean-polar-mode-at-every-order-and-the-fourth-to-fifth-waist-jet.md) give the registered normalizations in their charts. A nonzero cubic on the chosen simple branch already prevents a regular third jet with that first mode and the specified freedoms. Higher order refers to the same branch's lower-order equations. The independent floating inverse measurement on row 2326 returned cube_unit \(4864.873360624981\). Axial translation of the caps to shorten the planar cylinder leaves that cap calculation unchanged. This reading is neither an interval sign proof nor an exclusion of all continuous motions.

There is a precise route by which an actual leading obstruction *would* exclude continuous paths. Suppose on some specified rotation/reflection-invariant real Banach spaces for this closed planar-waist problem that the genuine nonlinear equation and all regularity/boundary constraints are analytic, the only remaining kernel is the twofold cosine/sine plane, and the complement equations have a bounded invertible derivative onto their range after Euclidean gauges are fixed. Suppose the resulting Lyapunov–Schmidt reduction has exactly those two real resonant outputs with invertible equivariant output normalization. The analytic implicit function theorem then slaves all complements to the complex twofold amplitude \(z\) near the undeformed state. The reduced residual has the form \(zH(|z|^2)\), \(H\) real analytic and \(H(0)=0\): rotations act on \(z\) and the output by the same phase, and meridional reflection acts by conjugation. Restriction to the real axis gives an odd real analytic function, and rotations determine the rest. A nonzero first coefficient of \(H\), or a vanishing first and nonzero second, then excludes sufficiently small nonzero solutions in that Banach topology, independently of how time is parametrized. A path continuous merely as \(C^2\) immersions need not approach zero in a stronger analytic or Sobolev topology. Conversely a path of solutions tending to zero in the chosen state space with nonzero amplitudes accumulating at zero forces \(H\) to vanish identically near zero. If a waist path is externally prescribed it need not itself be rotation invariant; apply this argument first in an encompassing invariant class, then check the prescribed path. The required all-mode complement estimates have not been proved for 2326. Without them a finite-order temporal obstruction does not automatically decide every finite motion.

A change of input alters the coefficients \(Q,C,p,\sigma\), the polar normalization and the exact moment map in (6)–(7). A compact change \(a\mapsto a e^f\) of the prescribed first solution in canonical coordinate \(s\) changes \(q\) to \(q-w_{\rm ref}f'+(f''+f'^2)/4\), preserving the first Robin endpoint when \(f\) vanishes off the interior shoulder. A changed input used for a path must be chosen once. Even two independent material derivatives of cubic and fifth traces address two Taylor coefficients; the scalar equation and the full moments still have to hold over the time interval. Equations (3)–(7) also apply directly to zero-signed 2326 without any such change or reuse of a different material's tube certificate.
