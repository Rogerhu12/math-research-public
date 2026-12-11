# R1999 — Arbitrarily many original inert first digits in one classical marked Petersson projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-arbitrarily-many-original-inert-first-digits-in-one-classical-marked-petersson-projection.md)。以下保留全部证明正文。

# Arbitrarily many original inert first digits in one classical marked Petersson projection

Let \(6\mid r\), and keep the genuine fixed weight function \(w_c\) modulo \(180\) and the full \(K\)-CM Petersson projection \(\Pi_r\) of [the marked harmonic form](../notes/2026-12-11-the-theta-derivative-on-the-full-native-hecke-component-and-the-first-ordinary-operator-on-the-original-marked-norm-shell.md). Use the raw characteristic-zero cusp form
\[
 H_{c,r}=\sum_{\alpha,\beta\in\mathcal O_K} w_c(\alpha,\beta)
 \big(\alpha^r-\bar\alpha^r+\beta^r-\bar\beta^r\big)q^{N\alpha+N\beta}.
\]
Its coefficients contain no choice of study prime. The full old packet projectors \(\Pi_r\) in weight \(r+2\) come from the algebraic characters \(\psi\Omega_r,\ \Omega_r((z))=z^r\).

For every sufficiently large inert study prime \(p\) such that
\[
             r=d(p+1),\qquad 1\le d\le (p-5)/2 ,
\]
there is an equality of *complete expansions* on the projected characteristic-\(p\) spaces:
\[
 \boxed{\displaystyle
   \frac{\Pi_r H_{c,r}}p\bmod p
     =\frac{2d}{d+1}\ \theta^{d-1}
              \left(\frac{\Pi_{p+1} H_{c,p+1}}p\bmod p\right). }                \tag{1}
\]
The quotient inside each reduction is integral. The fixed tame forms, full old twists, and coefficient embedding on both sides are the same. The form on the right before applying \(\theta^{d-1}\) is the actual first-precision native test at \(p\). Its vanishing is necessary if the usual \(p\)-primary group of the coefficient-\(225\) curve is infinite. In (1) the map on this space is injective. Thus the first digit at this prime is recovered from the *same* characteristic-zero projected vector \(\Pi_r H_{c,r}\) that supplies the first digit at every other retained divisor \(p+1\mid r\).

## The nonzero scalar at the supersingular divisor

Write \(g_a=\sum_{z\equiv a(180)}q^{Nz}\), and
\[
 h_{a,p}=\sum_{z\equiv a(180)}
             \frac{z^{p+1}-\bar z^{p+1}}p q^{Nz}.
\]
These have weights one and \(p+2\). Integrality of the quotient follows from the norm reduction at the inert prime, including the zero vector and all nonunits. With index \(r=d(p+1)\), the difference of powers gives, for every \(z\),
\[
        \frac{z^r-\bar z^r}{p}
     \equiv d(Nz)^{d-1}\frac{z^{p+1}-\bar z^{p+1}}p\bmod p.
\]
For \(d=1\) the power in this identity is one also at \(z=0\). It follows as an equality of modular forms modulo \(p\), by the expansion principle, that
\[
 H_{c,r}/p \equiv d\sum_{a,b}w_c(a,b)
       \big((\theta^{d-1}h_{a,p})g_b+g_a(\theta^{d-1}h_{b,p})\big).
\]
All terms have the same true weight \(2+d(p+1)\).

Let \(A\) be the Hasse section and \(S=(A=0)\) the supersingular divisor at the fixed tame level. At every point of \(S\) the Katz formula gives
\((\theta f)|_S=k A' f|_S\) for a weight-\(k\) form, in the common Kodaira–Spencer frame of the native proof. The operator raises its weight by \(p+1\). Consequently the \((d-1)\)-fold iterate multiplies the restriction there by \((A')^{d-1}\) times the rising factorial \((k)_{d-1}\bmod p\). Applying this to \(h_{a,p}\) gives the factor \(d!\), whereas applying it to the complete weight-\(p+3\) form \(H_{c,p+1}/p\) gives \((d+1)!/2\). Therefore the entire difference
\[
    H_{c,r}/p-\frac{2d}{d+1}\theta^{d-1}(H_{c,p+1}/p)                         \tag{2}
\]
vanishes on \(S\) modulo \(p\), with both denominators units. It belongs to the first Hasse kernel \(A M_{r+2-(p-1)}\).

By [the entire exterior inert Hasse filtration](../notes/2026-12-11-simultaneous-exterior-integrality-and-split-prime-divisibility-of-the-same-marked-cm-projection.md), this first kernel has zero localization at the lifted old systems \(\{\,t^d a_t(f):t\equiv1\bmod N\,\}\). Indeed its smaller pieces come from weights \(2+2j\) with \(j\ge1\), or their supersingular principal-parts complements; their nonordinary projective inertia exponents are \(\pm(2j+1)\) or \(\pm(2j+3)\) and miss the weight-two exponent \(\pm1\bmod p+1\). The integral projected space in this weight reduces exactly to \(\theta^d W\). Since \(T_t\theta^{d-1}=t^{d-1}\theta^{d-1}T_t\) away from \(pN\), localization of the second term in (2) takes exactly the correspondingly localized component in weight \(p+3\), with all other systems excluded by invertibility of \(t\). This proves (1). The operator in (1) is injective on \(\theta W\) because finitely many coefficients of the fixed \(W\) at exponents prime to \(p\) detect every vector for \(p\) sufficiently large. In particular for each fixed positive \(n\) its coefficient returns with the explicit multiplier \(2d n^{d-1}/(d+1)\). This calculation keeps the native unscaled angular differences in both variables; the reduction is taken after the division by \(p\).

## Simultaneous genuine primes on one weight

For every fixed \(h\ge1\) there are infinitely many weights \(r\) with \(h\) distinct actual inert primes \(p_i\asymp_h r\) satisfying the range of (1) together. One can also require any prescribed fixed divisor of \(r\).

Here are the sieve details. Take a sufficiently large fixed integer \(k\) in terms of \(h\), choose distinct positive multiples \(a_1,\ldots,a_k\) of six, and let \(D\) be a common multiple of the \(a_i\) and the optional fixed divisor. Use \(r=D(u+1)\) and the forms
\[
                          L_i(u)=a_i(u+1)-1 .
\]
They have positive coefficients, are primitive and pairwise nonproportional. For each prime the residue \(u=-1\) makes all of them \(-1\), proving admissibility. By [Maynard, *Dense clusters of primes in subsets*, Theorem 3.1](https://arxiv.org/abs/1405.2593) with all primes, \(\gg_{k,D} X/(\log X)^k\) integers \(X<u\le2X\) have at least \(h\) prime values. To check the distribution input, for each of the finitely many fixed forms, an auxiliary residue condition on \(u\bmod b\) is the corresponding prime progression of modulus \(a_i b\); the fixed-coefficient prime number theorem and Bombieri–Vinogradov give the required average for any fixed exponent below \(1/2\). The integers \(u\) have their elementary uniform distribution. The mean prime-density normalization in that theorem is \(\varphi(a_i)/a_i\) times the actual count for the form, hence tends to \(1/\log X\) after normalizing by \(X\). These verify its hypotheses for fixed \(k\), and one chooses \(k\) large enough to make the resulting constant times \(\log k\) at least \(h\).

Every resulting prime is \(p_i\equiv5\bmod6\), and \(r/(p_i+1)=D/a_i\) is a fixed integer. For large \(u\) all these ratios fall in the allowed range, and \(p_i\gg_h r\) when the optional divisor is fixed (the implied constants may include that divisor). This gives a lower bound for the number of simultaneous weights, without asking a predetermined prime tuple to consist entirely of primes.

If the usual \(p\)-primary groups are infinite for all sufficiently large inert \(p\), then at each such \(r\) the rational vector \(\Pi_r H_{c,r}\) belongs locally to \(p_i^2\) times the entire integral lattice for all the \(h\) primes. The first factor \(p_i\) is unconditional; the second is supplied by exactly the single native first-precision test at \(p_i\). At index \(n\) the \(h\)-fold product is therefore an actual divisor of the numerator of \(n^{-r/2}[q^n]\Pi_rH_{c,r}/\sqrt{-3}\) in lowest terms whenever this rational number is nonzero, taking the coefficient-conjugate complete packet and large \(p_i\nmid n\). Its size is \(\gg_h r^{2h}\), and the newly forced part alone is \(\gg_h r^h\).

The complex estimate in [the marked quaternionic amplification](../notes/2026-12-11-quaternionic-amplification-of-the-complex-size-of-the-same-integral-marked-cm-projection.md) applies to every such weight with the elementary raw scaling restored. Indeed its norm-\(t\) coefficient identity with \(H_{c,r}\) has the factor \(12\) in place of \(12/p\), and all estimates for the old matrix and \(\operatorname{Sym}^r\) are unchanged. Thus \(|n^{-r/2}[q^n]\Pi_r H_{c,r}|\ll_{n,\epsilon}r^{-1/3+\epsilon}\). On the simultaneous weights just constructed we can use \(r^{-1/2+\epsilon}\) as well, after omitting \(O_D(X^{1/2}\log X)\) of the \(u\)'s in the dyadic interval: for split amplifier primes \(t\asymp\sqrt X\), their fixed generator-angle frequencies have spacing \(\gg 1/\sqrt X\). The dual large sieve on all integer \(r\) in an interval of length \(O_D(X)\) bounds the exceptional count by \(O_D(X/H)\) with \(H\gg\sqrt X/\log X\); restriction to the progression cannot increase the count. This is negligible compared to \(X/(\log X)^k\). The archimedean reduction to one weight-amplifier set works for any fixed finite list of coefficients and packet conjugates.

For every nonzero rational coefficient above on these simultaneous weights, the remaining total denominator consequently has size \(\gg_{h,n,\epsilon} r^{2h+1/2-\epsilon}\) under the cofinite-infinite assumption. The unconditional exponent from the same \(h\) primes is \(h+1/2-\epsilon\). For \(n>1\) both count the fixed-support \(n^{r/2}\) normalization. No upper bound for the other prime divisors of the denominator, and no assertion that the indicated characteristic-zero coefficient is nonzero throughout these weights, is needed for the simultaneous identity or obtained from it.
