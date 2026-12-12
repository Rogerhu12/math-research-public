# R2367 — An infinite elementary ring class tower with one fixed rank-zero norm kernel, exact primary lengths and cohomologically trivial descent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-infinite-elementary-ring-class-tower-with-one-fixed-rank-zero-norm-kernel-exact-primary-lengths-and-cohomologically-trivial-descent.md)。以下保留全部证明正文。

# An infinite elementary ring class tower with one fixed rank-zero norm kernel, exact primary lengths and cohomologically trivial descent

Fix one of the density-one original primes $r$ in [the toric cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md). In this note $r$ stays fixed through the entire infinite construction. Use the original $E=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, the regular split auxiliaries and the true joint ring class elements $\Theta_S$ of [the multi-prime criterion](../notes/2026-12-12-the-coherent-quadratic-toric-form-on-all-regular-split-auxiliaries-and-its-exact-two-prime-test-for-the-original-selmer-group.md). Let $\kappa$ be the minimum nonzero augmentation degree on all finite regular supports, giving the zero element infinite degree. Then
$$
           2\le \dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)
                 \le \kappa \le r-2-(1-o(1))\sqrt r,
                       \qquad \kappa\ \text{even}.
$$
The upper bound uses just one of the given short ordinary auxiliary primes.

There exist a cyclic degree-$r$ ring class extension $C/K$ and an infinite elementary abelian ring class tower disjoint from $C$, with character space $W$ of countably infinite dimension over $\mathbf F_r$, with the following properties. Write $A=\ker(\operatorname{Res}_{C/K} E\to E)$ over $K$. For any finite-dimensional subspace $U\subset W$ let $D_U/K$ denote its field, of degree $r^{\dim U}$. Then $A(D_U)$ and $\Sha(A/D_U)$ are finite, and
$$
                  v_r\#\Sha(A/D_U)=2\kappa\, [D_U:K] .
 \tag{1}
$$
The same statements hold for the dual. In every subextension, restriction identifies the smaller primary group with the full invariants of the larger one, and corestriction on these primary groups is surjective. The finite group $\Sha(A/D_U)[r^\infty]$ is cohomologically trivial over $\operatorname{Gal}(D_U/K)$: all Tate cohomology groups vanish for every subgroup.

## A constant nonzero initial form on infinitely many character directions

Take a compatible choice of order-$r$ angular character at each regular prime. Write $V$ for their algebraic direct sum, the space of finitely supported characters. For finite nonempty $S$ multiply $\Theta_S\bmod r$ by $\prod_{q\in S}(a_q-2)^{-1}$. The degree-$\kappa$ homogeneous pieces are compatible on coordinate subspaces by the actual trace identity in the multi-prime criterion. They define a homogeneous polynomial function $H:V\to\mathbf F_r$ of degree $\kappa$, polynomial on each finite coordinate space. Since $\kappa<r-1$, interpolation on the nonzero residue classes supplies $v$ with $H(v)\ne0$, realized by a character primitive at all primes of its support. Take $C$ to be its cyclic degree-$r$ field. For every direction $z$ with $H(z)\ne0$ the individual order-$r$ Hecke twists and their conjugates are nonzero and the associated reflection norm kernel over $\mathbf Q$ has primary order exactly $r^\kappa$. Its cyclic norm kernel over $K$ has primary order $r^{2\kappa}$, by the same rank-zero BSD calculation. Its order-$r$ local directions are given by the actual character weights. In particular the substitution from a multivariate group ring into one cyclic line is $1+T_q\mapsto(1+T)^{z_q}$; its initial homogeneous term evaluates at $z_q$, including the normalization units on the chosen support.

We construct $W$ with
$$
                     H(av+w)=a^\kappa H(v)
                  \qquad(a\in\mathbf F_r^\times,\ w\in W).
 \tag{2}
$$
Suppose the first finite subspace $W_0$ has already been chosen. Use arbitrarily many fresh regular auxiliary primes splitting in $C$ and all previously constructed fields, and at which Frobenius on $E[r]$ is $-1$. These exist: over $K$ the CM division field at $r$ has degree prime to $r$, and it admits the scalar $-1$ by the CM ray description (use generators one at the old conductor and minus one at $r$). The compositum of the previously specified fields is an abelian $r$-extension over $K$. Chebotarev gives degree-one primes with both requirements. Their rational norms are one modulo $r$, their trace is $-2$ modulo $r$, and they are split rational primes of $K$.

Let $x$ range over the independent characters at these fresh primes. Impose on $x$ splitting at the finite places over $r$, the old bad primes, the support of $v$ and the supports already used. These are linear equations, since ramification of $x$ there is already absent. For every $b\in W_0$, impose vanishing of the coefficients of $t^j$, $1\le j\le\kappa$, in
$$
                         H(v+b+tx)-H(v+b).
$$
Each equation in the coordinates of $x$ is homogeneous of degree $j$, and the sum of their degrees, including the splitting equations, is bounded independently of how many fresh primes are available. By Chevalley–Warning there is a nonzero simultaneous solution when the number of fresh variables exceeds this degree sum; the zero solution exists and the solution count is divisible by $r$. This extends (2) to $W_0+\mathbf F_r x$ by homogeneity. Iterate on disjoint finite supports. Each chosen field splits at all previous support primes and the later support primes split in the older fields. In the resulting compositum, a new ramification prime of $W$ has a local degree-$r$ totally ramified extension, and splits in $C$. The tower is totally split at the original ramification of $C$, at the old bad primes and at $r$.

## Computing the primary length with all local factors

The Tate module of $A$ has the nontrivial characters of the cyclic line $v$ tensored with the two CM lines of $E$. After taking $D_U/K$, its $L$-value involves the labels $av+w$ with $a\ne0$, $w\in U$. These are partitioned into exactly $|U|$ projective lines with representatives $v+w$ ($w\in U$). Each contributes a nonzero product of Rankin values whose valuation after division by $\Omega(E/K)^{r-1}$ equals $2\kappa$. In fact (2) applies to the **actual support** of that direction. In the primitive squarefree formula the class denominator is $\prod(q-1)/3$ and the Gauss factors are $q/(q-1)^2$ for each ramified regular $q$. Only the product of the $q$'s and fixed old units remains after cancellation; no power of $r$ occurs here.

Equivalently $\operatorname{Res}_{D_U/K}A$ is $K$-isogenous to the product of the cyclic norm kernels belonging to these $|U|$ lines. This follows already on rational permutation lattices by the displayed character partition: rationalizing the integral augmentation twists of $E$ makes the direct-sum isomorphism, whose denominators can be cleared to obtain an isogeny. Every line has full rank-zero BSD over $K$ by the CM theorem used in the cardinality formula. Isogeny invariance and equivalence of BSD under Weil restriction give rank zero and full BSD for $A/D_U$. In using this argument for the order below we take the Néron data of $A/D_U$ itself.

* At $r$, both $D_U/K$ and the original splitting extension are unramified. The determinant differential from the augmentation basis of $A$ remains a Néron generator there. At every complex place the augmentation basis identifies $A$ with $E^{r-1}$, giving the product volume. The discriminant of $D_U$ has no prime factor $r$. Thus the BSD period of $A/D_U$ differs from $\Omega(E/K)^{(r-1)|U|}$ by an $r$-unit factor, allowing discriminant square roots; all other finite differential indices are prime to $r$.
* At each old ramified place of $C$, the new tower is split. The rational component group there has trivial $r$-part: the geometric $r$-part is $E[r]$ with no Frobenius-fixed line, as in the cardinality formula. At a new ramified regular place of $D_U$, the variety $A$ has good reduction already over $K$ (indeed $C$ splits there), and still has good reduction after that ramified extension. At the remaining places where $E$ has bad reduction the tower is split, and the geometric component-group primes of $A$ there are among the old primes from $E$ since the twist of the augmentation lattice is unramified. Every other place has good reduction.
* The field $CD_U/K$ is an $r$-extension, disjoint from $K(E[r])/K$ of prime-to-$r$ degree. Since $E(K)[r]=0$, also $E(CD_U)[r]=0$. Over that field both $A$ and its dual are isomorphic to $E^{r-1}$; on the dual use the quotient permutation lattice by its diagonal. Thus neither rational torsion factor in the BSD formula contributes at $r$.

This proves (1). The isogeny $A^\vee\to A$ of degree prime to $r$ from the cardinality formula works here as well (over $K$ the unsymmetrized $s-1$ already identifies the dual and augmentation lattices). It gives the same length for the dual.

## Invariants, norms and Tate cohomology

Take any intermediate extension $D/D'$ of the indicated finite tower, with group $J$, and let $M(D)=\Sha(A/D)[r^\infty]$. The groups $A(D)$ and $A^\vee(D)$ are finite of order prime to $r$. Inflation–restriction identifies the $r$-primary invariant Weil–Châtelet group over $D$ with the $r$-primary Weil–Châtelet group over $D'$, since both intervening cohomology groups of the point module are zero at $r$.

The local norms on the dual are surjective on $r$-primary completions. At any ramified place of $D/D'$ the residue field at the underlying split prime $q$ remains $\mathbf F_q$ by the mutual splitting conditions. The varieties $A$ and its dual split as powers of $E$ there, and $r\nmid\#E(\mathbf F_q)$. Local points are $r$-divisible, so the local claim follows even from the diagonal. At all unramified good places the norm is surjective by Lang on reduction and trace surjectivity on the unramified formal filtration. The other old places split completely. Local Tate duality therefore makes restriction injective on the relevant local Weil–Châtelet groups. Global descent gives
$$
                       M(D')\ \simeq\ M(D)^J .
$$
The same proof applies to $A^\vee$. The usual Cassels–Tate pairing is perfect on all the finite primary groups here, and restriction and corestriction for dual abelian varieties are adjoint. Injectivity of restriction for the dual implies surjectivity of corestriction for $A$. Hence the internal group norm maps $M(D)$ onto $M(D)^J$.

For cyclic $J$ this gives vanishing of Tate degree zero. The Herbrand quotient of the finite module is one, so all its Tate groups vanish. For an arbitrary elementary subgroup use a cyclic normal chain and Hochschild–Serre; each intermediate invariant module is the corresponding smaller primary group just identified, and all positive cohomology vanishes. For negative degrees use finite-group duality, the Cassels–Tate dual module, and the same cyclic-chain argument, with degree zero and minus one supplied by the norm and its dual. This proves cohomological triviality for every subgroup.

Length and cohomological triviality alone do not imply freeness over $\mathbf F_r[J]$. For example for $J=\langle s\rangle$ of order $r$ the module over $\mathbf Z_r[J]$ presented by the single nonzerodivisor $f=r+2(s-1)^{r-1}$ is cohomologically trivial, has order $r^r$ and invariants of order $r$. Indeed $f(1)=r$, and $f(\zeta_r)/r\equiv-1\bmod(1-\zeta_r)$, so the determinant has valuation $1+(r-1)=r$. Its coinvariants have order $r$, and norm gives the invariants. Yet $r/f$ is not in the group ring: its two evaluations in $\mathbf Z_r$ and $\mathbf Z_r[\zeta_r]$ do not agree modulo $1-\zeta_r$. Thus this module has elements of order above $r$. Additional control of the actual Selmer lifts is needed for a free-module assertion in the constructed towers.
