# R2437 — A uniform single-auxiliary size bound for the truncated orders of arbitrarily many original primary groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-uniform-single-auxiliary-size-bound-for-the-truncated-orders-of-arbitrarily-many-original-primary-groups.md)。以下保留全部证明正文。

# A uniform single-auxiliary size bound for the truncated orders of arbitrarily many original primary groups

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Fix any nonempty finite set $\mathcal P$ of sufficiently large primes of either splitting type and positive depths $a_r$. Write
$$
 N=\prod_{r\in\mathcal P}r^{a_r},\qquad
 D=\prod_{r\in\mathcal P}r^4(r-1),\qquad
 t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|,
$$
allowing $t_r=\infty$. Take the full rational integer $B_2(q)$ from [the unsquared toric ideal](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md).

**Theorem.** There is a single good split prime $q\equiv1\bmod N$ regular at every indicated $r$ with
$$
       \log q\ll_E D\log(2N),\qquad
       \gcd(N,B_2(q))=\prod_{r\in\mathcal P}r^{\min(a_r,t_r)} .     \tag{1}
$$
Moreover the second expression divides $\gcd(N,B_2(q'))$ at every other good split $q'\equiv1\bmod N$ regular at all these primes. Thus taking the gcd over the bounded search in (1) gives the same answer. The bound has no dependence on unknown Selmer dimensions, auxiliary class numbers or a prior estimate on the lengths. For fixed prime support it is polynomial in the depth modulus $N$. For the explicit governing field and class used below, $D$ is the least index of an abelian subgroup meeting the class.

## Only the residual pair needs to be tested

By [the point-pairing scalar](../notes/2026-12-12-one-integral-point-pairing-scalar-for-every-quadratic-coefficient-of-the-true-quaternionic-sums.md), it suffices to arrange $D_{u,1}(P,Q)\ne0$ at every $r$, for two fixed independent rational points $P,Q$ and an order-$r$ angular generator $u$. The reduction of the genuine depth-$a_r$ pairing is then a unit, irrespective of its higher digits. In particular only the cyclotomic condition needs the varying depth. The same formula proves the universal divisibility assertion.

We build a bounded-degree governing group at each $r$. Use the residual Kummer cocycles $x,z$ for $P,Q$, $V=E[r]$, $b(v,w)=e_r(Jv,w)$, and $f$ with $df=b(x\cup z)$ in $\mu_r\otimes\varepsilon_K$ as in [the independent laws](../notes/2026-12-12-the-exact-independent-denominator-laws-of-one-integer-quaternionic-moment-over-varying-auxiliary-primes.md). One can and does arrange that the cochains are unramified outside $2,3,5,r$. Here are details for the primitive $f$. The Kummer cocycles are unramified away from that set by good reduction. Off the set $f$ on inertia is a homomorphism to $\mu_r$ and there are only finitely many nonzero such restrictions by continuity and finite factorization. At a prime of $K$ away from $r$ every inertia character arising this way is the restriction of the Kummer class of a power of a uniformizer. Indeed tame inertia has cyclic order-$r$ quotient and a uniformizer gives a generator on it. Choose generators of the prime ideals in this class-number-one field and take the product with the required integer exponents. Its Kummer class introduces no other ramification outside the allowed set. The inertia prescriptions satisfy twisted conjugation equivariance: the differential identity for $f$ on conjugates of inertia has no cross terms since $x,z$ vanish there. Project the Kummer class to the invariant part for the twisted action by averaging over the group of order two. The prescriptions are unchanged, and by restriction–corestriction this class descends to a global twisted cocycle. Subtract it from $f$. Vanishing on these inertia groups means that the finite group representation consisting of the linear part, translations and primitive is unramified there.

Over $K$ the joint residual representation has linear part in the CM Cartan, two translations in $V$, and a central coordinate in $\mu_r$. The multiplication law for that last coordinate follows from $df=b(x\cup z)$:
$$
       f(gh)=f(g)+\det(g)f(h)-b(x(g),g z(h)).
$$
Here $\det$ refers to the residual linear part. It follows that the order of the recorded group is at most $(r+1)^2r^5$. Include for each $r$ the $r$th roots of chosen generators of the prime ideals over $2,3,5,r$, with conjugates, and $\mu_{r^{a_r}}$. The number of radicals at each $r$ is bounded by an absolute constant. Let $J_0/K$ be the compositum of these finite data. The group descriptions show
$$
   [J_0:\mathbf Q]\le (2N)^{O_E(1)},\qquad
   J_0/\mathbf Q\ \text{unramified outside }30N.                  \tag{2}
$$
We may include $\mu_{30}$ in the base data to exclude the old primes in the unramified prime search; alternatively at $2,5$ the primes of $K$ have residue degree two and $3$ is excluded by requiring unramifiedness over $\mathbf Q$ or by adjoining the fixed quadratic cyclotomic step $\mu_9$ over $K$. In what follows include $\mu_9$ to ensure ramification at $3$ over $K$.

## An abelian subgroup of exact index

Choose an element $g$ with linear parts $-1$, fixing the indicated cyclotomic and radical data, with zero evaluations $x(g),z(g)$ and $f(g)\ne0$ at every prime. Its existence follows by the scalar lift, independent evaluations and commutators of the joint distribution proof. Explicitly, the scalar can be chosen simultaneously with identity on the deeper cyclotomic data and the fixed field $K(\mu_9)$ by CM open image after finitely many exclusions. It lifts with order two over the odd radical kernels and so fixes the radicals. Evaluation correction and the commutator adjustment act trivially on those base fields. Even though radicals have been supplied separately for each $r$, the disjointness argument for evaluations is unchanged: only the $r$-primary radical kernel matters for that residual representation. At each $r$ its old places thus split in the residual angular extension. The obstruction is the primitive value at Frobenius up to a unit, by the reciprocity computation. Every prime realizing the class of $g$ has the required nonzero point tests.

In $\operatorname{Gal}(J_0/K)$ let $H$ be the subgroup on which all determinant characters modulo $r$ equal one and both residual evaluations at each $r$ vanish. This subgroup is abelian: all linear parts commute, the primitive coordinate adds, and all Kummer translations on the radicals add since $\mu_r$ is fixed. The higher cyclotomic parts commute as well. By simultaneous surjectivity of evaluations on the kernel of the abelian and radical data and the independent residual determinants,
$$
                       [\operatorname{Gal}(J_0/K):H]=D .
$$
It contains $g$. Conversely a group element commuting with $g$ must have zero evaluations, by comparing its two products with the scalar $-1$ and using that two is a unit. The central coordinate law then forces each determinant to fix a nonzero value, hence to be one. Thus $H$ is the whole centralizer. This proves the minimal-index assertion for any abelian subgroup meeting the class, also after conjugation.

## Discriminant and least prime bounds

Let $B=J_0^H$, of absolute degree $2D$. Write $d_L$ for the absolute discriminant and $\mathrm{rd}(L)$ for the root discriminant of any number field $L$. The local different bound $v_{\mathfrak P}(\mathfrak D)\le e-1+e v_p(e)$ at a place over $p$ and (2) give
$$
       \log\mathrm{rd}(J_0)\le \sum_{p\mid30N}\log p
                             +\log[J_0:\mathbf Q]\ll_E\log(2N).
$$
Here $J_0$ is Galois over $\mathbf Q$, using the twisted cochains and the paired conjugate radicals, so each ramification index divides the total degree. Hence $\log d_B\ll_E D\log(2N)$. For the abelian extension $J_0/B$ let $\mathcal Q$ be the maximum of the absolute conductor norms of its characters. At any place at least half the characters attain the largest positive local exponent, since those of lower exponent form a proper subgroup. The conductor-discriminant formula implies
$$
             \log\mathcal Q\le \frac{2}{[J_0:B]}\log d_{J_0}
                                     \ll_E D\log(2N).
$$
Apply [Thorner–Zaman, Theorem 1.1 and (1.3)](https://arxiv.org/pdf/1604.01750) to $J_0/K$, this conjugacy class and $H$. The logarithm of the least degree-one prime norm is bounded by a constant times $\log d_B+\log\mathcal Q+[B:\mathbf Q]\log(2[B:\mathbf Q])$. Since $D\le N^5$, this is $\ll_E D\log(2N)$. Its rational norm gives (1). This estimates a witness to any prescribed **truncation**. It does not assert that the truncation is unsaturated at infinitely many study primes.
