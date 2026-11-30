# The physical Teichmüller projection at three cusps and the extra supersingular vanishing

**会话核验：2026-11-30。** 接续 [同一物理两尖点 Fourier](R1082-physical-two-cusp-fourier-and-unique-reverse-flag.md)。根逐式核真实 Teich 投影和中间纤维，并阅读 Kling §3、A.19/A.21/A.25 及 Ramsey §§2–4；半权除子始终在固定 tame fine level 上处理。

Use the two-edge theta functions and the Fourier sign of (F1)–(F3). The elliptic curve is the original $E_{137}$, the prime $p=11\bmod 56$, and $h$ is its spherical quaternionic vector with $a_p=0$. Retain every actual tame scalar transport, original $137$ norm weight and stabilizer denominator. The weight-three-halves theta series below is cut out by the **fixed prime-to-$p$ ray sieve** of (S2) and the simultaneous away-Hecke projector of (B6). Work throughout with that entire coefficient array. For an index multiplied by a tame unit the transported test, including its normalized square-root chart, is part of the array. One may work at a sufficiently high fixed full tame level $N$, divisible by $4$, and discard the finitely many primes dividing its group order or a fixed coefficient denominator. Only the original ray and its actual transports enter the claimed implication.

The mod-$p$ projector on any of the finite integral coefficient modules used below can be imposed simultaneously on their direct sum. Use a common idempotent of the finite completed commutative unramified Hecke algebra for the residual system of the original $h$. One may instead use a polynomial approximating that idempotent to arbitrarily high fixed precision. For detecting its inertial type it suffices to use good primes $\ell=1\bmod N$. None of these restrictions is a congruence modulo the study prime. They keep the fixed tame frame and ray sieve. The new summands in such a simultaneous projection are projections of the actual displayed theta arrays.

## K1. An unramified first moment at infinity

Take an unramified local coefficient field $\Phi$, extending it by a fixed tame root of unity away from $p$ as necessary. Put $K=\Phi(\zeta_{p^2})$, $\Delta=\{[a]:a\in\mathbf F_p^\times\}$, $E=K^\Delta$, $\varpi=\zeta_p-1$, and $e=p(p-1)$. Normalize $\operatorname{ord}_K(\zeta_{p^2}-1)=1$. On the coefficients of the original local Schwartz function apply
$$
 e_\omega=\frac1{p-1}\sum_{a\ne0}[a]^{-1}\sigma_{[a]},\qquad
 g=e_\omega\zeta_p,\qquad f=\mathcal P\,e_\omega F_\xi/g.
$$
The Galois action here precedes any change of cusp. Since $g/\varpi\equiv1\bmod\varpi$, and $e_\omega\zeta_p^b=[b]g$ for $b\ne0$, the physical test at the original cusp is exactly $[q_p(l_A(x))]$, with value zero at a zero digit or a nonunit. Its coefficients are in $\mathcal O_\Phi$. Their reductions are the complete absolute moments in (F1). The change from a ratio to an absolute moment is paid by the old scalar and first-edge incidence projections. This remains valid at a nonzero nilpotent input modulo $p$: the unique excluded first line contributes the same Iwahori incidence, and the two longer shells at each allowed first line have the same two free continuations as in (B1). Its full projected period is old and zero. An input zero modulo $p$ contributes no allowed line. Thus (S2), including the isotropic-cone vanishing there, gives at the standard cusp
$$
 v_p(f_\infty)\ge0,\qquad
 \text{original usual bad at }p\ \Longrightarrow\ v_p(f_\infty)\ge1.
 \tag{K1}
$$
This last whole $p$ uses the unramified Teichmüller lift. Mere coefficientwise divisibility in $\mathbf Z_p[\zeta_p]$ before the projection gives a smaller gain.

## K2. The far cusp

Set $U=e_\omega\zeta_{p^2}/g$. It belongs to $E$ and $v_p(U)=-1/p$: in the numerator the constant cancels and the coefficient of $\zeta_{p^2}-1$ is a unit. For $b\in\mathbf F_p$,
$$
 \sigma_{1-pb}U-U=
 \frac{\sum_{a\ne0}[a]^{-1}\zeta_{p^2}^{[a]}
                   (\zeta_p^{-ab}-1)}{(p-1)g}
 \equiv-b\pmod{\mathfrak m_E}.
 \tag{K2}
$$
The projected transform for the positive Fourier kernel at $Y/p^2$, on its single primitive fiber $Y=t c_{v_A}\bmod p^2$, is $p^{-1}\sigma_{1-pq_p(t)}U$. The common Weil index on the unimodular lattice is a unit. On the full packet the constant factor $U$ times the total mass contributes no residue. For a unit reverse norm $Q(X)=b$, $X$ permutes the non-eigenlines. Their full endpoint mass is old and zero by (F3), with both horizontal translates included in the split case. For nonzero nilpotent $X\bmod p$ the $p$ allowed first lines all lead after applying $X$ to its unique kernel line, with the identical transported endpoint weight. Their mass is $p$ times that old weight. Since $v_p(pU)>0$, this also contributes zero to the residue. At $X=0\bmod p$ there are no terms. The primitive line and reverse correspondence of (F3) remain valid for any determinant divisible by $p^2$; in the reverse frame the required condition is precisely that the upper-right entry of $X$ is a unit. This proves on all far components
$$
 v_p(f|S)\ge-1 .
$$
The leading residue of $pf|S$ is, up to its common unit and actual tame test, the full $-\sum h(w_{Xe})q_p(t_{X,e})$ of (F2). In the compatible frame $t=\beta/u_A^2$. In particular the square-root-normalized Fricke companion is integral, while the unscaled Fricke transform has valuation at least $1/2$. An integral inverse operator on the whole level lattice does not follow.

The leading residue of $pf|S$ is invariant under the full local unit diamond group in its own cusp frame. A diagonal unit $d$ multiplies $t$ by $d$ (or $d^{-1}$ in the opposite convention). In (K2) this changes the residue by a constant times the whole mass just treated. The Weil diagonal factor for a unit in the uncentered, odd-$p$, unimodular ternary representation is $1$. The statements are stable under the genuine prime-to-$p$ projection and transport. Upper integral unipotents preserve the original functions and act transitively on the far component labels.

## K3. A ramified-norm middle fiber

Take the representative $n^-(pl)=S n(-pl) S^{-1}$, $l\in\mathbf Z_p^\times$. For precision take the last transform with the positive trace pairing of (F2). The initial inverse transform has the same value on these even functions. The intermediate Fourier support for $\xi^a$ is $y=t c_{v_A}/p^2+\Lambda$, $t$ a unit modulo $p^2$, with value $p^{-1}\zeta_{p^2}^{[a]}\xi^{-a}(t)$. Write the output argument $Y/p$ in the positive final Fourier kernel. Expanding $Q(y)$ in the intermediate unipotent and integrating over $\Lambda$ forces this congruence. The remaining scalar is the sum over $t=[t_0](1+pk)$ of
$$
 p^{-1}\zeta_{p^2}^{[a]+t\,l_A(Y)/p}\,\zeta_p^{ak}.
$$
Here $t_0$ is uniquely determined by the congruence when $Y\bmod p$ is a nonzero nilpotent. The sum vanishes unless $[t_0]l_A(Y)/p=-a\bmod p$. In that case its value is the single root $\zeta_p^{B_A}$, where
$$
 B_A=\frac{[a]+[t_0]\,l_A(Y)/p}{p}\pmod p .
 \tag{K3}
$$
One may check the signs without a convention for $S^{-1}$ by applying twice the positive transform: the original function is even in $x$ since $\xi(-1)=1$. The unipotent sign is fixed by the stated representative. In the frame
$$
 Y=\begin{pmatrix}pu&\beta\\p\gamma&-pu\end{pmatrix},\quad
 \det Y=pn,\quad A=(1,pk),\quad
 t_0=-\beta/l\bmod p,
$$
one has $l_A(Y)/p=\gamma-p(2uk+\beta k^2)$. Precisely when $p\nmid n$, the unique exponent in $e_\omega$ is $a=-n/l\bmod p$ and all $p$ lifts of this first line occur. In particular the middle series is supported on exponents $n/p$ with $p\nmid n$. Different primitive unit normalizations of $v_A$ carry their actual factors in $t_0$ and $l_A(Y)$.

The middle constant sum prior to dividing by $g$ is zero at each $n$. Indeed summing $h(z_A)$ over all $p$ lifts gives $-h(z)$ by $a_p=0$, and its complete primitive norm-$pn$ period is old and zero. All $Y$ of that norm are already primitive. Thus every middle component has $v_p\ge0$ even without (K1)'s extra $p$. Its coefficient modulo $\varpi$ is
$$
 \sum_{z,Q(Y)=pn}\frac{\phi^{(p)}_z(Y/p)}{|\Gamma_z|}
 \frac{1}{(p-1)a}\sum_{A\ {\rm above}\ \ker\bar Y}
               \iota_A h(z_A)B_A .
 \tag{K4}
$$
As everywhere, (K4) is followed by the stipulated global correspondences. In the frame just displayed, its inner numerator is
$$
 -h(z)\frac{[a]+[t_0]\gamma}{p}
       -[t_0]\big(2u\mu_1+\beta\mu_2\big),\qquad
 \mu_i=\sum_{k\in\mathbf F_p} k^i\iota_A h(z_A).
$$
This includes the true second moment. For arbitrary normalized frames use (K3). For an arbitrary $p$-unit $d=[d](1+ps)$, replacing $Y$ by $dY$ gives $a'=\bar d^2 a,\ t'_0=\bar d\,t_0$ and
$$
 B'_A=\bar d^2(B_A-sa)\pmod p .
$$
The resulting change of $B_A/a$ is the same $-s$ at all the flags. Its old full mass vanishes, proving full unit-diamond invariance of (K4) at its middle component in the uncentered model. In particular multiplying the local argument by $\ell$ in a good-prime Hecke recurrence changes none of these reduced full periods beyond its explicitly transported tame tests.

## K4. Pointwise supersingular orders and the genuine $p$th root

Use Kling, *Comparison of integral structures on the space of modular forms of full level $N$*, §3 and Appendix A, especially A.19, A.21, A.25 ([preprint](https://arxiv.org/pdf/2310.18869)). On $X(Np^2)$ over the cyclotomic DVR every irreducible component is an Igusa curve over the perfect residue field. Forgetting full level on it is the ordinary Igusa covering followed by the second relative Frobenius. The Igusa covering is generically Galois with group $(\mathbf Z/p^2)^\times$ and totally ramified at each supersingular point, with ramification $e$. The full level is tame-fine, so stabilizers introduce no denominators. The intersections of distinct components over **each** supersingular point have length $1$ for distinct mod-$p$ directions and $p^2$ for distinct lifts of a common direction. One can equivalently read these lengths from the local calculation underlying Kling §3. A section with component orders $n_i=\operatorname{ord}_K f_i$ has, after normalization at component $i$, at a supersingular point the lower bound
$$
 \sum_{j\ne i}(n_j-n_i)I_{ij}
 \tag{K5}
$$
for its restricted order; the horizontal divisor contributes nonnegatively. This is a local divisor calculation on the regular arithmetic surface, and allows negative summands. At a cusp of the chosen component no other component meets it.

Half-integral weight can be read using Ramsey, *Geometric and $p$-adic modular forms of half-integral weight*, §§2–3, Definition 3.1 and the cusp tables ([paper](https://arxiv.org/pdf/0906.3238)). Enlarge the fixed tame level so that the pullback of the theta cusp divisor is integral. Dividing by the corresponding power of the fixed tame Jacobi theta trivializes the half-weight line away from its cusp divisor. Its fourth power has that horizontal divisor and is a unit at every supersingular point. Thus (K5) applies to the section or to its fourth power with all orders multiplied by four. Full-diamond invariance of the restricted rational function after this trivialization is ordinary descent on the separable Igusa cover. The descended theta divisor and Hodge weight are multiplied by $p^2$ on account of the second relative Frobenius. Holomorphy at the cusps follows on the cover and descends with its prescribed theta divisor. This argument uses the half-weight at tame level only.

For the far component with $n_i=-e$, its far translates have equal valuation. The standard label has $n_\infty\ge0$, the $p-1$ middle labels have orders $\ge0$, and all these are in the other mod-$p$ directions from the chosen far label. Hence (K5) gives at least $p e$ at every supersingular point unconditionally. Under (K1) it gives at least $(p+1)e$. On the descended tame curve these mean divisibility by $\mathrm{Ha}^p$ and $\mathrm{Ha}^{p+1}$, respectively, where $\mathrm{Ha}$ is the ordinary Hasse invariant of weight $p-1$, with simple supersingular zeros. The far section has initial tame weight $3p^2/2$ before these divisions. When $n_i>-e$ the residue in question is already zero.

There is a different bound on a middle component $i$ with $n_i=0$. Its $p-2$ other middle neighbors have nonnegative orders in its own cluster, the standard component in that cluster has intersection length $p^2$, and the $p^2$ far components have length one. Under the bad hypothesis, (K5) therefore gives at least $p^2 e-p^2 e=0$ at each supersingular point. Thus its full residue is holomorphic also there. By (K4) it descends to the tame curve. Write the local full-level parameter as $Q=q^{1/p^2}$, suppressing the fixed tame cusp width or using its compatible root at all stages. **At the uncentered middle cusp** its exponents are $pn$ in $Q$, with $p\nmid n$. The descended tame weight-$3p^2/2$ form, divided by $\theta^{3p^2}$, has a $p$th-power expansion at that cusp. On a smooth curve over a perfect field a rational function with zero differential is a $p$th power in its function field. The q-expansion implies exactly this zero differential; descent is on the separable Igusa cover before taking the root. At a cusp the Igusa map is étale, so this test uses an honest tame local parameter, up to an invertible fixed tame width. The root is holomorphic as a section of the tame half-weight-$3p/2$ line at all points, by the divisor inequalities including those at all cusps. Its coefficients are the inverse Frobenius of those in (K4), so the actual sequence differs only by this residue-field automorphism. In particular its entire $U_p$ series vanishes. This proof does not assume a common integral structure for two Fricke-related forms. Centering by $z\mapsto z/p$ instead would insert the determinant quadratic Weil character on units and changes which powers occur in the local parameter.

## Root verification of the pointwise divisor step

Write the divisor of the meromorphic section as H+sum_j n_j C_j, where H is horizontal and effective. The special fiber is reduced, so dividing by the uniformizer to the power n_i changes it to H+sum_j(n_j-n_i)C_j. Restriction to C_i gives exactly the local intersection lower bound (K5); no global average of supersingular orders is substituted. After the fixed tame level makes the theta cusp divisor integral, the fourth power of the theta trivializer has only that horizontal cusp divisor. Its cusp-leading coefficients are units at odd p, by Ramsey's tables, and its divisor degree is the full degree of its weight-two line. Consequently its reduction has no additional zero at any supersingular point. This justifies the division and descent used above, including at all tame cusps.
