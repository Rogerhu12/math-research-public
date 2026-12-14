# R3574 — A single norm-one lift of each original Fermat derivative on both study primes and only conjugate split exterior divisors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-single-norm-one-lift-of-each-original-fermat-derivative-on-both-study-primes-and-only-conjugate-split-exterior-divisors.md)。以下保留全部证明正文。

# A single norm-one lift of each original Fermat derivative on both study primes and only conjugate split exterior divisors

Use the two fixed rank-two Fermat curves $F_n$ for $n=19,37$, the [complete signed cubic angular tables and their rational-product comparison](../notes/2026-12-14-a-single-rational-product-with-fixed-bounded-integer-exponents-reads-the-original-fermat-derivative-at-every-precision.md), and the [Eisenstein field products $U_{n,p^s}$ with the exterior square-root estimate](../notes/2026-12-14-global-lifts-of-the-native-fermat-products-over-the-eisenstein-field-with-square-root-bounds-at-every-place-and-on-all-simultaneous-divisor-tests.md). Fix the marked ordinary prime $\pi$ of $K=\mathbf Q(\omega)$ over $p$, its conjugate $\bar\pi$, and the ordinary unit root $\alpha$ of the level-$27$ form. All roots, tables and normalizations below are the ones in those comparisons.

There is a single fixed $h>0$ for both tables. A positive-density simultaneous choice of the study primes allows $h=3$. Put
$$
 Z_{n,p,s}=U_{n,p^{s+h}}/U_{n,p^s},\qquad
 V_{n,p,s}=Z_{n,p,s}/\overline {Z_{n,p,s}},\qquad s\ge2.               \tag{1}
$$
The last element has norm exactly one and is a unit at both study primes. Its absolute value at infinity is exactly one. Every exterior inert and ramified prime ideal has zero valuation, and the valuations at two conjugate split primes are opposite. Write $\ell_\pi=\log_\pi/\log_p(1+p)$. At every depth it satisfies
$$
 \ell_\pi(V_{n,p,s})\equiv
       24\,\frac{4\xi_n(3)}{3\sqrt{-3}}
             \frac{\alpha+1}{\alpha-1}\,\alpha^s(\alpha^h-1)
                       \widetilde L'_n(0)\pmod{p^{s-1}}.                \tag{2}
$$
At $\bar\pi$ the same element has the negative logarithm, with the embeddings identified by complex conjugation. Existence of an $s$ with $V_{n,p,s}^{p-1}\not\equiv1\bmod\pi^s$ is equivalent to nonvanishing of the original derivative. At all but $O_h(\sqrt X\log(2X))$ of the retained primes below $X$ the additional factor $\alpha^h-1$ is a unit, so (2) also keeps the original finite-depth truncated valuations. At every remaining retained prime that factor is still nonzero.

## Cancellation of the low shells before using a study logarithm

Write $e=e_n$ and define the double-primitive core for any integral old table $f$ by
$$
 B_k(f)=\prod_{\substack{Na+Nb=p^k\\ p\nmid NaNb}}(a/b)^{f(a+bj)}.
$$
For $t\ge0$ let $e_t(y)=e(\bar\pi^t y)$. The integer weight is unchanged by left global units, and the choice of generator of $\bar\pi$ has no effect. As in the complete-shell decomposition, in a contributing term of $U_{n,p^s}$ the valuations at $\bar\pi$ of $a$ and $b$ agree. Extract their common power. The ratio is unchanged, and the multiplier in the original product is one on the double-primitive shell and two at every positive extraction. In particular one has an equality in $K^\times$:
$$
 U_{n,p^s}=B_s(e)\prod_{k=1}^{s-1}B_k(e_{s-k})^2.                    \tag{3}
$$
A common exponent of the finite unit group of $\mathcal O_K/(3\cdot19\cdot37)$ gives $e_{t+h}=e_t$. Dividing two copies of (3) gives exactly
$$
 Z_{n,p,s}=B_{s+h}(e)\,B_s(e)
                     \prod_{k=s+1}^{s+h-1} B_k(e_{s+h-k})^2.           \tag{4}
$$
In particular (1) uses only the $h+1$ indicated actual double-primitive shells after cancellation. At every factor $a/b$ of a double-primitive shell its rational norm satisfies
$$
             N(a/b)=Na/Nb\equiv-1\pmod{p^k}.
$$
It follows from (4) that $(N Z_{n,p,s})^{p-1}\equiv1\bmod p^s$, regardless of the signs of the exponents. In fact $N B_k(e)=1$ exactly: left multiplication by $j$ permutes the shell, keeps $e$, and takes $a/b$ to $-\bar b/\bar a$. Its norm is a positive rational number equal to its own inverse. Consequently the two endpoint cores in (4) have exact norm one, and $(N Z)^{p-1}\equiv1\bmod p^{s+1}$ as well.

Now $V=Z^2/N Z$, so its normalized logarithm is $2\ell_\pi(Z)$ to precision at least $p^{s-1}$. By the twelve-generator angular comparison $\ell_\pi(U_{n,p^s})\equiv12\ell_\pi(P_{n,p^s})\bmod p^{s-1}$. Subtracting the two genuine finite-depth formulas proves (2). The moment comparison uses the original level-$27$ Fourier projector; neither taking the norm alone nor a change of the tame branch supplies its derivative.

## The small shift and the size of its scalar

At $3$ the norm-one residue of a pure Eisenstein unit acts trivially on the three old left classes by right multiplication. In the description by a coordinate ratio $b/a$ modulo $3$, right multiplication by $u\in(\mathcal O_K/3)^\times$ multiplies that ratio by $\bar u/u\equiv1\bmod(1-\omega)$; the nondistinguished classes have their ratio divisible by $1-\omega$. The distinguished class is preserved as well. Equivalently the image of the six Eisenstein units lies in the kernel of the three-point permutation action, as in the [old Cartan calculation](../notes/2026-12-14-a-three-term-cayley-equation-on-the-actual-quaternionic-edge-measures-and-the-complete-nonhorizontal-cartankernel.md). The six integral Eisenstein units exhaust $(\mathcal O_K/3)^\times$. Hence using any pure $\bar\pi^h$ on the left of $y$ introduces no change to the old restriction on $r_J y$ beyond that of a global Eisenstein unit.

At $n$ the multiplier on the two input rows of the matrix of $y$ has ratio $A=\bar\pi_+/\bar\pi_-$. Suppose $A$ has order nine. Then $A^3$ is a cube root of unity. Choose a global $u\in\mu_6$ with $u_+/u_-=A^3$ modulo $n$. The two matrices of $\bar\pi^3$ and $u$ at $n$ now differ by a scalar. Since the old coset condition on $r_J\bar\pi^3 y$ and $r_Ju y$ agrees by the preceding paragraph and projective slopes ignore scalar factors, $e(\bar\pi^3 y)=e(uy)=e(y)$. This works separately at $19$ and at $37$ with $h=3$ for both. The indicated order condition may depend on the choice of generator, but multiplying a primitive ninth root by a cube root of unity preserves order nine.

For completeness these choices occur simultaneously on a positive-density set. At each of $19,37$ the unit residues of a generator form two independent nonzero entries before quotienting by global units. Specify their ratio to have order nine in the respective cyclic group of order $18$ or $36$. Prescribe an invertible residue at $3$. The Chinese remainder theorem, class number one, and the prime ideal theorem in ray classes give positive density among prime ideals of $K$. Degree-two ideals have zero density. Conjugating or changing a generator preserves the order-nine property. These ratios are noncubes, precisely the two required nontrivial study characters. The density-zero trace exclusions in the native comparison may also be removed.

The complex absolute value of either Frobenius root is $\sqrt p$, so $\alpha^h-1\ne0$. If it is not a study unit then $p\mid a_p^h-1$ because $\alpha\equiv a_p\bmod p$. For $p\le X$ the trace $t=a_p$ has $|t|\le2\sqrt X$. Each nonzero integer $t^h-1$ has $O_h(\log(2X))$ distinct prime divisors. When $t^h=1$ the rational integer $t$ is $1$ or $-1$. The CM Frobenius of the level-$27$ curve is an Eisenstein integer of norm $p$ and trace $t$, so $4p=t^2+3b^2$ with integral $b$, giving only $O(\sqrt X)$ possibilities for these traces. This proves the claimed exception bound.

Finally, for every split ideal $\mathfrak r$ away from $p$ the absolute value of its exponent in (1) is
$$
 \ll_n (s+h+1)p^{(s+h)/2}
             \left\lfloor\frac{(s+h)\log p}{\log N\mathfrak r}\right\rfloor .
$$
This follows by the triangle inequality at the two conjugate places in the global square-root estimate. For a fixed $p$ and sufficiently large $s$ every individual exterior exponent is strictly smaller than $p^{s-1}$. Decomposing the split primes with fixed generators $\lambda_{\mathfrak r}$, the only contributions to $V$ modulo the six global units are the norm-one ratios $\lambda_{\mathfrak r}/\bar\lambda_{\mathfrak r}$ to these signed exponents. Formula (2) still requires a lower bound on their complete sum of marked logarithms at infinitely many different $p$.
