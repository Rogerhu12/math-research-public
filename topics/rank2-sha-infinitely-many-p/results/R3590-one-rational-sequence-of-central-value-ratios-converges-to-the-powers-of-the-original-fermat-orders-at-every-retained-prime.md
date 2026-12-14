# R3590 — One rational sequence of central-value ratios converges to the powers of the original Fermat orders at every retained prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-rational-sequence-of-central-value-ratios-converges-to-the-powers-of-the-original-fermat-orders-at-every-retained-prime.md)。以下保留全部证明正文。

# One rational sequence of central-value ratios converges to the powers of the original Fermat orders at every retained prime

Let $D$ be the Hecke character of the conductor-$27$ Fermat cubic over $K=\mathbf Q(\sqrt{-3})$, in the ideal convention $D\bar D=N$. For $n=19,37$ choose the cubic character $\nu_n$ so that $D\nu_n$ belongs to the rational rank-two curve $F_n:x^3+y^3=n$. For all sufficiently large positive multiples $m$ of $6$ put
$$
 B_n(m)=\frac{L_K(D^{2m+1}\nu_n,m+1)}
                   {L_K(D^{2m+1},m+1)}.
$$
Both entries in this quotient are nonzero. For any two such indices, $B_n(m')/B_n(m)$ is a nonzero rational number. In particular the expression uses fixed tame conductors and has no choice of a period, of a square root or of a study prime.

Write $r_{n,p}$ for the order at the origin of the original anticyclotomic Katz series for $D\nu_n$, at any retained split ordinary prime of the [native Fermat comparison](../notes/2026-12-14-four-unprojected-fourier-coefficients-at-each-precision-give-the-original-first-derivatives-for-two-fixed-rank-two-fermat-cubics.md). For each positive integer $t$ there is a single sequence of rational numbers with simultaneous limits
$$
             \lim_{j\to\infty}\frac{B_n(tj!)}{B_n(j!)}
                  =t^{r_{n,p}}\qquad\text{in }\mathbf Q_p                  \tag{1}
$$
at **every** such $p$. In this notation $r_{n,p}$ is twice the order of the original crossed triple-product regulator. Its value $2$ implies finiteness of the whole usual primary group. For example, at a fixed retained prime the rational sequence for $t=2$, minus $4$, tends to zero precisely when this order is $2$. The same factorial indices work for both curves.

## Two classical weight specializations

The exponent $m$ can be taken simultaneously in the CM weight-two family and in either of the two CM weight-one families. In the following table a character denotes its automorphic induction, the two high entries give the Hecke $L$-functions at $m+1$, and the two low entries give the Hecke $L$-functions at $1$. Write $\nu=\nu_n$.

| Inducing characters in the fixed order of the three families | High characters | Low characters |
| --- | --- | --- |
| $D^{m+1},\ \nu D^m,\ \nu^{-1}$ | $D^{2m+1}, D^{2m+1}\nu^{-1}$ | $D,D\nu$ |
| $D^{m+1},\ \nu,\ \nu^{-1}D^m$ | $D^{2m+1},D^{2m+1}\nu$ | $D,D\nu^{-1}$ |

Indeed keep the first orientation of $D^{m+1}$, choose independently either orientation of each theta character, and use $D^{m+1}\bar D^m=N^m D$. This gives the complete four-factor central products, including the twist by $N^m$ that lowers the argument in the last column. The first product is zero at every such weight. Both low factors on the second row have nonzero centres, by the fixed rank-zero calculations in the native comparison. Its varying factors give the numerator and denominator of $B_n(m)$. The proof of (1) below uses the two primitive Katz interpolations directly, so it requires no identification of Petersson or Hida congruence periods at different weights.

To verify nonvanishing in the high column, $D^{2m+1}\xi$, for $\xi=1,\nu_n,\nu_n^{-1}$, is an anticyclotomic weight change from $D\xi$ after unitary normalization. The multiplier is $(D/\bar D)^m$. For $6\mid m$ this is unramified at all finite places: on a principal ideal $(a)$ it is $(a/\bar a)^m$, well-defined even at ideals dividing the conductor of $D$ because units have order six and the finite part of $D$ takes values in them. At any pair of conjugate ramified primes the two exponents of the conductor are equal and the unramified factors in the local epsilon ratios cancel. At the ramified prime over $3$ the multiplier is one, since the ratio of a generator of that prime to its conjugate is a sixth root of unity. It also follows that the discriminant in the additive-character conductor has trivial multiplier. The change of the infinite epsilon has sign $(-1)^m=1$. All three initial signs are positive. At $3$ the twists agree locally with $D$ since $n\equiv1\bmod9$ is a cube there. At the split prime $n$ the two new cubic Gauss factors are inverse-character Gauss sums with normalized product $\nu_{\mathfrak n}(-1)=1$ and the unramified unitary factors at the two places cancel. The original $D$ has nonzero centre. The tame conductors stay bounded. Greenberg's Theorem 1 now excludes all but finitely many vanishing central values in each of these families. This is the fixed-conductor nonvanishing theorem applied to these specific characters. [Greenberg, Inventiones 79 (1985), 79–94](https://doi.org/10.1007/BF01388657)

For rationality use the CM period formula for a critical Hecke value and multiplicativity of the periods modulo the joint coefficient field. The ideal values of $D,\nu_n$ lie in $K$. In the quotient for $B_n(m)$ the periods for the common weight, including the power of $2\pi i$, cancel up to $K^\times$, leaving the one period of the fixed finite character (with the dual or conjugate convention from the critical-value formula). In particular $B_n(m)$ lies on one fixed $K$-line in $\mathbf C$, independent of $m$. More explicitly, in the ideal-character convention of Bertolini–Darmon–Prasanna, take $\psi=((D^{2m+1}\xi)^c)^{-1}$ in their Theorem 2.12. Its type is $(0,-2m-1)$, with the required first entry larger than the second. Conjugating ideals leaves the complex $L$-series unchanged. Their Proposition 2.11(2) applied to the two periods in the quotient leaves the fixed finite-character period modulo $K^\times$. Both Hecke series have real Dirichlet coefficients, because conjugating ideals conjugates the value. Thus the quotient at two indices belongs to $K\cap\mathbf R=\mathbf Q$. [Bertolini–Darmon–Prasanna, §§2B–2D, Propositions 2.9 and 2.11 and Theorem 2.12](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP2.pdf)

## Exact comparison at the marked place

For $\xi=1,\nu_n$ use the primitive tame modulus of $D\xi$ and the ideal character
$$
       \chi_{\xi,m}=(D^{2m+1}\xi)^{-1}N^m
            =(D\xi)^{-1}(\bar D/D)^m .
$$
Conjugating ideals gives $L(\chi_{\xi,m},0)=L(D^{2m+1}\xi,m+1)$. Its infinity type in Katz's convention is $(m+1,-m)$. Fix the two Katz measures with the same period choices and the same ordinary CM type. When $p-1\mid m$, its varying factor belongs to the weight branch through the identity on the anticyclotomic $\mathbf Z_p$-extension. The finite unit part at $p$ has exponent dividing $p-1$, and the global units are already removed. In a fixed generator this specialization has parameter
$$
                      X_p(m)=u^{e_pm}-1,\qquad u=1+p ,
$$
where $e_p\in\mathbf Z_p$ is nonzero and independent of $\xi$. This follows also from the principal-unit description of the split local ring class character $(\bar D/D)^m$; on one unit factor it has nonzero logarithmic differential. Inverting the choice of generator changes the sign of $e_p$ throughout.

Let $F_{n,p}(X)$ be the quotient of the anticyclotomic Katz measures for $D\nu_n$ and $D$ in this coordinate. It is analytic in a neighborhood of zero, and has order exactly $r_{n,p}$ there. The denominator at zero is nonzero by the central value of $D$, with the good ordinary interpolation factors, and the numerator is nonidentically zero by the high specializations just obtained. If a larger old tame modulus is used for the native comparison, its extra missing factors are nonzero near zero. At zero each such complex Euler parameter has absolute value different from one. These changes preserve the orders.

The factorial $\Gamma(m+1)$, archimedean factor $(2\pi/\sqrt{|d_K|})^m$, and power $2m+1$ of the common CM period cancel exactly in the quotient of the two primitive interpolation formulas. The only remaining adjustment to $B_n(m)$ is a ratio of the two completed local Euler factors at $p$. For the unramified $\chi=\chi_{\xi,m}$ the completed multiplier in front of the full complex value is
$$
                    (1-p^{-1}\chi(\mathfrak p)^{-1})
                          (1-\chi(\bar{\mathfrak p})).
$$
In the chosen orientation the valuations of $\chi(\mathfrak p)$ and $\chi(\bar{\mathfrak p})$ are $-(m+1)$ and $m$, respectively, since $\xi$ is unramified and finite order. Thus, for $m>0$, **each** multiplier is $1+O(p^m)$. Taking the primitive tame modulus introduces no further factors there; the conductor at $3$ stays fixed since $2m+1\equiv1\bmod6$, and the twist at $n$ is unchanged. Consequently, in the fixed embedding,
$$
                 B_n(m)=F_{n,p}(X_p(m))(1+O(p^m)).                       \tag{2}
$$
Constants from an overall normalization independent of $m$ would cancel in all the stated rational ratios. The notation $O(p^m)$ means valuation at least $m$. [Castella, Theorem 2.1.1, §3.2 and Proposition 3.3.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf)

Set $r=r_{n,p}$. The function $m^{-r}F_{n,p}(X_p(m))$ extends analytically at $m=0$ with a nonzero value there. Letting the positive integers $m=j!$ tend to zero $p$-adically in (2) proves (1). The native comparison identifies the square of the crossed regulator with the target Katz series times the reflected companion series and nonzero constants. The latter has nonzero centre. Hence $r$ is even and twice the crossed order. The ordinary CM main conjecture and ground-field Selmer bound in that comparison imply the claimed finiteness if $r=2$.

## Simultaneous exact valuations and higher precision

Take a finite set $S$ of retained primes. There are thresholds $b_p$ such that **every** sufficiently large $m$ divisible by each $p-1$ and satisfying $v_p(m)\ge b_p$ obeys
$$
      v_p\!\left(\frac{B_n(tm)}{B_n(m)}\right)=r_{n,p}\,v_p(t)
                  \qquad(p\in S,\ t\in\mathbf Z_{>0}).                  \tag{3}
$$
In the proof the nonzero analytic unit after removing $m^r$ has constant valuation throughout a small closed neighborhood, which includes $tm$ for every such $t$. All completed Euler corrections are units. Taking $t$ to be the individual primes of $S$ thus gives rational numbers with exactly diagonal valuation matrix and diagonal entries the native orders, for both curves and the same $m$.

Higher precision at every retained prime can be obtained with fixed positive integers $t_i$ and fixed integer coefficients $b_i$. Suppose $\sum b_i=0$ and $\sum b_i t_i^a=0$ for $1\le a<d$. Then
$$
 \prod_i B_n(t_i m)^{b_i}
     = \left(\prod_i t_i^{b_i}\right)^{r_{n,p}}
                         \left(1+O_p(p^{d v_p(m)-C_{p,d}})\right)        \tag{4}
$$
for $p-1\mid m$, as $m\to0$ $p$-adically and $m\to+\infty$. Here the indices and coefficients are fixed, the left hand side is rational, and $C_{p,d}$ is independent of $m$. Divide out $m^r$ in (2), divide the resulting analytic unit by its value at zero, and take its logarithm on a small neighborhood. Its terms of orders $1,\ldots,d-1$ cancel in the signed sum. The remaining analytic function is divisible by $m^d$ with bounded coefficients on a smaller closed disc after rescaling. The Euler errors still have valuation at least $m$, which eventually dominates $d\,v_p(m)$. Exponentiating gives (4). For example take $t_i=2^i$ and as coefficients those of $(X-1)\prod_{a=1}^{d-1}(X-2^a)$. Then the rational base on the right is $2^{\prod_{a=1}^{d-1}(1-2^a)}\ne1$.

The earlier [integral norm-one shell products](../notes/2026-12-14-one-digit-of-simultaneous-precision-per-shell-exponent-for-the-common-norm-one-fermat-elements-at-all-marked-primes.md) read the marked derivative itself with cross factors and control exterior prime divisors in the Eisenstein field. Here the primitive complex ratios yield rational numbers, and their limits recover the marked orders with all cross factors removed. The earlier factorial-weight Gram comparisons concerned the inert coefficient-$225$ projection. The remaining arithmetic estimate here concerns the reduced numerators and denominators of the rational ratios. Nonvanishing of every sufficiently high complex value guarantees finite ratios while allowing a marked order greater than two.
