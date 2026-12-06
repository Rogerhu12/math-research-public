# The raw polar interface on the complete positive caps at the physical lock

Fix the unique physical constant of [R516](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md), its two zero projections and the complete frozen border of [R517](R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md). The underlying state has SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. The estimates below hold for the larger real rectangle $|c|\le8.959391\,10^{-11}$, $|\nu|\le8\,10^{-10}$. The scalar is $v_b+c$, the southern positive log-metric displacement is $\nu d$ and the genuine small polar cap at each end takes exactly the current full Dirichlet trace. In the frozen-profile convention $\kappa$ does not enter its scalar derivative. Use the inherited threefold angular modes, including the constant, the old material angle and measure $d\theta/(2\pi)$. Signs on each interface use its own outward normal.

Write $\mathcal E$ for the natural symmetric whole positive-cap form. It consists of the actual self-adjoint annular form of R517 and the true regular small cap. The alternative raw realization uses the same inner cap normal-derivative graph and the actual annular coefficients to convert that graph to a conormal at the old cut. Denote its turn response by $\Lambda_{\rm raw}$ and the natural one by $\Lambda$. Let $P$ be any admissible extension of turn data that vanishes at the old cut, such as the finite-collar extension in [R508](R508-the-full-middle-scattering-on-critical-traces-and-both-polar-reflection-errors.md). Set $\Lambda_P=P^*\mathcal E P$ using the coefficients at this same point. For arbitrary complex turn data $h,k$ in the form trace domain,
$$
 |\langle(\Lambda_{\rm raw}-\Lambda)h,k\rangle|
 \le e\,\langle(\Lambda_P-\Lambda)h,h\rangle^{1/2}
                \langle(\Lambda_P-\Lambda)k,k\rangle^{1/2}.
 \tag{1}
$$
The constants are $e<.050162$ south and $e<.037017$ north. Equation (1) controls both input and output of the generally nonsymmetric difference, after allowing the whole polar interior and every intervening angular order to respond. The original raw scalar and metric border forcing columns are independent of this homogeneous scalar response estimate.

## Two traces in the natural zero-turn energy

On smooth fields vanishing at the turn, set $\|z\|_0^2=\mathcal E(z,z)$. Denote the old cut trace by $g$. The positive function $f$ from [R495](R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md) is one at that cut, exceeds $.402$ south and $.232$ north, and equals $(1-1.2s^2)/(1-1.2s_c^2)\ge1$ on the true inner cap. The [positive-parameter transfer](../notes/2026-12-06-e68bc6c3-amplitude-positive-cap-parameter-transfer.md) proves that the same radial supersolutions, including the signed interface flux inequality, work throughout a rectangle containing the one above. Put $y=z/f$. Integration by parts on the two pieces gives $\mathcal E(z,z)\ge\int f^2 A\nabla y\cdot\overline{\nabla y}$ with $A$ the actual positive principal tensor. The omitted interior and interface measures are nonnegative, and the turn boundary term vanishes. This is a norm by connectedness and the turn condition. Its completion is the natural zero-turn space. Smooth approximation or restriction to positive subintervals approaching the turn gives the estimates below on this completion.

On the small cap, in conformal coordinates, $A\succeq .13 I$. Indeed it is the cofactor of the shape operator divided by the square of the centered support. Across the allowed chart the latter has absolute value $<2.123$ and the principal curvatures exceed $.9803 H_0$ with $H_0>.6343$ on either cap. The [full cap energy](../notes/2026-12-06-e68bc6c3-R487-low-schur-final-cap-energy.md) and the preceding parameter transfer supply these bounds. The minimum flat Dirichlet energy for the trace $g$ on the half-cylinder is $\langle g,|D_\theta|g\rangle$, with zero cost for a constant. The first nonconstant frequency is three. Hence
$$
 \|g^\circ\|_{H^{1/2}}^2\le V\,\|z\|_0^2,\qquad V=\sqrt {10}/(3\cdot.13)<8.108405. \tag{2}
$$

For the complete $L^2$ trace put $C=B_{\theta\theta}$, $M=B_{s\theta}$, $X=B_{ss}$, $F=XC-M^2-KW$, and $D=-C/W^{3/2}=Q/(wW)$. Integrate in conformal time $t$ from cut to turn, with orientation $\sigma=\pm1$ relative to the original $\tau$. Transport $\theta$ by the drift $-\sigma M/C$, with initial angular Jacobian $J=1$. The positive-region square in the form bounds $\int f^2 DJ\,|\partial_t y|^2\,dt\,d\theta_0/(2\pi)$ on the whole interval. From [R498, equation (3)](R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md), the exact off-equation identity along each of these characteristics is
$$
 QJ=Q_{\rm cut}\exp\int_0^t H,\qquad H=u_o X/C+F p_o/(CW),\quad
 u_o=\sigma u,\quad p_o=\sigma v_\tau.
$$
Cauchy–Schwarz from the zero turn endpoint on each ray, then integration over its starting angle, gives
$$
 \|g\|_2^2\le U\,\|z\|_0^2,\qquad U\le\sup_{\theta_0}\int_0^L (DJ f^2)^{-1}\,dt. \tag{3}
$$
Here and below a numerical upper bound on the right is used for $U$.

The final ring of [R496](R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md), with the exact metric formulas in [R514](../notes/2026-12-07-e68bc6c3-R487-locked-physical-bulk-transfer.md), gives $w<1.723$, $.6315<W<4.426$, $-C>.388$, $|M|<1.142$, $|p_o|/w<1.512$. For reproducibility, if $q=\nu d,\ e=\nu d'/w,\ h=\nu d''/w^2$, then $|q|<.313|\nu|,\ |e|<1.108|\nu|,\ |h|<10.45|\nu|$ on its support. Substitution in the full signed R514 determinant identity gives $|F|<7.887\,10^{-8}$. The remaining $F$ terms in bounding $-\int H$ are smaller than $.000007837$ on every initial subinterval, using $L<5.75$, $|u_o|\le1.001$ and the above full-angle bounds. Where $u_o\ge0$, the identity $X/C=(M^2+KW+F)/C^2$ and $K\ge0$ suffice. This covers the entire south side, as $u_o$ decreases to the positive southern turn value. In the north $u_o$ decreases to a value greater than $-.38956$. On the portion with $u_o<0$, $w\ge w_{\rm turn}>1.54$. The last strict bound follows from $w>1.19166555,\ u>.33434490$ at $\tau=5.44979216741113$ and $u'=-k>0$ inside the negative band, up to $\tau_{\rm turn}>6.23092033$. The positive-only control vanishes there. See the [physical radius](../notes/2026-12-06-e68bc6c3-R487-low-schur-physical-radius-receipt.json) and [turn brackets](../notes/2026-12-06-e68bc6c3-R487-final-negative-action-receipt.json). On this northern portion
$$
 \int(-u_o)\,dt\le\log(1.723/1.54),\qquad
 \int(-u_o)K\,dt\le .38956^2/(2\cdot1.54^2)
$$
because $u_o'=-w^2K$. Thus the northern loss in the exponent is below $1.913374$, using $|M/C|^2$ times the first bound and $W/C^2$ times the second. Neither argument uses cancellation between distinct rays.

## The actual nonsymmetric error at the old cut

In each outward clock write $p$ for the normal-time scalar derivative and $J_c$ for the derivative of the full genuine cap graph $p_c(v)$. The two traces of $v$ and all their angular derivatives agree. The [full conormal formula](../notes/2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.md) gives the raw-minus-natural cut operator up to a common sign as
$$
 T g=m\Lambda_c g+n\partial_\theta g,\qquad m=D_b/D_c-1 .
$$
Here $\Lambda_c$ is the **small** natural-cap conormal, and $b,c$ distinguish the outer bridge and the genuine cap. The multiplier $n$ equals $W_b^{-3/2}[-\delta B_{s\theta}+(B_{s\theta,c}/B_{\theta\theta,c})\delta B_{\theta\theta}]$ up to that same orientation convention. With the analytic coefficient norm $\mathcal A=\ell^1(1.01^{|j|})$, the two general differences $\|\delta p/w^2\|_{\mathcal A}$ and $\|\partial_\theta\delta p/w^2\|_{\mathcal A}$ at the base come from the [actual full flux receipt](../notes/2026-12-06-e68bc6c3-R487-true-green-and-cap-interface-receipt.json). For the shifted mean their increases are bounded by the [true constant cap derivative](../notes/2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md) times $|c|/w^2$. The metric perturbation vanishes near the cuts. In the polar chart $W_c=d_0^2(1+D_0)^2$ and $Q_c=\rho(1+a)$. With $|d_0|>2.1031$ the complete chart amplitude bounds are $A_0<.00120,.000142$ in the south and north, $|D_0|\le .000343201 A_0$, $\|a\|\le1.013 A_0$, $\|B\|\le1.0315A_0$. Also $\|p_c/w\|_{\mathcal A}<.08$ at either cut: use $p_c/w=d_0 h$, $|h_0|\le(w/|d_0|+\rho(1+1.013A_0))/.9997$, and the complete $h^\circ$ bound from the cap energy proof. The tiny change of $d_0$ is $<|c|/(.99919\cdot 2.09)$. The calculator carries the analytic ratio bounds for $W$ and $C$ individually. In particular the **bridge** $Q_{\rm cut}$ in (3) exceeds $.01825617$ and $.00617289$, respectively, since $Q_b/Q_c=(C_b/C_c)/\sqrt{W_b/W_c}$.

Multiplication on $H^{\pm1/2}$ costs at most eight times the analytic coefficient norm, as in the full conormal formula. The true small-cap operator norm is at most $1.024a_*$, with $a_*<.2257,.1436$, respectively. On the constant direction the derivative term vanishes identically and $\Lambda_c1=D_cJ_c1$ up to sign. Here it is enough to multiply the coefficient norms on $L^2$, without the factor of eight. The [constant-column prices](../notes/2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md) for $J_c1$ include its entire angular part. Directed substitution gives the following uniform prices. All $H^s$ norms use the physical Bessel weights $\langle3j\rangle^s$.

| Old cut | $\|m\|_{\mathcal A}$ | $\|n\|_{\mathcal A}$ | $\|T\|_{H^{1/2}\to H^{-1/2}}$ | $\|T1\|_{L^2}$ | $U$ in (3) |
| --- | ---: | ---: | ---: | ---: | ---: |
| South | $<.000032871$ | $<.000011443$ | $<.000152547$ | $<1.184\,10^{-9}$ | $<12076.50$ |
| North | $<.000005398$ | $<.000000858$ | $<.000013249$ | $<2.218\,10^{-11}$ | $<894267.31$ |

The differing input and testing estimates are essential. For two arbitrary zero-turn fields let $g_1,g_2$ be their cut traces. Split the first trace into its constant and mean-free parts. Equations (2)–(3) bound $|\langle T g_1,g_2\rangle|$ by $\delta\|z_1\|_0\|z_2\|_0$, with
$$
 \delta\le (\|T\|\sqrt V+\|T1\|_2\sqrt U)\sqrt{U+V}
 < \begin{cases}.047766&\text{south},\\ .035696&\text{north}.\end{cases}
$$
The last values use the unrounded tabulated numbers. No symmetry of $T$ or smallness of its adjoint on a constant was used.

## Passing to the turning circle

For data $h$, let $Y_h$ be the natural harmonic extension. Then $\|Y_h-Ph\|_0^2=\langle(\Lambda_P-\Lambda)h,h\rangle$ by the variational equation. Define $d(z_1,z_2)=\langle T g_1,g_2\rangle$ and use the natural-energy Riesz representation on the full zero-turn space. Its operator there has norm at most $\delta<1$. The raw extension $X_h=Y_h+u_h$ solves
$$
 (\mathcal E+d)(u_h,z)=-d(Y_h-Ph,z)
$$
for every zero-turn test $z$, since $Ph$ has zero trace at the old cut. The Neumann inverse on the complete space gives $\|u_h\|_0\le\delta\|Y_h-Ph\|_0/(1-\delta)$. Pair the difference of the raw and natural turn responses against $Y_k$. By natural weak harmonicity of $Y_k$, it equals $d(X_h-Ph,Y_k-Pk)$. This yields (1). The Riesz argument extends the bilinear estimate by density and retains the old-cut mean and all angular modes at every intermediate stage.

For any positive trace impedance $T_0$, suppose a same-point Poisson comparison gives $0\preceq T_0^{-1/2}(\Lambda_P-\Lambda)T_0^{-1/2}\preceq V_0^2$. Then the normalized raw-minus-natural difference factors as $V_0 K V_0$ with $\|K\|\le e$, by (1) and the Riesz theorem on the closure of the range of $V_0$. Thus a bound $V_{0,j}^2\le A j^{-4/3}$ on an actual spectral tail transfers the same two weights and adds at most $eA J^{-4/3}$ on the tail-to-tail form. This statement concerns the resolvent inside the complete *positive* cap. Conversion to a reflection and gluing to the negative region retain their boundary normalization, intervening spectral modes and their own inverse estimates. The numeric Poisson tail in R508 is for its stated base field. A bound used at the R516 lock must be established at that same point.

[Directed scalar and cut estimates](../notes/2026-12-07-e68bc6c3-R487-raw-to-natural-polar-response.mjs) · [Short receipt](../notes/2026-12-07-e68bc6c3-R487-raw-to-natural-polar-response-receipt.json)
