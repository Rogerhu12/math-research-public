# R2271 — One rational prime carries the cubic norm conics at any finite set of study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-rational-prime-carries-the-cubic-norm-conics-at-any-finite-set-of-study-primes.md)。以下保留全部证明正文。

# One rational prime carries the cubic norm conics at any finite set of study primes

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Choose any finite nonempty set $\mathcal P$ of sufficiently large rational primes splitting completely in $K(E[20])$ as in [R2256](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md). For every $p\in\mathcal P$ choose one residual CM character $\beta_p$, its field $F_p=K(\beta_p)$, the strict space $D_p$ of dimension $d_p$, and the compositum $Y_p$ of all its cyclic degree-$p$ extensions of $F_p$ as in [R2263](../notes/2026-12-12-one-simultaneous-norm-and-the-split-prime-formula-for-the-cubic-class-conic.md). Put $V_p=\mathrm{Gal}(Y_p/F_p)$. The scalar group $\Delta_p=\mathrm{Gal}(F_p/K)$ acts on $V_p$ by $\beta_p$. At one place $\lambda_p$ of $K$ above $p$ inertia maps onto $\Delta_p$, of order $p-1$, and at its conjugate $\bar\lambda_p$ the character is unramified. These are the two ordinary CM inertia characters at a good split prime. The extension $Y_p/F_p$ is everywhere unramified. Fix the genuine primitive cubic unit representative $\varepsilon_p\in U_{F_p}$ used in R2263.

**Simultaneous norm support.** There are $t=\lceil\max_{p\in\mathcal P}d_p/2\rceil$ distinct rational primes $q_j$, outside any prescribed finite set, and elements $b_p\in Y_p^\times$ satisfying
$$
                         N_{Y_p/F_p}b_p=\varepsilon_p .
$$
For every $p$, the fractional divisor of $b_p$ lies over this same set of $q_j$. All $q_j$ split completely in $K(E[20])$ and in $Y_p$ and its conjugate over $K$. More precisely, the two places of $K$ over each $q_j$ allow the prescription of two independent, complete $p$-primary ordinary ideal classes of $Y_p$, simultaneously for all $p$. Each $q_j$ can be chosen from a positive-density set of rational primes after the preceding choices. No restrictions involving divisibility of $p'-1$ by $p$ for different study primes are needed.

If $d_p=3$ and the square compact pairing has rank two for each $p\in\mathcal P$, at most two common rational primes suffice for the full divisors, and **one common rational prime $q_1$ carries every effective contribution to every actual ternary quadratic of R2268**. At each $p$ the number of effective $F_p$-primes above $q_1$ can be its sharp minimum from [R2268](../notes/2026-12-12-the-exact-minimum-number-of-split-primes-in-the-joint-norm-conic.md), simultaneously with the other minima. It is respectively zero, one, or two when the quadratic is zero, a nonzero product of linear forms over $\mathbf F_p$, or does not factor over $\mathbf F_p$. In particular a nonsplit quadratic can have its two effective primes above the two opposite $K$-places of the same rational $q_1$.

Every such bilateral auxiliary prime satisfies
$$
 1200\prod_{p\in\mathcal P}p^2\ \bigm|\ \#E(\mathbf F_{q_j}),
 \qquad
 q_j\ \geq\ \left(\sqrt{1200}\prod_{p\in\mathcal P}p-1\right)^2 .       \tag{1}
$$
More generally, even a single degree-one prime over a study prime $q$ splitting in just one of the two one-slot fields $F_p$ requires $1200p\mid\#E(\mathbf F_q)$, for $q\ne p$. Thus directed across studies, using $q$ to read $p$ by this splitting condition always goes strictly upwards. The exact norm constructions impose no finite-list incompatibility among the conics. A fixed auxiliary prime has only finitely many possible study divisors.

## Independence at the two places of each study prime

Write $H_p$ for the full ordinary Hilbert class field of $Y_p$. It is Galois over $K$ because $Y_p/K$ is Galois and its full Hilbert class field is canonical. Set $A_p=\mathrm{Gal}(H_p/Y_p)=\mathrm{Cl}(Y_p)$ via Artin reciprocity. Write $A_p^{(p)}$ and $A_p^{(p')}$ for its $p$-primary and prime-to-$p$ subgroups. Both are normal in $\mathrm{Gal}(H_p/K)$. The following gives independence for entire primary ideal classes, including classes invisible in the moment of R2263.

**Claim.** Any Galois subextension $J/K$ of $H_p/K$ unramified at $\lambda_p$ has degree prime to $p$.

First put $H_p^+=H_p^{A_p^{(p')}}$ and $B=\mathrm{Gal}(H_p^+/F_p)$. This is a $p$-group, since both $V_p$ and $\mathrm{Gal}(H_p^+/Y_p)$ are $p$-groups. It is unramified at all finite primes over $F_p$. Its abelianization is therefore a quotient of $\mathrm{Cl}(F_p)[p^\infty]$, equivariantly for $\Delta_p$. The $\Delta_p$-coinvariants of this class group vanish. In fact the trace $\sum_{\delta\in\Delta_p}\delta$ factors through $\mathrm{Cl}(K)=0$ by ideal norm and extension, and $|\Delta_p|=p-1$ is invertible on a finite $p$-group. Hence $(B^{\rm ab})_{\Delta_p}=0$. There is no nontrivial abelian $p$-quotient of $\mathrm{Gal}(H_p^+/K)$: its restriction to $B$ would factor through these coinvariants, and its remaining quotient would factor through $\Delta_p$.

The inertia at $\lambda_p$ surjects onto $\Delta_p$. Any Galois quotient of $\mathrm{Gal}(H_p^+/K)$ killing that inertia is consequently a quotient of $B$ and is a $p$-group. Any nontrivial finite $p$-group has a cyclic quotient of order $p$, excluded by the preceding paragraph. Thus $H_p^+/K$ has trivial Galois quotient unramified at $\lambda_p$. For a quotient $\mathrm{Gal}(J/K)$ of the full group unramified there, divide by the image of $A_p^{(p')}$. This quotient factors through $\mathrm{Gal}(H_p^+/K)$ and is again unramified there. It is trivial, making $\mathrm{Gal}(J/K)$ an image of $A_p^{(p')}$. This proves the claim.

Fix complex conjugation $c$ on an algebraic closure of $\mathbf Q$. Include in a list both $H_p$ and $cH_p$ for every $p$, as well as $K(E[20])$. For each entry $H_p$ all other entries are unramified at $\lambda_p$. In the case of $cH_p$ this follows from the unramified ordinary character at $\bar\lambda_p$ and the two further unramified extensions. For $p'\ne p$ it follows from good reduction of $E$ at $p$ and unramifiedness relative to the division field. Similarly all other entries are unramified at $\bar\lambda_p$ for the entry $cH_p$. The fixed $20$-division field is unramified at all the study primes.

The intersection of an entry $H_p$ with the compositum of *all* other entries is Galois over $K$ and unramified at $\lambda_p$. By the claim its degree is prime to $p$. Every element of $A_p^{(p)}$ acts trivially on that intersection. It extends to an automorphism of the joint compositum acting trivially in all other coordinates, by the Galois description of the compositum via restrictions to the intersection. The identical argument applies to $cH_p$. Multiplying the resulting automorphisms with single prescribed coordinates realizes arbitrary tuples
$$
       (g_p,\,c g'_p c^{-1})_{p\in\mathcal P},
                \qquad g_p,g'_p\in A_p^{(p)},
$$
and the identity on $K(E[20])$. This conclusion uses full Hilbert class fields on both sides, so the Frobenius has trivial prime-to-$p$ component in each prescribed ordinary ideal class.

Chebotarev over $K$ now gives degree-one primes $\mathfrak q$ and choices of a prime above them with this Frobenius. Primes of $K$ of absolute degree greater than one have density zero. Equivalently the joint compositum is stable under $c$ and Galois over $\mathbf Q$, and Chebotarev applied to the same element over $\mathbf Q$ gives a positive density of rational primes together with a choice of prime above them. After this choice, $\mathfrak q$ realizes $g_p$ for each $p$. Its conjugate realizes $g'_p$, by applying $c$ to the chosen prime and reading the original $H_p$ coordinate. Each prime splits through $Y_p/K$ since its restriction there is trivial. This proves the bilateral ideal-class assertion.

## Preserving the original norm equalities and sharp moments

For each $p$, begin with a genuine solution from R2263. With any ordered basis $v_{p,i}$ of $V_p$ its divisor can be written
$$
                      (b_p)=\sum_i(v_{p,i}-1)D_{p,i}.
$$
Here and for the rest of the proof divisors and their classes are additive. Choose an integer $e_p$ divisible by the exponent of the prime-to-$p$ part of $\mathrm{Cl}(Y_p)$ and congruent to $1$ modulo $[Y_p:F_p]=p^{d_p}$. Replace $b_p$ with
$$
                   b_p^{e_p}\varepsilon_p^{(1-e_p)/p^{d_p}}.
$$
Its norm is still exactly $\varepsilon_p$, and its displayed divisor has coefficients $e_pD_{p,i}$ because $\varepsilon_p$ is a unit. All these coefficient-divisor classes now have $p$-power order. Also $e_p\equiv1\bmod p$, so the replacement preserves every residual moment tensor of R2268.

Apply the bilateral ideal-class assertion to the first and second coefficient-divisor classes at each $p$, using a trivial class for an unused coordinate. Above the two places of $K$ over $q_1$ choose primes of $Y_p$ representing these specified complete ordinary classes. Next do the same for coefficients three and four with a distinct $q_2$, and continue through all the coefficients. Replacing a coefficient divisor with a prime in its class changes it by a principal divisor. Adjust $b_p$ by the corresponding $(v_{p,i}-1)$-powers of global elements. Their norms are one. This gives the claimed common support for exactly the original base units.

In the ternary case begin with the minimizing solution of R2268. Order the basis there with the image of its moment tensor first. Only its first $s_p\le2$ coefficient-divisor classes have nonzero ordinary square Artin projection in the $V_p$-coinvariants. Clearing prime-to-$p$ components as above preserves that projection, and the prime replacements preserve the complete classes. Every supported base prime has moment exactly its basis vector because the different chosen primes of $F_p$ lie over distinct places of $K$ or distinct rational primes. Thus the effective primes are exactly the first $s_p$. Both coordinates lie above $q_1$.

For (1), the degree-one Frobenius at $q_j$ fixes both conjugate CM lines of $E[p]$, since $q_j$ splits in $F_p$ and its conjugate. At a good unramified prime reduction embeds the full $E[p]$ in $E(\mathbf F_{q_j})$. The full group $E[20]$ also embeds, of order $400$, and the rational point $(0,15)$ has order three by the horizontal flex tangent at that point. All these orders are pairwise coprime. The divisor in (1) follows, and the inequality is Hasse's bound. Under one-slot splitting a single group of order $p$ suffices for the one-sided variant. These restrictions give a relation among different study primes and genuine norm solutions. They leave open whether $\varepsilon_p$ is a norm of ordinary units on any strict axis and whether the usual divisible part vanishes at infinitely many $p$.
