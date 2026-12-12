# The conductor of every even sign and the gap between two large actual fields

Let $E/\mathbf Q$ be non-CM. Select any nonempty group of attained nonsplit-normalizer levels at distinct primes $p>37$, and group them by actual quadratic rotation fields $K$. Write $P_K$ for their product at $K$, $D_K$ for the absolute field discriminant, and
$$
 R=\prod_{\substack{q\ge5\\ q\mid D_K\ {\rm for\ some}\ K}} q ,
 \qquad
 V=\prod_{\substack{q\ge5\\ v_q(j(E)-1728)>0\ {\rm odd}}}q .
$$
Let $G$ be the Galois group of the selected fields together and $r=\dim_{\mathbf F_2}G$. For a nontrivial even character $\lambda$ of $G$ use its primitive conductor $D_\lambda$ and put
$$
         W_\lambda=\min_{\lambda(g)=-1}
                   \prod_{\chi_K(g)=-1}P_K ,
         \qquad U=\min_K P_K .
$$

**Theorem (proved).** For any $\epsilon>0$, if $r\ge2$ then
$$
            V\ge R\gg_\epsilon U^{(2-2^{2-r})\,8\sqrt e-\epsilon}. \tag{1}
$$
If $R\le X^A$, all $P_K\ge X^\eta$, and $W_\lambda\ge X$ for some $X\ge2$ and fixed $A,\eta>0$, then
$$
                     D_\lambda\gg_{A,\eta,\epsilon} X^{8\sqrt e-\epsilon}.
                                                                    \tag{2}
$$
The rank may grow. No hypothesis is needed on the cube class of the invariant, the denominator, or the class numbers.

In particular, for two distinct fields with products $P_1\ge P_2$, one always has $V\gg_\epsilon P_2^{8\sqrt e-\epsilon}$. Moreover if $D_1D_2\le P_2^A$, then the **real quadratic field** given by their product sign has discriminant $\gg_{A,\epsilon} P_2^{8\sqrt e-\epsilon}$. Even very large common ramified factors have been removed from this last lower bound.

## 1. A power bound on split trace-zero primes

Fix $0<\alpha<\beta<2$. Work under the assumptions of (2), and let $X\to\infty$. Uniformly over the selected $K$, consider rational primes $X^\alpha<q<X^\beta$ split in $K$ with a residue-degree-one good model giving integer Frobenius trace zero. Their reciprocal sum is
$$
                          O_{A,\eta,\alpha,\beta}(X^{-\delta})       \tag{3}
$$
for some $\delta>0$ depending only on these fixed parameters.

Indeed $D_K\le24R$. If $K$ has class number greater than one, the [enhanced class-discriminant bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) gives $P_K\le X^{O_A(1)}$ for large $X$. If it has class number one and $P_K>X^{13}$ then $4q^6<P_K$ so there is no such trace by [the principal split-prime argument, §1](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md). Thus we may assume $N=P_K\le X^B$ for a fixed $B=B(A)$.

Use the joint twelfth-power ideal character at all these attained levels, as in [the angular sparsity lemma](R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md), with the diagonal identification chosen separately for each coefficient. Project its values to
$$
            \prod_{p^h\Vert N}
            (\mathcal O_K/p^h)^\times/(\mathbf Z/p^h)^\times
$$
and let $H$ denote its image.
On principal ideals the character gives twelfth powers, so by the Chinese remainder theorem and inertness of all $p\mid N$,
$$
          |H|\ge\prod_{p^h\Vert N}\frac{(p+1)p^{h-1}}{12}
                 \ge N^{1-o(1)}\ge X^{\eta/2}.
$$
Every character of $H$ gives a Hecke character of conductor dividing $N\mathcal O_K$, and trace zero forces the identity of $H$ at a prime above $q$. Such a split $q$ cannot itself divide $N$.

To quantify the product argument of the angular lemma, take a dyadic interval $Q<q\le 2Q$ in the stated range, truncating it at the endpoints and taking $Q\ge X^\alpha/2$. For each qualifying prime choose one such prime ideal. Let $L_Q$ be their number. Take $k$ a large fixed positive integer. Ordered products with repetitions have multiplicity at most $k!$ by unique ideal factorization and have trivial image. Count with a fixed smooth nonnegative majorant of $[1,2^k]$ supported in $(1/2,2^{k+1})$ at scale $Q^k$ in norm. Averaging all characters of $H$ and deleting primes over $N$ gives
$$
      L_Q^k\ll_k Q^k\log(2Q)/|H|+Q^{k/2}X^{C(A)}.
$$
For the principal term use the divisor majorant on rational norms. For each nonprincipal term use the degree-two Hecke convexity and Mellin bound of the angular lemma without sieve weights: $D_K N^2\le24 X^{A+2B}$ and the deleted inverse factors cost $N^{o(1)}$ on the central line. There is no factor $|H|$ in the error because of averaging. Taking $k\alpha/2>C(A)+\eta+1$ and summing the dyadic bounds for $L_Q/Q$ proves (3).

## 2. All even characters at once

Discard the primes of $6R$ at cost $O_A(X^{-\alpha}\log X)$. True poles have reciprocal mass $o(1)$ in the interval: with $P=\prod_K P_K\ge W_\lambda\ge X$ they satisfy $P\mid q^2-1$. There are none if $P>X^4$, and otherwise the $2^{\omega(P)}$ possible residue classes each cost $O(P^{-1/2}+P^{-1}\log X)$.

At any remaining prime with $\lambda(q)=-1$, both signs occur among the fields since $\lambda$ is even. A degree-one good-model trace has to vanish. If $q$ is itself a selected coefficient this follows by potential supersingularity. Otherwise the trace is divisible by the whole negative product, at least $X$, whereas $2\sqrt q<X$ for large $X$. These are the same local assertions as in [the biquadratic trace test](R2119-a-biquadratic-norm-test-for-true-traces-at-eisenstein-inert-primes.md). To obtain a positive field for applying (3) it is enough to look among a basis of the selected signs. Indeed complex conjugation is negative on every basis member, so a pattern negative on all of them is excluded. The basis has cardinality $O_A(\log X)$ since the discriminants divide $24R$. Thus (3) gives reciprocal mass $o(1)$ for these negative primes even after the union.

Apply [the negligible-mass Vinogradov bound](R2119-the-burgess-vinogradov-bound-with-negligible-negative-prime-mass.md) with $u=2$ to get (2), by taking a counterexample sequence if necessary.

## 3. Averaging

We have $R\mid V$ by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). If $R>U^{30}$ then (1) is immediate. Otherwise take $X=U$, $A=30$, $\eta=1$ and apply (2) to every nontrivial even character with error exponent $\epsilon/2$. The conductor product over the $2^{r-1}-1$ characters is at most
$$
                      24^{2^{r-1}-1}R^{2^{r-2}},
$$
by the quadratic inertia restriction at each prime greater than three. This proves (1), since $(2^{r-1}-1)/2^{r-2}=2-2^{2-r}$. The two-field assertion follows also when some large prime dividing both discriminants cancels in their product character.
