# R3329 — A uniform total variation rate for the complete original symbol law with no bound on the primary lengths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-uniform-total-variation-rate-for-the-complete-original-symbol-law-with-no-bound-on-the-primary-lengths.md)。以下保留全部证明正文。

# A uniform total variation rate for the complete original symbol law with no bound on the primary lengths

Keep the fixed curve $E:y^2=x^3+225$, the excluded finite set of study primes, and the integers
$$
             m_q,\quad D_q=\frac{m_q}{\gcd(m_q,H_q)}
$$
at good split rational primes $q$, as in [the full first-invariant distribution](../notes/2026-12-13-the-full-distribution-of-one-prime-symbol-integers-and-a-density-series-with-unit-residues-at-exactly-the-finite-usual-primary-squares.md). The probability measure $\mu_X$ on pairs of positive integers is the empirical distribution of $(m_q,D_q)$ for these primes $q\le X$. Let $\mu$ be the independent product law in that result, retaining its actual lengths
$$
                     t_p=\ell\Sha(E/\mathbf Q)[p^\infty]
                                      \in\mathbf Z_{\ge0}\cup\{\infty\}.
$$
There is no hypothesis on which lengths are finite or on their magnitudes. Then
$$
        \|\mu_X-\mu\|_{\rm TV}
           \ll_E \frac{(\log\log X)^{3/2}}{\sqrt{\log X}}.             \tag{1}
$$
The implied threshold can be ineffective. The bound is uniform under replacement of the numbers $t_p$ by *any* array in $\mathbf Z_{\ge0}\cup\{\infty\}$ in the geometric formula for $D_q$ and in the product law. Thus (1) neither presupposes a finite support nor loses uniformity when a finite primary is very large.

More generally for $0\le\alpha<1$, uniformly over all real or complex functions $\Phi$ on such pairs with $|\Phi(m,D)|\le m^\alpha$, one has
$$
 \left|\int\Phi\,d\mu_X-\int\Phi\,d\mu\right|
       \ll_{E,\alpha}
          \left(\frac{(\log\log X)^{3/2}}{\sqrt{\log X}}\right)^{1-\alpha}.
                                                                        \tag{2}
$$
Both integrals in (2) exist. All subsets are allowed in (1), including subsets defined by an arbitrary list of study primes. The convergence does not require fixing that list before sending $X$ to infinity.

## A uniform bound for the entire first-invariant tail

Write $f(n)=|(\mathcal O_K/n)^\times|$, $K=\mathbf Q(\sqrt{-3})$, for integers supported at retained primes. We first prove
$$
        \Pr_X(m_q>Y)\ll_E Y^{-1}+X^{-\eta}\log X                       \tag{3}
$$
for some fixed $\eta>0$ and $Y\ge1$, with the second term unnecessary when $Y\ge X^\eta$ after replacing the right side by the direct lattice bound. Only (3) at polylogarithmic $Y$ will be needed for (1).

The extension $K(E[n])/K$ is abelian, with group of order $f(n)$. Its maximal Hecke conductor $\mathcal Q_n$ has $\log(D_K\mathcal Q_n [K:\mathbf Q]^{[K:\mathbf Q]})\ll_E\log(2n)$. This is the $b=1$ conductor argument in [uniform exact isolation](../notes/2026-12-14-uniform-isolation-of-the-exact-first-invariant-and-every-original-point-pattern-with-growing-precision.md). Alternatively the CM character gives ramification only at the fixed conductor and $n$, with conductor exponents bounded by a fixed multiple of those of $n$. Theorem 1.4 of J. Thorner and A. Zaman, [*A unified and improved Chebotarev density theorem*](https://arxiv.org/abs/1803.02823), Algebra & Number Theory 13 (2019), applied with this whole abelian group, gives
$$
      \#\{q\le X:\ q\text{ good split},\ n\mid m_q\}
                         \ll_E \frac{X}{f(n)\log X}
                      \qquad (n\le X^\eta).                           \tag{4}
$$
Choose $\eta$ small enough for the range in that theorem. Its possible secondary term is bounded in absolute value by the main logarithmic integral, so this upper bound is effective and requires no radical restriction.

For $n>X^\eta$ count instead all Eisenstein integers $\pi$ with $N\pi\le X$, $\pi\equiv1\bmod n\mathcal O_K$ and $\pi\ne1$. The bound is
$$
                 \ll X/n^2\qquad(n\le\sqrt X+1),
$$
and there are none above $\sqrt X+1$. Indeed writing $\pi=1+nz$, a nonzero $z\in\mathcal O_K$, gives a disk of radius $\sqrt X/n$ and center of magnitude $1/n$. For this range the constant and boundary terms in the lattice disk estimate are absorbed by $X/n^2$. The reduction condition $n\mid m_q$ implies this congruence on the actual CM Frobenius. Thus the normalized count of primes with $m_q>X^\eta$ is bounded by
$$
        \frac{\log X}{X}\sum_{n>X^\eta}^{\sqrt X+1}\frac{X}{n^2}
                    \ll X^{-\eta}\log X.                             \tag{5}
$$
Using the actual integer $n=m_q$ suffices for the union bound, so no divisibility selection is lost.

Finally
$$
                         \sum_{n>Y}\frac1{f(n)}\ll Y^{-1}.             \tag{6}
$$
To verify this without a pointwise totient loss, put $g(n)=n^2/f(n)$. The multiplicative function $g$ has $g(p^a)=g(p)$ for $a\ge1$ and $g(p)-1=O(1/p)\ge0$. Write $g=1*h$ with $h$ nonnegative and supported on squarefree integers. Then $\sum h(d)/d<\infty$. Splitting $d\le Y$ and $d>Y$ in $\sum_d h(d)\sum_{k>Y/d}(dk)^{-2}$ bounds both sums by a constant times $Y^{-1}\sum h(d)/d$. Combining (4)–(6) proves (3). The exact limiting mass at $m=n$ is $C(n)/f(n)$ in the isolation theorem and $0<C(n)\le1$, so $\Pr_\mu(m>Y)\ll Y^{-1}$ as well.

For later use, the same proof with weight $m^\alpha$ gives the stronger *uniform* estimate
$$
       \mathbf E_X\!\left(m_q^\alpha\mathbf1_{m_q>Y}\right)
                       \ll_{E,\alpha}
                    Y^{\alpha-1}+X^{-\eta(1-\alpha)}\log X.           \tag{7}
$$
For the large range sum $n^{\alpha-2}$ in the lattice estimate. For the smaller range use the weighted form of (6), proved by the same convolution. The limiting version of (7) has only its first term.

## Uniformity in every point pattern

Take
$$
                   T=\frac{\sqrt{\log X}}{(\log\log X)^{3/2}}.
$$
For every $n\le T$ the exact-isolation theorem applies with $b=n$. Its range $n^2\log(2n)(\log\log X)^2\le\log X$ holds for all sufficiently large $X$, and the required radical bound holds. Conditional on $m_q=n$, the two point translation columns modulo $n$ have the uniform distribution in $E[n]^2$, restricted only by conjugacy invariance of the event. For every invariant subset $\mathcal A$, the count is its exact limiting mass times $1+O_A((\log X)^{-A})$, uniformly in $n,\mathcal A$.

Let $\mathcal B$ be *any* subset of pairs $(m,D)$. At fixed $n$ the condition
$$
       \left(n,\ \prod_{p^a\parallel n}
               p^{(a-t_p-2v_p\det V_p)_+}\right)\in\mathcal B           \tag{8}
$$
defines such an invariant subset of $E[n]^2$. In this formula determinant valuations are capped at $a$, which leaves the positive parts unchanged. When $t_p=\infty$ take the corresponding exponent to be zero. This is precisely the original point-index formula. Empty subsets contribute zero. Divide the prime counts by the number of good split primes up to $X$, which is $\operatorname{Li}(X)/2$ with an error smaller than every logarithmic power since $K$ is fixed. Summing over $n\le T$, their *relative* errors total $O_A((\log X)^{-A})$, with no factor for the number of point patterns. The tails contribute $O(1/T)$ by (3). Taking the supremum over $\mathcal B$ gives (1).

For (2), on $m\le T$ the bounded-function consequence of this total variation estimate restricted to that set costs $O_A(T^\alpha(\log X)^{-A})$. Use (7) on both tails and choose $A$ large. This proves (2).

The array-independent estimate controls finite-conductor approximations to the complete law. It does not prove that its set of primary generators is infinite. At that last step one still needs independent information about the actual integers $H_q$.
