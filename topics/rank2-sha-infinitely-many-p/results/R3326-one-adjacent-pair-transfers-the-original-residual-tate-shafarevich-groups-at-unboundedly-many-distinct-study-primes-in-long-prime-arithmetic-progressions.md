# R3326 — One adjacent pair transfers the original residual Tate–Shafarevich groups at unboundedly many distinct study primes in long prime arithmetic progressions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-adjacent-pair-transfers-the-original-residual-tate-shafarevich-groups-at-unboundedly-many-distinct-study-primes-in-long-prime-arithmetic-progressions.md)。以下保留全部证明正文。

# One adjacent pair transfers the original residual Tate–Shafarevich groups at unboundedly many distinct study primes in long prime arithmetic progressions

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Fix two independent rational points $P,Q$. Take $Y$ above the fixed exceptional primes for this curve, its CM image, and the index of the two-point lattice. For a positive integer $m\ge2$, sample arithmetic progressions of good inert rational primes
$$
             q_i=x+i d\qquad(0\le i<m),\qquad d>0 .
$$
Precisely, take the relative counting frequency among the pairs $X\le x,d\le 2X$ giving such progressions, letting $X\to\infty$ with $m$ fixed. The following limits concern these actual relative natural frequencies as $m\to\infty$. Any fixed positive box for $(x/X,d/X)$ works; one can in particular require $d$ to be at most any fixed positive fraction of $x$ by changing the box.

Put
$$
        g=\gcd(x+1,d)=\gcd(q_i+1,q_{i+1}+1),\qquad
        A_Y=\{p>Y:p\mid g\}.
$$
For every $p\in A_Y$ and every adjacent pair choose arbitrary primitive ring class characters $\eta_1,\eta_2$ of the two inert prime conductors of respective orders $p^{b_1},p^{b_2}$, where $1\le b_j\le v_p(q_{i+j-1}+1)$. Put $\eta=\eta_1\eta_2$. Let $k_p$ be $\mathbf F_p$ or $\mathbf F_{p^2}$ according as $p$ splits or is inert in $K$. Write $G_\eta$ for the usual discrete Selmer group over $K$ of the $\psi\eta$ CM line, and $\varpi$ for the coefficient uniformizer. All assertions about a pair apply simultaneously to every permitted pair of orders and primitive characters.

**Theorem.** In the above order of limits, with frequency tending to one there is a **single adjacent pair** such that at every $p\in A_Y$ the entire residual Selmer group satisfies
$$
            G_\eta[\varpi]\ \simeq\
                 k_p\otimes_{\mathbf F_p}\Sha(E/\mathbf Q)[p].
            \tag{1}
$$
The isomorphism is induced by the old Selmer quotient after the unique adjustment by the plane of $P,Q$ which makes both localizations zero. The number of distinct study primes in $A_Y$ tends to infinity in probability. In fact its limiting counting law is asymptotically normal after centering at $\sum_{Y<p\le m}1/(p-1)$ and scaling by $\sqrt{\log\log m}$. Thus for every $T$ the limiting frequency with both (1) and $|A_Y|\ge T$ is one. For the *preassigned first pair* $(q_0,q_1)$ the same conclusion with the explicit point criterion for (1) and $|A_Y|\ge T$ has limiting frequency
$$
                \prod_{p>Y}\left(1-\frac{1-u_p}{p-1}\right)>0,
          \qquad u_p=(1-p^{-1})(1-p^{-2}).
          \tag{2}
$$
This is a nonempty moving set of study primes for the same two actual conductors. In particular one can take a sequence with $Y$ and the number of different primes in each support both tending to infinity.

For a given pair and $p$, call a central value minimal when
$$
      v_p(L(1,\psi\eta)/\Omega_K)
            =\phi(p^{b_1})^{-1}+\phi(p^{b_2})^{-1}
            \tag{3}
$$
in the original fixed CM period. The limiting frequency that *some adjacent pair has (3) for every $p\in A_Y$* is
$$
                 \prod_{\substack{p>Y\\ \Sha(E/\mathbf Q)[p]\ne0}}
                              (1-1/(p-1)).
                 \tag{4}
$$
The limiting frequency that *some adjacent pair has (3) at at least one $p\in A_Y$* is
$$
                1-\prod_{\substack{p>Y\\ \Sha(E/\mathbf Q)[p]=0}}
                              (1-1/(p-1)).
                \tag{5}
$$
The set $A_Y$ is nonempty with probability tending to one, independently of the original Selmer groups. The first unconditional assertion (1) transfers a possibly nonzero socle. The positivity of (5) for arbitrarily large thresholds is still open.

## Fixed-length distribution over all prime divisors of the common modulus

Use the [supersingular and ordinary CM minima on prime constellations](../notes/2026-12-13-supersingular-inert-mark-minima-and-independent-exact-cm-central-values-along-the-same-prime-arithmetic-progressions-at-distinct-study-primes.md). At an inert $q_i\equiv-1\bmod p$, the finite localization on the two rational point classes is a row in $\mathbf F_p^2$, up to common nonzero scalar. At inert study $p$ the coefficients lie in one $\mathbf F_p$-line of $k_p$ because the cocycle of rational Frobenius is evaluated on its square. A pair of independent point rows therefore gives an isomorphism from the original rational point plane after extension to $k_p$ onto the two old finite local lines. By duality the relaxed group is the old group; the two new ramified local lines are transverse to the old lines. This remains valid with unequal primitive orders since the other inert prime is rational principal and contributes no nontrivial unramified angular multiplier. The new residual Selmer group is the kernel of evaluation at both marks, and projection to the old quotient by points is precisely (1). Conversely a pair attains (3) if and only if $\Sha(E/\mathbf Q)[p]=0$ and the two point rows span. These statements use usual finite-flat local Kummer conditions at the study prime, including at supersingular $p$, and genuine rank-zero CM values.

For fixed $m$, the exact joint law of the set $A_Y$ and its projective point rows is as follows. Each $p>Y$ is independently present with probability
$$
    \delta_{p,m}=
          \begin{cases}
             \dfrac{1}{p-1},& p\le m,\\[4pt]
             \dfrac{1}{(p-1)(p+1-m)},&p>m.
          \end{cases}
          \tag{6}
$$
Conditional on its presence the $m$ rows there have the projective distribution of independent uniform vectors of $\mathbf F_p^2$, distinguishing the zero vector. These experiments are independent across different present primes. All row conclusions only use invariant rank conditions.

First fix finitely many study primes. When $(x,d)$ is sampled modulo $p$ in the local prime-constellation density, the only disallowed residues are those with at least one $x+i d=0$. For $d=0$ there are $p-1$ allowed choices of $x$. For $d\ne0$ there are $p-m$ when $m<p$ and none when $m\ge p$. Exactly the residue $(x,d)=(-1,0)$ gives $p\mid g$. This proves each factor (6), and the Chinese remainder theorem gives independence for any finite list. The base condition that all primes be inert is imposed by $x=-1,d=0\bmod3$. It does not affect these large-prime factors. More explicitly, the ordinary prime-constellation asymptotic gives the same leading constant per locally allowable residue class of $(x,d)$ modulo the product of the specified primes, since the forms have pairwise nonproportional linear parts, the contribution at all other primes agrees by the Chinese remainder theorem, and the archimedean factors agree. The base leading constant is positive by taking $d=0$ and nonzero $x$ at any other prime.

Conditioned on any resulting finite presence/absence pattern, use the Chebotarev-constellation version at the present primes. The simultaneous Kummer translations of $P,Q$ give the full $E[p]^2$ over the old division compositum at each of them, independently across $p$. The entire translation group lies in the commutator subgroup via the old scalar $-I$. Hence refining an old Frobenius class by these rows adds no abelian congruence obstruction, and multiplies its local class density by the uniform relative translation fraction, independently at every position. This is the fixed-finite-set argument of the linked theorem, with the extra cyclotomic specifications on $(x,d)$ accounted for before applying it. One can also apply it after replacing $x,d$ by affine-linear variables for each fixed allowable congruence class. The asymptotic applies to the boxes here and the von Mangoldt weights remove with a common $(\log X)^m(1+o(1))$ factor. [Frei and Tinková, *Linear constellations in primes with arithmetic restrictions*, Theorem 1.4](https://arxiv.org/pdf/2408.17441).

We justify passing from finitely many primes to *all divisors* of $g$. Write $Z>2m+Y$. For $Z<p\le\sqrt X$ with $p\mid g$, set $x=pu-1$ and $d=pv$. The lengths of the ranges of $u,v$ are $O(X/p)$; set $R_0=X/p$. The $m$ required primes are the values of $p(u+i v)-1$. A two-dimensional upper sieve gives the uniform bound
$$
       \#\{(x,d):p\mid g,\ \text{all }x+id\text{ prime}\}
              \ll_m \frac{X^2}{p^2(\log X)^m}.
              \tag{7}
$$
Here are details of the uniformity. Sieve by primes $\ell>2m$ with $\ell\ne p$. For each $\ell$ the excluded points in $\mathbf F_\ell^2$ form $m$ distinct lines meeting at $(p^{-1},0)$, hence have cardinality $\rho(\ell)=m(\ell-1)+1$. For a squarefree sieve modulus $h$, the density is $\rho(h)/h^2$ with multiplicative $\rho$ and $\rho(h)\le m^{\omega(h)}h$. Counting lattice points in the two coordinate intervals gives an error $O_m(m^{\omega(h)}(R_0+h))$, by summing $O(R_0/h+1)$ per residue pair. The upper bound sieve of dimension $m$ applies since $\rho(\ell)/\ell^2=m/\ell+O_m(\ell^{-2})$; omission of the one prime $p>2m$ changes the product bound by a uniformly bounded factor. Take sieve level $R_0^{1/4}$ and sieve primes up to $R_0^{c_m}$ with $c_m>0$ sufficiently small. The total weighted remainder with the usual upper-sieve weights is $O_m(R_0^{3/2})$, for example by bounding the weights by $3^{\omega(h)}$ and summing the preceding error. The resulting main upper bound is $O_m(R_0^2/(\log R_0)^m)$, and $\log R_0\ge\tfrac12\log X$ throughout the range. Every prime form in the box exceeds the sieving limit. This proves (7). [Diamond–Halberstam, *A Higher-Dimensional Sieve Method*, the fundamental lemma](https://www.cambridge.org/core/books/abs/higherdimensional-sieve-method/fundamental-lemma/ADA0817360576D0B04B600E5A64DBE33).

For $p>\sqrt X$ the number of pairs with $p\mid g$ is $O((X/p+1)^2)$ before any primality restriction. Since $p\le 2X+1$, summing over even all integers in this range gives $O(X^{3/2})$. The denominator in the relative frequency is $\asymp_m X^2/(\log X)^m$ by the positive leading constant. Hence the upper relative density of a prime divisor $p>Z$ is $O_m(\sum_{p>Z}p^{-2})$, tending to zero. The countable product model (6) also has a finite set of present primes almost surely for each fixed $m$. Truncation now gives the exact distribution for the events above, including arbitrary conditions on all present primes. The implied constants in the sieve are allowed to depend on $m$: its use precedes the limit in $m$.

## The large-length limit and a single shared adjacent pair

For $p>m$ the total activation probability tends to zero with $m$. Indeed
$$
 \sum_{p>m}\delta_{p,m}\ \ll\
     \sum_{j\ge1}\frac1{(m+j-1)(j+1)}
                       \ll\frac{\log(2m)}m .
 \tag{8}
$$
For $p\le m$ the independent Bernoulli parameters have stabilized at $1/(p-1)$. Construct one probability space for these stabilized variables for all $p>Y$, and call their random support $\mathcal A$. The divergent sum $\sum_p 1/(p-1)$ and independence give $|\mathcal A|=\infty$ almost surely. On the other hand
$$
        \mathbf E\sum_{p\in\mathcal A}\frac1p
               =\sum_{p>Y}\frac1{p(p-1)}<\infty.
$$
This implies $\sum_{p\in\mathcal A}1/p<\infty$ almost surely. For the count itself, the sum of the Bernoulli means up to $m$ is the stated centering. Its variance differs from the mean by a bounded quantity, since the squares of the parameters are summable, and is asymptotic to $\log\log m$. The bounded independent summands satisfy Lindeberg's condition. The normal limit therefore follows, with (8) removing the remaining primes. In particular its lower tail below any fixed $T$ has probability tending to zero.

Independently at every $p\in\mathcal A$ sample a sequence of independent uniform rational point rows in $\mathbf F_p^2$. Conditional on $\mathcal A$, any specified pair of positions spans at every such $p$ with probability
$$
                   U(\mathcal A)=\prod_{p\in\mathcal A}u_p>0
                   \qquad\text{almost surely},
$$
because $1-u_p=O(1/p)$. Disjoint pairs of positions give independent events even on this infinite support, conditional on $\mathcal A$. Thus at least one of $(0,1),(2,3),\ldots$ passes all of these infinitely many point tests almost surely. Restricting to $p\le m$ only weakens the requirements, and the probability of any activity at $p>m$ in the actual finite-length model is bounded by (8). By dominated convergence, the probability that one of the first $\lfloor m/2\rfloor$ disjoint adjacent pairs passes all the actual tests tends to one. Since the common modulus of every adjacent pair is *exactly* $g$, this gives a single pair with (1) at every one of its large common prime divisors. The isomorphisms for different characters are obtained by the same old kernel at a given $p$. For the first pair alone, the expectation of $U(\mathcal A)$ is the product (2). Imposing $|A_Y|\ge T$ changes that limiting frequency by zero, by the unconditional lower-tail result. To obtain the asserted sequence take increasing fixed $Y,T$, then choose $m$ and finally $X$ successively large; each required event has positive natural frequency for sufficiently large fixed $m$.

Set $\mathcal G=\{p>Y:\Sha(E/\mathbf Q)[p]=0\}$. On the event that some adjacent pair passes the point tests at all present primes, the same pair attains all of the genuine lower bounds if every present prime belongs to $\mathcal G$. A prime outside $\mathcal G$, once present, prevents (3) for every pair. The probability of a discrepancy between the all-prime minimum event and $A_Y\subseteq\mathcal G$ therefore tends to zero. Using the independence and (8) gives (4). On the same point-test event, the existence of a minimum at even one present prime is exactly $A_Y\cap\mathcal G\ne\varnothing$. This gives (5). In particular (4) is positive exactly when the reciprocal sum over the bad study primes above $Y$ converges, whereas (5) is positive exactly when the tail contains a good study prime. Neither conclusion has an empty-support density in the long-progression limit.

The [single split-conductor counting formula](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md) has activation probabilities of order $p^{-2}$, so a nonempty far tail is infrequent. The arithmetic progressions used here eventually force their common difference to be divisible by each fixed small prime. This changes the activation law to $1/(p-1)$, while the extra probability of point failure remains $O(1/p)$ conditional on activation. The two distinct summability properties give the unbounded simultaneous statement (1).
