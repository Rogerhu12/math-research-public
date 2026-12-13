# R3295 — Two extra wild layers detect the exact global Heegner vanishing order and its first nonzero original strict class at every study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-extra-wild-layers-detect-the-exact-global-heegner-vanishing-order-and-its-first-nonzero-original-strict-class-at-every-study-prime.md)。以下保留全部证明正文。

# Two extra wild layers detect the exact global Heegner vanishing order and its first nonzero original strict class at every study prime

Use the original integral norm-compatible system $z\in\mathcal M$, the arithmetic character $s\mapsto\gamma=1+p$, and $T=s/\gamma-1$. The [global index factorization](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md) writes $z=h e$ in a basis of the free rank-one point module, with localization factor $g$ divisible by $T$. Set $r=\operatorname{ord}_T h$. This integer is finite and is half the localized length of the inverse-weight infinite-layer usual group, by the [global divisibility calculation](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md).

There is a nonzero strict characteristic-zero class on the original curve at every sufficiently large split study prime on the strong ray:
$$
                  Z^{[r]}_{A,p}=\operatorname{sp}_{s=\gamma}(T^{-r}z)
                      \in H^1(K,T_{\bar\pi}A).                          \tag{1}
$$
Both its study localizations vanish. Its first visible divided-difference order $r$ can be defined using exclusively the actual top Heegner point tensors and reductions at inert rational primes. For a digit of precision $p^m$ one never needs a wild conductor exponent greater than $m+2$, regardless of $r$. The case $r=0$ is exactly the finite usual primary case.

## Integral specialization and binomial weights

Let $y=T^{-r}z\in\mathcal M$. It is not divisible by $T$ there. The [saturation of the integral Kummer system](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md) gives an injection $\mathcal M/T\mathcal M\hookrightarrow H^1(K,T_{\bar\pi}A)$, proving nonvanishing. Localization of $y$ at $\pi$ has coordinate $g(h/T^r)$, which vanishes at $T=0$. The other study localization is zero on the full inverse-weight point module. The old finite conditions persist. Thus (1) is in the compact strict Selmer group, without assuming finiteness of the original primary.

Fix $m$ and a degree cutoff $d\ge r$. In the ring
$$
                       B=(\mathbf Z/p^m)[X]/(X^{d+1})
$$
choose $b\ge m$ with $n=p^{b-1}>d$. For $d\ge1$ it suffices to take $b\ge m+1+\lfloor\log_p d\rfloor$; for $d=0$ take $b=m$. With these bounds $\gamma^n(1+X)^n=1$ in $B$. Indeed $v_p(\gamma^n-1)=b$, and for $1\le j\le d<n$ one has $v_p\binom{n}{j}=b-1-v_p(j)$, since $\binom{n-1}{j-1}$ is a unit. Put
$$
 \mathcal N_b(X)=\sum_{j=0}^{n-1}\gamma^{-j}(1+X)^{-j}s^j
                            \in B[\Gamma_{b-1}].
$$
Cyclic permutation of the summands gives $\mathcal N_b(X)T=X\mathcal N_b(X)$. Consequently
$$
        \mathcal N_b(X)z_b=X^r\mathcal N_b(X)y_b.                       \tag{2}
$$
This uses only the integral original group-ring equation, so no factorial denominator occurs, including at degrees beyond $p$.

For the genuine unnormalized top tensor $v_{B,b}$ define the individual readings
$$
         D_{k,b,m}=\sum_{j=0}^{n-1}\binom{-j}{k}\gamma^{-j}s^jv_{B,b}
                     \quad\bmod p^m,\qquad 0\le k\le d.                \tag{3}
$$
The number $\binom{-j}{k}$ is the coefficient of $X^k$ in $(1+X)^{-j}$. The [common unit comparison](../notes/2026-12-13-two-inert-residue-tables-recover-the-projective-elliptic-logarithm-of-the-original-rational-basis-with-a-common-frobenius-marking.md) gives $\alpha^{1-b}v_{B,b}=U(s)z_b$, with $\alpha$ and $U$ units. Multiplying (2) by $\alpha^{b-1}U(\gamma(1+X))$ proves that (3) vanishes in the integral point quotient for every $k<r$. At $r$ it is exactly the point $N_{\gamma,b}y_b$ multiplied by the scalar unit $\alpha^{b-1}U(\gamma)$. Here $N_{\gamma,b}=\mathcal N_b(0)$ and we write $U(\gamma)$ for evaluation at $s=\gamma$.

Under the identification of the two CM characters over the wild layer modulo $p^m$, this latter point is the restriction of the mod-$p^m$ arithmetic specialization of $y$. This follows from the same Shapiro corestriction and restriction calculation as for order zero, valid for every $b\ge m$, since the arithmetic twist is trivial modulo $p^m$ on the absolute group at that layer. The restriction detects the class: the nontrivial residual tame character gives zero invariants, and restriction to the old tame CM realization likewise detects it, for example by injectivity further on the absolute commutator. Kummer on the integral point quotient is injective. In particular the additive order of $D_{r,b,m}$ equals that of $Z^{[r]}_{A,p}\bmod p^m$.

## An unconditional nonzero reading, with a uniform conductor offset

The original global and local factorization gives $\lambda(h)\le\lambda(V)$ and $r\le\lambda(h)$, since $T$ is distinguished of degree one and the integral series have $\mu=0$. The [second pure wild orbit bound](../notes/2026-12-12-nonvanishing-at-conductor-p-cubed-on-the-original-pure-wild-orbit-by-sieving-the-critical-angular-shell.md) for the original unary series gives $\lambda(V)<p^2$ for all sufficiently large primes of this ray. Therefore one may take $d=p^2-1$ and $b=m+2$ for every $m$. In particular $n\ge p^2>d$ even at $m=1$.

For $k<r$ all reductions of (3) vanish at all good auxiliary primes under the stated splitting conditions. At $k=r$ take any $m$ for which the nonzero class (1) survives modulo $p^m$. At a positive-density set of inert rational primes $q$, its actual value (3) is nonzero in
$$
                     (E_1(\mathbf F_{q^2})/\pi^m)\otimes\mathcal O .
$$
Here one prescribes splitting of $(q)$ in the old data, the finite anti-ray layer $F_b$ and the required torsion fields. The proof of the [inert Kummer test](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md) applies to the class (1): its restriction to the absolute commutator of $K$ is nonzero, and its conjugate functional has a distinct residual character. Choosing $g$ on that commutator and an inert Frobenius conjugate to $cg$ detects the first functional at $(q)$. Its values at finite fields are exactly the point readings just identified. One can require additional fixed finite abelian splitting.

It follows that $r$ is the least $0\le k<p^2$ for which there exist $m\ge1$ and such an inert prime with a nonzero finite-group reading (3) at $b=m+2$. This asserts existence of a successful higher reading at each prime. It does not upper-bound the first precision $m$ or assert that order zero succeeds at infinitely many primes. If $r>0$, the nonzero strict class in (1) lies in usual compact Selmer, but its origin in the Mordell–Weil subspace or in the Tate module of the usual primary requires a separate determination.
