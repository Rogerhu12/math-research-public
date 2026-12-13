# R3150 — One genuine norm-kernel twist on the entire wild tower and every transverse support in a two-place wreath extension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-genuine-norm-kernel-twist-on-the-entire-wild-tower-and-every-transverse-support-in-a-two-place-wreath-extension.md)。以下保留全部证明正文。

# One genuine norm-kernel twist on the entire wild tower and every transverse support in a two-place wreath extension

Use $E=E_{225}$, its CM field $K=\mathbf Q(\sqrt{-3})$, the fixed old marking, the stipulated ordinary split prime $p$ and the actual projective ring class fields $L_b$ of [the short-prime local surjectivity theorem](../notes/2026-12-13-full-local-mordell-weil-surjectivity-and-no-relaxation-of-any-usual-primary-selmer-condition-above-one-short-prime-on-the-wild-tower.md). Fix $i\ge2$, $k=L_i$ and one place $v$ above one of that theorem's good inert primes $q$. Write $k_j=L_{i+j}$, $G_j=\operatorname{Gal}(k_j/k)=C_{p^j}$ and $S_j$ for the $p^j$ places above $v$. They split completely throughout the tower, with common residue field $\mathbf F_{q^2}$. The earlier theorem proves actual point surjectivity onto the local direct sum, including at every descendant level. The supply of suitable small $q$ for almost every $p$ in the specified ray and the two-dimensional local point calculation are inputs from that result and [R2562](../notes/2026-12-12-primitive-weil-pairings-of-fixed-points-at-large-prime-factors-of-heegner-conductors.md).

There exists a **single** cyclic field $C/k$ of degree $p$, totally ramified at $v$, split at all places above $p$ and at bad places, and ramified outside $v$ at at most one further prime $w$. At $w$ the residual Frobenius on $E[p]$ is $-1$ and the residue characteristic differs from $p$. Let
$$
      A=\ker(N:\operatorname{Res}_{C/k}E\longrightarrow E),\qquad
      R=\mathbf Z[\zeta_p],\qquad \pi=\zeta_p-1 .
$$
For every $j\ge0$, identify $A[\pi]$ with $E[p]$ using the usual cyclic norm-kernel identification. Then
$$
 \operatorname{Sel}_\pi(A/k_j)=
 \ker\left(\operatorname{Sel}_p(E/k_j)
       \longrightarrow\bigoplus_{u\in S_j}E(k_{j,u})/p\right).        \tag{1}
$$
The maps in (1) are surjective, and their target modules are isomorphic to $\mathbf F_p[G_j]^2$. There are point-defined sections simultaneously commuting with restriction and corestriction throughout the tower. In particular, with compatible choices,
$$
 \operatorname{Sel}_p(E/k_j)
       \simeq\operatorname{Sel}_\pi(A/k_j)\oplus\mathbf F_p[G_j]^2.    \tag{2}
$$
If $\Gamma=\operatorname{Gal}(\bigcup k_j/k)$, passing to the direct limit under restriction gives a split difference $C_{\rm lc}(\Gamma,\mathbf F_p)^2$, the continuous locally constant functions with the translation action. Its compact dual is $\mathbf F_p[[\Gamma]]^2$. At each level the projection of the kernel in (1) to the original usual $\Sha(E/k_j)[p]$ is surjective. The sections in (2) thus identify precisely which two regular representations come from point Kummer classes.

There is also a simultaneous finite-level realization. For each fixed $j$ one can find a Galois extension $W/k$ containing $L=k_j$ with
$$
             \operatorname{Gal}(W/k)\simeq C_p\wr G_j
                          =\mathbf F_p[G_j]\rtimes G_j.
$$
Outside the existing ramification of $L/k$, at most two primes of $k$ are ramified, the parent $v$ and one additional prime of good reduction which splits completely in $L/k$ and is silent on $E[p]$ at all its lifts. Over $L$ index the coordinate characters by $u\in S_j$. For each nonzero $b\in\mathbf F_p^{S_j}$, let $C_b/L$ be the degree-$p$ character field for this linear combination, and $A_b$ its genuine norm kernel. Scalar multiples of $b$ give the same field. One has the equality of subgroups of $H^1(L,E[p])$
$$
 \operatorname{Sel}_\pi(A_b/L)=
 \ker\left(\operatorname{Sel}_p(E/L)\longrightarrow
          \bigoplus_{u:b_u\ne0}E(L_u)/p\right).                       \tag{3}
$$
Thus its dimension is exactly $\dim\operatorname{Sel}_p(E/L)-2|\operatorname{supp} b|$, and it again maps onto the whole original $\Sha(E/L)[p]$. In particular the strict conditions at all subsets of a parent fiber occur inside one Galois extension with only two possible new ramified primes downstairs.

## Realizing a prescribed local character with one silent place

The following argument works over each of the indicated finite fields $B=k$ or $k_j$. Its residual CM image over $B$ is abelian of order prime to $p$. It contains the simultaneous scalar $-1$, which fixes $\mu_p$ by the determinant. For clarity, in the projective split torus description one may prescribe $-1$ in both $p$-adic coordinates of the CM representation and prescribe trivial action on the fixed old data. The CM open image over the fixed old field contains the full product of the split local units at $p$ for all sufficiently large $p$. The ratio of the two units $-1,-1$ is one at every precision, so this element fixes every projective layer; this is precisely the stabilizer of the graph coordinate in [the direct-point tower](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md). Equivalently use a principal CM ray representative congruent to $1$ at the old marking and to $-1$ at both factors of a sufficiently high power of $p$.

Let $S$ be a finite set of places of $B$ including all the requested places, all places above $p$, and all bad places. At one distinguished $u\in S$ over $q$ choose a tame ramified character to $\mathbf F_p$. This exists since $p\mid q+1$ and the residue field has order $q^2$. At all other places of $S$ prescribe the zero character. Denote these local specifications by $\xi_s$. We use the finite space of virtual units
$$
       V_S=\{a\in B^\times/B^{\times p}:\ 
                       \operatorname{ord}_t(a)=0\bmod p\quad(t\notin S)\}.
$$
Finiteness follows from the finite generation of the $S$-units and the finiteness of the $S$-class group. Use local invariant maps for the pairing of $\mathbf F_p$ with $\mu_p$. The functional $a\mapsto\sum_{s\in S}\langle\xi_s,a_s\rangle$ on $V_S$ is prescribed. Restriction embeds $V_S$ in $B(\mu_p)^\times/B(\mu_p)^{\times p}$ since the degree is prime to $p$. The Kummer extension generated by its $p$th roots over $B(\mu_p)$ has Galois group the full dual of $V_S$ with values in $\mu_p$. Over $B(\mu_p)$ it is linearly disjoint from $B(E[p])$, whose degree is prime to $p$.

Choose a place $w\notin S$ by Chebotarev, splitting in $B(\mu_p)$, having scalar $-1$ on $E[p]$, and with the residue-symbol functional of $V_S$ equal to the negative of the preceding sum in chosen coordinates. A conjugate Frobenius amounts to a common unit change of the chosen $\mu_p$ coordinate and can be absorbed in the choice of tame character. One may choose $w$ of absolute residue degree one: places of absolute residue degree greater than one have density zero among the primes of the fixed field $B$, whereas the specified Frobenius conjugacy class has positive density. No effective size bound is asserted for $w$. At $w$ the chosen tame character of units gives the required local cancellation on $V_S$; a unit class here means the valuation-zero-modulo-$p$ part, independent of representatives modulo $p$th powers. If the original sum vanishes one can also take the character of units to be zero.

Allow now the enlarged space $V_{S\cup\{w\}}$. Modulo $V_S$ it has dimension at most one, detected by valuation at $w$. The unramified part of the local character at $w$, still free, cancels the sum on any such remaining generator without altering its values on $V_S$. The local specifications now annihilate the entire obstruction to a global character unramified outside $S\cup\{w\}$. Explicitly, annihilators of unramified characters at all other places are the valuation-zero-modulo-$p$ local Kummer classes. Poitou–Tate duality with those unramified conditions and with prescribed local classes on $S\cup\{w\}$ gives the asserted global realization. Equivalently this is the extension criterion for a linear functional on the idèles modulo principal idèles, local units off this set and $p$th powers. The prescribed ramification at $u$ makes the resulting character surjective.

## Genuine residual conditions at all layers

First apply the construction over $k$ with $u=v$, prescribing splitting also at all other places above the same rational prime if desired. The field $C$ stays disjoint from the wild tower because it is totally ramified at $v$ and the tower is completely split there. Thus $Ck_j/k_j$ has degree $p$. Above its auxiliary prime all residue degrees in $k_j/k$ are powers of the odd prime $p$. Good reduction persists there and the induced residual Frobenius remains $(-1)^{p^d}=-1$. The usual local finite space at such a prime vanishes. The whole residual local $H^1$ vanishes as well: the finite dimension equals $\dim E[p]^{\rm Fr=1}=0$ and the singular quotient is dual to the finite space by local Tate duality.

For a cyclic degree-$p$ field, the residual local condition for its norm-one variety has the same dimension as the usual $E[p]$ Kummer condition. Their intersection inside the latter is the local norm subgroup modulo $p$. These are the actual local comparison and self-duality statements of [Mazur–Rubin, Propositions 4.4 and 5.2 and Lemma 5.5](https://annals.math.princeton.edu/2007/166-2/p08). At primes above $p$ or of bad reduction our prescribed field is split, also after base change. At other good unramified places the local norm is surjective. At every $u\in S_j$ we have good reduction and tame total ramification of degree $p$, so the norm equals $pE(k_{j,u})$ and the intersection is zero. Thus the genuine $\pi$-condition is complementary to the ordinary local condition there. The short-prime theorem gives
$$
    E(k_j)/pE(k_j)\twoheadrightarrow
                   \bigoplus_{u\in S_j}E(k_{j,u})/p \simeq E[p]^{S_j}.
$$
Global reciprocity against these rational point Kummer classes implies that any global cohomology class satisfying usual conditions outside $S_j$ already lies in the usual condition at all its places. Indeed the point values exhaust the local finite direct sum, and that sum is self-annihilating. A class satisfying the new complementary conditions must therefore be zero locally on $S_j$. Conversely every strict class satisfies the new conditions, proving (1).

The action of $G_j$ on $S_j$ is regular and the local identifications are transported by the split places. Choose a compatible distinguished place in the tower and a basis at $v$. At level $j$ the finite set of classes in $E(k_j)/p$ taking the first basis value at the distinguished place and zero at the other places is nonempty, and likewise for the second basis value. The point norm maps each such set into the corresponding set at the previous level by the sum of the local values. Inverse limits of these finite nonempty sets are nonempty: every finite list of transition requirements is met by taking a point at the deepest listed level and its successive norms. Choose two such sequences. Their $G_j$-translates define the sections of (2). Corestriction on the local function module sums over children. Restriction repeats a value at each child, and restriction of the norm of a point modulo $p$ is exactly the sum of its relative conjugates. This proves both compatibilities and the stated direct-limit formula, interpreted using finite-layer usual Selmer groups. Finally, the usual Kummer sequence maps onto $\Sha(E/k_j)[p]$. Subtracting a genuine point lifting the entire local value gives a strict representative of each class, proving the surjectivity assertion.

## All supports in one extension

Fix $j$ and perform the one-auxiliary construction over $B=L=k_j$ at one distinguished child $u_0$. Prescribe zero at the other children. The absolute degree-one choice of $w$ places it over a prime of $k$ splitting completely in $L/k$. The $G_j$-conjugates of the chosen character therefore have pairwise distinguished children and have all possible auxiliary ramification over a single prime of $k$. They are independent: on tame inertia at any one child only its own character is nonzero. Their character span is a regular $\mathbf F_p[G_j]$-module, and the compositum $W$ is Galois over $k$ with the dual regular module as kernel over $L$. The resulting extension of $G_j$ by the regular module splits since $H^2(G_j,\mathbf F_p[G_j])=0$ by Shapiro. This proves the wreath product assertion, including the case $j=0$.

The linear combination indexed by $b$ is ramified at exactly the children in its support among $S_j$, and all places where it could ramify outside $S_j$ are silent. All prescribed bad and coefficient places split. Applying the same local norm comparison and ordinary point surjectivity to the chosen subset proves (3) and its surjectivity onto $\Sha(E/L)[p]$.

[The earlier single norm-kernel residual identification](R1082-the-full-usual-group-of-the-specified-short-inert-norm-kernel-is-finite-and-its-even-blocks-have-half-length-at-most-its-actual-hall-depth.md) already uses local complementarity and global reciprocity at a single specified inert conductor. The earlier [full-fiber theorem](../notes/2026-12-13-full-local-mordell-weil-surjectivity-and-no-relaxation-of-any-usual-primary-selmer-condition-above-one-short-prime-on-the-wild-tower.md) supplies all the geometric point evaluations used here. Here one abelian variety over the fixed parent implements the entire tower, its point sections commute with both transition maps, and the separate finite wreath extension realizes every support in the same fiber. The uniformizer-Selmer groups in (1) and (3) can contain strict representatives of every original residual Tate–Shafarevich class. These results leave the original divisible corank undetermined.
