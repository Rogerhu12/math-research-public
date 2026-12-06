# A mixed derivative of the universal Coleman unit detects the finite local row

**Proved intermediate result.** The infinitude target remains open.

Let $p\equiv3\bmod4$ be sufficiently large, $d=137$ or $219$, $\mathcal O=\mathbf Z_{p^2}$, and $D=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q)$. Use arithmetic $\Gamma$ acting on the local norm-compatible units by Coleman pullback. For $0\le j<p$ put
$$
  k=(j+1)p,\qquad r=k-j,\qquad
  {\cal V}_{d,j}=4(-1)^{j+1} A^{-j}(F/\Omega)^r
                 L(\bar\psi_d^{\,k+j},k),\qquad A=\Omega^2/\pi,\quad F=4d .
$$
Here $\pi$ in the area is the complex constant, and $\Omega$ is the positive real period of the Gaussian curve $E_1$. These are complete Hecke values, with the good factor at $p$. For $j=0,1,2$ they are respectively $V_{0,p-1}$, $V_{1,2p-1}$, $V_{2,3p-1}$ in the regularized half-period calculation. For higher $j$ the definition is the displayed critical value. We obtain
$$
                         v_p({\cal V}_{d,j})\ \ge\ D-j .                    \tag{1}
$$
In particular $D\ge3$ implies $V_{1,2p-1}\in p^2\mathcal O_H$ in the fixed unramified old coefficient field at $p$. Both $V_{2,3p-1}$ and $V_{1,p^2-1+2p-1}$ then vanish modulo $p$, the latter by the exact upper-slot comparison (5) of the cyclotomic three-moment calculation. This applies when the usual $p$-primary group is infinite, since the two rational generators already account for two residual dimensions. The valuation of the mixed carry across varying inert primes is a further question.

## The integral operator on every local unit

Work on the formal moduli of the supersingular elliptic curve, with its zero section $0$, over a finite unramified extension $H/\mathbf Q_{p^2}$ carrying any required prime-to-$p$ marks. Let $\sigma$ be its arithmetic Frobenius over $\mathbf Q_{p^2}$, and write $\varpi=-p$ for the Gaussian Lubin–Tate parameter of the rational curve. It is central, so on the universal elliptic deformation multiplication by $\varpi$ is defined over the same base. In Coleman notation $N_{[\varpi]} f=\sigma f$; equivalently the norm for $\sigma\otimes[\varpi]$ fixes $f$. Tsuji's canonical specialization isomorphism lifts the Coleman power series of *each* compatible local unit to a norm-fixed integral universal unit $\widetilde f$. This holds before taking powers or forming sums on the scalar-extended module.

Use the relative invariant derivative $\partial$ on the universal elliptic curve and $D_p$ on Hodge powers on the divided-power neighborhood of the CM section. At that section, the two embeddings of the unramified quadratic order split $H^1_{\rm dR}$ integrally. The Gauss–Manin crystal gives the horizontal complementary line on the divided-power neighborhood. Composing the connection with inverse Kodaira–Spencer and projection along this line defines $D_p$ on integral Hodge powers. One may pass to a fixed auxiliary level prime to $p$ for a smooth fine chart. The divided-power derivation is integral, as differentiation of $s^{[h]}$ gives $s^{[h-1]}ds$. Thus iterating $D_p$ on sections of this base preserves integrality. These assertions concern evaluation at the zero section, which is itself integral. In a Néron frame define the additive functional
$$
 {\cal L}_j(f)=\frac{1}{(k-1)!}
  \left.D_p^j\left(0^*\partial^r\log\widetilde f\right)\right|_{\rm CM}.
                                                                    \tag{2}
$$
Already the expression before division by the factorial is integral, since the first log derivative is $d\widetilde f/\widetilde f$. Extend by $\mathcal O$-linearity on the coefficient tensor. Since $k-1=(j+1)p-1<p^2$, the factorial has valuation $j$. In particular $p^j{\cal L}_j$ is integral.

The following more precise reduction matters on the finite local columns. Choose a local integral frame $\eta$ of the relative invariant differentials and write $\delta=d/\eta$, $b=\delta\widetilde f/\widetilde f$. In characteristic $p$, $\delta^p=H_\eta\delta$ for the Hasse invariant in this frame. Indeed the $p$-th iterate is an invariant derivation; its scalar is the restricted Lie algebra Hasse scalar. It vanishes at our supersingular lift modulo $p$. As derivations on functions, conjugating $\delta$ by $\widetilde f$ and taking the $p$-th power gives
$$
             \delta^{p-1}b=H_\eta b-b^p .
$$
This follows from $(\delta+b)^p=\delta^p+\delta^{p-1}b+b^p$. The other description of that $p$-th power is $\widetilde f^{-1}\delta^p\widetilde f=\delta^p+H_\eta b$. Successive substitutions of $\delta^p=H_\eta\delta$, noting that $H_\eta$ is pulled back from the base and that $r-1=(j+1)(p-1)$, give
$$
 \delta^{r-1}b=H_\eta^j(H_\eta b-b^p).
$$
On the base $0^*\partial^r\log\widetilde f$ is this coefficient times $\eta^{\otimes r}$. At the supersingular point, applying $D_p^j$ leaves only the term in which each of the $j$ factors $H_\eta$ is differentiated once. In any fixed local frames its value is
$$
                -j!\,(\nabla_{\rm KS}H_\eta)^j\, b(0)^p .                 \tag{3}
$$
The leading symbol $\nabla_{\rm KS}$ here is the tangent derivative identified by Kodaira–Spencer. Derivatives hitting the frame or the complementary projection have lower order and leave a factor $H_\eta$; this also shows frame compatibility. For $j=0$, (3) means $-b(0)^p$. Thus the reduction of $p^j{\cal L}_j$ is a common scalar times the genuine residual pure weight-$p$ row on the whole unit module. In fact the unit-frame pure row is $\delta^{p-1}b(0)/(p-1)!$, whose reduction is $-b(0)^p/(p-1)!$. For a single unit the Frobenius here acts on its actual value. For $\sum c_i f_i$ in the scalar-extended module the expression is $\sum c_i b_i(0)^p$, so no Frobenius of the scalar $c_i$ is introduced.

## The character on the whole local module

The functional (2) satisfies
$$
        {\cal L}_j(\gamma f)=\rho_j(\gamma){\cal L}_j(f),\qquad
           \rho_j(\gamma)=\gamma^k\bar\gamma^{-j}.                       \tag{4}
$$
One way to check the two embeddings and all degree factors is Tsuji's explicit reciprocity at the first Lubin–Tate layer, followed by its trace. Over the characteristic-zero generic base the norm equation gives the sum of the translates of $\partial^r\log(\sigma^{-1}\widetilde f)$ over all $p$-division points. It is $\varpi^r0^*\partial^r\log\widetilde f$. Removing the zero point subtracts $0^*\partial^r\log(\sigma^{-1}\widetilde f)$. The finite étale trace commutes with the connection, Hodge operations and evaluation. The trace of the corresponding primitive-$p$ expression divided by $(k-1)!$ is therefore $(\varpi^r-\sigma^{-1}){\cal L}_j(f)$. Tsuji's theorem identifies the primitive expression, multiplied by $(-1)^j\varpi^{-k}\bar\varpi^j$, with the dual exponential after the twist of the Kummer class by $\eta_T^{-k}\bar\eta_T^{\,j}$, where $\eta_T$ is a Tate basis. Applying $\gamma$ to the untwisted input, the trace of the field action is trivial and the contragredient of the explicit basis twist gives exactly $\gamma^k\bar\gamma^{-j}$. Since $\varpi^r-\sigma^{-1}$ is an integral automorphism commuting with this character, this proves (4). The factor $\varpi^{-k}\bar\varpi^j$ is retained in this comparison; the integral bounds in (2)–(3) were obtained at zero. In particular no negative-valuation Euler factor from a primitive-layer dual exponential is treated as a unit. Equivalently this argument may be made first over $H=\mathbf Q_{p^2}$ and then on the full old unramified packet.

For a Teichmüller lift $\gamma\in\mu_{p^2-1}$, $\bar\gamma=\gamma^p$, so $\rho_j(\gamma)=\gamma^p$ exactly. For $\gamma\in1+p\mathcal O$, $\rho_j(\gamma)-1\in p\mathcal O$. The character on the local Iwasawa algebra therefore sends the branch maximal ideal to $(p)$, and (4) holds for the completed algebra by continuity. For clarity, Coleman identifies the specialization topology with the inverse-limit topology. Tsuji's lift is a continuous homeomorphism on the norm-fixed subgroups (coefficientwise compact Hausdorff groups over any finite unramified extension, with continuous bijective specialization). Evaluation of the finite derivatives entering (2) is continuous in that topology.

## The complete original Robert element

Fix the original ray conductor generator $f_d$, integral smoother $v>1$ prime to $6F$, $v\equiv1\bmod f_d$, positive real period $\Omega_d^+=\Omega/\sqrt d$, and the original complete odd Robert quotient $z_d$. Write $\beta=f_d\sqrt d/F$, a $p$-unit at every good inert $p$; use the chosen embedding for $\bar\beta^j$ in the ratio below, with $\overline{\sqrt d}=\sqrt d$ in the complex algebraic conjugation. In concrete Gaussian terms the ratio uses $f_d^k/\bar f_d^{\,j}$ and the real period scaling $d^{(k+j)/2}/F^r$. This convention also applies when the *local* quadratic Frobenius sends $\sqrt d$ to its negative.

On a prime-to-$p$ mark $P$, the universal $\theta_v(P+T)$ is an integral unit of the formal disc. Here $\operatorname{div}\theta_v=v^2[0]-\sum_{S\in E[v]}[S]$. The divisor avoids the disk, and the distribution normalization $N_{[\varpi]}\theta_v=\theta_v$ removes a possible vertical constant at $p$: a vertical valuation $c$ would satisfy $p^2c=c$. Integral invertibility follows also from the relative prime-to-$p$ theta construction. The old étale torsion lifts uniquely; $\sigma P=[-p]P$ on the CM fibre by squared Frobenius, hence also on the unique étale extension of this section to the unramified deformation. Thus its universal translates obey $N_{[\varpi]}\theta_v(P+T)=\theta_v([\varpi]P+T)=\sigma\theta_v(P+T)$. Their products, odd quotient and old trace really are the lift in (2). Multipliers independent of $T$ disappear under $\partial$.

The classical calculation of $D^j\xi_P^*\partial^r\log\theta_v/(k-1)!$, in the complex CM frame, gives the sum of $A_d^{-j}\bar w^{\,j}/w^k$, $A_d=(\Omega_d^+)^2/\pi$, over the translated period lattice, with smoothing $v^2$ minus $v^r$ times the sum for $vP$, and common sign $(-1)^{r-1}=1$. At the CM point the Hodge splitting agrees with its $p$-adic realization by Tsuji's Proposition 1.7. Taking the actual twelfth power, the odd quotient and full old ray sum in $z_d$ gives
$$
 {\cal L}_j(z_d)=24(v^2-v^r) A_d^{-j}
        \frac{f_d^k}{\bar f_d^{\,j}}(\Omega_d^+)^{-r}\,
                                L(\bar\psi_d^{\,k+j},k).                  \tag{5}
$$
Indeed the odd quotient doubles the kernel since $k+j$ is odd. The good ideals prime to the conductor are parametrized once by the ray-normalized generators $\psi_d(\mathfrak b)$ in the Robert sum. The corresponding kernel $\bar\psi_d^{\,j}/\psi_d^k$ equals $\bar\psi_d^{\,k+j}/(\mathrm N\mathfrak b)^k$; multiplying the marked generator by $v$ leaves its ray class fixed. This computation over the full lattice includes ideals divisible by the good inert $p$. Its relation to ${\cal V}_{d,j}$ has multiplier
$$
  6(-1)^{j+1}(v^2-v^r)d^{(k+j)/2}
         \frac{f_d^k}{F^r\bar f_d^{\,j}} .
$$
The factor is a $p$-unit: $r=1+(j+1)(p-1)$ makes $v^2-v^r\equiv v(v-1)\bmod p$, and its other factors are fixed $p$-units or powers of them. This avoids identifying the global old marking with any new scalar extension of a different marked unit.

## The maximal minors

Use the original two-variable Fitting presentation and usual finite local row on $\omega^p$, as in mother R1082 (blob $\mathtt{39ec050d935f31f8a10d61f3182cdf4aea177ca1}$) and the $E_{219}$ companion R2/R3. There are $G=D$ or $G=D+1$ minimal global columns. The original localized $z_d$, up to a branch unit, is a sum $\sum_i m_i u_i$ of the actual columns with coefficients in $\mathfrak m^{G-1}$. If $G=D$, every $u_i$ is killed by the genuine pure weight-$p$ row modulo $p$. Evaluation of this identity under the integral $p^j{\cal L}_j$ and (4) gives valuation at least $G-1$. When $G=D$, (3) gives another factor of $p$ on each column, so in both cases the valuation is at least $D$. Using the exact unit multiplier in (5) and dividing by $p^j$ proves (1). For $j=1$, this pays the additional digit of the fixed half-period mixed carry without any stronger weight-congruence assumption on whole modular symbols.

The local source is Takeshi Tsuji, *Explicit reciprocity law and formal moduli for Lubin–Tate formal groups*, J. reine angew. Math. **569** (2004), 103–173, DOI 10.1515/crll.2004.022. The author's eight-page account *Explicit reciprocity law for Lubin–Tate groups*, February 2001, states the specialization, CM comparison, and primitive reciprocity in Propositions 2.2, 1.7 and Theorem 4.1 respectively, and gives the explicit lattice kernel immediately before Theorem 1.4. [Author's account](https://swc-math.github.io/notes/files/DLSTsuji1.pdf)

## Registered global and coefficient inputs

The original columns and finite row are from [the mother true local-row theorem](../../../rank2-sha-infinitely-many-p/results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md) and [the second-curve R3](../../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md), with its R2 old-local comparison. The names $V_{a,n}$ and the exact carry are fixed in [the common half-period result](R102-supplement-the-common-half-period-germ-and-five-critical-values.md); the two further congruences used in the opening paragraph are proved in [the three-moment cyclotomic calculation](R102-supplement-the-cyclotomic-action-on-the-three-original-moment-rows.md). The pure higher critical estimates are in [their separate supplement](R102-supplement-higher-pure-critical-values-and-the-remaining-mixed-carry.md). The [literature scope note](../notes/literature-increment-mixed-reciprocity-20261206.md) records why a comparison over $\mathbf Q_p$ alone, or removal of the nonunit study-prime Euler factor, would not have paid the integral step proved here.
