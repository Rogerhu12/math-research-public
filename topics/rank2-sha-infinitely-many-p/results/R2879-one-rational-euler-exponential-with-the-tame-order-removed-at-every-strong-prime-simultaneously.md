# R2879 — One rational Euler exponential with the tame order removed at every strong prime simultaneously

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-rational-euler-exponential-with-the-tame-order-removed-at-every-strong-prime-simultaneously.md)。以下保留全部证明正文。

# One rational Euler exponential with the tame order removed at every strong prime simultaneously

Let $Q_n\in\mathbf Q(\sqrt{-3})^\times$ be the fixed norm-one products for $A:y^2=x^3+225$, and take the actual double differences
$$
  G_n=\prod_{d\mid n}Q_{n/d}^{\,2(\mu*\mu)(d)}.
$$
Put $M(1)=1$ and $M(d)=\operatorname{lcm}_{p\mid d}(p-1)$ for $d>1$. Fix a primitive cube root $\omega$. Define a single sequence and one rational power series by
$$
 v_n=\prod_{d\mid n}G_d^{\,M(d)},\qquad
 t_n=\frac{\omega v_n+\bar\omega v_n^{-1}}2,\qquad
 H(X)=\exp\left(\sum_{n\ge1}t_n\,\frac{X^n}{n}\right)\in1+X\mathbf Q[[X]].
$$
All exponents and all the global norm-one factors are specified before choosing a place of reduction. Since $|v_n|=1$ over $\mathbf C$, $|t_n|\le1$ and every real coefficient of $H$ and $1/H$ has absolute value at most one.

**The native radius.** For every sufficiently large strong prime $q=\pi\bar\pi$, $\pi\equiv1\bmod720$, let $\tau_q=v_q(\Lambda_q^*)$ for the actual ordinary first derivative. If $\tau_q<\infty$, the first nonintegral coefficient of each of $H,1/H$ is at $q^{\tau_q+2}$ and has valuation $-1$. Both convergence radii are exactly
$$
                   q^{-1/((q-1)q^{\tau_q+1})}.
$$
If $\tau_q=\infty$, both series have only $q$-integral coefficients. Thus $H$ alone works at all strong primes with no tame-order condition, choice of exponent at the testing prime, or preliminary choice of a density subset. Infinitely many strong primes with nonintegral coefficients of this one rational series would give infinitely many finite entire usual primary groups of the fixed curve.

**The exterior cost.** There are constants $c_0,c_1>0$ such that for every sufficiently large $X$ at least $c_0 X/\log X$ exterior rational primes $l\asymp X$ satisfy
$$
            \min(r_l(H),r_l(1/H))\le l^{-c_1},
$$
where the radii are capped at one. The logarithmic derivative $XH'/H$ satisfies no linear differential equation over $\mathbf Q(X)$ and $H$ is transcendental.

## Divisor products and the rational marking

For $q\nmid m$ there is the identity in $K^\times$
$$
            v_{q^r m}/v_{q^{r-1}m}
                  =\prod_{d\mid m}G_{q^r d}^{\,M(q^r d)}.                  \tag{1}
$$
Every $G_n$ is a unit at both places of every strong $q$. For $j\ge1$, the [native shell identity](../notes/2026-12-12-two-consecutive-original-shells-generate-the-entire-native-local-image-and-a-nearly-linear-index-for-global-relations.md) is
$$
 G_{q^j d}\equiv Z_{q^j}^{\,12(\mu*\mu*a^*)(d)}
                                                \pmod{\pi^j},\qquad q\nmid d.
$$
The reduction of $Z_{q^j}^{12}$ at $q$ belongs to $\mathbf F_q^\times$. The exponent $M(q^r d)$ is divisible by $q-1$ in every factor of (1), so $v_{q^r m}/v_{q^{r-1}m}\equiv1\bmod q$. For $r\ge2$ the normalized principal logarithm of $Z_{q^r}^{12}$ is $12u_B^r\Lambda_q^*$ modulo $q^{r-1}$ with $u_B$ a $q$-unit. Consequently
$$
        v_q(v_{q^r m}-v_{q^{r-1}m})\ \ge\ \min(r,1+\tau_q).
$$
When $\tau_q$ is finite, at $m=1$ and $r=\tau_q+2$ this is an equality. Indeed the cofactor exponent $(\mu*\mu*a^*)(1)$ is one and $M(q^r)=q-1$ is a $q$-unit. Here and throughout valuations of elements of $K$ may be taken at either marked split place.

For $x=v_{q^rm}$ and $y=v_{q^{r-1}m}$ the rational marking gives
$$
            t_{q^rm}-t_{q^{r-1}m}
                     =\frac{x-y}{2}\left(\omega-\frac{\bar\omega}{xy}\right).
$$
Both factors after $x-y$ are integral. At $m=1$ one has $x\equiv y\equiv v_1=1\bmod q$ by (1), and $\omega-\bar\omega$ is a unit. Thus the same bound and the same equality hold on the rational sequence. This fixed cubic mark retains the principal logarithm even when the two conjugate native values are both one in the residue field.

In the Euler product of $H$ the exponent at $n$ is $z_n=(\mu*t)(n)/n$, meaning the additive divisor convolution of the rational sequence. For $e=\tau_q+2<\infty$, pairing the $d$ and $qd$ divisors gives
$$
 v_q(z_n)\ge-\max(0,v_q(n)-e+1),\qquad v_q(z_{q^e})=-1.
$$
If $\tau_q=\infty$ all $z_n$ are integral. Apply the binomial factor argument of [the bounded Euler exponential](../notes/2026-12-12-an-archimedean-bounded-euler-exponential-with-the-exact-ordinary-radii-of-the-original-norm-one-sequence.md). The unique factor with smallest ordinary convergence radius is $(1-X^{q^e})^{-z_{q^e}}$, with the same radius for its inverse. This proves all the native assertions.

## Exterior prime denominators and their size

For a strong prime index $s$, $Q_1=G_1=1$ gives $G_s=Q_s^2$ and $v_s=Q_s^{2(s-1)}$. Fix $0<\delta<1/5$ and write $T=X^{1-\delta}$. The [short primitive valuation theorem](../notes/2026-12-12-one-fixed-primitive-exterior-valuation-within-a-power-saving-distance-of-almost-every-original-prime-index.md) gives a fixed nonzero $D_*$ with the following consequence. For all but $O_B(X/\log^B X)$ strong primes $s\in[X,2X]$ there are $\gg T/\log^2 X$ split primes $l\asymp X$ with
$$
 v_{\mathfrak l}(Q_s)=D_*,\qquad s=l+A r,\quad r\ll T\text{ prime},
$$
where the positive integer $A$ is fixed. Partition the dyadic interval into the short blocks of that theorem, allowing overlapping end blocks if necessary. Since the strong ray has positive prime density, this supplies $\gg XT/\log^3 X$ pairs $(s,l)$.

At fixed $l$ the number of pairs is $O_A(T/\log^2 X)$. In fact $r$ and $l+Ar$ must both be prime. For every sieving prime $v\nmid 2Al$ the two distinct classes $0,-l/A$ are forbidden. Since $l\asymp X$ exceeds $\sqrt T$ and $A$ is fixed, the usual upper-bound sieve for two linear forms gives $O_A(T/(\log T)^2)$ uniformly in $l$. If desired one may first remove the $O_A(T^{1/4})$ cases in which either linear form is itself a sieving prime up to $T^{1/4}$ and apply the dimension-two large sieve to the remaining interval. Its denominator for squarefree moduli up to $\sqrt T$ is $\gg_A(\log T)^2$, by restricting to prime factors $\le T^\eta$ with sufficiently small fixed $\eta$ and bounding the discarded tail by the mean of $\log d$. This proves the asserted uniform upper bound. Hence at least $\gg X/\log X$ different rational primes $l$ occur.

For any such pair, $v_l(t_s)=-2(s-1)|D_*|$. Indeed over either split place the two terms in the trace have opposite valuations and their unit coefficients are integral away from two. On every common disk of radius $\rho<1$ for $H$ and $1/H$, both Gauss norms equal one since their product is one and both constant terms are one. The Gauss norm of $XH'/H$ is therefore at most one. Its coefficient at $s$ gives
$$
        \rho^s\le l^{-2(s-1)|D_*|}.
$$
This proves the stated exterior estimate, for example with $c_1=|D_*|$.

Finally the fixed-window proof in the [bounded exponential theorem](../notes/2026-12-12-an-archimedean-bounded-euler-exponential-with-the-exact-ordinary-radii-of-the-original-norm-one-sequence.md) applies directly to $t_n$. Namely at the isolated index $n=c l^a+u$ all proper-divisor indices are below the first possible occurrence of $l$, so $v_{\mathfrak l}(v_n)=2M(n)E(u)\ne0$. At each of the preceding arbitrarily many indices the corresponding valuation is zero. The rational trace thus has a denominator at that last term and is integral at every preceding term of the fixed window. Varying $l$ first and then $u$ gives infinitely many zeros of the leading polynomial of any hypothetical recurrence. This proves nonholonomy and transcendence. The exterior estimate describes an unconditional source of losses for this bounded complex series. It leaves open the required infinitude of losses on the strong native ray.
