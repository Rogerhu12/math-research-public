# The two Airy reflection signs and the material first phase

Consider the two physical cuts and the complete positive cap boundary operators of R508, with the joint negative-side angular half-density convention in the [Airy trace calculation](2026-12-07-e68bc6c3-R508-the-airy-trace-at-the-complete-polar-boundaries.md). Take the positive physical carrier $n=3j$ and denote the slower and faster angular characteristics, in increasing conformal time, by $c_s=c-z/Q$ and $c_f=c+z/Q$. Here $z=\sqrt{-k}$, $h=z/(wW)$ and $c=E/D$ with $D<0$. Let $G=F_f^{-1}F_s$ on the south material circle. The rotation convention is $H\circ G\circ H^{-1}(y)=y+2\pi\alpha/3$ for a smooth increasing conjugacy on the period-$2\pi/3$ circle. The principal two-reflection condition, written with the positive exponent $2\pi j\alpha$, lies in the **half-integer sector**. In this convention the signed material first-phase mean is
$$
 b=\frac{1}{3\pi}\operatorname{FP}\int_{\tau_S}^{\tau_N}\langle d_s\rangle\,d\tau .
$$
The mean here is the averaged first symbol after closing the two traveling branches. Trace-class errors have zero logarithmically averaged diagonal. A bound on the whole remainder in the conjugated coordinates and a quantitative lower bound on each coupled resonant block are separate requirements.

### Displacement transport with a single material carrier

Write $\mathcal L=\partial_a(\widetilde A^{ab}\partial_b)-w^2V$ and $\sigma_s=-1,\sigma_f=+1$. For a branch label $L_i$ solving $D_i L_i=(\partial_\tau+c_i\partial_\theta)L_i=0$ with positive angular derivative, the eikonal identity gives $\widetilde A\,dL_i=\sigma_i h\, (\partial_\theta L_i)(1,c_i)$. Since $L_{i,\theta}$ satisfies the continuity equation, the first displacement amplitude equals $a=h^{-1/2}$ on both branches. Substitution of $e^{inL_i}a(1+q_i/(in))$ into the equation yields, through order zero,
$$
 D_i q_i=-\frac{\sigma_i a\mathcal L a}{2L_{i,\theta}}.
$$
Consequently the derivative of the mean in the transported label equals $-\sigma_i\langle a\mathcal L a\rangle_\theta/2$. An integration by parts in the periodic angular coordinate gives
$$
 \langle a\mathcal L a\rangle
 =\partial_\tau\langle aD(\partial_\tau+c\partial_\theta)a\rangle
 -\left\langle D((\partial_\tau+c\partial_\theta)a)^2
       -\frac{h^2}{D}a_\theta^2+w^2Va^2\right\rangle .
$$
The slow derivative is therefore $\langle d_s\rangle+\tfrac12\partial_\tau\langle aD D_c a\rangle$, with $d_s$ given by the [regularized material coefficient](2026-12-06-e68bc6c3-R508-physical-central-finite-part.md); the fast derivative has the opposite sign. This derivation retains $3F/W^{5/2}$ in $V$. On any compact interior substrip the expansion is the displacement version of R488. Equivalently, solve the next smooth transport equation on each smooth panel for a term $(in)^{-2}$ and impose the flux transmission conditions at the common interfaces. The R488 face transformations implement this in the physical conservation variables and put the interior remainder in $H^{-1}\to H^1$.

### Taking the matching sections to a physical turning circle

Use the true curvature angle $y$ at the circle and the negative optical coordinates $(x,\phi)$ of R479. Put $S(x)=2x^{3/2}/3$. The local homogeneous displacements have phases $H_e(\phi\pm S)$ for the common endpoint label $H_e$ and radial density $A=h/\sqrt{x}$. The equality $A^{-1/2}x^{-1/4}=h^{-1/2}$ matches the two leading displacement amplitudes exactly. The condition of the whole cap in the scalar $Z=\sqrt A\,u$ is the decaying Airy condition up to the critical trace-class error proved in the Airy trace calculation.

Here is an estimate that allows the near-root potential to be retained as the section shrinks. On $0\le x\le\delta$ take the two real reference solutions $\sqrt{\pi}|n|^{1/6}\operatorname{Ai}(-|n|^{2/3}x)$ and the analogous $\operatorname{Bi}$ solution. Their Wronskian has absolute value $|n|$. For wave coefficients normalized by a further factor $|n|^{-1/2}$, the variation-of-parameters matrix has entries bounded by
$$
 C\,\frac{|V_{n-m}(x)|}
 {\sqrt{|n m|}\,(x+|n|^{-2/3})^{1/4}(x+|m|^{-2/3})^{1/4}},
 \qquad nm\ne0 .
$$
Here $V_{n-m}$ are the Fourier coefficients of the bounded optical potential, which includes the half-density conjugation. These bounds follow from the real-axis Airy and derivative bounds and the constant Wronskian. Including the finitely many low orders with inhomogeneous weights changes only the absolute constant on a bounded $x$ interval; the zero order uses $1,x$. Multiplying by the two half-order weights and applying the convolution bound leaves $C x^{-1/2}\sum_\ell |V_\ell(x)|$. Its integral is $O(\sqrt\delta)$. The propagator minus the pure Airy one on this piece therefore maps $H^{-1/2}$ to $H^{1/2}$ with norm $O(\sqrt\delta)$. For the Volterra iteration use the same bound on $H^{-1/2}$ and Gronwall; a fixed extra absolute Fourier moment of $V$ suffices for this weighted bound. The finite-dimensional mean-to-high entries are covered by smooth angular Fourier decay. Near each of the specified roots one may take the interval within one smooth radial trial element. All angular coefficient norms in this estimate stay bounded down to $x=0$, by R479. This gives a logarithmically averaged order-minus-one contribution bounded by $C\sqrt\delta$: on angular order $j$ the diagonal of such a remainder is $O(\sqrt\delta/j)$. Changes by the limiting smooth angular labels preserve this estimate with a bounded constant. For the full two-root composition the factorization $R=(1+|D|)^{-1/2}B(1+|D|)^{-1/2}$ gives $s_{2j-1}(R)\le C\sqrt\delta/j$. Uniformly bounded $L^2$ factors retain this estimate. Such bounds hold between any $x\le\delta$ and a fixed positive optical section by the same integrable Volterra estimate in the unit-Wronskian basis. On a fixed interior section the changes to physical flux coordinates are bounded. One can therefore compare first on a fixed optical section, where the complete error estimate applies, and evaluate the transported first symbol on a material section. In optical coordinates the potential term in the first transport equation on a ray is $\mp V/(2\sqrt{x}H'_e)$, which has bounded integral $C\sqrt\delta$ even if the final $x$ depends on the observation angle.

For the pure Airy solution at a fixed section the two outgoing waves have a common displacement multiplier $|D_\phi|^{-1/6}$ applied to the regular boundary data, followed by the translations $\phi\mapsto\phi\pm S$. The next Airy terms on the two branches have opposite signs and are a universal real multiple of $(inS H_e'(\phi\pm S))^{-1}$. One may use initial carrier amplitude $(H_e')^{1/6}$ to give unit leading material transport amplitude. The order-minus-one coefficient from the common fractional multiplier is then the same function of the initial label on both branches and cancels at reflection. Periodic smoothness and $H'_e>0$ make the oppositely signed input frequencies rapidly decreasing by repeated angular integration by parts.

A material section fixes the inward physical time $t$, so $x$ may depend on $\theta$ on that section. Integration of the first Airy term in its actual label gives the exact angle integral
$$
 \int\frac{\partial_\theta[H_e(\phi\pm S)]}{S H_e'(\phi\pm S)}\,d\theta
 =\int\frac{\phi_\theta}{S}\,d\theta
 \ \pm\int \partial_\theta\log S\,d\theta
 =\int\frac{\phi_\theta}{S}\,d\theta .
$$
R479 gives $x=t b(t,\theta)$ with $b>0$ regular and $\phi$ regular in $t$. Thus this integral has only the two divergent powers $t^{-3/2}$ and $t^{-1/2}$ followed by terms $O(\sqrt{t})$. The material flux $\langle aD D_c a\rangle$ has the same allowed powers, by $h=\sqrt t\,\sqrt{\kappa}/(wW)$. Neither has a constant term. Taking the finite part of the section formula consequently gives precisely the material integral above. The order of limits is first the high-frequency first symbol on each fixed section and then the shrinking section. A uniform numerical error estimate for an individual high frequency requires control of both limits together.

### Orientation, reflection and the integer sector

At the south end $t=\tau-\tau_S$, the slower wave carries $H_e(\phi+S)$ and the faster carries $H_e(\phi-S)$. The regular Airy displacement is proportional, at leading order, to
$$
 e^{i(nS+\pi/4)}-e^{-i(nS+\pi/4)} .
$$
The ratio of slow to fast coefficients is $-i$. At the north end $t=\tau_N-\tau$, the slower wave in physical time carries $H_e(\phi-S)$ and the faster carries $H_e(\phi+S)$. The ratio of fast to slow is also $-i$. The two-reflection factor is $-1$. The forward slow leg and the reversed fast leg contribute twice the same signed mean to $q_i$. Since $1+q_i/(in)$ contributes phase $-q_i/n$, propagation of boundary displacements by $f\mapsto f\circ G^{-1}$ has leading factor $-\exp(-2\pi i j\alpha)$ and averaged next phase $-2\operatorname{FP}\int\langle d_s\rangle/(3j)$. Conjugating the entire condition gives the positive-exponent convention used at the start. In a formal diagonal leading-plus-first-order reduction its divisor is $1+\exp(i(2\pi j\alpha+2\pi b/j))$. The relevant integer row in the independent arithmetic computation is $t\equiv2\pmod4$ with $j(j\alpha-t/4)+b$.

This sign convention can also be checked on a rotationally symmetric linear two-turn well: the round-trip phase accumulated by the carrier is twice the one-way action, and its regular quantization requires a half-integer one-way action in units of $\pi$. [Arithmetic rows for the two signs](2026-12-06-e68bc6c3-amplitude-discriminant108-both-halfturn-signs.md)
