# R2801 — Independent alternating groups on almost full blocks of every small prime-power CM splitting orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-independent-alternating-groups-on-almost-full-blocks-of-every-small-prime-power-cm-splitting-orbit.md)。以下保留全部证明正文。

# Independent alternating groups on almost full blocks of every small prime-power CM splitting orbit

Fix a CM elliptic curve $E/k$ over a number field containing the endomorphisms. Let $X/k$ vary over its torsors. Let a point of $X$ have degree $n=p^m\to\infty$, $p\ge7$, with distinct conjugates modulo torsion, and centered height
$$
 H=\widehat h\left(n^{-1}\sum_j(R_i-R_j)\right)\le n^{-1+o(1)} .
$$
Write $G$ for the permutation group of the normal closure of the point field over $k$. For all sufficiently large members of any such family there is a block system of $r$ blocks of size $u$ satisfying
$$
                  u=n^{1-o(1)},\qquad r=n^{o(1)},\qquad
            A_u^{\,r}\ \le\ G\ \le\ S_u\wr S_r                       \tag{1}
$$
in the ordinary imprimitive action, allowing $r=1$. In particular
$$
                       \log |G|=(1+o(1))n\log n.
$$
The lower inclusion persists over the maximal solvable extension of $k$. For prime degree, $G=A_p$ or $S_p$ for **every** sufficiently large prime in the family. This removes the projective-prime exclusion in [R2758](../notes/2026-12-12-superpolynomial-normal-degrees-and-alternating-groups-for-small-splitting-points-of-cm-torsors.md) and treats arbitrary exponents, including unbounded exponents at a fixed prime. It concerns every point at the stated height scale. Special choices of symmetric fields are not required.

For a rational usual CM class of exact order $n$ at a sufficiently large prime, [R2762](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md) ensures the distinctness for each degree-$n$ point after the fixed good CM base change. Thus (1) holds for any such point with image height at most $n^{1+o(1)}$ on the $n$-covering. The small representatives of [R2750](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md) qualify. When $m$ stays bounded one necessarily has $r=1$, since a nontrivial $r$ is at least $n^{1/m}$.

## Two restrictions on the permutation action

By [R2777](../notes/2026-12-12-a-sharp-height-exponent-without-a-normality-condition-and-large-relative-degrees-for-every-pair-of-conjugates.md), **every** point-stabilizer orbit off the fixed point has size at least $n^{1-o(1)}$, uniformly. Also if some fixed $t$ and some fixed $\rho>0$ give $t+1$ conjugates with $t$ independent differences to the first over $K=\operatorname{End}^0 E$ modulo torsion, the orbit of this ordered tuple cannot have size $\le n^{t-\rho}$ along a subsequence. Indeed the joint field degree of the differences is at most the tuple orbit size and each height is at most $4H$. The CM Lehmer estimate (3) of R2777 then gives
$$
                  H\gg_{E,k,t,\delta} n^{-(t-\rho)(1/t+\delta)}
$$
for any $\delta>0$, impossible for small enough $\delta$. We will use the two restrictions for different purposes.

Take a smallest nonsingleton block, possibly the whole set. Its size $u$ is at least $n^{1-o(1)}$ by the first restriction, so $r=n/u=n^{o(1)}$. Its setwise stabilizer induces a primitive group $J$ on it. An ordered tuple inside it costs at most $r$ times its orbit size under $J$. Use the space of differences within the block, over $K$. The $J$-action is faithful: equality of all differences modulo torsion would translate all centered vectors by the same vector, zero by summation. The dimension tends to infinity by the finite group bound in R2777. Centering here can be taken inside the block.

## The elementary abelian case

A minimal normal subgroup $N$ of $J$ is transitive by primitivity. If abelian, it is elementary abelian and regular, so $J$ acts affinely on $\mathbf F_p^a$ where $u=p^a$. If $a$ stays bounded on a subsequence, $|J|\le u^{a+1}$, so we can take a fixed $t$ larger than this bounded exponent plus one, and $t$ independent differences to a common member. This violates the tuple restriction.

If $a\to\infty$, extend the difference space to $\mathbf C$ and decompose under translations. Its character support spans the dual $\mathbf F_p$-space by faithfulness. The centered vector at the origin has nonzero projection at each supported character since its translations span, and no trivial component. Choose eight independent supported characters and a two-dimensional translation subspace on which they restrict to eight different nonzero characters. To do this, prescribe their values as linear forms on two basis vectors, using eight distinct nonzero rows in $\mathbf F_p^2$ including the two coordinate rows. The map of the whole translation space to these eight coordinates is surjective. On this plane the differences to the origin span dimension at least eight, by projecting to those distinct nontrivial characters. The rank over $K$ is the same as after scalar extension. Take eight independent differences there. The orbit of the nine entries has size at most $ru^3$, by choosing the affine images of the origin and the two basis points. This too is impossible.

## Simple factors and projective subspaces

Otherwise $N=T^j$ for a nonabelian finite simple group $T$. Let $L$ be a point stabilizer in $N$. The factors are conjugate by $J$ and already by the point stabilizer in $J$, since $N$ is transitive. The projections $L_i$ of $L$ are all proper. Indeed, if all were full, a subdirect product of isomorphic nonabelian simple groups is a product of diagonal copies, by successive application of Goursat's lemma. Its index would be a positive power of $|T|$, impossible for a prime power. Moreover $L=\prod_i L_i$: the product is normalized by the point stabilizer in $J$, and enlarging that stabilizer by it would otherwise give a strictly intermediate subgroup, by transitivity and properness of the product in $N$. This proves the product description on the coset spaces $T/L_i$. In particular $J$ permutes the coordinate fibers since it normalizes $N$ and permutes its factors.

If $j\ge2$ write $w=u^{1/j}$. A neighbor differing in just one coordinate has stabilizer orbit of size at most $j(w-1)\le(\log_2 u)\sqrt u$. This also bounds the orbit under the full point stabilizer in $G$, which preserves the block. This contradicts the first restriction.

We now have $N=T$. By [Guralnick, Subgroups of prime power index in a simple group, Theorem 1](https://doi.org/10.1016/0021-8693(83)90190-4), apart from bounded cases we have the natural alternating action or the point or hyperplane action of $\operatorname{PSL}_a(Q)$ on $u=(Q^a-1)/(Q-1)$ objects. In the latter case use duality to work with points. The action is doubly transitive, so the complex augmentation module is irreducible. The map taking formal differences to the actual differences modulo torsion is nonzero, hence injective on the augmentation module after scalar extension. Thus any distinct $t+1$ points give $t$ independent differences.

If $a$ stays bounded, $|J|$ is polynomial in $u$. For example, the centralizer of this doubly transitive simple group is trivial, and its automorphisms have the usual inner-diagonal, field and graph bound. Equivalently in dimension at least three one can use the preservation of lines below and the fundamental theorem of projective geometry. In dimension two the projective semilinear bound follows directly by normalizing a permutation in the normalizer to fix $\infty,0,1$ using $\operatorname{PGL}_2(Q)$. It preserves the translation group, the unique Sylow subgroup in the defining characteristic of the infinity stabilizer. Hence it is additive on the affine line. It normalizes the two-point stabilizer acting by square multipliers, so takes $cx$ to its value at $c$ times its value at $x$ for every nonzero square $c$. This extends to all multipliers by additivity since every element is a sum of two squares including zero. It is therefore a field automorphism. The polynomial bound contradicts the tuple restriction for large fixed $t$.

If $a\to\infty$, $J$ preserves lines: the stabilizer of two distinct points in $N$ has two remaining orbits, the other $Q-1$ points on the line and the points outside. This follows by completing a vector basis and adjusting the determinant, using $a\ge4$. The sizes distinguish them and $J$ normalizes $N$. Thus it preserves spans. Take nine distinct points in the span of four independent projective points, possible already at $Q=2$. The ordered orbit size is at most
$$
                    ru^4(1+Q+Q^2+Q^3)^9=n^{4+o(1)} .
$$
The nine entries give eight independent differences, again impossible. All subsequence arguments above give exclusions eventually, since a varying positive integer parameter has a bounded or a diverging subsequence.

## Separating the different blocks

Hence $A_u\le J\le S_u$. Let $P$ be the kernel of the action of $G$ on the $r$ blocks. Its projection in each $J$ is normal and contains $A_u$, since the remaining quotient has order at most $r!<|A_u|$. Thus $P'$ is a subdirect product of $r$ copies of $A_u$, and is normal in $G$. If two coordinates were joined in a diagonal factor, they would have a unique equivariant bijection of their $u$ letters for the action of $P'$. Indeed automorphisms of $A_u$ for $u\ge7$ are induced by permutations and its natural centralizer is trivial. The partition into such diagonal factors is preserved by $G$, as is this matching relation. A letter would then have a distinct matched neighbor whose orbit under its stabilizer has size at most $r-1$, contradicting the first restriction. Therefore $P'=A_u^r$, proving (1). This perfect subgroup survives passage to the maximal solvable base, and Stirling's formula proves the claimed asymptotic.

The conclusion restricts the fields of small representatives. It does not exclude the existence of a divisible usual direction admitting such fields.
