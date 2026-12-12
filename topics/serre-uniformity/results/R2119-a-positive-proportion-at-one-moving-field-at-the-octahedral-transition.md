# A moving Cartan field of positive weight at the quadratic conductor transition

For a non-CM $E/\mathbf Q$ with $J=j(E)\notin\mathbf Q^{\times3}$, select finitely many attained nonsplit normalizer levels $p^h$, at distinct $p>37$. Write $P$ for their product, $P_K$ for the products grouped by their actual imaginary quadratic sign fields, and $w_K=\log P_K/\log P$. Put $M=\mathbf Q(\sqrt{-3})$, $I=\mathbf Q(i)$, $k$ for the binary permutation sign field,
$$
 V=\prod_{q\ge5,\ v_q(J-1728)>0\;\mathrm{odd}}q,\qquad
 T=\prod_{q\ge5,\ 3\nmid v_qJ}q,\qquad H=10+VT.
$$

**Theorem (proved).** There are absolute constants $a,b>0$ such that, for all sufficiently large $P$, either $H\ge P^{2+b}$ or one actual field $K$ of class number greater than one satisfies $P_K\ge P^a$. With integral $J$ one may require this $K$ to lie in $kI$; there is at most one such field of class number greater than one. The latter conclusion remains true if the product of primes of odd pole order is at most $P^a$, on decreasing $a$ if necessary. The first assertion allows all denominators.

## 1. The short primes and the range of products

Suppose $P\to\infty$ and $H\le P^{2+o(1)}$. Take the actual nonprincipal cubic partition character $\gamma$ over $M$ for $M(\sqrt[3]J)$, of rational conductor away from six at most $T$. Apply [the interior reciprocal-mass theorem](R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval.md) with the norm pullback of $\chi_{-4}$ and parameter $\max(P^2,20+T)$ (bounded conductor factors may be inserted). It gives absolute $\epsilon_0,\delta_0>0$ and a set of rational split primes $q$ in $P^{\epsilon_0}<q<P^{1-\epsilon_0}$ with $\gamma(\mathfrak q)\ne1$ and $\sum 1/q\ge\delta_0$. We only use this cubic condition. Delete $q\mid B=6VT$ at cost $o(1)$ by size. Delete also all true poles. The actual Tate criterion implies $P\mid q^2-1$ at every such pole. Since the interval lies below $P$, there are at most $2^{\omega(P)}=P^{o(1)}$ such integers, costing $o(1)$ in reciprocal mass.

At any remaining prime choose one Frobenius of a degree-one good model. Its projective ternary action is even and outside the Klein four, hence its integral trace $a_q$ is nonzero modulo three. This also excludes $q$ as a coefficient, by potential supersingularity there. We have
$$
              0<|a_q|\le2\sqrt q,\qquad
              \prod_{K:\chi_K(q)=-1}P_K\mid a_q .                    \tag{1}
$$
These assertions follow from the Frobenius and cubic partition identifications in [the original fourth-power comparison](R2119-the-original-cubic-partition-character-and-the-fourth-power-of-every-noneisenstein-same-field-level.md). They also hold for every split $q\le P^\zeta$ with $q\nmid B$ and $\gamma(\mathfrak q)\ne1$, where $0<\zeta<1/4$; the Tate congruence rules out all such poles.

There are fixed $0<l<u<1$, $k_1\ge1$, and $c>0$, after passage to a subsequence, such that we retain reciprocal mass at least $c$ of the displayed primes in $P^l<q<P^u$ and
$$
                     1/2<k_1l<k_1u<1 .                               \tag{2}
$$
Indeed each point $s\in[\epsilon_0,1-\epsilon_0]$ other than $1/2$ has an integer $k_1$ with $1/2<k_1s<1$: for $s<1/2$ take $\lfloor 1/(2s)\rfloor+1$, and for $s>1/2$ take one. Removing a sufficiently small fixed neighbourhood of $1/2$ costs at most half the mass by Mertens' estimate on all rational primes. Cover the compact remainder by finitely many fixed intervals satisfying (2). Pigeonhole and pass to a subsequence. In particular all ensuing constants may be taken from finite lists depending only on the absolute mass theorem.

Choose a sufficiently small fixed $\zeta>0$ with $\zeta<l/2$, $\zeta<1/4$, $k_1u+\zeta<1$, and $20\zeta<k_1l-1/2$. Put $z=P^\zeta$. Call a prime $q\le z$ forbidden if $q\nmid B$ and it fails the split nontrivial cubic condition. Set
$$
 \rho_B=\prod_{q\mid B}(1-1/q),\qquad
 \rho=\rho_B\prod_{q\le z\ \mathrm{forbidden}}(1-1/q).
$$
The sieve below is over ordinary rational integers.

## 2. A biased family of positive mass

Choose $k_1$ distinct primes from the interval retained in (2). Their unordered products have reciprocal mass bounded below by a fixed positive constant, since repetitions in ordered choices cost $o(1)$. Multiply by any integer $m\le z^{1/3}$ prime to $B$ and all forbidden primes. Its harmonic mass is $\gg\rho\log z$: take the Euler product over all powers of allowed primes $\le z^\sigma$ with $\sigma$ small and absolute. Mertens gives the unrestricted product $\gg\log z$; deletions reduce it by at most the factor $\rho$. The expected logarithm in the resulting harmonic probability distribution is $\le\sigma\log z+O(1)$, which proves the assertion by Markov. Distinguished large primes are recoverable from the product because the cofactor is smaller than any of them.

Set $S(n)=\sum_Kw_K\chi_K(n)$. All prime factors of an integer $n$ just constructed satisfy (1). Every negative sign at $n$ has a negative prime factor, so
$$
                      \prod_{\chi_K(n)=-1}P_K\le 2^{\omega(n)}\sqrt n .
$$
Thus $S(n)\ge 1-\log n/\log P-o(1)\ge c_2$ for some fixed $c_2>0$, since $n\le P^{k_1u+\zeta/3}$ and $\omega(n)=o(\log P)$ uniformly. The family has harmonic mass $\gg\rho\log P$ inside
$$
                P^{k_1l}\le n\le P^{k_1u+\zeta/3},                   \tag{3}
$$
and all these integers are prime to $B$ and all the forbidden primes.

## 3. The rational one-dimensional comparison

Partition the forbidden primes into blocks $(z^{2^{-j-1}},z^{2^{-j}}]$. Let $U(n)$ be the product of their even Bonferroni upper truncations of orders $2j+2$, as in [the common block sieve](R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level.md). It is nonnegative, majorizes the exclusion indicator, and expands with coefficients of absolute value one on squarefree divisibilities $d\mid n$, $d\le z^8$. Write $\mathcal H(F)$ for the sum of $U(n)F(n)/n$ on (3) prime to $B$. Uniformly for distinct $K,K'$,
$$
       \mathcal H(1)\ll \rho\log P,\qquad
       |\mathcal H(\chi_K\chi_{K'})|=o(\rho\log P).                   \tag{4}
$$
For the second inequality the nonprincipal primitive rational quadratic character has conductor $\ll V\le P^{2+o(1)}$ by [the ramification restriction on Cartan fields](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md); its dyadic conductor is bounded. Use dyadic initial counts varying up to $X$ in (3) and partial summation. For each $d\le z^8$ remove the prime divisors of $B$ by squarefree Möbius inversion. There are $P^{o(1)}$ such divisors $e$. The part $e>P^\zeta$ costs $O((X/d)P^{-\zeta+o(1)})$ using $\lfloor X/(de)\rfloor\le X/(de)$. For smaller $e$ the inner character length is at least $P^{k_1l-9\zeta+o(1)}$, a fixed power above the fourth root of its conductor. The cubefree estimate in D. A. Burgess, [*On character sums and L-series II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524), after splitting into classes modulo eight as in the four-character binary witness below, gives $O((X/(de))P^{-c_3})$ with a fixed $c_3>0$, uniformly also for small conductors by periodicity. For imprimitive deletion it suffices to use the primitive character and the coprimality restriction already imposed. Summing over $d$ costs only $\sum_{d\le z^8}1/d\ll\log P$. This proves the second inequality since $\rho\gg(\log P)^{-O(1)}$.

For the principal term the integer count has main term $X\rho_B/d$ with the common deletion (all $d$ are prime to $B$); summing errors $O(2^{\omega(B)})$ per $d$ costs $O(P^{8\zeta+o(1)})$. Each block has bounded $\sum 1/q$ by Mertens, so its exact product $\prod(1-1/q)$ is bounded below absolutely, including the final small blocks. Its main-term truncation exceeds the exact product by at most $C^{2j+3}/(2j+3)!$ for absolute $C$, by the next Bonferroni term. Their upper ratios have bounded product. This proves the first inequality of (4).

On one hand §2 and nonnegativity give $\mathcal H(S^2)\gg\rho\log P$. On the other hand, expanding the square and using (4) gives
$$
             \mathcal H(S^2)\ll(\sum_Kw_K^2+o(1))\rho\log P.
$$
The bound is uniform in the number, conductors and relations of the sign characters. Therefore $\max_K w_K$ is bounded below along this subsequence. By [the quantitative class-number-one theorem](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md), along $H\le P^{2+o(1)}$ no class-number-one field can have positive limiting weight. A diagonal counterexample sequence to the first assertion would give $H\le P^{2+o(1)}$ and all other field weights $o(1)$, a contradiction. This proves the assertion for arbitrary denominators.

## 4. The integral case

The binary discriminant $d=|\operatorname{disc}k|$ is $\ll V$ times the product of primes of odd pole order, by $J-1728=c_6^2/\Delta$. Suppose $d\le VP^{o(1)}$ in a counterexample sequence and all class-number-greater-than-one fields in $kI$ have weights $o(1)$. The class-number-one theorem just used implies the total weight $w_0$ inside $kI$ tends to zero. Restrict the other characters to $G_{kI}$. By [the four-character binary witness](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md), the negative weight on every group element is $\le(1/4+\epsilon)\log(d)/\log P+o_\epsilon(1)\le1/2+o(1)$ after sending $\epsilon\downarrow0$. Its mean is $(1-w_0)/2$. Hence $S_0=\sum_{K\not\subset kI}w_K\chi_K$ on this group has mean zero, minimum at least $-o(1)$ and maximum at most one. Its second moment tends to zero by $(1-S_0)(S_0-\min S_0)\ge0$. Orthogonality identifies this second moment with the sum of squares of the masses in the distinct nontrivial restricted characters. All weights are positive, so $\max_Kw_K=o(1)$, contrary to §3. A diagonal choice of the powers and thresholds proves the stated uniform conclusion, also allowing a small positive power of $P$ in the odd pole support. There is at most one possible imaginary quadratic field other than $I$ in $kI$.
