# R2389 — The minimum degree of the genuine joint toric period equals the full original Selmer dimension

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md)。以下保留全部证明正文。

# The minimum degree of the genuine joint toric period equals the full original Selmer dimension

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $V=E[r]$ and $S=\operatorname{Sel}_r(E/\mathbf Q)$ of dimension $s$. Take the regular split auxiliaries and the unaveraged integral sums of [the coherent toric form](../notes/2026-12-12-the-coherent-quadratic-toric-form-on-all-regular-split-auxiliaries-and-its-exact-two-prime-test-for-the-original-selmer-group.md). Assume $r$ sufficiently large and one primitive order-$r$ direction $v$ on a finite regular support has genuine cyclotomic valuation $w$ with $w+2<r$. This holds at relative density one in $r$ with a one-prime support by [the short auxiliary theorem](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md).

**Theorem.** The minimum augmentation degree $\kappa$ over all finite regular supports is **exactly $s$**. One can retain $v$ on its old support and add at most $s/2$ fresh regular split primes to get an actual primitive period of valuation $s$. The associated degree-$r$ reflection field $L$ and norm kernel $B$ satisfy
$$
 \operatorname{Sel}_r(E/\mathbf Q)
     \xrightarrow[\rm res]{\ \sim\ }\operatorname{Sel}_r(E/L)
     \simeq \Sha(B/\mathbf Q)[r^\infty].
                                                               \tag{1}
$$
The full $\Sha(B/\mathbf Q)$ is finite. The new extensions can be made to split any prescribed finite list of old places over $K$.

## The first obstruction on a regular direction

For an additive anticyclotomic character $u$ of order $r$ supported at regular primes, extend it to a cocycle in $\mathbf F_r(\varepsilon_K)$ zero on a fixed complex conjugation. Orient the cyclic labels compatibly with translations on the permutation basis. Put $J=[\sqrt{-3}]$ and let $R$ be the restriction of scalars from the reflection field of $u$. Over $K$ its residual permutation factor is $\mathbf F_r[\sigma]/(\sigma-1)^r$ with reflection acting by inversion as well as by its action on $V$. Let $\tau=J(\sigma-\sigma^{-1})$ and
$$
 W_u=R[r]/\tau^2 R[r]\ \simeq\ R[r][\tau^2]
$$
via multiplication by $\tau^{r-2}$. In coordinates using the constant term and $J$ times the linear coefficient of $\sigma-1$, the quotient is the extension
$$
     g(x,y)=(gx,gy+u(g)Jgx).
                                                               \tag{2}
$$
The bottom copy is identified with the diagonal $V$ in $R[r]$ up to a fixed unit. Indeed $\tau^{r-2}$ times the linear term lands on $(\sigma-1)^{r-1}$ times the coefficient, with the two $J$-conventions differing by an even power. The top projection of the quotient is the norm.

Give $W_u$ the local conditions pulled back from the usual Kummer conditions of $R$ under the displayed inclusion. Every finite local $V$-class lifts to such a class: lift its point by local norm surjectivity from [the Selmer filtration](../notes/2026-12-12-one-finite-primary-group-calculates-the-entire-selmer-filtration-of-a-dihedral-tame-extension.md), then project its Kummer class to the quotient. The composite back into $R[r]$ is induced by an endomorphism, so is finite. On the bottom copy the preimage is exactly the original local condition, since restriction on $H^1$ of the elliptic curve is injective by duality with the same norm. Conversely every allowed lift projects to a finite class by applying $\tau$ and using this bottom calculation.

There is a bilinear obstruction $D_u:S\times S\to\mathbf F_r$ whose left kernel consists exactly of those $x$ having an allowed global lift in (2). We recall the construction to keep track of changes at old places. Write $e$ for the additive Weil pairing. A global cochain $y$ solving $dy=-u\cup Jx$ exists, since there are local solutions $y_z$ as above and $\Sha^2(\mathbf Q,V)=0$. The latter follows by duality from the zero locally trivial $H^1$: restriction to the division field vanishes by Chebotarev, then inflation vanishes by a nonidentity central scalar. With all choices linear take
$$
       D_u(x,t)=\sum_z\operatorname{inv}_z e((y-y_z)\cup t).
                                                               \tag{3}
$$
The sum is finite. Changes of global solution disappear by reciprocity and changes of local solution pair trivially by finite self-duality. The assertion about the kernel follows from finite Poitou–Tate duality as in [the governing cochain calculation](../notes/2026-12-10-prescribing-the-entire-first-bockstein-on-the-strict-selmer-hyperplane-of-the-actual-cm-quotient.md).

If $D_u$ is invertible, the ordinary $\operatorname{Sel}_r(E/L_u)$ is killed by $\tau$. Otherwise, if a nontrivial chain existed, its last two terms would give a Selmer class killed by $\tau^2$ but not by $\tau$. This class lifts to $H^1(W_u)$ under the inclusion: the map from $H^1(\tau^2 R[r])$ into $H^1(R[r])$ is injective by the vanishing of invariants of the quotient. The latter has a two-step filtration by $V$. Its lift is allowed by definition and projects to a nonzero $x$, contradicting invertibility. In particular on a successful direction of valuation below $r-1$, invertibility forces that valuation to be $s$ by the filtration theorem. Conversely a lift of a nonzero $x$ gives a chain of length at least two, by global injectivity of the diagonal. This proves the equivalence on successful directions.

## An arbitrary alternating increment at one fresh prime

For any finite set of old supports and any prescribed alternating matrix $D$ on $S$ we can choose a fresh regular direction $\eta$ of single prime conductor $t_0$ such that
$$
                  D_{u+a\eta}=D_u+aD                            \tag{4}
$$
for all nonzero old $u$ supported there and all $a\in\mathbf F_r$. Only increments are required to be alternating in this argument.

Use the bilinear primitives $f_{x,t}$ of the governing cochain calculation with $b(x,t)=e(Jx,t)$ symmetric, $df_{x,t}=b(x\cup t)$ and $f_{x,t}+f_{t,x}=-b(x(g),t(g))$ evaluated at $g$. They exist by local isotropy over $K$, Brauer reciprocity and restriction of degree two. Fix a finite set $\Sigma$ including the old supports, the bad primes, $r$, and all ramification of the chosen finite cochains and modules. Choose a fresh prime split in $K$, with Frobenius acting by $-1$ on $V$ and trivially on the $r$th roots of the chosen generators of primes of $K$ over $\Sigma$. Require the cocycles of $S$ to be literally zero at its Frobenius. These choices and the prescription of $f$ there are justified below. The determinant gives $t_0\equiv1\bmod r$ and regularity holds. The new character is a coboundary on each decomposition group at $\Sigma$ by the class-number-one residue description of the ring class quotient.

At $z\in\Sigma$ write $\eta=d a_z$. The local change from $u$ to $u+a\eta$ is a translation of the affine permutation coordinates, giving $y'_z=y_z-a a_z Jx$. This respects the full Kummer conditions because a translation identifies the two local permutation sets with their Galois actions. At the fresh prime take both lifts zero, since the residual cocycles there are zero. Elsewhere take unramified lifts. Subtracting (3) for the two directions and using reciprocity on the global two-cocycle
$$
        e((y'-y)\cup t)-a\eta\cup f_{x,t}
$$
leaves only the pairing of $a\eta$ with the unramified value $f_{x,t}(\operatorname{Fr}_{t_0})$ at the fresh prime. Indeed the terms at $\Sigma$ are coboundaries $a\,d(a_z\cup f_{x,t})$, and unramified two-classes contribute zero. The local tame character pairs perfectly with the unramified line. This proves (4) up to a common nonzero normalization which can be absorbed into $\eta$.

For the prescription, put $L_0=\mathbf Q(E[r])$ and adjoin the indicated radicals and their conjugates to form $L_1$. A scalar $-1$ exists in the residual CM image for large $r$ by the CM open image theorem. It fixes $K$ and $\mu_r$. A lift fixing these radicals can be chosen: on the elementary Kummer group over $L_0$ conjugation by such a lift acts trivially, so first take a lift of order two over the scalar subgroup. Its ratios on the roots belong to $\mu_r$ and square to one. The joint evaluation of the cocycles on $G_{L_1}$ is all of $\operatorname{Hom}(S,V)$, by absolute irreducibility, scalar inflation vanishing and disjointness from the radical quotient (the scalar acts there trivially and on evaluations by $-1$). Correct the lift by such an evaluation to make all cocycles zero. For $h_1,h_2\in G_{L_1}$ the commutator changes the primitive values by
$$
          -b(x(h_1),t(h_2))+b(x(h_2),t(h_1))
$$
and preserves the evaluations and all the splitting requirements. Independent evaluations on two basis elements and perfection of $b$ realize every elementary alternating entry. Chebotarev in the joint finite quotient realizes the required Frobenius with a choice of place. This proves (4), with the old places split in the new extension even when earlier fresh primes have been added to the old list.

## Retaining a genuine nonzero period

The filtration theorem for $v$ gives $s$ even. In a basis of $S$ take $s/2$ elementary alternating matrices $D_i$ on disjoint successive pairs. Choose fresh directions as above successively. On
$$
                    v+\sum_i a_i\eta_i
$$
the obstruction is $D_v+\sum_i a_iD_i$. Its determinant is a nonzero polynomial, of degree at most two in each $a_i$, since the coefficient of $\prod_i a_i^2$ is one.

Project the full integral toric sum on the union of the supports to these cyclic labels. In the substitution sending each group generator with exponent $b$ to $(1+T)^b$, take the coefficient of $T^w$ modulo $r$. It is a polynomial $Q(a)$ of degree at most $w$ in each variable by binomial expansion ($w<r$). At $a=0$ the conductor traces give the old sum multiplied by units with nonzero augmentation. Hence $Q(0)\ne0$. The product of $Q$ and the obstruction determinant is nonzero and has degree at most $w+2<r$ in each variable. Interpolation supplies an actual tuple on which both survive. If some $a_i=0$, remove its prime by the same trace identity. This does not change the first surviving degree, which is at most $w$. The resulting primitive period thus has valuation below $r-1$. Its obstruction is invertible, so its valuation is $s$ and (1) holds. Finally the universal lower bound $\kappa\ge s$ in the coherent toric form and this specialization give equality. This proves exactness of the minimum independently of any estimate for $s$ beyond the short auxiliary bound.
