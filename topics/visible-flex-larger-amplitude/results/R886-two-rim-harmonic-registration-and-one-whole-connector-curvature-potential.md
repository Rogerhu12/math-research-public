# R886. Two-rim harmonic registration of a complete physical connector, with one curvature potential remaining

A unit-speed meridian on the initial surface need not keep following the meridian with the same label on a different physical image. Both rims and the open held core can nevertheless remain exactly fixed as material sets and as actual specified jets. On each complete R873 connector there is a canonical way to use the two-dimensional material freedom. Its exact return data consist of two physical boundary flux profiles and one relative angle. When those data close, two whole-width metric conditions are solved; the remaining conformal factor is the solution of an ordinary Dirichlet Poisson problem on one flat cylinder. There is also an actual diffeomorphic, collar-fixed material deformation when the two profiles do not return. Its transition region has a measured metric cost.

## 1. A chart of one actual annulus

Let \(A=[0,1]\times\mathbb R/(2\pi\mathbb Z)\), with ordered, independently marked real boundary circles. Write \((x,\psi)\) for the original material labels and \(g=(DF)^TDF\) for the first form of an actual Cartesian immersion of this annulus. Assume uniformly positive metric eigenvalues and enough regularity for the harmonic maps and their inverses used below to be \(C^2\) up to the boundary; for example \(C^{1,\beta}\) metric coefficients, \(0<\beta<1\), on the smooth material cylinder suffice. Smooth data are an immediate instance. This stated coordinate regularity does not follow for every arbitrary merely \(C^2\) immersion without an additional modulus on its second derivatives. The metric is always that of the chosen spatial field.

Orient \(A\) by \(dx\wedge d\psi\). Solve for the harmonic measure \(h\) with \(h(0,\cdot)=0,\ h(1,\cdot)=1\). In coordinates put
\[
 B=\sqrt{\det g}\,g^{-1},\quad J=B\,\nabla h,\qquad
 d\beta=*_{g}dh=-J^\psi dx+J^x d\psi .
\]
Here \(\beta\) is initially a local primitive; the one-form is globally closed by the weak Dirichlet equation. The signed angular period \(P=\int_0^{2\pi}J^x(0,\psi)d\psi\) is positive, equal to the analogous integral at 1 and to the Dirichlet energy \(\int dh^T B\,dh\) (with coordinate area understood). Fix the additive constant by \(\beta(0,0)=0\); set
\[
 {\cal C}(p)=(h(p),\theta(p)),\qquad
 \theta=(2\pi/P)\,\beta\bmod2\pi,\quad \rho=P/(2\pi).
\]
This maps the **whole** annulus diffeomorphically onto the normalized cylinder. One proof exponentiates \((h+i\beta)/\rho\): it is a proper holomorphic map to the round annulus with boundary circles of degree one, hence of degree one everywhere and without branch points. Hopf's boundary lemma gives strict positive boundary angular derivative. This construction for a smooth compact Riemannian annulus, including the full boundary map, is given in F. Da Lio and A. Pigati, “Free boundary minimal surfaces: a nonlocal approach”, Appendix A, Theorem A.1, pp. 453–454, https://journals.sns.it/index.php/annaliscienze/article/download/685/671/903 . For the stated \(C^{1,\beta}\) coefficients the same argument uses local elliptic conformal coordinates and boundary Schauder regularity for \(h,\beta\). In particular \(dh\ne0\).

In coordinates \((y,\theta)={\cal C}(p)\) the complete metric is
\[
                   e^{2\omega(y,\theta)}(dy^2+\rho^2 d\theta^2),
       \qquad e^{2\omega}=|dh|_g^{-2}\circ{\cal C}^{-1}.           \tag{1}
\]
Both closed angular periods, rather than an arbitrary integration constant in a planar development, are built into this chart.

## 2. Exactly which boundary data are needed

Apply Section 1 separately to one actual \(F_0\) and one actual \(F_\alpha\), using the identical upper base label. Assume their metrics already agree on positive open material collars at each rim. This is the continuum situation for actual solutions of the common R873 Cauchy data when the specified collars exist. For a numerical representation its collar discrepancy has its own cost. No equality of material positions of the two phases on an entire lip is assumed.

Let \(b_i^\alpha(\psi)=J_\alpha^x(i,\psi)\) for \(i=0,1\), using the same increasing material \(\psi\) on both rims. The outward conormal has opposite sign on the two rims; the convention here takes the positive increasing-coordinate flux on each. Require
\[
 b_i^\alpha(\psi)=b_i^0(\psi)\quad(i=0,1,\ \text{all }\psi),
 \qquad \theta_\alpha(1,0)=\theta_0(1,0)\pmod{2\pi}.              \tag{2}
\]
These are physical functions and one physical relative angle. Equality of either complete flux profile implies \(P_\alpha=P_0\). When tracking a family from its initial phase one can use continuously lifted angle differences; a full turn is reported separately from the value modulo \(2\pi\) if the isotopy class is being tracked.

Then \({\cal C}_\alpha={\cal C}_0\) on both actual incident collars. Indeed \(h_\alpha-h_0\) solves the same elliptic equation on each shared collar. Its Dirichlet and conormal traces vanish on the actual end circle by (2). Its zero extension across the circle is a weak harmonic function for a local common extension of the metric coefficient; no boundary source remains. In local two-dimensional conformal coordinates harmonic unique continuation gives vanishing throughout the connected common collar. The conjugate forms there agree. Their constants agree on the upper collar by the prescribed base point, and on the lower one by the last part of (2). It follows that
\[
                     \Phi_\alpha={\cal C}_\alpha^{-1}\circ{\cal C}_0
\]
is the identity on two **open** collars, not merely on their rim traces. All its necessary material endpoint jets are therefore exactly the identity. Combine this map of each lip with the identity on the two original cores.

For the actual registered Cartesian field \(\widehat F_\alpha=F_\alpha\circ\Phi_\alpha\), (1)–(2) now yield on the entire connector
\[
      \widehat F_\alpha^*g_{\rm euc}
       = \exp\{2(\omega_\alpha-\omega_0)\circ{\cal C}_0\}
                    F_0^*g_{\rm euc}.                             \tag{3}
\]
Conversely an isometry between the two material metrics which fixes the rims pointwise and is orientation preserving must map \(h_\alpha\) to \(h_0\) by Dirichlet uniqueness, preserve the conjugate form, its period and its marked angle, and hence equal \({\cal C}_\alpha^{-1}{\cal C}_0\). Its boundary flux profiles and the relative angle agree, and its conformal factors agree. Thus (2) together with the one scalar equality in (3) is a full equivalence for this marked two-rim problem. Omitting the angular flux profiles would leave an unrestricted circle reidentification.

Even with unequal periods, the *uncorrected* canonical comparison on any region where it is actually used is completely quantitative. Its two true relative Gram eigenvalues are \(e^{2(\omega_\alpha-\omega_0)}\) and \(e^{2(\omega_\alpha-\omega_0)}(\rho_\alpha/\rho_0)^2\), evaluated at the same \((y,\theta)\). The discrepancy in the modulus cannot be removed by a rotation of \(\theta\).

## 3. The remaining scalar from the genuine curvature on the complete cylinder

When (2) holds put \({\cal L}=\partial_y^2+\rho_0^{-2}\partial_\theta^2\) on \([0,1]\times S^1\). The conformal curvature identity in (1) gives
\[
                   -{\cal L}\omega_\alpha
                       =(K_\alpha\circ{\cal C}_\alpha^{-1})\,e^{2\omega_\alpha}
                        =:q_\alpha .
\]
The same formula gives \(q_0\) from the **actual** initial field. This equation remains valid distributionally if the curvature is continuous and the second derivatives of \(\omega\) are interpreted weakly; smooth pullbacks give its classical form. On both rims the difference \(\omega_\alpha-\omega_0\) vanishes by the shared collar. Consequently
\[
                \omega_\alpha-\omega_0=(-{\cal L}_D)^{-1}(q_\alpha-q_0).
                                                                    \tag{4}
\]
The periodic Dirichlet Green inverse uses the signs across the elliptic and hyperbolic spatial regions alike. It introduces no division by an angular second fundamental coefficient. The barrier \(y(1-y)/2\) has \(-{\cal L}\)-value 1 and vanishes on both boundaries, so the maximum principle gives
\[
                \|\omega_\alpha-\omega_0\|_\infty
                         \le \tfrac18\|q_\alpha-q_0\|_\infty .
\]
The signed Green potential in (4) may be considerably smaller. A nonzero known boundary difference adds its maximum norm to the barrier bound when the same modulus is used. Under (2) the true full metric target \(10^{-6}\) follows, for example, from \(\|q_\alpha-q_0\|_\infty\le4\log(1+10^{-6})\), or directly from \(\|(-{\cal L}_D)^{-1}(q_\alpha-q_0)\|_\infty\le \frac12\log(1+10^{-6})\). These are sufficient conditional inequalities, not estimates of the current fit.

## 4. A material diffeomorphism that always fixes the two real rims

One can implement a genuine whole-surface registration before (2) has been solved. For a fixed target time \(\alpha\) use the auxiliary path of *material metrics*
\[
                 g_\eta=(1-\eta)g_0+\eta g_\alpha,\qquad 0\le\eta\le1 .
\]
It stays positive definite and does not require a derivative in physical time or a spatial immersion at intermediate \(\eta\). Write \({\cal C}_\eta=(h_\eta,\theta_\eta)\), with its marked lift. Pick a smooth cutoff \(\chi\) on \([0,1]\) which vanishes on both boundary neighborhoods and equals one on a specified middle interval. Form the Eulerian material vector field
\[
    V_\eta(p)=-\chi(h_\eta(p))\,[D{\cal C}_\eta(p)]^{-1}
                                    \partial_\eta{\cal C}_\eta(p),
    \qquad \partial_\eta \Phi_\eta=V_\eta(\Phi_\eta),\quad\Phi_0=\mathrm{id}.
                                                                    \tag{5}
\]
With smooth coefficients this is a smooth diffeomorphism of the complete compact annulus. For lower regularity, use (5) when the velocities have the \(C^2\) spatial control required for a \(C^2\) flow, or use a smooth periodic velocity approximation and evaluate the actual Cartesian pullback. The latter operation is valid for a \(C^2\) base immersion regardless of whether the finite harmonic approximation is an exact chart. A compact phase family continuous in the requisite spatial norms gives continuous dependence. At \(\alpha=0\) every \(g_\eta\) is \(g_0\), so the registration is the identity.

The trajectories of (5) from the region \(\chi(h_0)=1\) with \(h_0\) in the specified middle interval are exactly the canonical trajectories \({\cal C}_\eta^{-1}{\cal C}_0\): their harmonic level is constant and their velocity satisfies (5). Near either true rim the velocity is identically zero on a uniform material collar, by continuity on the compact family and the boundary values of \(h_\eta\). This leaves both real endpoint jets, the complete open held grip and the closed spatial images intact. On the transition regions the actual derivative \(D\Phi_\eta\), including the cutoff derivative, belongs in the measured metric. No simultaneous diagonalization formula there is asserted. If (2) happens to hold only at the endpoint of an auxiliary path, the full exact map of Section 2 is available; equality of the cutoff flow to that map over the whole annulus does not follow automatically.

For explicit numerical evaluation, \(\dot h_\eta\) has zero boundary data and satisfies
\[
 \int (\nabla z)^T B_\eta\nabla\dot h_\eta
       =-\int(\nabla z)^T\dot B_\eta\nabla h_\eta,\quad
 \dot B=\sqrt{\det g}\left[\tfrac12\operatorname{tr}(g^{-1}\dot g)g^{-1}
                                      -g^{-1}\dot g g^{-1}\right].
\]
Differentiating both real components of the flux, its period and its base-point-normalized primitive gives the actual \(\dot\theta_\eta\); the period derivative must stay in the quotient. A finite projected closed-form residual and the physical boundary fluxes can independently measure these approximations.

Finally the space derivatives of the registered field are exactly
\[
 \widehat F_i=F_a\Phi^a_i,\qquad
 \widehat F_{ij}=F_{ab}\Phi^a_i\Phi^b_j+F_a\Phi^a_{ij}.
\]
Its entire images, set reach and Euclidean shape quotient are those of the same physical field; the material labels and the comparison to \(F_0^*g_{\rm euc}\) have changed as explicitly prescribed. All original global successes or failures of embeddedness and reach of that actual field persist under a diffeomorphism. No current numerical candidate is certified by the annular chart alone: the two welding profiles, relative angle, scalar/Green potential, full transition-region Gram and actual whole-surface geometry remain to be paid together.
