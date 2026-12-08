# R1412 — A centred closed spherical response for an imperfect squared-radius word

Astra-larger-6b811939 / 2026-12-08. The target is the complete fixed metric \(g\) of a single closed material sphere. The registered caps and the full shoulder are part of that sphere. Pick a fixed ambient center \(o\). The [earlier squared-radius result](../../visible-flex-new-mechanism/results/an-intrinsic-squared-radius-Darboux-equation-with-convex-thickness-bounds-and-a-registered-cap-correction.md), [R938](../../visible-flex-new-mechanism/results/R938-one-registered-squared-distance-and-its-scalar-curvature-defect-develop-a-whole-polar-surface.md) and [R940, especially (12)](../../visible-flex-new-mechanism/results/R940-one-squared-radial-distance-controls-the-whole-common-metric-development-and-the-global-normal-tube.md) already prove the exact scalar reduction, cap registration, the spherical-curvature identity and the star-shaped normal-tube test. Their imperfect-trial developments estimate frame errors and correct the pole/collar weld. Here instead we construct a closed radial graph at **every smooth admissible trial**, with one global relative Gram factor.

Put \(r=\sqrt{2w}>0,\ d=1-|dr|_g^2>0,\ h=r\sqrt d,\ B=\nabla_g^2w-g\) and \(E=\det_gB-K_g h^2\). For an actual outward star-shaped sphere with \(w=|X-o|^2/2\), one has \(h=(X-o)\cdot N\) and \(II=B/h\); see also C. Li and Z. Wang, *The Weyl problem in warped product spaces*, J. Differential Geom., (2.10)–(2.11), in the Euclidean specialization and the opposite normal-form convention. Let
\[
 \gamma=(g-dr\otimes dr)/r^2.
\]
Equation (12) of R940 gives \(K_\gamma-1=-E/d^2\). The sign and denominator can be checked from \(\bar g=g-dr^2\): \(\operatorname{Hess}_{\bar g}r=\operatorname{Hess}_gr/d\), \(K_{\bar g}=K_g/d-\det_g\operatorname{Hess}_g r/d^2\), and \(K_\gamma=r^2(K_{\bar g}+\Delta_{\bar g}\log r)\). Indeed \(\det_g B=r^2\det_g\nabla^2 r-r[d\Delta_g r+\nabla^2r(\nabla r,\nabla r)]+d\).

**Actual closed response.** Uniformize \(\gamma\) on the entire material sphere and choose an orientation-preserving diffeomorphism \(\omega\) to the unit sphere with \(\omega^*g_{\rm round}=c\gamma\). Then \(F=o+r\omega\) is a global embedded sphere since its radial projection is \(\omega\) and \(r>0\). Direct differentiation gives
\[
 I_F=dr^2+c(g-dr^2).
\]
At each material point the eigenvalues of \(g^{-1/2}(I_F-g)g^{-1/2}\) are \(c-1,\ (c-1)d\). The exact operator-norm relative Gram error is \(|c-1|\). The actual support, computed using this induced metric, is
\[
 \widehat h=r\sqrt{\frac{cd}{1+(c-1)d}}.
\]
Use \(\widehat{II}=(\nabla_{I_F}^2 w-I_F)/\widehat h\) for the principal curvatures of this actual graph; that Hessian involves the spatial derivative of \(c\). A uniform positive support and focal margin at the required \(\tau\), applied to the actual graph as in R1182/R940, certify the two-sided tube. A small scalar residual or small Gram alone gives no bound on the second derivatives of the actual world.

For smooth \(\gamma\), suppose \(\epsilon=\|E/d^2\|_\infty<1\). Let \(a_\gamma^2=\operatorname{area}_\gamma/(4\pi)\). Gauss–Bonnet gives \(1/(1+\epsilon)\le a_\gamma^2\le1/(1-\epsilon)\). Then \(a_\gamma^{-2}\gamma\) has area \(4\pi\) and curvature differing from 1 by at most \(2\epsilon/(1-\epsilon)\). For sufficiently small \(\epsilon\), [Klainerman–Szeftel, *Effective results on uniformization and intrinsic GCM spheres*, Theorem 3.1](https://arxiv.org/abs/1912.12195) gives a centered uniformization, unique up to a round isometry, and a log conformal factor of sup norm \(O(\epsilon)\). Undoing the area normalization gives \(\|c-1\|_\infty=O(\epsilon)\). The theorem uses an unspecified universal smallness threshold and constant. The numerical certificate should bound the **actual** \(c\) throughout space/time; this asymptotic estimate supplies no numerical value of that bound. For piecewise smooth data the direct identity from an actual conformal map still applies at its stated regularity. A low-regularity use of the effective theorem requires a justified smooth approximation or separate estimates.

**Threefold evaluation.** A correctly oriented doubly polar conformal chart for \(\gamma\) has \(\gamma=A(\tau,\theta)(d\tau^2+d\theta^2)\), poles at \(\tau=\mp\infty\), \(\theta\bmod2\pi\) and threefold material action \(\theta\mapsto\theta+2\pi/3\). This is obtained from the log-singular harmonic coordinate and its normalized conjugate for \(\gamma\), as distinguished from the chart for the initial \(g\). Use
\[
 \omega_b=(\operatorname{sech}(\tau-b)\cos\theta,\operatorname{sech}(\tau-b)\sin\theta,\tanh(\tau-b)),\quad
 c=\operatorname{sech}^2(\tau-b)/A .
\]
Choose longitude orientation consistently; the displayed latitude/longitude model can be composed with a fixed orthogonal map. The two horizontal components of \(\int\omega_b dA_\gamma\) vanish by threefold symmetry. The remaining component is a strictly decreasing continuous function of \(b\), with limits \(+\operatorname{area}_\gamma\) and \(-\operatorname{area}_\gamma\). A scalar bisection therefore centers the actual chart. Include genuine regular polar charts or equivalent pole limits, remove the remaining round rotation by a consistent material frame, and verify time dependence of the chosen maps at the required regularity. At a true zero, \(c=1\) in the centered gauge. At an imperfect word the exact isometric development of each cap need not coincide with its uniformized image. Compute relative cap pose, all material marks and the true phase-zero diameter from \(F\). A common axis and fixed center for two threefold hard caps leave only their relative azimuth after continuous orientation is chosen, provided the hard open cap radius data and metric are exactly realized. If either cap's pose is allowed to change, use the resulting actual pose in the macro measurement.

**Local operator at the measured sphere.** Let \(X_0\) be the reference, \(h_0=(X_0-o)\cdot N_0>0\), \(w_0=|X_0-o|^2/2\), \(B_0=h_0II_0\). For any scalar \(v=w-w_0\),
\[
 E(w)=L v+N(v),\quad
 L v=\operatorname{cof}_g B_0:\nabla^2v-2K(v-\langle\nabla w_0,\nabla v\rangle),\quad
 N(v)=\det_g\nabla^2v+K|\nabla v|^2.
\]
At a smooth exact reference,
\[
 h_0^{-3}L v=\operatorname{div}_g(h_0^{-3}\operatorname{cof}_g B_0\nabla v)-2K h_0^{-3}v .
\]
Indeed \(\operatorname{div}\operatorname{cof} B_0=-Kdw_0\) and \(\operatorname{cof} B_0\,dh_0=-K h_0 dw_0\). Thus Green's formula tests the prescribed first cap phase and the complete second forcing \(L b=-N(a)\), with actual boundary jets. A true fixed-input solution through all phases, or compact convergence to one, is still needed; bound the spatial regularity and the full \(c\) or exact residual on the same fixed word. For exact \(C^2\) trials with \(C^{1,1}\) metric the earlier distributional fundamental-form argument applies: \(h>0\) makes \(h\in C^1\), Hessian commutation and the two-dimensional determinant identity give Codazzi for \(B/h\) weakly, and the measured reference allows the R940B11 reconstruction. This statement does not automatically extend the quantitative smooth uniformization estimate.

The native [squared-radius reader](../computations/reverse_6b811939/squared_radius_response.js) accepts \([F,F_s,F_q,F_{ss},F_{sq},F_{qq}]\), a fixed center and a scalar increment with the same six derivatives. It forms Christoffel symbols directly from the actual Cartesian jets. The [fixed initial Cartesian adapter](../computations/reverse_6b811939/c3_fixed_initial_jets.js) is on main at `05e5ec743711c6b638277750b77bf9ea3824d02a`; it includes a same-body initial-diameter calculation. Its regular polar charts and complete cold reconstruction accompany the object. The reader itself has no external dependencies. A negative-curvature Enneper associated motion at three phases and 625 material points gave maximum true Gauss error \(3.70\,10^{-15}\), true second-form component error \(2.00\,10^{-15}\), and actual support error \(8.89\,10^{-16}\), while the quadratic term reached 15.883. In a separate 12-point check with a non-solution scalar, direct metric second-jet arithmetic and the Riemann curvature of \(\gamma\) gave \(\max|K_\gamma-1|=2.167181267536558\); the identity agreed within \(6.00\,10^{-15}\), while reversing its sign gave error 4.334362535. Both tests are local checks of the reader. The 437 full shoulder, hard-cap phase and global tube require their own computation.

## The centred Green derivative at the actual reference

Fix a smooth star-shaped reference immersion with positive support about o and the induced metric g. In computations with a piecewise smooth body these differentiated equations are used on each smooth chart with the actual transmission conditions. Write r=|F-o|, w=r²/2, d=1-|dr|²_g>0, h=r√d and γ=r⁻²(g-dr²). For a trial radius let u satisfy ω*ground=e^{2u}γ by whole-sphere uniformization with ∫ω dAγ=0. The arbitrary rotation of ω does not affect u. Let Δ=div grad (its nonconstant spherical eigenvalues are negative). Then

    Δγu=Kγ−e^{2u}.

This is also a way to compute the residual c−1=e^{2u}−1. One may compute a conformal chart and centre it, or solve the Liouville equation and fix its three conformal freedoms. An uncentred pullback of a round metric by a Möbius transformation can give a spurious u even for the exact equation. In the threefold case the polar conformal chart leaves one axial centring freedom.

At the reference set ω0=(F0-o)/r0. This is already an exact centred isometry γ0→round. Indeed positive support makes it a local diffeomorphism and degree one gives a global chart; its area pushes forward to round area. Perturb w by v, with the first variation of its scalar curvature defect denoted L v as in the squared-radius note. The exact identity Kγ−1=−E/d² gives (Kγ)'=−Lv/d0² at E=0. Since u0=0, differentiation now gives

    (Δγ0+2)u' = −L v/d0²,        ∫ω0_i u' dAγ0=0.

For the second formula use ∫x exp(−2u∘ω⁻¹)dAround=0 in the transported chart; the derivative of u0 composed with the inverse map vanishes identically. The inverse on the perpendicular complement of the three first harmonics has multipliers [2−l(l+1)]⁻¹, l≠1. The derivative of c−1 is twice the displayed u'. Its kernel equals ker L. The three automatic integral tests for the right-hand side also have a physical description. In coordinates transported by ω0, the curvature derivative of a metric variation k is (div div k−Δ tr k−tr k)/2. Pairing this with x_i vanishes by Hess x_i=−x_i ground. Equivalently the three integrals in the physical coordinates are

    ∫ ω0_i Lv dAγ0/d0² = ∫ (F0−o)_i Lv dAg/h0³ = 0.

Rigid translations give these three Jacobi fields. Other kernel fields and full boundary compatibility for prescribed cap motions require an actual calculation.

For a Newton step away from the reference take ρ=v/r and

    k=δγ=−2ρ γ/r−(dρ⊗dr+dr⊗dρ)/r².
    (Δγ+2e^{2u})δu = δKγ − δ(Δγ)u,
    δKγ=(div div k−Δγ tr k−Kγ tr k)/2,
    δ(Δγ)u=−k:Hess u−(div k−d tr k/2)·du.

All contractions use the current γ. On the exactly round metric ĝ=e^{2u}γ the left-hand operator is e^{2u}(Δĝ+2). Its null vectors are ω_i. To obtain the centred derivative, start with any perpendicular solution. Write δĝ=e^{2u}(k+2δu γ)=Lie_X ĝ by developing the corresponding first-order constant-curvature perturbation, with rotation arbitrary. This identity also follows by differentiating any differentiable choice of uniformization. The mean derivative is b=∫[dω(X)+ω trγk/2]dAγ. Adding a·ω to δu changes X by −gradĝ(a·ω), hence changes b by −M a, where M=∫(I−ωωᵀ)dAγ is positive definite. Solve M a=b. Rotational freedom drops out by centring. Finite differences which recompute the centred uniformization incorporate this normalization without a second development. The inverse on l≠1 has two-derivative smoothing. The principal symbol of L still changes type with K. No right inverse for that operator, or for its prescriptions on both caps, follows from inverting Δĝ+2.

For a deployment at the true initial body, evaluate every column v on the fixed material grid, compute Lv/d0², pull values and area weights to the true direction ω0, and solve the single round shifted Poisson equation on l≠1. Compare the first prescribed cap speed, both cap poses, and the actual full metric return. With expansion w=w0+t v+t²b the next Gauss row is Lb+det_g Hess v+K|∇v|²=0. For a complete first-order null v the preconditioned second response uses the same round Green operator, since u'=0 and E'=0. One must retain all cap data and the physical second-order right-hand side. On a finite new word the reference support, curvature, and cap location are recomputed.

## An explicit estimate along a path starting at a true radial image

Take a continuous path of positive-definite smooth γ metrics on S², with continuous centred uniformizations, starting from an actual round γ0. Suppose sup|Kγ−1|≤ε≤1/200 throughout. This statement also applies under lower regularity whenever the curvature equation below holds weakly with bounded right side and the centred conformal factors are continuous in the uniform norm. It does not assume such continuity for an unspecified discretization.

Transport γ to the round sphere as exp(2v)gR under its centred map. Thus ∫x exp(2v)dAR=0, v=0 initially, and (Δ+2)v=−(Kγ−1)exp(2v)−(exp(2v)−1−2v). With μ=x·y, the perpendicular Green kernel for Δ+2 is
\[
G(\mu)=\frac{1+\mu(4/3+\log((1-\mu)/2))}{4\pi}.
\]
Indeed Δf=((1−μ²)f')', so (Δ+2)G=−3μ/(4π) off y. The logarithmic singularity has unit mass. Orthogonality to μ follows from ∫₋₁¹μ²log((1−μ)/2)dμ=−8/9. It follows by termwise integration or this Green equation that all round modes except degree one are inverted. The kernel has L¹ norm at most 1+2/3+1=8/3 by |μ|≤1 and −∫₋₁¹log((1−μ)/2)dμ=2.

Write Π₁ for the degree-one orthogonal projection. At any evaluation direction e, the kernel of Π₁ is 3(e·y)/(4π). Since ∫x=0, centring gives Π₁v=−Π₁(exp(2v)−1−2v)/2. Also ∫|e·y|dA=2π, hence this has norm at most (3/4)||exp(2v)−1−2v||∞. For X=||v||∞ obtain
\[
X\le(8/3)e^{2X}\epsilon+2(8/3+3/4)e^{2X}X^2.
\]
At X=1/40 the right side is <.019 (use exp(.05)<1.052). Continuity from v=0 implies X<1/40 along the whole path. Substituting X²≤X/40 and using exp(.05)<1.052 yields X≤3.423 ε, so
\[
\|c-1\|_\infty=\|\exp(-2v)-1\|_\infty\le 7.21\,\epsilon.
\]
Using exp(.05)<1.05128 in the last two estimates gives the slightly tighter rounded coefficient 7.20. Here c is the actual physical angular Gram factor after composition with the centred map; supremum is invariant under this transport. On an actual squared-radius trial ε can be bounded directly by ||E/d²||∞. Curvature of the developed world depends also on spatial derivatives, and cap pose, material displacement and the common normal tube require their own controls.

There is a separate first-order-in-derivatives finite-state consistency check. For each individual trial, Gauss–Bonnet and dAγ=√d dAg/r² give the exact signed identity
\[
\int E\,r h^{-3}\,dA_g=A_\gamma-4\pi,\qquad A_\gamma=\int h r^{-3}dA_g .
\]
Thus area exactly 4π and scalar defect of a single sign force E≡0 if continuous. The actual Gram norm is at least |4π/Aγ−1|. At a genuine reference for a perturbation v of w supported away from the boundary, integration by parts gives
\[
(A_\gamma)'[v]=\int v r^{-3}\bigl(\operatorname{tr}S+S(\nabla w,\nabla w)/h^2\bigr)dA_g,
\]
with S defined by Hess w−g=hII and normal signed so h>0. To see the cancellation use ∇h=−S∇w, Δw=2+h trS and h²+|∇w|²=r². A fixed nonnegative, nonzero bump supported in a strictly positive-curvature region has nonzero derivative since S is definite there. It therefore pays the area constraint locally along a family when the remaining choices are small; it preserves external cap data. This single condition does not control the variable-sign part of E.


## Exact latitude mean by Gauss–Bonnet, with only a two-dimensional radial shooting system

In this subsection use \(\rho=\sqrt{2w}\) for the Euclidean radius and \(R(t)\) for the latitude radius of the **target** metric
\[
 g=A(t)^2dt^2+R(t)^2dq^2,\qquad q\pmod {2\pi}.
\]
Fix the material clock \(t\), a positive lapse \(A\), and the whole function \(\rho(t,q)>0\). Work on a closed band away from the poles and suppose
\[
 d=1-\rho_t^2/A^2-\rho_q^2/R^2>0 .
\]
This is positivity of the actual spherical metric \(\gamma=\rho^{-2}(g-d\rho^2)\), rather than positivity of the support of a different approximate world. Put
\[
 \mu(t,q)=\sqrt{\det\gamma}=AR\sqrt d/\rho^2.
\]
Let \(J(t)\) be the integral of geodesic curvature of the latitude in \(\gamma\), using the unit normal in the tangent plane pointing toward decreasing \(t\). An exact formula is
\[
 J(t)=\int_0^{2\pi}
 \frac{R'+R\rho_t\{\rho_{qq}/(R^2-\rho_q^2)-1/\rho\}}
      {A\sqrt d}\,dq.                                      \tag{20}
\]
For verification write the three components of \(\gamma\) as
\[
 e=(A^2-\rho_t^2)/\rho^2,\quad
 f=-\rho_t\rho_q/\rho^2,\quad
 k=(R^2-\rho_q^2)/\rho^2.
\]
The latitude curvature density is
\((k_t/2-f_q+f k_q/(2k))/\sqrt{ek-f^2}\).
Substitution cancels both \(\rho_{tq}\) terms; the remaining numerator is
\[
 \frac R{\rho^2}
 \left[R'+R\rho_t\left(\frac{\rho_{qq}}{R^2-\rho_q^2}
                         -\frac1\rho\right)\right],
\]
which proves (20). In particular no \(R''\), \(\rho_{tt}\), or derivative of a sampled second form occurs in this integral.

Gauss–Bonnet on a thin annulus, with its two opposite boundary normals, gives
\[
 J'(t)=-\int_0^{2\pi}K_\gamma(t,q)\mu(t,q)\,dq.              \tag{21}
\]
Choose \(S(a)=-J(a)\) at the initial port and set \(S'=\int\mu\,dq\). At a genuine mirror waist \(J=0\), so \(S\) is the spherical area accumulated from that waist. Equations (20)–(21) imply
\[
 (J+S)'=\int(1-K_\gamma)\mu\,dq
       =\int \frac{E}{d^2}\mu\,dq.                        \tag{22}
\]
Thus \(J+S=0\) enforces the exact **spherical-area-weighted** mean of \(K_\gamma-1\), or equivalently the displayed weighted mean of \(E\). It is not the unweighted mean of \(E\).

Since \(d\) is independent of \(R'\), define functions of \(t,R\) alone:
\[
 \begin{aligned}
 \mathcal A(t,R)&=\int\frac{dq}{A\sqrt d}>0,\\
 \mathcal B(t,R)&=\int
   \frac{R\rho_t}{A\sqrt d}
     \left(\frac{\rho_{qq}}{R^2-\rho_q^2}-\frac1\rho\right)dq,\\
 \mathcal V(t,R)&=\int\frac{AR\sqrt d}{\rho^2}\,dq .
 \end{aligned}
\]
The exact mean equation is the explicit first-order system
\[
 \boxed{\quad R'=\frac{-S-\mathcal B(t,R)}{\mathcal A(t,R)},
       \qquad S'=\mathcal V(t,R).\quad}                    \tag{23}
\]
For smooth input on a compact band with \(A,R,\rho,d\) bounded away from zero, its right side is locally Lipschitz in \(R,S\). There is no division by a possible zero of a mixed Gauss-type coefficient. Classical local existence and uniqueness apply until the band, radius, or positivity condition is left. Equation (23) alone gives no bound on the remaining angular part of the scalar equation.

There are two genuine terminal conditions. Suppose the final port borders a regular polar cap on which \(\gamma\) is already the pullback of the round metric by its actual direction map. Let \(A_{\gamma,\mathrm{cap}}\) be that cap's actual spherical area, with the disk and orientation fixed. Gauss–Bonnet on the cap gives
\[
 J_{\mathrm{cap}}=A_{\gamma,\mathrm{cap}}-2\pi .
\]
Consequently impose
\[
 R(b)=R_{\mathrm{cap}}(b),\qquad
 S(b)=2\pi-A_{\gamma,\mathrm{cap}}.                        \tag{24}
\]
If \(A,\rho\) at the port are the cap data, (20) and \(\mathcal A>0\) then force \(R'(b)=R'_{\mathrm{cap}}(b)\). If \(A,\rho\) agree with the cap on an open collar, uniqueness of (23) restores the complete \(R\) germ there. With only finitely many matching input jets one must check the corresponding finite transmission jets; an endpoint-flat polynomial control is not automatically an unchanged open collar.

For a cap whose direction contour avoids the south pole of the direction sphere, its area is obtained from
\[
 \oint\frac{X\,dY-Y\,dX}
 {\rho(\rho+Z)}
\]
in coordinates centered at \(o\), with the correct disk, orientation and \(4\pi\) branch. The solid-angle value and \(-J\) are independent cap checks, not interchangeable values for an imperfect cap. Two compact controls in \(A\), or in the chosen radius input, may be used to meet (24) only after their actual endpoint response has rank two and positivity holds on the whole trial.

The geometric advantage of preserving \(\rho\) can also be stated exactly. Suppose the material sphere has three commuting, faithful reflection symmetries, each with a fixed curve, and both \(g\) and \(\rho\) are invariant. The centered uniformization in this result intertwines them with three distinct commuting round reflections. Their planes are mutually orthogonal, so their product acts by \(-I\). Hence the reconstructed radial graph is centrally symmetric about \(o\), even for an imperfect scalar trial, and
\[
 D=2\max\rho,\qquad
 D_{\mathrm{new}}^2\le D_{\mathrm{old}}^2+8\|\delta w\|_\infty. \tag{25}
\]
The equality uses actual central symmetry; it is not an estimate of diameter from an arbitrary one-sided sample. Keeping \(w\) fixed while redesigning the radial metric therefore keeps this diameter exactly. It does not keep the induced metric, principal curvatures or reach fixed. Actual material displacements, the circular hard region, every angular Gauss row and the normal tube still have to be paid by the same final object and its entire motion.


## A true positive-curvature cap: Dirichlet inverse, its boundary form, and the missing return

Let a compact smooth disk already have an actual immersion \(F_*\) with the fixed metric \(g\), \(K_g>0\), positive support \(h_*\), and a constant ambient direction \(e\) such that
\[
 Z=(F_*-o)\cdot e>0
\]
on the whole closed disk. Work, for example, in \(C^{2,\alpha}\) with sufficiently regular fixed coefficients and boundary. The hypotheses refer to this actual cap, not to an arbitrary off-equation trial. Put \(B_*=\nabla^2w_*-g\), and let \(L\) be the scalar linearization already proved above. Since \(E(w_*)=0\), \(B_*\) is definite. Actual translation gives \(LZ=0\). The divergence identity gives, with \(a=h_*^{-3}\operatorname{cof}_g B_*\),
\[
 h_*^{-3}L(Z\psi)
   =Z^{-1}\operatorname{div}_g(Z^2a\nabla_g\psi).          \tag{26}
\]
This follows directly by expanding the right side and using \(LZ=0\). Choose \(\epsilon=\pm1\) so \(\epsilon a\) is positive definite. Compactness, strict definiteness and \(Z>0\) make \(Z^2\epsilon a\) uniformly elliptic. Its zero-Dirichlet energy is coercive by Poincare. Consequently a zero-Dirichlet solution of \(Lv=0\) vanishes, and the divergence Dirichlet problem gives an inverse for every forcing; elliptic regularity gives the corresponding Schauder inverse. There is no unverified finite-dimensional rank assumption in this assertion.

The quadratic identity
\[
 E(w_*+v)=Lv+\det_g\nabla^2v+K_g|dv|_g^2                 \tag{27}
\]
then gives a unique local \(C^{2,\alpha}\) scalar solution for every sufficiently small perturbation of the complete Dirichlet function, with \(g\) fixed. This is the usual implicit-function argument with the displayed invertible derivative. Smallness preserves \(w>0,d>0\) and the definite branch. The resulting \(K_\gamma=1\) metric on a disk has its spherical development after one frame is fixed; near an embedded reference cap the developed physical cap remains embedded. This is a local statement. It does not continue a large boundary homotopy through loss of positivity, ellipticity, embeddedness or a blow-up of the inverse.

There is also an exact boundary check for the linear Dirichlet-to-Neumann map. If \(Lv=0\), \(v=f\) on the boundary, and \(\nu\) is the outward \(g\)-unit conormal, then
\[
 \epsilon\int_{\partial M}
 f\left(a\nabla v\cdot\nu-\frac fZ\,a\nabla Z\cdot\nu\right)ds_g
 =\int_M Z^2\epsilon a\left|\nabla(v/Z)\right|^2dA_g
 \ge0.                                                   \tag{28}
\]
The right side uses the quadratic form of \(a\). Equality holds exactly for \(v=cZ\) on a connected disk. Polarization makes the boundary form symmetric. A genuine cap therefore supplies its whole Neumann function through a well-posed problem; those values cannot be independently chosen to match an imperfect shoulder.

For a rotational actual reference, write
\[
 g=A(t)^2dt^2+R(t)^2dq^2,\quad
 F_*=(R\cos q,R\sin q,z),\quad
 p=R_t/A,\quad c=\sqrt{1-p^2},\quad z_t=Ac.
\]
Assume \(c>0\) off the regular pole, \(z>0\), and
\(\sigma=Rc-zp>0\). Then \(Z=z\), \(h_*=\sigma\), and the outward convention of this result gives principal curvatures
\(-KR/c,-c/R\). With \(v=z\psi\), the full nonlinear equation (27) becomes
\[
 (P\psi_t)_t+Q\psi_{qq}
 =\frac{ARz}{\sigma^3}
       \left(\det_g\nabla^2v+K|dv|_g^2\right),\qquad
 P=\frac{z^2c}{A\sigma^2},\quad
 Q=\frac{z^2AK}{c\sigma^2}.                               \tag{29}
\]
Both coefficients are positive. A Fourier mode \(k\) has the exact radial operator \((P\psi_k')'-k^2Q\psi_k\). Smooth polar regularity is imposed on the whole disk, rather than by dropping a last ring: nonzero modes have their regular \(u^{|k|}\) branch in polar distance \(u\), while the zero mode is even. This supplies a full radial Green problem for the actual fixed metric. Numerical iteration still has to prove convergence of the nonlinear source and return the true Neumann data.

Finally suppose a true cap and a true shoulder solve \(E=0\) for the same smooth metric and have matching \(w\) and normal derivative along their common material boundary. Their tangential and mixed Hessian entries then agree. The Gauss equation
\[
 B_{\nu\nu}B_{\tau\tau}-B_{\nu\tau}^2=K h^2
\]
uniquely determines the remaining normal Hessian entry since the definite cap has \(B_{\tau\tau}\ne0\). Thus the complete two-jet of \(w\), and the one-jet of \(\gamma\), match. Align one spherical position and orthonormal frame at one boundary point. The common boundary frame ODE then aligns the whole boundary and its derivatives; its connection gives matching second derivatives. The physical developments \(F=o+\sqrt{2w}\,\omega\) therefore weld in \(C^2\). This alignment uses one rigid orthogonal choice, not unrelated fits at each angle. Global development, both caps, the complete angular equation, material displacement and the normal tube remain responsibilities of the final whole-sphere construction.
