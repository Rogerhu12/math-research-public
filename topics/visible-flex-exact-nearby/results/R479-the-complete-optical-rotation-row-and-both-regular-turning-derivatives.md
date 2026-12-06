# R479. The complete optical rotation row and the two regular endpoint derivatives

**Proved.** Consider a smooth centered trial on a material cylinder with $W>0$. Suppose the residual-corrected self-adjoint operator of [R476](R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md) has exactly two simple turning circles and $B_{\theta\theta}$ does not vanish on the intervening closed cylinder. Assume the angular return has a smooth increasing conjugacy $h$ to an irrational rotation. The derivative of its rotation is a single real functional of the variations of **both entire** characteristic velocities. The squared derivatives of the two transported angular labels give its weights. Both endpoint derivatives of the normalized potential have regular formulas in the smooth root jets. These conclusions hold without angular truncation.

Let the material sector have length $L$, the two flows from the first root be $F_{\pm,t}$, and the return be $G=F_{-,b}^{-1}F_{+,b}$. With $hGh^{-1}(y)=y+\omega$, the exact differential of the angular displacement in radians is
$$
 D\omega={1\over L}\int_a^b\int_0^L
 \left[(\partial_\theta(h\circ F_{+,t}^{-1}))^2\delta c_+
       -(\partial_\theta(h\circ F_{-,t}^{-1}))^2\delta c_-\right]\,d\theta\,dt .
$$
The two roots may move while remaining simple with a common smooth germ across each root. The normalized rotation number has differential $D\omega/L$. In particular, holding $P,Q$ fixed in $c_\pm=-(P\pm\sqrt{-k})/Q$ gives a strictly positive coefficient of a variation of $k$ wherever $Q>0$. A physical variation of the whole sphere also varies $P$ and $Q$. The proof uses the two variational flow equations and unique ergodicity of the *base* rotation and therefore applies to perturbations passing through rational rotations. The derivation and signs are given in the [complete calculation](../notes/2026-12-06-e68bc6c3-threefold-two-turn-spectral-phase.md).

For the normalized PDE, use conformal material coordinates $(\tau,\theta)$, so the principal quadratic-form density is $\widetilde A$ and the zero-order density is $-w^2V$. Write $\phi$ and $\sigma$ for the half-sum and inward-oriented half-difference of the transported labels on a half-band. The two coordinates $\phi\pm\sigma$ are null. Setting $\xi=(3\sigma/2)^{2/3}$ consequently diagonalizes the principal density with diagonal entries proportional to $(1,-\xi)$. Its determinant is $K/W^2$. Its sign on the radial covector is $\operatorname{sgn}(B_{\theta\theta})$. Hence the positive multiplier in this density after the sign choice is exactly $a=\sqrt{-K}/(W\sqrt\xi)$. Substituting $a^{-1/2}Y$ gives
$$
Y_{\xi\xi}-\xi Y_{\phi\phi}+
\left(-{(\partial_\xi^2-\xi\partial_\phi^2)\sqrt a\over\sqrt a}
      -{\operatorname{sgn}(B_{\theta\theta})w^2V\over|\partial(\xi,\phi)/\partial(\tau,\theta)|\,a}\right)Y .
$$
Here $V=2K/W^{3/2}+3F/W^{5/2}$, including the residual of the centered trial.

To see the endpoint regularity, orient $s\ge0$ into the band at either root and write the two velocities as $c\mp\sqrt s\,d$, $d>0$. Starting from $\phi(0)=h_e,\sigma(0)=0$, put $\psi=\sigma/s^{3/2}$. The transport equations give
$$
\phi_1=-c_0h_e',\quad\psi_0=2d_0h_e'/3,\quad
\psi_1=2(d_0\phi_1'+d_1h_e'-c_0\psi_0')/5 .
$$
The coefficients are ordinary Taylor coefficients in $s$. Smoothness to each required order follows by extending the characteristics in $z=\sqrt s$. Their equations have smooth coefficients in $z$ and exchange branches under $z\mapsto-z$. The sum is even, the difference is odd and vanishes to order three. Thus $\phi$ and $\psi$ are smooth functions of $s$ up to the root. Since $\xi=s(3\psi/2)^{2/3}$, with $\ell=\log\sqrt a$, one obtains
$$
\ell=\tfrac14\log(-k/s)-\tfrac12\log w-\tfrac12\log W-\tfrac16\log(3\psi/2),
\qquad
\partial_\xi\ell(0,\phi)
={\ell_s+c_0\ell_\theta\over(d_0h_e')^{2/3}} .
$$
Subtracting this value before the radial integration by parts makes the averaged second-derivative integral integrable at both roots. This addresses the actual root contributions to the first phase calculation. It does not prove an effective bound on the complete Fourier integral remainder.

## Two polar replacements behind positive collars

For a fixed smooth strictly elliptic annulus, let $D_I,D_O$ be its self-response blocks and $P_{IO},P_{OI}$ its two cross-boundary Dirichlet-to-Neumann blocks. Suppose two polar fillings, in common trace coordinates, have inner response differentials $N_0,N_\rho$, with $\|N_\rho-N_0\|_{H^s\to H^{s-1}}\le e_\rho$. Suppose also that $D_I+N_0$ has a bounded inverse $H^{s-1}\to H^s$ after removing the chosen rigid gauge. For $e_\rho\|(D_I+N_0)^{-1}\|<1$, Schur elimination gives the difference of the two outer responses, up to the common orientation convention, as
$$
 P_{OI}(D_I+N_\rho)^{-1}(N_\rho-N_0)(D_I+N_0)^{-1}P_{IO}.
$$
The two cross-boundary blocks between disjoint boundary circles are smoothing. This follows from the elliptic Dirichlet solution with zero trace on the separated observation boundary and local boundary regularity there, followed by its conormal derivative. Thus for any fixed finite orders $r,t$, the difference has $H^r\to H^t$ norm at most $C_{r,t}e_\rho$. For two disjoint positive collars the estimate applies at each end. The threefold version of the energy estimate of [R439](R439-uniform-macroscopic-dirichlet-and-curvature-data-on-the-gripped-fourfold-disk.md), with first frequency three, permits any $2<\gamma<3$ in the shrinking-hole response. With the [R473 reference](R473-a-threefold-gripped-polar-disk-with-all-angular-matching-rows.md), the normalized inner error is $O(\rho^{\gamma-2})$ and the fixed separated collar gains $\rho^2$, giving $e_\rho=O(\rho^\gamma)$ in the physical height chart. The elliptic annulus in the Schur comparison must have the same coefficients in the two calculations. One can keep the middle trial fixed and impose the two actual polar responses at its boundaries. An inverse for that middle problem and a nonlinear closure are additional requirements.

The [floating observer](../notes/2026-12-06-e68bc6c3-threefold-two-turn-spectral-phase-observer.py) and its [input extractor](../notes/2026-12-06-e68bc6c3-threefold-two-turn-spectral-phase-extract.mjs) evaluate the first phase on the nine-mode threefold sphere trial. The documentation records the finite data, root cutoff refinements, and the distinction between the sampled frame and a single-valued centered scalar. The output is not an all-mode inverse or an exact closed sphere.
