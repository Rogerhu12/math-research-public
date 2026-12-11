# R1825 — An equivalence on the entire first division scheme and sifting every other study factor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-equivalence-on-the-entire-first-division-scheme-and-sifting-every-other-study-factor.md)。以下保留全部证明正文。

# An equivalence on the entire first division scheme and sifting every other study factor

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\omega)$ and the [old rational function](../notes/2026-12-11-one-fixed-rational-function-and-four-fixed-differences-on-the-entire-division-algebra.md) $G=B\circ w$ with poles only at primitive old points. Invert a single fixed finite set $S$ of rational primes, including $2,3,5$ and the finite exclusions in that construction and the marked Selmer comparisons. Write $R=\mathcal O_K[S^{-1}]$ and
$$
    A(q)=\mathcal O(E[q]/R),\qquad
    I(q)=\ker\big(R[(\mathcal O_K/q)^\times]\longrightarrow R\big).
$$
Here $A(q)$ means the ring of functions on the full kernel of multiplication by $q$ over $R$, including the origin. Use CM substitution for the action. There is no choice of a cyclic quotient, logarithm, generator, study prime or root of unity in the test below.

For $Y>\max S$ let $\mathcal Q(Y)$ consist of split rational primes $q>Y$ such that **every** prime $l\notin S$ dividing $q-1$ satisfies
$$
                        l>Y,\qquad l\nmid\#E(\mathbf F_q).
$$
Write $D_d(q)$ for the additive order of $G$ modulo $I(q)^d A(q)$, for $d=3,4$. These positive integers divide the part of $q-1$ outside $S$. The following are equivalent.

1. The entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is finite for infinitely many distinct $p$.
2. For arbitrarily large $Y$ there is $q\in\mathcal Q(Y)$ with $G\notin I(q)^3 A(q)$.
3. The same assertion holds with $I(q)^4$.
4. For every $Y>\max S$ and every $H>0$, there are $\gg_{Y,H} X/\log X$ primes $X<q\le2X$ in $\mathcal Q(Y)$ with $D_3(q)>H$, for every sufficiently large $X$.

In (2) and (3) it also suffices, equivalently, to use just a single one-sided kernel $E[\lambda]$ including zero, for $(\lambda)$ above $q$, with the same CM unit action. In (4) the same bound holds on **both** one-sided kernels at once. The implication from (1) to (4) uses the exact quadratic coefficient, including an arbitrary nonzero finite length of the primary group. It does not require a vanishing-primary conjecture.

## The denominator on the full kernel

At a prime above $q$ both powers have zero obstruction by [the full finite flat calculation](../notes/2026-12-11-the-entire-finite-flat-division-algebra-and-the-exact-two-variable-order-without-a-character-projection.md) with $n=1$. Here one can also use that the acting group has order prime to $q$, and the group average of $G$ is identically zero in characteristic zero. In fact the four orbits on the split kernel are the origin, the two one-sided primitive kernels and the points primitive on both sides. The sum on each is zero by (2) of [the ordinary axes calculation](../notes/2026-12-11-the-connected-and-etale-ordinary-axes-of-the-fixed-rational-function-at-every-large-split-prime.md), applied to the two arithmetic CM generators and their product, with $G(0)=0$. This also deals with every residue characteristic prime to $q-1$, since averaging splits the augmentation ideal idempotently there. At the primes over $q$ the vanishing of the average holds integrally by flatness.

Take $p^j\parallel q-1$ with $p\notin S$. Over unramified local integers splitting the étale kernel each orbit is a permutation module. The nontrivial prime-to-$p$ characters disappear modulo the stated ideal powers. The trivial prime-to-$p$ quotient on the orbit primitive on both sides is the regular module of $C_{p^j}^2$. On a single side it is that of $C_{p^j}$. This follows directly from CRT and the CM freeness of $E[q]$. Rotation averaging costs only a unit. On the primitive orbit the tuple pushed to these two cyclic factors equals the actual marked orbit with both new Eulers omitted up to a unit scalar and a unit reindexing. Indeed use the same residue grouping as (5) of the fixed-function calculation with $q$ as the new generator in place of $\lambda$. Each old index becomes $qb$ modulo $f=90$, with character $t(q)t(b)$, and the new point has label $f^{-1}g\bmod q$. The six associates cancel the factor six when grouped in the ray class. Summing the full tuple over the prime-to-$p$ kernel counts each such class six times, a unit factor. On the one-sided orbits this is exactly that formula. The opposite Euler has unit augmentation by admissibility, so it preserves the truncated content.

The quotient through degree $d-1$ in either one or two variables has the constant coordinate over the coefficient integers and all positive coordinates modulo $p^j$. This follows by factoring the binomial group relations since $d\le4<p$. In particular $D_d(q)$ divides the indicated part of $q-1$. To see whether all the coefficients of positive degree less than $d$ vanish in two variables it suffices to test all cyclic quotients of order $p^j$. Induct on the degree $i$ of the initial nonvanishing term. Along the directions $(1,b)$, $b=0,\ldots,i$, its specialization is evaluation of its homogeneous form at those vectors. The Vandermonde determinant is a unit modulo $p^j$. The same argument computes the minimum content up to any precision at most $j$.

For each such cyclic quotient the argument of [the arbitrary admissible conductor calculation](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) applies. For clarity its unramified local algebra at the study prime is unchanged in the argument when both conductor primes ramify. The ray field is unramified at $p$, at either place in the ordinary case. At both primes over $q$ the residual complex is acyclic, since $p\nmid\#E(\mathbf F_q)$ and $q=1\bmod p$. This applies also after induction by a $p$-group, by filtering the residual group algebra by its augmentation ideal. The marked row has both Euler factors omitted. The unramified normal-basis and reciprocity comparison therefore puts it in the determinant ideal of the usual finite Selmer complex exactly as there. No splitting of a study place in this ray field is used. At augmentation the number of free zero rows in a Smith reduction is
$$
                  2+\operatorname{corank}_{\mathbf Z_p}
                                     \Sha(E/\mathbf Q)[p^\infty].
$$
If the primary is infinite, this number is at least four by parity. Thus all coefficients through degree three vanish modulo $p^j$ in that case. This proves that every prime divisor of $D_4(q)$ for $q\in\mathcal Q(Y)$ supplies a genuine finite primary. The same proof applies to the individual sides. It proves (3) implies (1), while (4) implies (2) and (2) implies (3).

## Sifting while keeping a specified exact reading

Suppose (1) holds. Choose $p>Y$ sufficiently large with finite primary, put $t_p=\log_p|\Sha(E/\mathbf Q)[p^\infty]|$, and choose $a>t_p$ with $p^{a-t_p}>H$. Use the [exact second moment at every slope](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md). Its finite Frobenius conditions give $p^a\mid q-1$, good residual Frobenius $-1$ at the conductor primes and the quadratic reading of content $t_p$ modulo $p^a$ in every direction. The statement includes both one-sided quotients. Thus on each of the three algebras the order at $p$ is at least $p^{a-t_p}$, by projection to an order-$p^a$ quotient. Higher $p$-valuation of $q-1$ does not weaken this inequality.

We need that these conditions can be kept while removing **all** other small and anomalous factors. The governing extension $L/\mathbf Q$ for this construction may be taken finite Galois and unramified outside $\{2,3,5,p,\infty\}$. In detail the $p$-division representations and the residual Selmer cocycles are unramified outside this set. The cochains for the two governing matrices may be chosen over this same ramification set by [the governing matrix calculation](../notes/2026-12-10-the-density-of-split-conductor-primes-reading-the-whole-original-selmer-dimension.md) and [its ordinary version](../notes/2026-12-10-the-ordinary-coefficient-primes-and-the-simultaneous-horizontal-readings.md). Passing to the higher roots of unity and the Kummer extensions of the fixed generators at these places introduces no other ramification. The free point subspaces are specified in these same residual spaces. Taking a normal closure does not enlarge the rational support. Select one nonempty conjugacy class of the required Frobenius elements. All constants below may depend on this fixed extension.

For squarefree $d$ supported outside $S\cup\{p\}$ the field $L$ and $\mathbf Q(\zeta_d)$ have trivial intersection by ramification over $\mathbf Q$. The primes in the chosen class satisfying $q\equiv1\bmod d$ have main term in the dyadic interval
$$
      Z/\varphi(d),\qquad
      Z=\frac{|\mathcal C|}{|\operatorname{Gal}(L/\mathbf Q)|}
                 \big(\operatorname{Li}(2X)-\operatorname{Li}(X)\big).
$$
By M. Ram Murty and V. Kumar Murty, *A variant of the Bombieri–Vinogradov theorem*, 1987, the sum of absolute errors through $d\le X^\alpha$ is $O_{A,L}(X/(\log X)^A)$ for some $\alpha>0$ and every fixed $A$. See also the [statement in Theorem 4.1](https://www.sciencedirect.com/science/article/am/pii/S0022314X20300901). Only a positive exponent depending on the fixed field is used. Decrease $\alpha$ below $1/2$ if necessary. The lower linear sieve at $z=X^{2\alpha/5}$ has parameter $5/2$ and a positive lower function. The dimension-one verification is the same as in [the bounded generator construction](../notes/2026-12-11-four-small-cm-multipliers-and-one-bounded-generator-with-all-study-factors-admissible.md), deleting the fixed primes $S\cup\{p\}$ from the sieve. Hence $\gg_{L,S} X/(\log X)^2$ primes remain with every factor of $q-1$ outside $S\cup\{p\}$ at least $z$.

Finally if such a factor $l$ divides $\#E(\mathbf F_q)$, the arithmetic CM generator of norm $q$ belongs to $1+l\mathcal O_K$, as shown in the bounded generator construction. Summing the lattice count gives $O(X/z+\sqrt X)$ possible exceptional primes. This is negligible for the chosen fixed exponent. The prescribed $p$ is already nonanomalous by Frobenius $-1$. For large $X$ one has $z>Y$, giving the assertion with the extra roughness $z$ and the weaker lower count $\gg_{Y,H} X/(\log X)^2$. The following density calculation removes that loss when the threshold is $Y$ as in (4).

## Exact density of the admissibility restriction

In fact, relative to this fixed Frobenius condition, the natural prime density of $\mathcal Q(Y)$ is exactly
$
 \prod_{\substack{l\le Y\\l\notin S}}
      \left(1-\frac1{l-1}\right)
 \prod_{\substack{l>Y\\l\ne p}}
      \left(1-\frac1{(l-1)(l-\chi_K(l))}\right)>0 .                 \tag{5}
$
The same assertion relative just to split primes uses no prescribed $p$ and omits no factor in the second product. In particular the latter relative density is asymptotic to $c_S/\log Y$ for a positive constant, by Mertens' theorem. This formulation gives the count in (4) on every sufficiently large dyadic interval.

For the proof first take finitely many of the restrictions. Over $K$ the Galois action on $E[l]$ is by $(\mathcal O_K/l)^\times$. For $l\notin S\cup\{p\}$, the inertia groups above $l$ together give this full group and are trivial on $L$ and all the other selected division fields. Indeed the CM reciprocity character on each local unit group at a prime outside the fixed conductor acts in the corresponding $l$-adic factor by the unit or its inverse, with the other factors unchanged. Equivalently use the ray class description by $\psi((u))=\epsilon(u)u$ and CRT with $u$ one modulo the old conductor. On the $l$-part this yields every unit and the local unit classes are inertia. Thus the finite factors are independent even after conditioning. Chebotarev over $K$ gives the same proportions on the underlying split rational primes, as all the restrictions here are invariant under conjugation and degree-two prime ideals contribute density zero in $K$. The norm onto $\mathbf F_l^\times$ is surjective. Its value one is precisely $q=1\bmod l$. With that norm fixed, anomalous reduction is equivalent to the CM generator itself being one modulo $l\mathcal O_K$. The full group has size $(l-1)(l-\chi_K(l))$, giving exactly the finite products in (5).

Here is the uniform tail argument needed for natural density. For $l>X^{1/4}$ the lattice count already gives $O(X^{3/4})$ in total. For $Z<l\le X^{1/4}$ set $R_l=\sqrt{2X}/l$. Count even all $\beta\in\mathcal O_K$ with $|1+l\beta|\le\sqrt{2X}$ and $N(1+l\beta)$ a prime in the interval. They lie in a disk of radius $R_l$. At a rational prime $v\equiv1\bmod3$, $v\ne l$, norm divisibility excludes $2v-1$ classes of the $v^2$ lattice classes, by the two split coordinates. For squarefree $d$ on these sieve primes the density is multiplicative with factors $(2v-1)/v^2$ and the absolute lattice error is $O(2^{\omega(d)}(R_l+d))$, by counting each selected class in the disk. The main count is its area divided by the fixed covolume. The upper linear sieve to level $R_l^{1/3}$, sifting below $R_l^{1/9}$, gives $O(R_l^2/\log R_l)$ uniformly. In detail the product of remaining fractions is comparable to $1/\log R_l$ by Mertens in the two classes modulo three, with a bounded change from omitting $l$. The same estimate on subintervals gives dimension one, and the sum of errors is $O(R_l^{4/3}\log(2R_l))$ by $2^{\omega(d)}\le\tau(d)$. All target prime norms exceed the sieve cutoff. Since $R_l\gg X^{1/4}$, the sum over this range is $O(X/(Z\log X))$. Taking $Z$ arbitrarily large proves the density claim, even inside the specified fixed Frobenius family by bounding all exceptions before conditioning. This proves (4) and the two simultaneous one-sided assertions.

The resulting equivalence leaves the failure of the integral difference equation on the sifted first kernels to be proved. The sieve preserves an exact reading at a given prime of finite length. By itself it does not supply a new such prime.
