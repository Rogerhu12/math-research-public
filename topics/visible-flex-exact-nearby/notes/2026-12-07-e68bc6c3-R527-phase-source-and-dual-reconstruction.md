# The physical rotation source at both turning circles and the dual Wronskian field

This note supplies the northern local $L^2$ property in [R527](../results/R527-radial-controls-separate-the-physical-phase-and-the-last-regular-axial-obstruction.md) for the dual reconstruction with the two exterior halfweights used in R518. It also gives a continuation test that uses distributional transmission across both actual turns.

## The scalar phase is a volume source

Let $\Omega=w\sqrt WQ=w^2-v_{\theta\theta}-uv_\tau$, $p=v_\tau$, $a=v_\theta$. On each leg put $m_\pm=\pm\sqrt{-k}$ and $c_\pm=(-P+m_\pm)/Q$. Denote by $h_\pm(\tau,\theta)$ the actual conjugate angle transported along that leg, so $(h_\pm)_\tau+c_\pm(h_\pm)_\theta=0$. Pick lifts having common orientation. At either turn the two transported angles differ by a constant. This holds at the starting turn by the conjugacy of the entire return and at the intermediate turn by continuation of the same transported coordinate. Consequently all their positive-order angular derivatives coincide at each end. Work in the material angular period $\ell=2\pi/3$ with the conjugate coordinate normalized to the same period.

In the true conjugate the derivative of the rotation number (in turns) equals $\ell^{-2}$ times the integral in material time and angle of
\[
    (h_{+,\theta})^2\dot c_+-(h_{-,\theta})^2\dot c_- .
\]
For example, in an initial angle $x$ the scalar rotation differential pairs $\dot R(x)$ with $h'(R(x))h'(x)\,dx$. The variation of an individual transported foot is the integral of $\dot c/J$ times the final Jacobian. Use $h'(R)R'=h'$ and change $x$ to the current angle. This gives the square $(h'(x)/J)^2$; the negative leg has the reverse time orientation. The formula concerns the actual lock; its justification of the first derivative uses invariant probabilities as in R527, without differentiating an unknown family of conjugacies.

For a scalar variation $z$ at fixed material metric, differentiating the exact algebraic speed formula gives
\[
 \Omega\dot c_\pm=z_{\tau\theta}+c_\pm z_{\theta\theta}
 +\left(uc_\pm-\frac{m_\pm p}{w\sqrt W}\right)z_\tau
 +\left(-u-\frac{m_\pm a}{w\sqrt W}\right)z_\theta
 +\frac{wm_\pm}{\sqrt W}z .
\]
Put $E_\pm=(h_{\pm,\theta})^2/\Omega$ and define
\[
 \begin{split}
 B_\pm&=E_\pm(uc_\pm-m_\pm p/(w\sqrt W))-\partial_\theta E_\pm,\\
 C_\pm&=E_\pm wm_\pm/\sqrt W
        -\partial_\theta[E_\pm(-u-m_\pm a/(w\sqrt W))]
        +\partial_\theta^2(E_\pm c_\pm).
 \end{split}
\]
Angular integration by parts followed by one time integration gives the physical strong source
\[
       \dot\rho[z]=\ell^{-2}\iint f_\rho\,z\,d\tau\,d\theta,\qquad
       f_\rho=C_+-C_--\partial_\tau(B_+-B_-).
\]
The endpoint terms are zero: $m_\pm=0$, $c_+=c_-$ and the angular jets of $h_\pm$ coincide there. The material polynomial knots supply no interior endpoint terms because $B_\pm$ are continuous. For inward material distance $t$ from either turn, the angular derivatives required here are bounded, and $|\partial_\tau m_\pm|\le Ct^{-1/2}$. The transport equation for $h_\pm$ gives the time derivatives of its angular jets from $c_\pm$ and angular derivatives alone. The underlying actual physical coefficients are piecewise regular in time with their first derivatives bounded locally at these turns. It follows that $|f_\rho|\le Ct^{-1/2}$ uniformly in angle. On the compact middle region $f_\rho$ is bounded. The formula extends by duality against test functions supported inside the full ring. In particular it has no Dirac mass at either turning circle.

## Inhomogeneous optical dual reconstruction

In the genuine optical coordinates of [R518](../results/R518-the-complete-negative-band-return-at-angular-order-minus-one.md), write $s_e$ for distance in optical time to the relevant face and $Y=e^P z$ for the Liouville field. The two distinct real foot labels agree to leading angular order at the turn. Their ratio of Jacobians stays positive; the characteristic speed gap is a positive angular factor times $\sqrt t$. The endpoint coordinate construction gives uniformly
\[
       s_e\asymp t^{3/2},\quad
       |\det\partial(s,x)/\partial(\tau,\theta)|\asymp\sqrt t,\quad
       e^{P}\asymp t^{1/4}.
\]
For the last assertion, in the physical optical momentum convention $e^P=\sqrt h$ with $h=\sqrt{-k}/(wW)$; any fixed smooth positive angular rescaling at the face leaves the comparison unchanged. Thus the adjoint forcing $f_\rho\,e^{-P}\,d\tau\,d\theta/(ds\,dx)$ has absolute value at most $Cs_e^{-5/6}$, giving a member of $L^1_s L^2_x$. No uniform second time derivative of the angular label is required.

Let $D=1+|D_x|$. On two-component Frobenius data with each coefficient in $H^{-1/2}_x$, the R518 diagonal solution operator $E(s)$ maps into $L^2_x$ uniformly in $s$, since $\sup_{s,n}(1+|n|)^{1/2}|E_n(s)|<\infty$. This includes boundary data $D^{1/2}a$ with $a\in\ell^2$ arising from the dual halfweighted Wronskian row. Bounded diagonal reference connections preserve this negative half-order space. A perturbation of a boundary line bounded $H^{-1/2}\to H^{1/2}$ preserves it as well. This latter requirement concerns the matched trace in the same Wronskian coordinates. On the same spaces the near-identity bounded outer row changes in R518 preserve $H^{-1/2}$: the negative-order sandwiches map $H^{-1/2}$ into $H^{1/2}$, and angular translations preserve both.

With $U\in L^1_s C_x$ the true interior Green equation from either endpoint can be solved in $L^\infty_sL^2_x$. Its free term is the homogeneous wave just discussed plus the convolution with the scalar phase forcing. The reference scalar Green kernel is bounded on $L^2_x$ uniformly in both times and all modes, including zero, by the [R523 whole-interval comparison](../results/R523-finite-reference-waves-and-the-first-interaction-on-the-locked-negative-band.md). The $k$-fold perturbation in this Volterra equation costs at most $(C\|U\|_{L^1_sL^\infty_x})^k/k!$. This argument gives the same bound in the backward direction. It therefore applies to an adjoint reconstructed from an $\ell^2$ output and any scalar multiplier for the phase row: transposition propagates the endpoint coefficients backward and inserts exactly the physical volume source above. This identification follows first for smooth distributed sources compactly supported in the open band by Green's formula, then distributionally by testing such sources. If a system is specified by this Frobenius reconstruction, an additional surface-supported distribution is not part of its reconstruction.

The resulting physical field is locally square integrable up to either turn. One must change both variables in the spacetime integral, since fixed material time can correspond to angle-dependent optical time. In fact
\[
  |z|^2\,d\tau\,d\theta
      \le C |Y(s,x)|^2 s_e^{-2/3}\,ds\,dx,\qquad
             \int_0^\epsilon s_e^{-2/3}ds=3\epsilon^{1/3}.
\]
In particular the phase-forced dual field in this realization meets R527's $o(\sqrt\delta)$ shell-pairing hypothesis.

## Continuation across the two actual roots

There is a second way to handle homogeneous adjoints that do not a priori have the critical energy traces. Suppose that after the scalar phase multiplier is eliminated the adjoint satisfies the distributional equation across each turning circle, including transmission of both field and conormal. Each actual zero of $k$ is interior to an analytic germ of the true metric. It is also strictly interior to a single polynomial panel of the locked 7232-node scalar. The zero-based south panel is 741 with endpoints $4.6712257480924935$ and $4.672524531009503$, and the north panel is 3688 with endpoints $6.230868333547710$ and $6.230928312101508$. These inequalities follow directly from the [directed root enclosure](2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json) and the physical time array (clock SHA256 86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8). The normalized positive-support radial control in the physical lock vanishes on both such neighborhoods. The angular warp is analytic with positive Jacobian, $\chi=1$ and $W>0$. Consequently all coefficients of the R517 homogeneous differential operator are real analytic there. The coefficient of the second material time derivative is a nonzero positive factor times $C=B_{\theta\theta}<0$. Both constant-material-time turning circles are noncharacteristic as Cauchy surfaces, even though the symbol changes type.

Holmgren–John uniqueness therefore extends vanishing of a distribution from one open side to a full neighborhood of either circle. Apply this at every point of the compact circle. Between the two turns, strict hyperbolicity on compact substrips gives uniqueness from zero Cauchy data. The coefficients are sufficiently regular in time for the energy identity and smooth in angle on the fixed material panels. For locally square integrable weak solutions one may equivalently test against the backwards smooth-in-angle solution with a compactly supported interior source, matching the test and its conormal through the finitely many material panels. On either positive side interior elliptic regularity and unique continuation apply. Thus the zero-data step of R526 also holds in this distributional transmission realization; after continuation across the northern turn, vanishing extends to the northern cap by the homogeneous regular cap Dirichlet condition. This argument needs the equation across the turns; a distributional source added on a turning latitude changes the Cauchy problem. [L. Hörmander, *Remarks on Holmgren’s uniqueness theorem*, Annales de l’institut Fourier 43 (1993), 1223–1251](https://www.numdam.org/item/AIF_1993__43_5_1223_0/)

The conclusions concern dual regularity and uniqueness. They still require the full change to the actual cap Wronskian coordinates, a closed Fredholm realization for the nonlinear scheme and a right-inverse price sufficient for its physical residual.
