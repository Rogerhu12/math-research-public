# R3086 — A square-root bound for all large primary factors of the complementary twists and growing families of clean study-prime axes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-square-root-bound-for-all-large-primary-factors-of-the-complementary-twists-and-growing-families-of-clean-study-prime-axes.md)。以下保留全部证明正文。

# A square-root bound for all large primary factors of the complementary twists and growing families of clean study-prime axes

Let $A=389{\rm a}1$. Use the [two sets of primes selected by the independent point localizations](../notes/2026-12-13-two-complementary-prime-twist-classes-for-389a1-with-a-clean-ramified-axis-and-opposite-parities-of-all-local-breaks.md). In both sets retain ordinary nonanomalous primes for $A$ with surjective residual image, and omit a fixed finite initial segment. Denote the resulting sets by $\mathcal P_1,\mathcal P_2$; each still has natural density $1/32$. For every $q\in\mathcal P_1,r\in\mathcal P_2$ all three twists with discriminants $-q,-r,qr$ have analytic rank zero. In this note $p$ denotes the study prime and may itself be a member of one of these two sets.

There is a fixed $C$ such that, uniformly for these discriminants,
$$
     \prod_{\ell>C}\#\Sha(A^d/\mathbf Q)[\ell^\infty]
                       \ \ll_{A,\varepsilon} |d|^{5/6+\varepsilon}.       \tag{1}
$$
Each factor is a square. In particular every prime divisor of this product is $\ll_{A,\varepsilon}|d|^{5/12+\varepsilon}$. The two primes in a product $d=qr$ may vary independently. The estimate clears **all** study primes beyond the bound together, including $q$ and $r$ themselves if they exceed it.

Here are resulting ranges for genuine anticyclotomic directions. All cutoffs below are for fixed positive $\eta$ small enough that the displayed exponents are positive. They are independent of the auxiliary primes.

* For every sufficiently large $p\in\mathcal P_2$ all $q\in\mathcal P_1$ up to $p^{7/5-\eta}$ give the three whole-primary vanishings of the preceding note, now simultaneously for all primes $\ell\ge p$. There are $\asymp_\eta p^{7/5-\eta}/\log p$ distinct $q$-axes. For **each** such $p$, almost every $q\in\mathcal P_1$ in $[Q,2Q]$, $Q=p^{2-\eta}$, still gives all three vanishings for every $\ell\ge p$.
* For almost every $p\in\mathcal P_2\cap[P,2P]$ the same simultaneous vanishings hold with $\ell\ge P$ for almost every $q\in\mathcal P_1\cap[Q,2Q]$ at $Q=P^{3-\eta}$. One may require $p\nmid h(\mathbf Q(\sqrt{-q}))$ in this assertion. Here and below “almost every” means relative exceptional proportion tending to zero. Thus the two integral fiber bounds and the opposite local conductor parities of the preceding note hold on these pairs as well.
* For any large threshold $P$, form the two sets of vertices $\mathcal P_1\cap[Y,2Y]$ and $\mathcal P_2\cap[Y,2Y]$. Every cross pair has the three simultaneous vanishings for all $\ell\ge P$ if $Y=P^{6/5-\eta}$. If $Y=P^{4/3-\eta}$, deleting $o(Y/\log Y)$ vertices suffices to recover **every** cross pair between the survivors. If $Y=P^{2-\eta}$, the proportion of good cross pairs still tends to one. In particular one may take two distinct study primes of size $P$ in these statements, or the full set above the same threshold. When working with a specified study prime $p\ge P$ on the unramified axes, the at most one vertex equal to $p$ can be omitted.

## Bounding the actual large-primary cofactor

All three $2$-Selmer and central nonvanishing assertions are from the complementary twist construction. For an ordinary marked $\ell\mid d$, the rank-zero additive-prime BSD formula is [Banwait–Huang, Proposition 2.9(1)](https://arxiv.org/html/2601.16044v3). For good primes $\ell\nmid 389d$, the ordinary and supersingular cases of the same proposition apply: for the supersingular case the twisting field has discriminant coprime to $389\ell$, and we take $\ell>3$. We omit $389$ in $C$. Irreducibility for the marked ordinary primes holds by construction. Galois twists preserve it whenever it is needed. Gross–Zagier–Kolyvagin gives finiteness of the whole individual groups in (1). Their $\ell$-parts have square order by the Cassels pairing.

Use the positive absolute values of the real and imaginary period generators of $A$ and choose a single positive integer $M$ from its integral modular symbols. For each $d$ as above the positive number
$$
             I_d=M\sqrt{|d|}\,L(A^d,1)/\Omega_A^{\operatorname{sgn}(d)}
                    \tag{2}
$$
is a nonzero integer. This follows by applying the quadratic Gauss sum to the signed modular symbols, as in the preceding note. The normalized real Néron period of the twist differs from $\Omega_A^{\operatorname{sgn}(d)}/\sqrt{|d|}$ by a rational factor whose prime support is bounded independently of $d$. To check the uniformity, use a fixed short model away from $2,3$ with the same minimal differential up to a $2,3$-unit-supported factor. At a new prime dividing $d$ its twist has discriminant valuation six and is minimal; at a good prime outside $d$ it stays minimal. At $389$ its discriminant valuation stays one. The real component index in the period comparison has order at most two. Tamagawa factors have prime support bounded independently of $d$, since there is multiplicative discriminant valuation one at $389$, good reduction outside $389d$ and additive reduction with component number at most four at the odd factors of $d$. Rational torsion has uniformly bounded prime support. On increasing $C$ to include the prime divisors of $M$ and the fixed period and torsion factors, these facts and the rank-zero BSD formulas show that
$$
          \prod_{\ell>C}\#\Sha(A^d/\mathbf Q)[\ell^\infty]\quad
                                      \text{divides } I_d.              \tag{3}
$$
In fact the valuations agree prime by prime above $C$.

The weight-two newform of $A$ has squarefree level $389$ and trivial nebentype. [Petrow–Young, Corollary 1.2](https://arxiv.org/abs/1608.06854) gives $L(A^d,1)\ll_{A,\varepsilon}|d|^{1/3+\varepsilon}$ for a primitive real character, including composite conductor $qr$. Substitution in (2) proves (1). Since the rank is zero, the usual $\ell^\infty$-Selmer group is the $\ell$-primary Tate–Shafarevich group. If $d=pq$ with $q\le p^{7/5-\eta}$, then $|d|^{5/12+\varepsilon}=o(p)$ on choosing $\varepsilon$ sufficiently small. The same holds for $|d|\le 4Y^2$ at $Y=P^{6/5-\eta}$, relative to $P$. This proves the two every-pair ranges.

## Simultaneous large-primary exceptions from the quadratic large sieve

For odd fundamental discriminants $|d|\asymp D$ prime to $389$, the following two bounds suffice:
$$
 \sum_d |L(A^d,1)|^2\ll_{A,\varepsilon}D^{1+\varepsilon},\qquad
 \sum_{\substack{q\in[Q,2Q]\\q\ \mathrm{prime}\\q\ne p}}
               |L(A^{pq},1)|^2\ll_{A,\varepsilon}(pQ)^{1+\varepsilon}.
                    \tag{4}
$$
In the second sum restrict to the odd fundamental discriminants under consideration, with $p$ a fixed odd prime away from $389$. To verify the bounds, the approximate functional equation for the fixed weight-two form reduces the central value to smoothed sums of its unitary coefficients $\lambda(n)\chi_d(n)/\sqrt n$, of length $\ll (pQ)^{1+\varepsilon}$ in the second case, and $\ll D^{1+\varepsilon}$ in the first. The two dual sums are bounded separately, so signs cause no restriction. After a dyadic decomposition in $d,n$, Mellin inversion of the smooth weight on the dyadic block removes dependence on $|d|$; the factor $|d|^{it}$ has absolute value one and rapidly decaying Mellin tails absorb the costs into the displayed $\varepsilon$. A smooth cutoff outside the stated length gives an arbitrarily small error. In the second case $\chi_p(n)$ is absorbed into the coefficients. Here $p,q\equiv7\bmod8$ in the application, so $\chi_{pq}$ is the product of the two primitive quadratic characters of discriminants $-p,-q$.

For completeness, write $n=b^2m$ with $m$ squarefree. At fixed $b$, the factor $\chi_d(b)^2$ is an indicator in $d$ which can be discarded after taking absolute square. For a dyadic block of length comparable to $N$, the square norm of the coefficients in $m$ is $\ll N^{\varepsilon}/b^2$ by Deligne's divisor bound. [Heath–Brown's real-character large sieve, Theorem 1](https://doi.org/10.4064/aa-72-3-235-275) supplies the factor $(H+N/b^2)(HN)^\varepsilon$, where $H$ bounds the varying character conductor ($D$ or $2Q$). Factors at two are removed by splitting the parity of $m$ and the character discriminant classes modulo eight. The triangle inequality in the square-mean norm and $\sum_{b\le\sqrt N}1/b\ll\log(2N)$ then bound the mean square by $(H+N)(HN)^{O(\varepsilon)}$. This gives (4) after decreasing $\varepsilon$ in the intermediate cutoffs. This proof keeps a uniform constant for the extra fixed factor $p$ in the second sum.

If any $\ell\ge P>C$ divides one of the groups for a clean discriminant $d$, (2)–(3) and the square order imply $L(A^d,1)\gg_A P^2/\sqrt{|d|}$. A single inequality marks exceptions for the entire half-line $\ell\ge P$, including its additive study primes. It follows from the first bound in (4) that the number of exceptional clean $d$ in $|d|\asymp D$ is
$$
                       \ll_{A,\varepsilon} D^{2+\varepsilon}/P^4.       \tag{5}
$$

First hold $p\in\mathcal P_2$ fixed, put $P=p$, and vary $q\in\mathcal P_1\cap[Q,2Q]$. By the second bound of (4) the number of $q$ with an exceptional product $pq$ is $\ll_{A,\varepsilon}(pQ)^{2+\varepsilon}/p^4$. For the vertex $-q$, (5) gives $\ll Q^{2+\varepsilon}/p^4$ exceptions, and $-p$ is cleared pointwise by (1). Since there are $\sim Q/(32\log Q)$ eligible $q$, the total relative exception tends to zero at $Q=p^{2-\eta}$. At this scale $h(\mathbf Q(\sqrt{-q}))\ll\sqrt Q\log Q<p$ without removing any vertex.

Now vary both $p\in\mathcal P_2\cap[P,2P]$ and $q\in\mathcal P_1\cap[Q,2Q]$. Their products are distinct, since the two sets are disjoint. With $D\asymp PQ$, (5) bounds the number of pairs exceptional for the product by $(PQ)^{2+\varepsilon}/P^4$ times a constant. Their relative proportion is $\ll (PQ)^{O(\varepsilon)}Q/P^3$. At $Q=P^{3-\eta}$ this tends to zero. Exceptions for the individual $-q$ have relative proportion $\ll Q^{1+O(\varepsilon)}/P^4$, and $-p$ is again pointwise clean. To retain the full local angular quotient, exclude $p\mid h(\mathbf Q(\sqrt{-q}))$. For each $q$ this class number is $O(\sqrt Q\log Q)<P^2$, so at most one prime in $[P,2P]$ divides it. This further exclusion has relative size $O(\log P/P)$. The elementary mean-value inequality now gives the stated almost-every-$p$, almost-every-$q$ result. The other required local ordinary-control conditions depend on $A,p$ alone here. At $q$ the original curve has good reduction. The old place $389$ is inert in both imaginary fields.

Finally suppose $q,r\in[Y,2Y]$ are in opposite sets and $p$ need not be either vertex. Exceptional products give $\ll Y^{4+O(\varepsilon)}/P^4$ edges and exceptional negative single-prime discriminants give $\ll Y^{2+\varepsilon}/P^4$ vertices. At $Y=P^{2-\eta}$ the former count is $o((Y/\log Y)^2)$ and the latter $o(Y/\log Y)$. At $Y=P^{4/3-\eta}$ the former is already $o(Y/\log Y)$. Delete an endpoint of each exceptional edge and the exceptional vertices to obtain the full surviving rectangle. At all these scales $h(\mathbf Q(\sqrt{-q})),h(\mathbf Q(\sqrt{-r}))<P$ for large $P$, directly by the class number bound. The separate physical dihedral towers from distinct imaginary prime discriminants are jointly independent: the finite direct product assertion follows by induction since any common nontrivial Galois quotient with a new dihedral tower would give its unique quadratic subfield inside the preceding product, whose quadratic characters are generated by its distinct old ramified discriminants. The full pairwise usual-primary assertion concerns opposite vertices; it imposes no vanishing on untested higher products.

The complete family at these scales uses a single fixed original curve and bounds on actual finite groups. It supplies many independent quadratic fields at the same study prime with vanishing auxiliary usual Selmer groups. It leaves the trivial quadratic-character summand $S_p(A/\mathbf Q)$ in each such comparison.
