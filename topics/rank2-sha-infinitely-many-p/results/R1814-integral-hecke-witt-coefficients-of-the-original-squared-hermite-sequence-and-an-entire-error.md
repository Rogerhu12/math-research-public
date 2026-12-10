# R1814 — Integral Hecke–Witt coefficients of the original squared Hermite sequence and an entire error

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-integral-hecke-witt-coefficients-of-the-original-squared-hermite-sequence-and-an-entire-error.md)。以下保留全部证明正文。

# Integral Hecke–Witt coefficients of the original squared Hermite sequence and an entire error

Let $\psi_1$ be the arithmetic CM Hecke character of $E_1$ over $K=\mathbf Q(\sqrt{-3})$. Keep the fixed marked section $C$ for the coefficient-$225$ curve on this Néron model and its original derivatives $h_k$. Omit a finite conjugation-stable set $S$ of primes containing the bad primes of the integral interpolations, of $\psi_1$, and the small primes through seven. Let $\mu_K$ be the ideal Möbius function. For every positive $n$ define
$$
 U_n=\sum_{\substack{N\mathfrak a\mid n\\(\mathfrak a,S)=1}}
       \mu_K(\mathfrak a)\psi_1(\mathfrak a)^{2n/N\mathfrak a}
                                  h_{n/N\mathfrak a}^{\,2}.           \tag{1}
$$
Then $U_n/n\in\mathbf Z[S^{-1}]$ for all $n$. The factor at each Hermite index $k$ is the Dirichlet coefficient at $n/k$ of the actual reciprocal $L^{(S)}(z,\psi_1^{2k})$. This identity of individual coefficients uses no convergence assertion involving a sum over all weights. In particular (1) includes both prime ideals above a split prime and their product, as well as the prime ideal of norm $p^2$ at an inert prime. Conjugation makes the answer rational.

## Primewise divisibility

The $h_j$ are integral at every allowed prime. At a split prime this follows from the unit measure and period and the unit connected Euler correction at the positive occupied indices. At an inert prime write $j=(p+1)m+b$ and use
$$
 h_j=(p\gamma)^m L_p(m)\prod_{i=1}^{m+b}(pm+i)\,M_{p,b}(m).
$$
All factors are integral and the factor $j$ itself is present when $j>0$. Thus $v_p(h_j)\ge v_p(j)$ there. Here and below $h_0=0$.

At a split prime choose the Frobenius factor $\pi$ of positive valuation, so $\bar\pi$ is a unit. At every positive $k$ one has
$$
              h_{pk}^2\equiv\bar\pi^{2k} h_k^2
                           \pmod {p^{1+v_p(k)}}.                       \tag{2}
$$
This follows from [the oriented ordinary Frobenius calculation](../notes/2026-12-10-the-two-oriented-ordinary-frobenius-operators-on-every-euler-primitive-of-the-original-squared-hermite-series.md): the consecutive unit factorial $(-1)^k L_p(k)$ is one in exactly the stated congruence. Directly, the ratio of the period scalars has the correct reduction by the sixth moment and the ordinary curvature recurrence; raising the principal unit to $k/6$ lifts by $v_p(k)$ on the sixfold support. The true connected Euler factors have sufficient precision. At the other indices both sides vanish.

Put $p^h\Vert n$, $h>0$, and pair ideals in (1) according to the presence of the unit-root prime ideal with value $\bar\pi$. If the remaining ideal $\mathfrak d$ is prime to $p$, write $n/N\mathfrak d=pk$. Its value $v=\psi_1(\mathfrak d)$ belongs to $\mathbf Q_p^\times$ and is a unit. The oriented pair, up to its common Möbius sign, is
$$
       v^{2pk}h_{pk}^2-v^{2k}\bar\pi^{2k}h_k^2 .
$$
It vanishes modulo $p^h$ by (2) and $v^{2(p-1)k}\equiv1\bmod p^h$. If $\mathfrak d$ already contains the positive-valuation prime above $p$, its value has valuation one. For $h=1$ the unpaired term is then divisible by $p$. For $h\ge2$ the two possible exponents of this value are at least $2p^{h-2}\ge h$. Thus all these terms are divisible by $p^h$ as well.

At an inert $p$, the terms prime to $(p)$ contain the square of $h_k$ with $v_p(k)=h$ and have valuation at least $2h$. If $\mathfrak a$ contains $(p)$ then $h\ge2$, and its character value has valuation one. Its exponent is at least $2p^{h-2}\ge h$. This proves $p^h\mid U_n$ at every allowed prime. The argument works with the original integral coefficients and their fixed Frobenius, without an independent choice of residues for the different indices.

## Archimedean comparison

Let $I=(T\,d/dT)^{-1}$ with constant zero and $Q(T)=\sum h_n^2T^n/n!$. Set
$$
                 W(T)=\sum_{n\ge1}\frac{U_n}{n}\frac{T^n}{n!}.
$$
Then $W-IQ$ is entire of order at most $d_0/(d_0-1)$, where $d_0>1$ is the least norm of an allowed nontrivial ideal. To check this, for $k=n/N\mathfrak a$ the archimedean size of the character factor is $(n/k)^k$. The order-two bound for the actual section gives $|h_k|^2\le k! A^k$ for a fixed $A$. Since the number of ideals of norm dividing $n$ is polynomially bounded, for the correction terms $k\le n/d_0$ we obtain
$$
          \log |[T^n](W-IQ)|
                   \le -(1-1/d_0)n\log n+O_S(n).
$$
This also proves the claim if some coefficients vanish. Enlarging $S$ makes the upper bound on the entire order arbitrarily close to one. The first finite circle and all singularities of analytic continuations of $IQ$ are shared by $W$ up to this entire summand. Formula (1) concerns the first Euler primitive; its unconditional divisibility uses the first full Frobenius congruence and makes no assertion about a second native tangent.
