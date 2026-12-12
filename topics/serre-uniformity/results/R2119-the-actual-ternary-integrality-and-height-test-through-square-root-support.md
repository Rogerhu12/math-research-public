# Original ternary integrality and height through square-root support

**Theorem (proved).** Let $p$ be a sufficiently large nonsurjective prime of a non-CM $E/\mathbf Q$. Suppose
$$
 J=j(E)\in\mathbf Q_3^{\times3}\setminus\mathbf Q^{\times3},\qquad
 C=\prod_{q\nmid3p,\ 3\nmid v_q(J)}q\le p^{1/2-\delta}
$$
for a fixed $\delta>0$. Then
$$
                     J\in\mathbf Z,\qquad h(J)\ll_\epsilon p^{2+\epsilon}.
$$
All nonsurjective primes $s>37$ of $E$ satisfy $s\equiv2\bmod3$. If $t$ distinct non-CM systems with nonzero ternary central value are available at each $p$-pair of order $(p-1)/2$ and the stated ternary cuspidal type below, the height bound improves to $O_\epsilon(p^{2+\epsilon}/t+p\log(2p))$.

**Proof.** Any pole $\ell$ satisfies $\ell\ge2p-1$ and $p\mid-v_\ell(J)$ by the nonsplit Tate condition. Hence every pole order is divisible by $3p$, since otherwise $\ell\mid C$. In particular every denominator is a cube. By [R15 (1.2)](R15-ramification-splitting-and-cube-numerator.md) the existence of even one exceptional $s>37$ with $s\equiv1\bmod3$ would make the numerator a cube too. This gives the asserted congruence, including $p\equiv2\bmod3$.

The cubic resolvent in [the actual ternary sign computation](R2119-the-actual-ternary-artin-resolvent-and-the-overlapping-rankin-sign.md) is irreducible because $J$ is a noncube, and has splitting field $\mathbf Q(\sqrt{-3},\sqrt[3]{J})$ with group $S_3$. The projective ternary image is transitive on the four lines by [simultaneous transitivity](R2119-simultaneous-transitivity-on-all-primitive-torsion-with-one-large-exceptional-prime.md), and maps onto this $S_3$. Its order is therefore divisible by twelve, and it is not in $A_4$, so it is $S_4$. This replaces the use of order-three inertia at $p$.

At a putative pole choose an even principal parameter $\alpha$ of order greater than six detecting the first frequency as in [the original pole argument](R2119-integrality-from-the-actual-ternary-artin-quotient.md). To impose this order cutoff, use $F(u)+F(-u)$ of that proof on cosets of sixtieth powers. If all allowed coefficients vanished its Fourier support would have orders dividing $60$. It would be constant on each coset, while the two sign patterns in that proof each occur $p/(4g)+O(\sqrt p)$ times with $g=(60,p-1)$. Their zero and nonzero values contradict this. The residue characteristic exceeds $p+1$, as required there.

By [the square-root moment](R2119-square-root-range-for-the-actual-ternary-rankin-moment.md), this pair and the order-four cuspidal type at three occur with nonzero central value against the actual standard constituent. The form is non-CM by the last paragraph of [the first-moment calculation](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md), since $p$ is inert in $\mathbf Q(\sqrt{-3})$. The [rank-zero implication](R2119-an-ordinary-prime-for-the-actual-artin-rank-zero-implication-at-overlapping-level.md) uses only the rational odd irreducible $S_3$ representation and the trivial bad Euler factors, all verified here. Thus the full projection and formal integration of [the original pole argument](R2119-integrality-from-the-actual-ternary-artin-quotient.md) apply unchanged, proving integrality. Finally choose the complex order-$(p-1)/2$ pair of [the bounded Artin correspondence theorem](R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md). The same nonvanishing and rank-zero implication now give its height bound with $t=1$, or with the indicated $t$ if available. No step uses an upper bound on the conductor of the Cartan quadratic character or requires bad reduction at $p$.
