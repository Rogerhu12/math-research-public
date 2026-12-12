# R2646 — A fixed inert ray detects the actual fundamental unit for a positive density subsequence of prime-discriminant real quadratic fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-fixed-inert-ray-detects-the-actual-fundamental-unit-for-a-positive-density-subsequence-of-prime-discriminant-real-quadratic-fields.md)。以下保留全部证明正文。

# A fixed inert ray detects the actual fundamental unit for a positive density subsequence of prime-discriminant real quadratic fields

Let $\Sigma$ be any set of rational primes $p\equiv1\bmod4$ of positive upper natural density $\gamma$ among all primes, $F_p=\mathbf Q(\sqrt p)$, and $\epsilon_p$ a fundamental unit of $F_p$. For $q\equiv2\bmod3$ let $G_q$ be the set of $p$ for which $q$ is inert in $F_p$ and $\epsilon_p$ is a noncube in $\mathbf F_{q^2}^{\times}$ at that place. Inversion or sign of the fundamental unit does not change $G_q$.

For all sufficiently large such $q$ the set $\Sigma\cap G_q$ has positive upper prime density. In fact
$$
       \liminf_{\substack{q\to\infty\\q\equiv2\bmod3}}
                         \overline d(\Sigma\cap G_q)\ \ge\ \gamma/3.               \tag{1}
$$
More generally, for any fixed $t$ and distinct $q_i\equiv2\bmod3$,
$$
      \liminf_{\min_i q_i\to\infty}
             \overline d\left(\Sigma\cap\bigcap_{i=1}^tG_{q_i}\right)
                     \ \ge\ \gamma\,3^{-t}.                                      \tag{2}
$$
There is a common sequence $X_j\to\infty$ along which $\Sigma$ has density $\gamma$ and all the indicated finite-intersection densities exist. With these subsequence densities in place of $\overline d$, the limit on the left of (2) exists and equals $\gamma\,3^{-t}$. The order of the two limits matters. The assertion fixes any auxiliary tuple before varying $p$.

Choose any fixed orders $m_i\ge1$ for the tame $3$-primary residue groups; the primes $q_i$ can be taken in the progressions $v_3(q_i+1)=m_i$. For every sufficiently large distinct tuple in these progressions, on a set of $p\in\Sigma$ of positive upper density one has
$$
 \ker\left(\operatorname{Cl}_{q_1\cdots q_t}(F_p)[3^\infty]
                 \longrightarrow\operatorname{Cl}(F_p)[3^\infty]\right)
       \simeq\bigoplus_{i\ne i_0}\mathbf Z/3^{m_i}\mathbf Z,\qquad
             m_{i_0}=\max_i m_i.                                                  \tag{3}
$$
In particular a single ray gives an isomorphism on entire $3$-primary groups. Taking $\Sigma$ to be the prime-discriminant class-number indivisibility set of Belabas–Fouvry gives the right side of (3) as the **entire** ray $3$-group for these primes. This uses their published positive lower bound for primes $p\equiv1\bmod4$. It assumes no class-number indivisibility theorem in a further prescribed progression. [Belabas–Fouvry, Corollary 1.1](https://www.math.u-bordeaux.fr/~kbelabas/research/duke.pdf)

## The cubic field attached to the actual fundamental unit

Write $\nu=N_{F_p/\mathbf Q}(\epsilon_p)=\pm1$ and take a real cube root $\alpha^3=\epsilon_p$. The element $z=\alpha+\nu/\alpha$ satisfies
$$
                       z^3-3\nu z-\operatorname{Tr}_{F_p/\mathbf Q}(\epsilon_p)=0.
                                                                                \tag{4}
$$
This cubic is irreducible: if any root were rational, upon choosing the corresponding cube root of $\epsilon_p$ its quadratic equation with product $\nu$ and this rational trace would place that cube root in a quadratic field. The field must contain $\epsilon_p$ and hence must equal $F_p$. A fundamental unit is not a cube there. The polynomial discriminant is $-27(\operatorname{Tr}(\epsilon_p)^2-4\nu)$, with square class $-3p$. Thus its non-Galois cubic field $M_p$ has normal closure with group $S_3$ and quadratic resolvent $\mathbf Q(\sqrt{-3p})$.

The compositum $F_p(\omega,\alpha)$, $\omega^2+\omega+1=0$, contains the normal closure. Its degree is $12$ for $p>3$, since the noncube remains a noncube under an extension of degree two. Away from $3,p$ its constituent radical algebra is unramified, because $\epsilon_p$ is a unit and the derivative of $x^3-\epsilon_p$ is a unit at each of its roots there. At $p$ the quadratic resolvent is ramified, while the degree-three radical step is unramified over $F_p(\omega)$; inertia in the $S_3$ group is therefore a transposition. It contributes discriminant exponent one. The $3$-adic discriminant exponent of a cubic local algebra belongs to a fixed finite set. Consequently
$$
                     \operatorname{disc}(M_p)=s p                              \tag{5}
$$
for $s$ in a fixed finite set of negative integers supported at $3$. No bound for the size of the fundamental unit is being used.

For $q>3$, $q\ne p$, $q\equiv2\bmod3$, the following are equivalent:
$$
       p\in G_q\quad\Longleftrightarrow\quad
             \operatorname{Frob}_q(M_p)\text{ is a three-cycle}.                  \tag{6}
$$
An even Frobenius means $q$ is split in the resolvent, hence inert in $F_p$ because it is inert in $\mathbf Q(\omega)$. In that case the residue field of $F_p(\omega)$ at $q$ is $\mathbf F_{q^2}$. Frobenius squared is the cubic Kummer action there, nonidentity exactly when the reduction of $\epsilon_p$ is a noncube. The cubic Kummer subgroup maps injectively to the normal closure of (4): a nontrivial rotation permutes the three distinct values of $z$. This proves (6), in both directions.

## Counting exceptional prime discriminants for finite lists

For any fixed number $k$ of disjoint ordered $t$-tuples of distinct primes $q\equiv2\bmod3$, consider at a cubic field of discriminant $sp$ the $k$ indicators that every prime in the corresponding tuple has three-cycle Frobenius. For every fixed $\delta>0$ there are constants $C,c_\delta>0$ independent of the chosen lists (for fixed $t$) such that, when the sum of the reciprocals of all selected primes is at most one, the number of rational primes $p\le X$ with
$$
       \left|k^{-1}\sum_{\text{tuples}}\mathbf1_{\{p\in\cap G_q\}}
                          -3^{-t}\right|>\delta
$$
is at most $C\exp(-c_\delta k)X/\log X+o_{\rm list}(X/\log X)$. It suffices to count all cubic fields in (5) with the exceptional local patterns; an exceptional fundamental unit supplies its own such field.

Here are details of the upper bound. For a fixed $s$, use the local-specification cubic-field count at $Y=|s|X$ as in [R2634](R2634-a-fixed-cubic-twist-with-two-dimensional-three-selmer-has-all-five-native-sextic-shifts-zero-at-infinitely-many-primes.md). At each selected prime, conditional on being unramified, the local masses for three-cycle, identity, and transposition are $1/3,1/6,1/2$. The different primes factor. Unramifiedness holds for every target field except the finite set of $p$ in the list. To get the prime upper bound sieve the discriminant by all primes $v\le Y^{1/100}$ away from the selected ones and $3$. The local divisibility density is $(v^{-1}+v^{-2})/(1+v^{-1}+v^{-2})$. The missing primes change the upper sieve constant by an absolute factor since their reciprocals sum to at most one. A sieve level $Y^{1/30}$ is sufficient: for $d$ square-free up to that level the specified count has error $O_{\rm list}(Y^{7/9+\eta}d^{16/9+\eta})$ by the published local-specification theorem; its secondary term is $O_{\rm list}(Y^{5/6}d^\eta)$ since each additional ramification factor in the local table is $O(1/v)$. Both can be summed over the level, with divisor-function weights, to $O_{\rm list}(Y^{1-\eta_0})$ for sufficiently small fixed $\eta>0$. The dimension-one upper sieve thus bounds each fixed pattern by $C_s X/\log X$ times its product of conditional masses plus $o_{\rm list}(X/\log X)$. Dropping the product of unramified probabilities only increases the bound. The finitely many fields for study primes below the sifting limit can be handled directly here by discarding those study primes before applying the upper sieve. [Taniguchi–Thorne, Theorem 6.2 and local tables](https://arxiv.org/pdf/1102.2914)

For the product of conditional masses the indicators for disjoint tuples are independent Bernoulli variables with mean $3^{-t}$. The elementary exponential-moment bound gives the displayed exponential tail after summing the exceptional patterns and the fixed $s$. Uniformity of the error in the prime list is unnecessary: throughout, the entire list is fixed before $X\to\infty$.

Choose a sequence giving the upper density $\gamma$ of $\Sigma$ and pass to a diagonal subsequence on which the densities of $\Sigma$ intersected with each of the countably many finite-tuple events converge. Write $d_*$ for these limits. If along infinitely many $t$-tuples with minimum prime tending to infinity one had $d_*(\Sigma\cap\cap G_q)>(3^{-t}+\epsilon)\gamma$, one could select arbitrarily long disjoint lists of those tuples with total reciprocal sum at most one. Averaging their individual limiting densities gives more than $(3^{-t}+\epsilon)\gamma$. On all but a set of upper density $C\exp(-c_{\epsilon/2}k)$ the average indicator is at most $3^{-t}+\epsilon/2$, contradicting this lower bound for large $k$. The same argument with the lower tail excludes values below $(3^{-t}-\epsilon)\gamma$. This proves the double-limit assertion, hence (1) and (2). In particular the result also holds for a specified infinitely thin unbounded family of auxiliary tuples.

## Whole ray groups and the mixed isogeny Selmer of the Fermat curve

At the indicated inert primes the $3$-part of the residue multiplicative group is cyclic of order $3^{m_i}$. A noncube maps to a generator of that part. The ray exact sequence gives the $3$-primary kernel as the product of these cyclic groups modulo the projected image of the unit group. The signs have trivial projection, and the one fundamental unit generates a diagonal cyclic subgroup which projects surjectively to each factor. Eliminate any factor of maximal order to obtain (3). Narrow and ordinary choices yield the same $3$-primary assertion. The involution of $F_p/\mathbf Q$ acts by inversion on each residue $3$-part because $q_i\equiv-1\bmod3^{m_i}$. It acts by inversion on the ordinary class group as well, so the whole ray $3$-group in (3) is anti-invariant when the ordinary $3$-part is zero. In fact anti-invariance on the whole $3$-primary ray group holds even when the ordinary part is nontrivial, by exactness of the two eigenspaces.

For the particular original curve $C_{65}$ the distinguished place would be $5$. Let $p$ satisfy the starting conditions (4) of R2634. In its three quadratic-study twists $C_{65p^a}^{(p)}$, $a=0,1,2$, let $S_2$ denote the common isogeny Selmer group on the fixed character $\mathbf F_3(\chi_p)$. Then
$$
       S_2 \simeq
       \operatorname{Hom}\left(\operatorname{Cl}_{5}(F_p),\mathbf F_3\right)^- . \tag{7}
$$
Indeed restriction to $F_p$ gives the anti-invariant characters unramified away from the possible bad primes. At $p,13$ the local $H^1$ is zero by (4). Over $F_p$ at $p$ an unramified anti-invariant local character is automatically zero: the ramified quadratic involution acts trivially on the residue extension. At $13$ the same is true for an inert place, because the unramified local quotient is abelian. At $3$, $p$ is a local square and cube. The $\mu_3$-side local Kummer line is the unit line: the ratio at $3$ is $3$, the kernel is trivial, and its class $65$ is a noncube unit modulo nine. Its annihilator is just the unramified local character line. At $5$ the $\mu_3\chi_p$ finite image is zero by the local quadratic-twist calculation of R2634, so its dual is the full $H^1(\mathbf Q_5,\mathbf F_3(\chi_p))$. Since $5\ne3$ this permits exactly the tame $3$-ramification of the anti-invariant ray character. At $2$ and the other good places the finite conditions are unramified, and the archimedean conditions do not affect odd characters. Conversely an anti-invariant ray character satisfies all these same conditions, proving (7).

The two isogeny dimensions in R2634 agree. It follows from (7) that the full rational $3$-Selmer groups of all three mixed curves vanish simultaneously exactly when $3\nmid h(F_p)$ and the fundamental unit is a noncube modulo the inert $5$. In one direction both isogeny Selmer groups then vanish. In the other direction the first isogeny Selmer injects into the full $3$-Selmer because neither twisted kernel has rational invariants, and equal dimensions then force $S_2=0$. As $v_3(5+1)=1$, the ray exact sequence proves the precise unit criterion. The class of $\epsilon_p$ in $\mathbf F_{25}^\times$ is a noncube exactly when it lies outside $\mathbf F_5^\times$ if its norm is $-1$. Indeed in a cyclic group of order $24$ the norm-$-1$ condition selects exponents $2\bmod4$, and the cube exponents among them are $6,18$, the elements of order four.

For an arbitrary unbounded sequence of possible inert markers the joint estimates (1)–(3) do establish maximal unit reduction, even after restriction to an independently specified positive-upper-density set of study primes. They do not by themselves settle (7) at the particular marker $5$ or give a bound on the unshifted $\Sha(C_{65}/\mathbf Q)[p^\infty]$. For a related fixed-marker question at $2$ concerning Eisenstein discriminants, see [Breuer–Punch, *Quadratic units and cubic fields*](https://arxiv.org/abs/2507.06579).
