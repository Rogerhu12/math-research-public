# R2370 — Small Weil fibers for every usual class and the minimum degree needed to put several of their points in a solvable extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-small-weil-fibers-for-every-usual-class-and-the-minimum-degree-needed-to-put-several-of-their-points-in-a-solvable-extension.md)。以下保留全部证明正文。

# Small Weil fibers for every usual class and the minimum degree needed to put several of their points in a solvable extension

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. For a product $n$ of powers of sufficiently large good split study primes, choose a one-sided CM ideal $(\alpha)$ of norm $n$, and take the generator with $\alpha\bar\alpha=n$. The finite group $E[\alpha]$ is cyclic of integer order $n$. Fix a generator $T$, its scalar field $L=K(T)$, and the normalized function $f=f_{n,T}$ of divisor $n[T]-n[O]$ with leading coefficient one at $O$ in $-x/y$. Let $y\in\operatorname{Sel}_n(E/\mathbf Q)$ be any finite usual Selmer class, including a class which has no lift to the next level. Write $a\in L^\times$ for its Weil pairing with $T$, choosing the sign convention in which evaluating $f$ gives the contraction of the point Kummer map. The notation $a$ denotes a representative modulo $L^{\times n}$.

**Theorem.** A representative can be chosen so that every point of the exact fiber $f(Q)=a$ satisfies
$$
                 \widehat h(Q)\ll_E \sqrt{[L:K]}\log(2n)+1.
                 \tag{1}
$$
Its field $L(Q)$ kills the $\bar\alpha$ component of the Weil–Châtelet image of $y$. If $n=p$ is prime and the original class has nonzero image in $\Sha(E/\mathbf Q)[p]$, the entire fiber is reduced and irreducible of degree $p$ over $L$. This last assertion holds for every representative of its radical.

Take any finite list of such data $(n_i,\alpha_i,T_i,y_i)$, allowing repetitions, opposite choices, products of primes, and prime powers. There is a finite abelian extension $B/K$ containing the scalar fields and roots of unity $\xi_i\in B$ such that each $\xi_i$ is an $n_i$-th power in $B$. Write $\Omega_i$ for the geometric fiber of
$$
                            f_i(Q_i)=a_i\xi_i.                         \tag{2}
$$
All its points still satisfy (1). Over $K^{\rm ab}$ the Galois permutation group of the union of the labeled fibers contains the independently acting product $\prod_i A_{n_i}$. Here a union of labeled fibers means the disjoint union, with its specified permutation actions. In particular every choice of one point from each fiber has degree $\prod_i n_i$ over $B$ and over $K^{\rm ab}$.

Let $D$ be any number field containing $K$ and let $D^{\rm sol}$ be the union of the finite solvable Galois extensions of $D$. If one point from each of the selected fibers belongs to $D^{\rm sol}$, then
$$
                         [D:K]\ \ge\ \prod_i n_i .                    \tag{3}
$$
For $D\supset B$ the minimum possible $[D:B]$ is exactly $\prod_i n_i$. The choice of the points within the fibers does not affect any assertion. The auxiliary cyclotomic degrees used in making (2) can all be taken prime to every study prime in the finite list. If both CM directions of a class are included, the compositum of the two point fields kills the whole original class after base change to $B$.

[The previous height theorem](../notes/2026-12-12-small-arithmetic-representatives-for-every-virtual-radical-and-a-quadratic-height-cost-for-replacing-them-by-points.md) supplies the small arithmetic representative and the uniform comparison with the normalized Weil function. [The cyclic Heegner splitting theorem](../notes/2026-12-12-every-usual-class-has-a-cyclic-splitting-field-of-its-period-and-an-exact-weil-chatelet-kernel.md) supplies different point representatives of the full original class in abelian extensions of a fixed Heegner field. The degree in (3) concerns the points in the specified small fibers. It need not be a lower bound on the degrees of all fields killing the original class.

## The projected Kummer classes on exact fibers

Over $L$, pairing with $T$ induces an isomorphism of Galois modules $E[\bar\alpha]\simeq\mu_n$. Indeed $E[\alpha]$ is cyclic of order $n$, is its own orthogonal for the full Weil pairing, and complements $E[\bar\alpha]$. The evaluation formula holds with exactly the chosen normalization. One can choose a function $g$ with $g^n=f\circ[n]$, normalizing its leading coefficient at $O$ to $1/n$. Its divisor is $[n]^*([T]-[O])$, which is principal, and translation of $g$ by an $n$-torsion point multiplies it by the corresponding Weil pairing, up to the single common choice of sign. Thus for $Q$ in (2) the projection of the full point Kummer class $\kappa_n(Q)$ to $E[\bar\alpha]$ equals that of $y$ after restriction to $B(Q)$. For the untwisted fiber the same statement holds over $L(Q)$.

If $[n]R=Q$, then $[\bar\alpha]([\alpha]R)=Q$. Applying $[\alpha]$ to the projected equality gives
$$
          \kappa_{\bar\alpha}(Q)
               =[\alpha]\operatorname{pr}_{\bar\alpha}(y)|_{B(Q)} .
$$
Multiplication by $\alpha$ is invertible on the $\bar\alpha$-torsion. Passing to Weil–Châtelet cohomology consequently kills the required projection. For both complementary projections the two vanish on the compositum. The height bound follows by taking the representative of [the small-representative theorem](../notes/2026-12-12-small-arithmetic-representatives-for-every-virtual-radical-and-a-quadratic-height-cost-for-replacing-them-by-points.md), which gives $h(a)\ll_E n\sqrt{[L:K]}\log(2n)$ and $|\widehat h(Q)-h(f(Q))/n|\le C_E$. Multiplication by any root of unity preserves absolute height exactly.

In the case $n=p$, restriction of the nonzero rational Weil–Châtelet class to $K$ preserves order, by corestriction and $[K:\mathbf Q]=2$. Its components are interchanged by conjugation, so both have order $p$. The degree $[L:K]\mid p-1$ preserves their order as well. Over any residue field of any point of the untwisted fiber the projected class vanishes, so its residue degree over $L$ is divisible by $p$ by corestriction. The sum of these degrees weighted by multiplicities is $p$. This proves the assertion on the whole untwisted fiber. The same degree argument works for any $n$ if the opposite component retains exact order $n$ over $L$.

## Geometric monodromy in all degrees

Over an algebraically closed field of characteristic zero, the map $f$ is indecomposable whenever $T$ has exact order $n$. Indeed, suppose $E\to C\to\mathbf P^1$ is a factorization with the two degrees strictly bigger than one, and take $C$ smooth projective. Riemann–Hurwitz gives $g(C)\le1$. If it is one the first map is unramified, whereas above zero there is just the single point $T$. If $C$ is rational, the second map has one point over zero and one over infinity. In a coordinate on $C$ it is a constant times a power of degree $e>1$. This makes $(n/e)([T]-[O])$ principal, contradicting the order of $T$. Thus the geometric monodromy on $n$ letters is primitive by the correspondence between intermediate fields and blocks.

There is total ramification over both $0$ and $\infty$. Riemann–Hurwitz leaves exactly two units of ramification elsewhere. Either there is a separate branch value with a transposition, or there is a value with a $3$-cycle, or the remaining inertia is a product of two disjoint transpositions. In the first case the conjugate transpositions generate $S_n$, since the connected components of their graph form a block system. In the second case the classical theorem of Jordan on primitive groups containing a prime cycle gives $A_n$ for $n>10$. For the third case apply Liebeck's Theorem 1 to the subgroup generated by the double transposition. It has two nontrivial orbits and fixes $n-4\ge2$ letters. Thus the group is doubly transitive. [Liebeck, *Extensions of a theorem of Jordan on primitive permutation groups*, 1983.](https://doi.org/10.1017/S1446788700023181)

Here is the short remaining argument in that case. Write $S$ for the four moved letters, $g$ for a uniformly random group element and $X=|S\cap gS|$. Double transitivity gives
$$
             \mathbf E X=16/n,\qquad
             \mathbf E\bigl(X(X-1)\bigr)=144/(n(n-1)).
$$
The first quantity exceeds the second for $n>10$. Some translate meets $S$ in exactly one letter. The commutator of the two double transpositions on these supports is a $3$-cycle, as the two transpositions avoiding the common letter commute with everything in the other support. This reduces to the preceding case. One can also see the $3$-cycle implication directly. The hypergraph of supports of all conjugate $3$-cycles is connected by primitivity. Starting with a triple on which the alternating group acts, adjoin intersecting triples in turn. A triple meeting the current set in two letters enlarges its alternating group by one letter, by conjugating the triple and taking inverses. For a single common letter, conjugate a triple of the old set through the new cycle to obtain a triple with two old letters and one new one, then adjoin the second new letter. This gives the alternating group on the full set.

All the degrees here are odd. An $n$-cycle at either endpoint is therefore even. If the geometric group is $S_n$, at least one interior inertia permutation is odd since all geometric inertia groups together generate the group. It is a transposition by the residual ramification count. Its conjugates generate $S_n$. If the geometric group is $A_n$, the conjugates of any nontrivial interior inertia generate $A_n$ by simplicity. Thus in either case there is an interior branch value whose inertia normally generates the entire geometric group.

## Independent torsion translates and one cyclotomic specialization

Write $G_i$ for the geometric group, either $A_{n_i}$ or $S_{n_i}$. Over the target coordinate $t$ consider $f_i(Q_i)=a_i\eta_i t$. Choose roots of unity $\eta_i$ so that the finite nonzero branch loci of all these maps are pairwise disjoint. At each step only finitely many ratios are forbidden. All $\eta_i$ can be taken of a common sufficiently large prime order $l$, or order one, where $l\equiv-1$ modulo every study prime in the list. Dirichlet's theorem supplies arbitrarily large such $l$. Their orders and Euler degrees are therefore prime to every study prime.

Take the compositum of the geometric Galois closures. Its group projects onto each $G_i$. At the interior branch value of factor $i$ just identified, inertia maps trivially to all other factors and surjects to the inertia of the $i$th cover. The normal closure therefore contains a copy of $G_i$ in that factor alone. This proves that the compositum has full geometric group $G=\prod_iG_i$, including for arbitrarily many repetitions of an identical cover. The same inertia groups show that its function field intersects $\overline{\mathbf Q}(t^{1/d})$ in $\overline{\mathbf Q}(t)$ for every $d\ge1$. Indeed any such intersection is Galois over $\overline{\mathbf Q}(t)$, is unramified at every interior branch value, and hence is fixed by the product of the indicated normal closures. The compositum cover satisfies the geometric pullback condition (PB) of Zannier.

Choose a finite number field $k$ over which the geometrically connected Galois cover, its full group action, and all individual maps are defined. It may be enlarged to absorb the fields of constants. Write $k^c=k(\mu_\infty)$. Zannier's Theorem 2.1, in dimension one, shows that away from finitely many roots of unity the fiber of this cover over a root of unity has degree $|G|$ and is irreducible over $k^c$. Omit the finitely many branch values as well. The fiber is then a Galois torsor with full Galois action $G$. [Zannier, *Hilbert irreducibility above algebraic groups*, Theorem 2.1.](https://arxiv.org/abs/1001.3079)

Choose a specialization $t=\zeta$ of sufficiently large prime order $l'$ with the same congruences as $l$, and set $\xi_i=\eta_i\zeta$, $B=(\prod_i L_i)(\mu_l,\mu_{l'})$, with the product of fields denoting compositum. This $B/K$ is abelian by CM and cyclotomic theory. The orders of $\xi_i$ are coprime to $n_i$, so they are already $n_i$-th powers in $B$. The auxiliary field $k$ used to apply Hilbert irreducibility need not belong to $B$. The extension $k^c K^{\rm ab}/k^c$ is abelian, so the specialized group over $k^c K^{\rm ab}$ contains $[G,G]=\prod_i A_{n_i}$. Restricting the base to $K^{\rm ab}$ or to $B$ contains the same permutations. They act transitively on the product of the individual point sets. This proves the orbit and degree assertions.

## The exact lower bound for the base of a solvable extension

Let $F=K^{\rm ab}$, let $M/F$ be the joint splitting field of (2), and let $\mathcal G=\operatorname{Gal}(M/F)$ with its faithful permutation action on the labeled fibers. Write $A=\prod_i A_{n_i}\subseteq\mathcal G$. For an arbitrary $D/K$ set $H=\operatorname{Gal}(MFD/FD)$, identified with its restriction image in $\mathcal G$. Then
$$
         [\mathcal G:H]\le[FD:F]\le[D:K],\qquad
         [A:A\cap H]\le[\mathcal G:H].
$$
If $D$ contains $B$, then $[FD:F]\le[D:B]$. The extension $FD/D$ is abelian, and base change of a solvable extension of $D$ is solvable over $FD$. If $Q_i\in D^{\rm sol}$, the image of $H$ on the orbit of $Q_i$ is solvable, by taking the normal closure of this point over $FD$. If the $i$th projection of $A\cap H$ were all of $A_{n_i}$, this orbit would be the entire $i$th fiber and the permutation image would contain the nonabelian simple group $A_{n_i}$. Thus all these projections are proper. Every proper subgroup of $A_n$ has index at least $n$ for $n\ge5$: a smaller coset action would embed the simple group $A_n$ into $S_{n-1}$, impossible by orders. Multiplication of the separate indices proves (3), even if $D/K$ has no normality properties. Equality over $B$ is attained by $D=B(Q_1,\dots,Q_t)$, of degree $\prod_i n_i$. The conclusion also excludes $D^{\rm sol}$ for an arbitrary number field $D$ with $[D:\mathbf Q]<\prod_i n_i$, by replacing $D$ with $KD$.

This argument constructs points with small canonical height and prescribed Weil–Châtelet splitting behavior in fields of explicitly large nonsolvable monodromy. It applies to old point classes as well. A comparison that distinguishes additional usual classes from old points on infinitely many primes is still needed.
