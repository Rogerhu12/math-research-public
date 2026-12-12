# R2722 — Polynomial orders for complete divisor sums of the original rank-two modular symbols in every minus-one progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-polynomial-orders-for-complete-divisor-sums-of-the-original-rank-two-modular-symbols-in-every-minus-one-progression.md)。以下保留全部证明正文。

# Polynomial orders for complete divisor sums of the original rank-two modular symbols in every minus-one progression

Fix $E=389\mathrm a1$ and the normalized integral even modular symbol $\alpha$ of [R2718](../notes/2026-12-12-exact-transfer-between-the-modular-symbols-at-two-prime-conductors-and-simultaneous-lower-bounds-over-a-density-one-set-of-conductors.md). Put $N=389$. For a good odd prime $q$ write $C_q=\mathbf F_q^\times/\{\pm1\}$. For positive integers $L,d$ with $N\mid L$, $d$ prime, and $L\mid q+d$, define the integral tensor
$$
 P_{q,L,d}=\sum_{B\mid(q+d)/L}\alpha(r_B/q)\,(r_B\otimes r_B)
                    \ \in C_q^{\otimes2},\qquad
                         r_B=(LB)^{-1}\bmod q.                     \tag{1}
$$
Only sufficiently large $q$ coprime to $Ld$ are considered. All the positive divisors occur. Their residues are distinct even up to sign, since $B\le(q+d)/L<q/2$. Thus twice (1) occurs term by term in the original untrimmed tensor.

**Theorem.** Given $M\ge1$ and $0<\epsilon<1$, there are a fixed prime $d$, a fixed finite nonempty set of integers $\mathcal L$, a single reduced progression $\mathcal A$ inside $q\equiv-1\bmod M$, and a number $\delta>0$ with the following properties. Every $L\in\mathcal L$ divides $q+d$ for every $q\in\mathcal A$. All these choices are independent of the large prime factors of $q-1$.

1. On a set of positive lower relative density in $\mathcal A$, the least common multiple of the orders of the complete tensors (1) is at least $q^{1-\epsilon}$. At each such $q$ in the set constructed below a prime greater than $q^\delta$ divides the order of some member, and that member attains its full primary order in $C_q^{\otimes2}$ at that prime. In particular **one fixed $L$** has such a prime divisor on a set of positive upper relative density. Its mean log order up to $X$ in $\mathcal A$ has positive limsup after division by $\log X$.
2. The primes $q\in\mathcal A$ with $(q+d)/N$ squarefree have relative natural density $c>0$. On this subfamily the number of distinct prime factors of the displayed least common multiple tends to infinity in probability. For each fixed sufficiently large $p$, a positive lower proportion of $q$ in the progression $\mathcal A$ with $q\equiv1\bmod p$ attain full $p$-primary order on at least one member of the same $\mathcal L$. This proportion has a uniform positive lower bound as $p$ increases. There is one fixed $L$ for which infinitely many different $p$ each occur on a set of positive upper relative density in their respective progressions.

3. One can also fix a single subset $W$ of a finite set of rational primes $S$ and apply just one divisor condition. On a set of positive upper relative density in $\mathcal A$, the individual unweighted sum (1) for $L=N$, restricted to the divisors $B$ with $\gcd(B,\prod_{e\in S}e)\in W$, has order at least $q^{1-\epsilon}$. Here $W\subset S$ consists of primes, and all divisors with the specified greatest common divisor are included. Both sets are fixed before the conductor and its prime factors vary.

Here the lower density in the first assertion can already be taken over each large dyadic interval. The multiplication by two on passing to the original untrimmed tensor has no effect at the large primes in the theorem. The complement of (1) in that tensor is still present.

## A fixed old denominator of odd character group

We arrange that $d\equiv3\bmod4$, $d\equiv1+N\bmod N^2$, and $d\equiv-1\bmod\ell$ for each odd prime $\ell\mid M$ different from $N$. Let $D$ be the least common multiple of these moduli and $u$ the resulting reduced class. Lift $\operatorname{diag}(u^{-1},u)$ modulo $D$ to $\mathrm{SL}_2(\mathbf Z)$. Its lift lies in $\Gamma_0(N)$. The integral homomorphism $\mu$ for the even period is nonzero, and its restriction to the finite-index subgroup $\Gamma(D)$ remains nonzero. By right multiplication there we may make the period nonzero. A lower elementary matrix in $\Gamma(D)$ can ensure that the bottom-left entry $c_1$ is nonzero. An upper elementary matrix there can then replace the bottom-right entry $d_0$ by $d_0+kD c_1$, preserving the period. Both types are parabolic. Since $\gcd(d_0,Dc_1)=1$, Dirichlet gives a large prime $d$ in the progression, outside all fixed exclusions. Evaluating the resulting matrix at zero, as $\alpha(0)=0$, shows that at least one of the integers
$$
            h(s)=\alpha((s^{-1}\bmod d)/d),\qquad
                    s\in H=\mathbf F_d^\times/\{\pm1\}              \tag{2}
$$
is nonzero. The finite group $H$ has odd order.

Choose an integer $k\ge1$, specified in the estimates below, and for each $s\in H$ choose $k+2$ distinct rational primes representing $s\bmod d$. Choose all these primes distinct and outside $2NMd$, using Dirichlet; call their fixed union $S$. Define $\mathcal A$ by imposing
$$
  q\equiv-1\bmod\operatorname{lcm}(4,M,N^2),\qquad
                    q\equiv-d+e\bmod e^2\quad(e\in S).             \tag{3}
$$
This is a reduced progression; denote its modulus by $F$. For $n=(q+d)/N$ every $e\in S$ divides $n$ exactly once. Moreover $2\parallel n$, $N\nmid n$, and none of the odd prime divisors of $M$ other than $N$ divides $n$. Put
$$
                \mathcal L=\{N\prod_{e\in J}e:J\subseteq S\}.        \tag{4}
$$
Each member divides $q+d$ throughout (3).

## Detecting an entire primary order with complete divisor sums

Fix a prime $p\mid q-1$ outside the finite exceptional set dividing $2Fd$ and the content of the nonzero vector $h$. Let $\lambda:\mathbf F_q^\times\to\mathbf F_p$ be a surjective index. Say that the indices at $p$ qualify if, for **each** $s\in H$, at least three distinct values of $\lambda(e)$ occur among the $k+2$ chosen primes representing $s$. This condition is independent of the orientation.

Suppose $n$ is squarefree and that the indices qualify. Write $n_0=n/\prod_{e\in S}e$. For every $s\in H$ define over $\mathbf F_p$ the quadratic polynomial
$$
       Q_s(X)=\sum_{B\mid n_0}h(sNB)
                            \bigl(X+\lambda(NB)\bigr)^2.             \tag{5}
$$
At least one has nonzero leading coefficient. Indeed the vector of those leading coefficients is a translate of the result of applying the operators $1+\tau_{\bar e}$ to $h$ for the prime divisors of $n_0$, where $\tau$ denotes translation on $H$. Each such operator is invertible: for $\tau$ of odd order $t$ the product $(1+\tau)(1-\tau+\cdots+\tau^{t-1})$ equals $2$. Choose $s$ with nonzero leading coefficient. Some fixed prime $e\in S$ of type $s$ satisfies $Q_s(\lambda(e))\ne0$, because a nonzero quadratic has at most two distinct roots.

This evaluated polynomial is the actual quadratic moment at $q$ of the divisors of $n$ whose intersection with $S$ is **exactly** $\{e\}$. For each $B\mid n_0$ the corresponding marked denominator is $NeB$. Apply the two-conductor identity of R2718 to replace its even symbol by $h(NeB)$; the index of its inverse is $-\lambda(NeB)$. Now for any subset $J\subseteq S$, the quadratic moment of all divisors of $n$ divisible by every prime in $J$ is exactly the index coordinate of $P_{q,L,d}$ for $L=N\prod_{a\in J}a$. This equality includes every divisor of $(q+d)/L$. Inclusion-exclusion therefore writes the nonzero (5) at $\lambda(e)$ as
$$
                \sum_{\{e\}\subseteq J\subseteq S}
                  (-1)^{|J|-1}(\lambda\otimes\lambda)
                           (P_{q,N\prod_{a\in J}a,d}).               \tag{6}
$$
Some tensor on the right has nonzero coordinate modulo $p$. As $C_q^{\otimes2}$ is cyclic of order $(q-1)/2$, the order of that tensor contains the entire factor $p^{v_p(q-1)}$. This argument allows different $J$ for different prime factors of the same $q-1$.

## Squarefree shifts in the single progression

The relative natural density of $q\in\mathcal A$ with $n$ squarefree is
$$
           c=\prod_{\ell\nmid Fd}\left(1-\frac1{\ell(\ell-1)}\right)
                   \ \ge\ c_0=\prod_{\ell\ge3\ {\rm prime}}
                               \left(1-\frac1{\ell(\ell-1)}\right)>0. \tag{7}
$$
At primes of $F$ this follows from (3), and the prime $d$ cannot divide $n$ for $q\ne d$. Outside $Fd$, the condition $\ell^2\mid n$ specifies one reduced residue class modulo $\ell^2$, independently for any finite list. For the tail $Y<\ell\le X^{1/4}$, Brun–Titchmarsh in the reduced class modulo $F\ell^2$ bounds the upper proportion by $O(\sum_{\ell>Y}1/(\ell(\ell-1)))$ for fixed $F$. For $\ell>X^{1/4}$ sum the elementary bounds $O(X/\ell^2+1)$ up to $\sqrt{X+d}$, which give $o(X/\log X)$. This also proves the same asymptotic on each dyadic interval. If we add $q\equiv1\bmod p$ for a fixed $p\nmid Fd(d+1)$, the corresponding squarefree density still exceeds $c_0$, since $p\nmid n$.

## All large prime factors of a typical $q-1$ qualify

Fix $\delta>1/(k+1)$. With relative density one in $\mathcal A$, **every** prime $p\mid q-1$ with $p>q^\delta$ qualifies. To prove this, suppose a type $s$ fails. Partition its $k+2$ fixed primes according to their index, into at most two sets. Within each nonempty set divide every member other than a chosen representative by that representative. The resulting list contains at least $k$ multiplicatively independent positive rational ratios. Their independence follows from the distinct prime numerators, none of which is a chosen representative. Their reductions all belong to the subgroup of $p$th powers. For $p>q^\delta$ the order of the group they generate is at most $(q-1)/p<q^{1-\delta}$.

For clarity, for any $k$ fixed independent positive rationals $a_1,\ldots,a_k$, only a density-zero set of primes $q$ can have the order of this reduced group at most $q^{1-\delta}$. For $X/2<q\le X$ take $B=\lceil 2X^{(1-\delta)/k}\rceil$. The $(B+1)^k$ products with exponents in $[0,B]$ give two equal reductions. Thus $q$ divides the nonzero numerator of some $\prod_i a_i^{v_i}-1$ with $0<\|v\|_\infty\le B$. Each such numerator has log absolute value $O(B)$, and the log of the product of their absolute values is $O(B^{k+1})=o(X)$, by the strict inequality on $\delta$. Dividing by $\log(X/2)$ proves the claim. There are only finitely many partitions of the fixed lists. This proves the simultaneous assertion without an effective Frobenius estimate.

For any fixed small $0<\delta<1/12$, on $X/2<q\le X$ in the progression one has
$$
  \operatorname{mean}\left(\sum_{p\le X^\delta} v_p(q-1)\log p\right)
                           \ \le\ (10\delta+o_F(1))\log X.          \tag{8}
$$
For $p\nmid F$ and $p^a\le X^{1/3}$ apply Brun–Titchmarsh modulo $Fp^a$ in the combined reduced progression, then divide by the dyadic prime count in (3). This gives an upper bound $10/\varphi(p^a)$ per power for large $X$. Summing with weight $\log p$ gives (8) by the classical Mertens estimate $\sum_{p\le y}(\log p)/p=\log y+O(1)$ and the convergence of the terms of degree at least two. The finitely many $p\mid F$ contribute $O_F(1)$ in this range by applying the same estimate modulo $\operatorname{lcm}(F,p^a)$ when compatible. Powers $p^a>X^{1/3}$ with $p\le X^\delta$ contribute negligibly: there are $O(X^\delta\log X)$ possibilities, each giving at most $O(X^{2/3}+1)$ integers, and each weighted by at most $\log X$.

Choose $\delta<\min(1/12,\epsilon c_0/100)$ and then fix $k$ with $1/(k+1)<\delta$ before making (3). By (7), Markov's inequality applied to (8), and the density-one multiplicative order bound, a positive lower proportion on every sufficiently large dyadic interval have $n$ squarefree, all large factors qualifying, and small-factor log sum at most $(\epsilon/2)\log X$. Hence the factor of $q-1$ supported on $p>X^\delta$ is at least $(q-1)X^{-\epsilon/2}\ge q^{1-\epsilon}$ for large $X$. Each of these primary factors is accounted for by (6). At least one prime $p>X^\delta$ occurs. A finite union and a subsequence of dyadic intervals give the asserted single member with positive upper relative density, including the assertion on its mean log order.

## A single fixed divisor condition with near-full order

In choosing the parameters, run the preceding small-prime estimate with $\epsilon/2$ in place of $\epsilon$. Fix an additional large integer $t$, to be specified from $\epsilon$. Increase the number of distinct primes chosen for each $s$ from $k+2$ to $k+t+2$. The finite list of partitions used in the multiplicative-order argument now shows that for almost all $q$ every $p>q^\delta$ dividing $q-1$ has **at least $t+2$ distinct** indices for every $s$: any partition into at most $t+1$ sets gives at least $k$ independent same-index ratios. None of the preceding divisibility or squarefree arguments depends on an upper bound for the size of the fixed progression modulus.

Consider the positive lower proportion of primes on each dyadic interval for which $n$ is squarefree, these order bounds hold, and the factors $p>X^\delta$ account for at least $q^{1-\epsilon/2}$. For each such $p$, choose, in (5), an $s$ with unit leading coefficient. At most two distinct indices are roots, so at least $t$ distinct primes $e\in S$ have a nonzero index coordinate for their **exact** single-prime slice. For each $e\in S$ call that coordinate $b_e\in\mathbf F_p$; the exact slices are disjoint. Choose $W$ by independent fair inclusions in the fixed set $S$. The coordinate of the retained unweighted sum is exactly $\sum_{e\in W}b_e$.

For at least $t$ nonzero coefficients in $\mathbf F_p$, the probability of obtaining zero is at most $O(1/\sqrt t+1/p)$, with absolute constant. Indeed condition on all but $t$ nonzero coefficients. Fourier inversion bounds the largest point probability by
$
      \frac1p\sum_{u\bmod p}\prod_{j=1}^t
                           |\cos(\pi u b_j/p)|.
$
Hölder's inequality and the permutation of residues by each $b_j$ bound this by $p^{-1}\sum_{u\bmod p}|\cos(\pi u/p)|^t$. The last sum divided by $p$ is $O(1/\sqrt t+1/p)$ by comparison with a Gaussian integral, using $|\cos(\pi x)|\le\exp(-c_1\|x\|^2)$ with distance to the nearest integer and an absolute $c_1>0$.

The expected total log weight $v_p(q-1)\log p$ of the missed factors $p>X^\delta$ is consequently $O(1/\sqrt t+X^{-\delta})\log q$, regardless of dependence between the different prime factors. Choose $t$ so this is less than $(\epsilon/4)\log q$ for large $X$. For at least half the choices of $W$, the missed log weight is at most $(\epsilon/2)\log q$. Nonzero coordinates retain the entire primary order, so these choices all give order at least $q^{1-\epsilon}$. Averaging over the finite set of masks on each dyadic interval and taking a subsequence gives one fixed $W$ with the claimed positive upper relative density. This step uses no signed weights and no multiplicities.

## The number of different detected primes

Fix a sufficiently large prime $p\nmid Fd(d+1)$. Among $q\in\mathcal A$ with $q\equiv1\bmod p$, the relative probability that the first three primes chosen for a fixed $s$ do not have three distinct indices is at most $3/p$. Indeed over $\mathbf Q(\mu_p)$ the $p$th roots of the distinct rational prime marks have independent Kummer coordinates, by valuations. The maximal abelian subfield of their compositum with $\mathbf Q(\mu_p)$ over $\mathbf Q$ is precisely $\mathbf Q(\mu_p)$: conjugation by complex conjugation acts by inversion on the odd Kummer group. Hence the cyclotomic progression field adds no Kummer restrictions, even though the primes in $S$ divide $F$. Chebotarev on degree-one primes of $\mathbf Q(\mu_p)$ gives the asserted bound, which descends since equality of indices is orientation-invariant. The conditional probability of failure over all types is at most $3|H|/p$. Intersecting with (7) gives lower density at least $c_0-3|H|/p$ for detection by (4) in this progression. Individual packet conditions need not themselves have known natural densities. The upper-density pigeonhole principle supplies the final fixed-$L$ assertion in part 2.

For a fixed finite set of large study primes $\mathcal P$, the events $p\mid q-1$ are independent in (3), with respective probabilities $1/(p-1)$ by the Chinese remainder theorem. Their count has mean $\mu_{\mathcal P}=\sum_{p\in\mathcal P}1/(p-1)$ and variance at most $\mu_{\mathcal P}$. The mean number among these factors that fail to qualify is at most $\sum_{p\in\mathcal P}3|H|/(p(p-1))$, bounded independently of the set. Given any fixed threshold, let the finite set grow so $\mu_{\mathcal P}\to\infty$; Chebyshev for the first count and Markov for the second show that a density-one set of primes has more than that threshold of qualifying factors. This remains true relatively on the positive-density squarefree subfamily. There (6) detects every qualifying factor, which proves the assertion in probability.

In comparison, finite prime support of the **whole** original tensor gives tight orders and a bounded mean log order as in R2733 whenever its stated implication applies. More elementarily, on any subprogression on which the whole tensor is zero, removing twice (1) leaves exactly its additive negative. Thus the large primary orders exhibited here record a quantitative cancellation that the complement would have to supply on such a progression. The proof does not identify a nonzero primary component of the sum with the complement restored.
