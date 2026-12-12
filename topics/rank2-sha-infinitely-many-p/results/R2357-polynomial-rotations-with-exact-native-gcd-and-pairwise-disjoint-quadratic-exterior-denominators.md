# R2357 — Polynomial rotations with exact native gcd and pairwise disjoint quadratic exterior denominators

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-polynomial-rotations-with-exact-native-gcd-and-pairwise-disjoint-quadratic-exterior-denominators.md)。以下保留全部证明正文。

# Polynomial rotations with exact native gcd and pairwise disjoint quadratic exterior denominators

Use $C=s_{225}$, $u_n=C^{(n)}(0)$, $\delta=\sqrt{-3}$ and the definitions in [the two-rotation inverse formulas](../notes/2026-12-11-two-rational-rotations-for-the-whole-factorial-defect-and-the-exact-second-inverse-on-the-ordinary-disk.md). Thus $D_{n,h}(g)$ clears the degree-$n$ prefix of the potential with additive derivatives
$$
                 u_i/(1-g^i)^h,\qquad 0<i\le n,\quad 6\mid i,
$$
in the ordinary coefficient lattice after returning to the algebraic frame. We use $h=1,2$. Write $H_n(g)$ for the first potential tested in the first lattice (unit Euler moments at split primes, ordinary coefficients at inert ones). All denominators include both places above retained split primes. A fixed finite set $S$ including the primes through 13 is deleted. Write $r_p=p-\chi_{-3}(p)$, $m_p=\lfloor n/r_p\rfloor$, $e_p=m_p+v_p(m_p!)$, and
$$
               d_p=\max(\{0\}\cup\{j+v_p(j):1\le j\le m_p\}).
$$
As before $t_p$ is the valuation of the original normalized first derivative, finite precisely when the entire usual $p$-primary group of $E_{225}$ is finite.

**Theorem.** Fix a sufficiently large absolute integer $B$. For every large $N$ there exist $O(\log N\log\log N)$ distinct integers $a\in[N^B,2N^B]$ giving rotations $g_a=(a+\delta)/(a-\delta)$ with the following simultaneous properties.

1. For every $6\le n\le N$ one has
$$
 \begin{aligned}
 \gcd_a H_n(g_a)&=\prod_{p\notin S}p^{(e_p-t_p)_+},\\
 \gcd_a D_{n,1}(g_a)&=\prod_{p\notin S,\ p\ {\rm inert}}p^{(e_p-t_p)_+},\\
 \big(\gcd_a D_{n,2}(g_a)\big)_{\rm split}
                   &=\prod_{p\notin S,\ p\ {\rm split}}p^{(d_p-t_p)_+}.
 \end{aligned}                                                       \tag{1}
$$
All three equalities persist on deleting any $\lfloor\log N\rfloor$ members.
2. At primes $p>N^8$ there is one integer $J_a$ per member with
$$
           (H_N(g_a))_{>N^8}=(D_{N,1}(g_a))_{>N^8}=J_a,\qquad
                    (D_{N,2}(g_a))_{>N^8}=J_a^2.                    \tag{2}
$$
The $J_a$ are pairwise coprime. Uniformly for the chosen members,
$$
                   \log J_a\sim \frac{B}{2\pi^2}N^2\log N.           \tag{3}
$$
In fact $\log H_N(g_a)$ and $\log D_{N,1}(g_a)$ have the same asymptotic, and $\log D_{N,2}(g_a)$ has twice this asymptotic. These are the actual denominators of the fixed curve.

The directions in this theorem can vary with $N$. The proof gives polynomial sizes even for the first-lattice and second-inverse identities, for which a direction with bad split reduction could erase the desired common exponent. It also isolates quantitatively the part of the individual height that need not reach the common divisor.

## Restricting the parameters before taking gcds

Let $A=N^B$. Use the uniform distribution on the set $\mathcal R$ of $a\in[A,2A]$, $a\equiv4\bmod6$, for which $a^2+3$ has no prime factor $\le N+1$. At 2 and 3 the progression already guarantees this. At every prime $q\ge5$ there are $\rho(q)=1+\chi_{-3}(q)$ forbidden classes. Write
$$
                 V=\prod_{5\le q\le N+1}(1-\rho(q)/q).
$$
We have $V\gg(\log N)^{-2}$ by Mertens. For every prime $5\le p\le N^8$ and **every** class modulo $p^2$ coprime in the norm condition at $p$, the number of surviving $a$ in that class is
$$
                          \asymp AV/p^2.                              \tag{4}
$$
Also $|\mathcal R|\asymp AV$. To verify this, sieve the other primes to $N+1$ on the stated progression. The densities are $\rho(q)/q$, satisfying the dimension-two upper product condition by Mertens, with or without one prime removed. For squarefree $d$ the error from counting residue classes modulo $6p^2d$ is at most $2^{\omega(d)}$. Use the upper and lower fundamental lemma of the sieve at level $(N+1)^s$ for a sufficiently large fixed $s$, as in [the two-neighbour estimate](../notes/2026-12-12-a-quarter-level-progression-estimate-for-the-physical-theta-tests-and-two-almost-prime-neighbours-of-the-extreme-rational-weights.md). The total error $O_s(N^s\log N)$ is negligible on taking $B>s+30$. The same argument without $p^2$ gives the size assertion. Only upper dimension two is needed.

For each retained $p\le N^8$, call a parameter successful if its rotation is a topological generator of the local norm-one units. The Cayley map modulo $p$ covers all nonidentity torus elements, and above each generator exactly one of the $p$ lifts fails the principal condition. By (4) success has probability $\gg\varphi(r_p)/r_p\gg1/\log\log N$. With $K_0\log N\log\log N$ independent draws, rounded up, for a sufficiently large fixed $K_0$, each such prime has more than $\log N$ successful draws simultaneously with probability tending to one. This follows from the binomial lower tail and the union bound over at most $N^8$ primes. Repetitions have probability $o(1)$.

At $p\le N+1$ all draws, including unsuccessful ones, are units. Therefore the local lower bounds in the two-rotation proof hold for every draw, and a successful draw attains them at all the prefixes simultaneously. At inert primes this follows from the integral cyclic module on the invariant component. At split primes the unit assumption is essential in the argument by approximation by powers of a topological generator. For the ordinary coefficient lattice of the first potential a successful split rotation gives a unit denominator by [the first inverse calculation](../notes/2026-12-11-a-logarithmic-family-of-rotation-denominators-with-the-exact-common-inert-defect-and-large-individual-growth.md). At $N+1<p\le N^8$ a successful draw has residual order $r_p>N$, so clears all three tests. We handle larger primes below.

## The complete cyclotomic size and the cost at small primes

Put $\alpha=a+\delta$, $\beta=a-\delta$, and $M=\lfloor N/6\rfloor$. For the homogeneous cyclotomic polynomials define
$$
 \mathcal D=\{d\ge1:d/\gcd(d,6)\le M\},\qquad
                 W_a=\prod_{d\in\mathcal D}\Phi_d(\alpha,\beta).
$$
Use the extension of $v_p$ normalized by $v_p(p)=1$; the valuation of every displayed cyclotomic factor is independent of the place over $p$ since conjugation interchanges the variables and changes at most the sign. The logarithm of its complex absolute value is therefore the sum of finite valuations times $\log p$, by the norm. We have
$$
 \sum_{d\in\mathcal D}\varphi(d)=6\sum_{j\le M}\varphi(j)
                \sim N^2/(2\pi^2).
$$
Indeed the sum of totients in the fiber $d/\gcd(d,6)=j$ equals $6\varphi(j)$ by summing over $j\mid l$ and using $\sum_{d\mid6l}\varphi(d)=6l$, then inverting. For $d>1$ the product over primitive roots $\xi$ has each factor
$$
             \alpha-\xi\beta=a(1-\xi)\big(1+O(N/A)\big).
$$
Use $1\le\Phi_d(1)\le d$ and $\Phi_1(\alpha,\beta)=2\delta$. Thus uniformly for all choices
$$
             \log |W_a|=\left(\frac{B}{2\pi^2}+o(1)\right)N^2\log N.    \tag{5}
$$

We claim that with probability tending to one, simultaneously for all draws,
$$
               \sum_{p\le N^8}v_p(W_a)\log p\le N^{3/2}.              \tag{6}
$$
This also holds with $W_a$ replaced by the full product
$$
                     Z_a=\prod_{j\le M}(\alpha^{6j}-\beta^{6j}),
$$
which is divisible by $W_a$. At 2 and 3, $\alpha,\beta$ are units. For any $n$ the valuation of $\alpha^n-\beta^n$ is $O(\log A+\log(2n))$ at these two primes. Indeed raise the ratio to a fixed power putting every unit into the deep logarithm disk, bound the valuation of this fixed power minus one by the archimedean norm of its numerator, then use the logarithm on the disk. The input is nontorsion for large $a$.

At $5\le p\le N^8$ a prime dividing $\alpha^n-\beta^n$ must be a unit place for $g_a$, since $\alpha-\beta=2\delta$. The number of parameter classes modulo $p^h$ giving valuation at least $h\ge1$ is bounded by
$$
                      \gcd(n,r_p)p^{\min(v_p n,h-1)} .
$$
Indeed the Cayley map is injective there, and this counts the $n$-torsion in the tame cyclic group times the principal units modulo $p^h$, also cyclic. The probability of each class is $O((\log N)^2(p^{-h}+A^{-1}))$ by the lower bound for $|\mathcal R|$. Only $O_B(N\log N)$ values of $h$ need be considered by the norm bound for the nonzero difference. The total contribution of the $A^{-1}$ errors to the expectation, even using at most $n$ classes, is $o(1)$ for the chosen $B$. Summing the $p^{-h}$ part costs at most
$$
              O\left((\log N)^2(1+v_p n)\frac{\gcd(n,r_p)}p\right)
$$
per $n,p$. Consequently the expectation in (6), even for $Z_a$, is $O_B(N(\log N)^6)$, since
$$
 \begin{aligned}
 \sum_{n\le N}\sum_{5\le p\le N^8}
                      \frac{\log p}{p}\gcd(n,r_p)
 &\le N\sum_{d\le N}\frac{\varphi(d)}d
            \sum_{\substack{5\le p\le N^8\\p\equiv\pm1\bmod d}}
                           \frac{\log p}p\\
 &\ll N\sum_{d\le N}\frac{(\log N)^2}{d}\ll N(\log N)^3 .
 \end{aligned}
$$
The inner sum is bounded by harmonic summation over integers in those progressions starting at 5. Markov's inequality and the number of draws prove the simultaneous assertion.

This controls the small-prime parts of the actual denominators as well. At $p\le N+1$ the map $1-\rho(g_a)$ is integral on the ordinary coefficient lattice and on the first lattice by the [rotation action on the first lattice](../notes/2026-12-11-generating-the-second-jet-lattice-by-small-prime-rotations-with-subexponential-loss.md) and the ordinary formal group coordinate. Its determinant on positive six-divisible jets is $\prod_{j\le M}(1-g_a^{6j})$. Since $C$ belongs to both lattices, the adjugate bounds the exponent of the $h$-th inverse by $h v_p(Z_a)$. At $p>N+1$ the factorials and all coordinate changes in this window are units or integral triangular isomorphisms. The unit-moment test adds no restriction, by interpolation at $N+1$ units distinct modulo $p$. At a nonunit split place the inverse scalars $1/(1-g_a^n)$ are integral at both embeddings. At a unit place the same determinant bound therefore suffices. This proves a total upper bound $2N^{3/2}$ in logarithmic size at retained primes through $N^8$ for all three denominators on the stated event.

## Disjoint exterior primes with no cancellation by the true derivatives

For $p>N^8$ the probability $p\mid W_a$ is
$$
                      \ll N^2(\log N)^2(p^{-1}+A^{-1}),                \tag{7}
$$
by the degree bound on the union of the congruences from $Z_a$. Take the list of all such primes dividing some nonzero $u_{6j}$, $1\le j\le M$. Every one of these derivatives is nonzero by [the physical positive-weight result](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). Their common fixed denominator and Gaussian upper bounds give $O(N^2)$ primes on the list. By (7), with probability tending to one none divides any $W_a$ drawn. Likewise, conditioning on one draw, the list of primes $>N^8$ of its $W_a$ has size $O_B(N^2)$ by (5). Applying (7) to each other draw and taking the union bound over all pairs shows that no such prime occurs twice, with probability tending to one.

For such a prime $p$ of $W_a$, write $d$ for the residual order of $g_a$. This is a unit place. Because $p>N$ and every index of $\mathcal D$ is at most $N$, the only cyclotomic factor hit is the one indexed by $d$. It occurs with exactly its full valuation already in $\alpha^{6j}-\beta^{6j}$ at $j=d/\gcd(d,6)$. All later multiples in the prefix give the same valuation. At the first such index the target derivative is a unit by the exclusion in the preceding paragraph. Thus the full contribution to the first inverse is $v_p(W_a)$ and to the second it is $2v_p(W_a)$. No other exterior prime can contribute. This proves (2) with $J_a=\prod_{p>N^8}p^{v_p(W_a)}$, and (3) follows from (5) and (6). Pairwise disjointness also finishes the exterior assertion of (1), simultaneously for the shorter prefixes and after any of the allowed deletions.

All the events used have simultaneous positive probability for large $N$. In particular the dominant quadratic logarithmic size in each direction can be removed entirely by taking the gcd, even though the gcd exactly preserves the native test at every depth. These size estimates alone give no lower bound on the number of primes with $t_p<\infty$.
