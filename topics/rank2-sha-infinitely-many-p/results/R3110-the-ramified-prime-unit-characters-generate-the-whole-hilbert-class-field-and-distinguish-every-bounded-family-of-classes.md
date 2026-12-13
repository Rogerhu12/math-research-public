# R3110 — The ramified-prime unit characters generate the whole Hilbert class field and distinguish every bounded family of classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-ramified-prime-unit-characters-generate-the-whole-hilbert-class-field-and-distinguish-every-bounded-family-of-classes.md)。以下保留全部证明正文。

# The ramified-prime unit characters generate the whole Hilbert class field and distinguish every bounded family of classes

Let $\mathcal P$ be the primes $p\equiv7\bmod8$ such that $389$ is inert in $K=\mathbf Q(\sqrt{-p})$. Let $H/K$ be its Hilbert class field, $C=\operatorname{Gal}(H/K)$, $A=389{\rm a}1$, and
$$
 \mathcal U_p=\{\kappa\in\widehat C:\ Y(\kappa)\text{ is a unit
 at the chosen place above }p\}.
$$
Here $Y(\kappa)$ is the Fourier transform of the original CM packet function $c(a)=\phi(x_a)$ of the fixed integral Brandt eigenform, as in [the unramified-unit theorem](../notes/2026-12-13-polynomially-many-unramified-unit-branches-on-the-original-389-curve-with-simultaneous-tests-at-split-ideals.md). The base curve is unchanged. The earlier power-count and fixed small split-ideal tests hold for all sufficiently large primes in their stated congruence sets. Here the test elements can be **arbitrary ideal classes depending on $p$**.

For a relative density-one set in $\mathcal P$ the following holds for all sufficiently large $p$, for each fixed support bound $b$. On extending scalars to $\overline{\mathbf F}_p$, every $b$ distinct translates of $c$ by elements of $C$ are linearly independent. Equivalently, for any $b$ distinct $u_1,\ldots,u_b\in C$, the matrix
$$
                     (\bar\kappa(u_j))_{\kappa\in\mathcal U_p,\ 1\le j\le b}
                                                                    \tag{1}
$$
has full column rank. The single density-one set may be taken to work for every fixed $b$, with thresholds depending on $b$. No restriction is placed on the norms of representatives or their orders.

In particular the unramified character fields from $\mathcal U_p$ have compositum **all of $H$**. More generally for any subgroup $J\subset C$ of bounded order and any character $\theta$ of $J$, let
$$
              \mathcal U_{p,\theta}=\{\kappa\in\mathcal U_p:
                                                    \kappa|_J=\theta\}.
$$
This set is nonempty. The ratios of its elements generate the full character group $(C/J)^\wedge$. In the case $\theta=1$, the unit characters trivial on $J$ themselves generate $(C/J)^\wedge$. The condition on $J$ is its order, not its index. In particular these field-generation statements do not assert that every character of $C/J$ has unit period. The trivial character has period zero.

At the ordinary nonanomalous primes in this set, every constituent used here has its complete two-variable family of nonzero true centers. Each has zero usual $p^\infty$-Selmer and Tate–Shafarevich components over $HM$, for every finite subfield $M$ of the maximal pro-$p$ extension of $K$ unramified outside $p$, by [the ramified-prime descent theorem](../notes/2026-12-13-vanishing-of-the-usual-selmer-components-at-the-ramified-discriminant-prime-on-every-descended-pro-p-layer.md).

## Correlations for bounded and unbounded relative ideal norms

We begin along a sequence of fundamental discriminants $-p$ with two fixed split rational primes and with no exceptional real zero of the quadratic Dedekind zeta function. The density passage is given below. For $u\in C$ write $n(u)$ for the smallest norm of an integral ideal in $u$. Conjugation gives $n(u)=n(u^{-1})$, and multiplication gives $n(uv)\le n(u)n(v)$. Let $T_u c(a)=c(au^{-1})$.

If $n(u)\to\infty$ along such a sequence, then
$$
               |C|^{-1}\sum_{a\in C} c(a)c(au)\longrightarrow0.     \tag{2}
$$
Apply [Khayutin, *Joint equidistribution of CM points*, adelic Theorem 3.2 and Corollary 3.3](https://arxiv.org/abs/1710.04557) to $\operatorname{PGL}_1(B)$ for the definite quaternion algebra $B$ of discriminant $389$. These results apply to forms of $\operatorname{PGL}_2$ over $\mathbf Q$, including the definite form. The projection of the maximal-order packet to the finite Brandt set is the class packet used in $c$. Unbounded minimum norm is the separation criterion in Theorem 1.3 and its adelic formulation. The CM conductor is one and the archimedean torus can be conjugated to a fixed compact torus without changing $\phi$, which is constant on the real compact group. The function $\phi\otimes\phi$ is orthogonal to the residual spectrum on the product: each factor is cuspidal, in the Jacquet–Langlands summand of a genuine weight-two cuspidal newform, and is orthogonal to automorphic characters. Thus Corollary 3.3 gives zero in (2). This last spectral check is important for a definite finite quotient, since a mere uniform measure on an unspecified connected component need not evaluate a given vertex test to zero.

For bounded relative norm one has a different description. After passage to a subsequence, every one of finitely many classes with bounded minimum norms is given by a fixed signed word in prime ideals over fixed split rational primes. A least-norm representative has no nontrivial rational integral ideal divisor; the ramified prime is growing and hence cannot occur, and neither an inert prime nor both conjugate factors of a split prime can occur. Passing to a subsequence fixes the norms, exponents and orientations. A collection of different classes therefore has different signed exponent vectors. Their CM tests on $c$ are the old translates of $\phi$ at a single fixed Eichler level, shifting all vectors by a common monomial to make them nonnegative. By [Jetchev–Kane, Theorem 1.1](https://arxiv.org/abs/0908.3905), the single chosen orientation of the maximal-order CM orbit at this fixed level is equidistributed on its supersingular set modulo $389$. The Gram limit of the translated tests is positive definite. Indeed the old translates are independent, by Jacquet–Langlands and the distinct initial exponents of the classical oldforms $f(dz)$, and the canonical mass has full support. This is the fixed-word calculation from the linked unramified-unit theorem; its use here allows the rational primes in the test to be identified only after a subsequence is chosen.

## Uniformity for moving classes and integral linear independence

Fix $b$. Suppose classes $u_1,\ldots,u_b$ vary with the discriminant, remaining different for each $p$. By subsequencing, for each pair $i,j$ the numbers $n(u_i^{-1}u_j)$ are either uniformly bounded or tend to infinity. The bounded relation on the finite set of indices is an equivalence relation by the preceding norm inequalities. For pairs in different classes of this partition the normalized Gram entry of $T_{u_i}c,T_{u_j}c$ tends to zero by (2). For indices in a common class, translate its first element to the identity before computing the Gram entries. The average runs over the complete class group, so this reindexing is exact. The remaining relatives in the class form a fixed-word list after further extraction. Its limiting Gram matrix is positive definite by the fixed-level result. Thus the Gram limit of the complete system is block diagonal with positive definite blocks.

In particular along the original fixed-splitting and zero-free family a positive uniform lower bound for the smallest normalized Gram eigenvalue holds for all $b$-tuples for sufficiently large $p$. Otherwise choose a sequence on which that eigenvalue tends to zero, and apply the preceding argument to obtain a contradiction. This is an existence bound for fixed $b$ and the fixed split primes.

Consider the $|C|$ by $b$ sample matrix with entries $(T_{u_j}c)(a)$. Its characteristic-zero rank is $b$ by the Gram bound. Its entries are integers from the one fixed finite set of values of $\phi$. Thus it has a nonzero $b$ by $b$ minor of absolute value at most $b!\|\phi\|_\infty^b$, independently of $p$ and of the tuple. For all larger $p$ this minor is nonzero in $\mathbf F_p$. This argument uses bounded individual sample minors; the determinant of the unnormalized Gram matrix itself can grow too large for this reduction. Fourier diagonalization is exact since $p\nmid |C|$. It takes the translate columns to $(\bar\kappa(u_j)\overline{Y(\kappa)})_\kappa$ with the chosen translation convention. Removing the zero Fourier rows proves (1). The rank holds for each $p$-adic embedding; all the columns before Fourier transformation are rational integers.

## Removing the density exclusions

The prime $2$ splits for every $p\in\mathcal P$. Fix any second odd prime $l\ne389$ and impose its splitting. On the dyadic discriminants $p\asymp X$ at most $O_\epsilon(X^{2/3+\epsilon})$ of the quadratic characters can have a zero with $\Re(s)\ge9/10$, $|\Im(s)|\le1$: this is [Jutila, *On mean values of Dirichlet polynomials with real characters*, Theorem 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27116.pdf) at $\alpha=9/10,T=1$. A real exceptional zero of $\zeta_K=\zeta L(\chi_{-p},s)$ would lie in this region for large $p$. Its removal has prime density zero. Hence for the fixed $l$ the preceding rank statement holds outside a zero-density set among the allowed primes where $l$ splits. The set in $\mathcal P$ where none of a fixed list of $r$ odd primes outside $389$ splits has relative density $2^{-r}$, by the Chinese remainder theorem and primes in progressions. Taking their finite union first, and then $r\to\infty$, proves relative density one for each $b$.

For completeness, one may obtain a single relative density-one set along which the permitted support bound tends to infinity. The bad sets for support at most $b$ are nested and each has density zero. Take increasing thresholds so that the relative proportion for the $b$th bad set is at most $1/b$ at every cutoff after its threshold. On each successive interval remove the bad set for that interval's bound. Up to a cutoff in the interval for $b$ the previous removals lie in the same $b$th bad set, and hence have combined proportion at most $1/b$, apart from a fixed initial interval. This proves the stated common-family version. Alternatively all generation conclusions for a single fixed upper bound on $|J|$ require just that one rank statement.

## Prescribed restrictions and the fields they generate

Use the translation operators on $\overline{\mathbf F}_p^C$. On the group algebra let
$$
  E_\theta=|J|^{-1}\sum_{j\in J}\bar\theta(j)^{-1}T_j .
$$
Its Fourier support on $c$ is precisely $\mathcal U_{p,\theta}$, since all involved character orders are prime to $p$ and reduction preserves their orders. It is a nonzero formal polynomial with at most $|J|$ terms. The rank theorem implies $E_\theta c\ne0$. If $u\notin J$ and $\lambda\in\overline{\mathbf F}_p^\times$, the polynomial $(T_u-\lambda) E_\theta$ is nonzero: its two cosets in $C$ are disjoint. It has at most $2|J|$ terms, so $(T_u-\lambda) E_\theta c\ne0$ as well. It follows that the extensions in $\mathcal U_{p,\theta}$ cannot all have the same value at any $u\notin J$. Their pairwise ratios are trivial on $J$ and have common kernel exactly $J$. Duality for finite abelian groups gives the generation assertion. For $\theta=1$ these characters themselves lie in $(C/J)^\wedge$ and generate it. Taking $J=1$ gives the full Hilbert class field as their compositum.

The argument also realizes power-many detections in a fixed two-split, zero-free family. Suppose $J$ has bounded order and $u\notin J$, both allowed to depend on $p$. The nonzero integral group-ring word $(T_u-1)\sum_{j\in J}T_j$ has bounded support and coefficients $\pm1$. The uniform Gram bound gives mean square $\gg |C|$ in the unnormalized sum over $C$. Its individual transformed coefficients are bounded by $2|J|$ times the Michel pointwise bound used in the preceding unit theorem. The word has rational integer coefficients, so the product-over-conjugates argument there still applies orbit by orbit. It follows that $\gg_{\epsilon} p^{1/1057-\epsilon}$ characters in $\mathcal U_p$ are simultaneously trivial on $J$ and nontrivial at $u$, with constant uniform in $J,u$ in this family. More generally the same conclusion applies to the nonzero Fourier tests of any nonzero integral word of fixed support and bounded coefficients, even when its support moves. No part of the argument promotes a bounded-order restriction on $J$ to an unrestricted trace over $C$. At the full trace the original rational rank-two component still has $Y(1)=0$.
