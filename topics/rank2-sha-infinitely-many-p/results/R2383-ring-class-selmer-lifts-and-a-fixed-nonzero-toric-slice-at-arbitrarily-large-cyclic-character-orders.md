# R2383 — Ring class Selmer lifts and a fixed nonzero toric slice at arbitrarily large cyclic character orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-ring-class-selmer-lifts-and-a-fixed-nonzero-toric-slice-at-arbitrarily-large-cyclic-character-orders.md)。以下保留全部证明正文。

# Ring class Selmer lifts and a fixed nonzero toric slice at arbitrarily large cyclic character orders

Let $r$ be a sufficiently large prime of the density-one set in [the toric cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md). Fix integers $h,m\ge1$ and set $H=r^h$. Write $v$ for the primitive old degree-$r$ character of minimal order $\kappa$ and $C_v/K$ for its field as in [the elementary tower](../notes/2026-12-12-an-infinite-elementary-ring-class-tower-with-one-fixed-rank-zero-norm-kernel-exact-primary-lengths-and-cohomologically-trivial-descent.md). For a finite-order angular character $z$ of $r$-power order, let $P(z)$ be its actual integral toric sum at primitive conductor. We use the valuation $v_r(r)=1$ on its cyclotomic value. Put $b=\log_r|\operatorname{Sel}_{r^m}(E/\mathbf Q)|$.

There is an infinite ring class tower disjoint from $C_v$, with character group $W$ a direct sum of cyclic groups of order $H$, such that
$$
        v_r P(av+w)=\kappa/(r-1)
              \qquad (a\in\mathbf F_r^\times,\ w\in W).          \tag{1}
$$
The labels are written additively, so this is multiplication of characters. For every finite subextension $D/K$ in the tower with group $G$ and every $1\le j\le m$,
$$
   \operatorname{Sel}_{r^j}(E/D)\simeq
          \operatorname{Sel}_{r^j}(E/K)[G] .                     \tag{2}
$$
For $A=\ker(\operatorname{Res}_{C_v/K}E\to E)$ the entire $\Sha(A/D)$ is finite, $A(D)$ has rank zero and
$$
     \Sha(A/D)[r^\infty]\simeq\Sha(A/K)[r^\infty][G],
       \qquad \log_r|\Sha(A/D)[r^\infty]|=2\kappa[D:K]. \tag{3}
$$
The right side of the first formula is induced over $\mathbf F_r$, including its original cyclotomic elementary divisors. The corresponding assertions of compatibility with subfields, corestriction and reflection in the elementary tower hold in (2) and (3).

The pure directions have a different valuation. For $0\ne w\in W$ of exact order $r^a$, write $C_w/D_0/K$ for its cyclic field with $[D_0:K]=r^{a-1}$. With infinite valuation assigned to a zero value,
$$
             v_{\zeta_{r^a}-1}P(w)\ \ge\
                    \varphi(r^a)b+\tfrac12\operatorname{rank}E(D_0).
                                                                    \tag{4}
$$
Thus the same integer precision survives all the conductors and all the character orders up to $r^h$, including the top primitive characters of each cyclic subextension.

## Constructing the primitive cyclic step

Suppose the preceding finite stage is $F$. Use arbitrarily many fresh rational primes $q$ splitting in $C_v,F$ and $K(\mu_H)$ such that Frobenius acts as $-1$ on $E[r]$. To check compatibility, the existing elementary or higher $r$-extension is disjoint from the prime-to-$r$ CM division field, and adjoining $\mu_H$ adds only an $r$-extension over $\mu_r$. The possible intersection with $K(E[r])$ lies in $K(\mu_r)$, which scalar $-1$ fixes. The CM ray description supplies that scalar, so Chebotarev gives the asserted primes. Each $q$ supplies a primitive order-$H$ angular character, independently at its ramified prime. The congruences $q\equiv1\bmod 6H$ hold.

Require the new character to split at every old marked place, primes above $r$ and old bad primes. In the free module $(\mathbf Z/H)^N$ on the fresh characters this imposes at most a fixed number of linear equations. Smith reduction over $\mathbf Z/H$ gives a free direct summand in their common kernel of rank at least $N$ minus that fixed number. Choose its basis $\chi_i$. It is enough to search among
$$
                  \chi=\sum_i [x_i]\chi_i,\qquad
                       x_i\in\mathbf F_r,\quad [x_i]\in\{0,\ldots,r-1\}.
$$
For every nonzero vector $x$ at least one original fresh coefficient is a unit modulo $r$, by linear independence of the chosen basis after reduction modulo $r$. Thus $\chi$ has full order $H$ even when restricted to $G_F$, as its primitive ramification at a fresh prime of $K$ persists over the split field $F$.

To impose the integral Selmer lifting conditions, use the proof by relative cochains in [the finite-precision lifting theorem](../notes/2026-12-12-integral-corestriction-lifts-of-the-full-elliptic-selmer-group-to-every-prescribed-finite-precision-in-a-ring-class-tower.md). For a coefficient $E[r^j]$ replace its regular group ring by $\mathcal B=(\mathbf Z/r^j)[C_H]$, with $I=(s-1)$ and $\mathfrak m=(r,s-1)$. Filter the augmentation kernel by $\mathfrak m^k I$. The filtration is finite: $\mathfrak m^H\subset r\mathcal B$ and $\mathfrak m^{jH}=0$. Every graded quotient is a fixed finite $\mathbf F_r$-space with trivial $C_H$ action; after tensoring with $E[r^j]$, free over $\mathbf Z/r^j$, it gives a direct sum of copies of $E[r]$. The initial quotient by $I$ is the original $E[r^j]$. The induced action is genuinely $s^{\chi(g)}$. Its expansion in the input variables is a product of the terms $1+(s^{[x_i]\chi_i(g)}-1)$, and products of at least $jH$ differences vanish. Thus the representation order in the finite-difference proof stays bounded independently of $N$. Use the same local split targets at old places, the same vanishing at new places for Frobenius $-1$, and the same uniform bound on relative $H^2$. Digit extraction on finite $r$-groups has bounded translation-difference order even in mixed characteristic. This gives the needed polynomial obstruction equations with total degree bounded independently of $N$, and vanishing at $x=0$. For the coefficients $A[(s_v-1)^j]$ killed by $r$ in the previous free-module proof use $\mathbf F_r[C_H]$ and its ordinary augmentation filtration, with the same local acyclicity since $C_v$ splits at each fresh prime.

We impose (1) directly on the full toric class sum. Enlarge the old conductor by *all* candidate primes. The integral joint class sum for the order-$H$ local quotients exists as before, by summing the same definite quaternionic vector over the finite ring class group. For any old direction $z=av+w_0$ with $a\ne0$, and for all $\lambda\in\mathbf Z/H$, compare the evaluators $z+\lambda\chi$ and $z$ in the single finite ring
$$
     \mathcal O_h/(\zeta_H-1)^{1+r^{h-1}\kappa},
                 \qquad \mathcal O_h=\mathbf Z_r[\zeta_H].
$$
The comparison uses the common-conductor element before removing any horizontal factors. In a fixed summand of the class sum the varying root of unity is a product of one-variable factors, each equal to one modulo $\zeta_H-1$. Expanding their differences gives representation order bounded by $r^{h-1}\kappa$, independently of how many input variables appear. Summing over the class group preserves this bound. The finite-group digit argument in the lifting theorem expresses equality in this finite ring by finitely many $\mathbf F_r$ polynomial equations of bounded degree, vanishing at zero. For example, use the indicator of inequality, which is a fixed function on the additive finite $r$-group of the ring and vanishes at zero. The sum of degrees for all $z,\lambda$ is bounded independently of $N$ since the old character group is finite. At $x=0$ each new prime multiplies the old period by $a_q-2$, since it splits in the old character fields. This is an $r$-unit. More generally every inactive prime of any nontrivial direction contributes the horizontal factor $a_q-\xi-\xi^{-1}$ with an $r$-power root of unity $\xi$; this is an $r$-unit since $a_q-2\ne0\bmod r$. The trace identity holds at higher-order local quotients by projecting the full conductor trace, which counts the same horizontal and descending neighbors. Therefore maintaining the common value modulo the displayed power preserves **exactly** the primitive valuation in (1).

There are enough remaining variables for Chevalley–Warning applied to all these equations and all the Selmer lifting equations at once. Its nonzero solution gives the next primitive independent cyclic field of degree $H$. At each new step the new ramification primes split in every old field and the new field splits at all previous ramification places. Iterate. This gives (1) integrally at every finite stage. The invariant control, induced-module injection and vanishing of first cohomology of its induced image in the finite-precision lifting theorem apply to every finite $r$-group here, proving (2).

## Primitive factors, all local corrections and the lower bound

For any finite stage $D$ the nontrivial labels of the fixed variety $A/D$ are exactly the $(r-1)[D:K]$ labels $av+w$ in (1). Partition them into rational Galois orbits of primitive characters. An orbit of exact order $r^a$ has $\varphi(r^a)$ elements. The norm of the primitive true period in that orbit has $r$-valuation $\varphi(r^a)\kappa/(r-1)$ by (1); the product of Rankin values after dividing by the base periods contributes twice this valuation. The rational character decomposition exhibits the Weil restriction of $A/D$ as isogenous to the product of these primitive abelian factors. Each is given by the primitive cyclic permutation lattice over $K$: for a generator $g$ it is the ideal generated by $g^{r^{a-1}}-1$, isomorphic to $\mathbf Z[\zeta_{r^a}]$ as lattice with action. The quotient by its annihilator is the cyclotomic ring, so the full CM endomorphism ring is the maximal $\mathcal O_K[\zeta_{r^a}]$ by coprime discriminants and the centralizer computation of the toric cardinality formula. The nonzero central values give the full rank-zero CM BSD formula and isogeny invariance transports BSD to $A/D$.

For the Néron data of this fixed $A$, the tower splits at $r$ and at the old ramification and bad places. At its new ramified places $A$ already has good reduction. The determinant differential is minimal at $r$, and the discriminant of $D$ is an $r$-unit. The $r$-extension splitting $A$ remains disjoint from $K(E[r])$, so both point torsion terms have trivial $r$-part. The primitive split Gauss factor at each actually ramified prime is $q/(q-1)^2$ irrespective of the power of $r$ in the nontrivial local character order. With the genuine class number $\prod_{q\in S}(q-1)/3$ for nonempty primitive support $S$, the denominators cancel as in the multi-prime criterion. Together these calculations prove the exact length in (3). The previous corestriction lifts of all elementary cyclotomic blocks and the length argument now prove the first formula in (3), with the same restrictions and reflection averaging as in [the free-module theorem](../notes/2026-12-12-free-primary-tate-shafarevich-modules-and-simultaneous-corestriction-of-the-original-selmer-group-in-a-selected-ring-class-tower.md).

Finally take a pure direction of exact order $r^a$. If its period is nonzero, all primitive conjugate factors are nonzero. For $B=\ker(\operatorname{Res}_{C_w/D_0}E\to E)$ the Weil restriction to $K$ is the primitive cyclotomic factor just described. Hence $B(D_0)$ and its usual $\Sha$ are finite. Its Néron volume has the correct $r$-unit ratio to the product of $\varphi(r^a)$ base volumes, since all fields are unramified at $r$ and the augmentation determinant is minimal there. At a ramification place of $C_w/D_0$ the $r$-primary geometric component group is $E[r]$, with Frobenius acting by $-1$ on this module since the residue degree over the fresh split prime is an odd $r$-power. Away from its ramification the old bad component orders are prime to $r$. The two torsion orders are $r$-units by disjointness from the division field. The primitive square formula and BSD give
$$
             \log_r|\Sha(B/D_0)[r^\infty]|=
                           2v_{\zeta_{r^a}-1}P(w).
$$
Restriction identifies the $r$-adic point lattice of $E(D_0)$ with that of $E(C_w)$ by rank zero of $B$ and no $r$-torsion. Local norms at ramified primes are onto by the same Frobenius calculation; elsewhere use the unramified norm and the prime-to-$r$ old component groups. Thus the norm-kernel exact sequence of [the integral vanishing bound](../notes/2026-12-12-arbitrarily-deep-integral-vanishing-on-an-infinite-angular-subspace-alongside-a-fixed-nonzero-toric-slice.md) applies over $D_0$. By (2) the group $\operatorname{Sel}_{r^m}(E/C_w)$ is induced from $\operatorname{Sel}_{r^m}(E/D_0)$ over the top cyclic group of order $r$, with its actual restriction and corestriction. Indeed one may group the regular basis over $K$ in cosets of that subgroup. The truncated relative kernel on usual $\Sha$ therefore has order $|\operatorname{Sel}_{r^m}(E/D_0)|^{r-1}$. The point boundary has order $r^{\operatorname{rank}E(D_0)}$. Formula (2) evaluates the logarithm of the base Selmer order as $2r^{a-1} b$, giving (4). This makes no assumption on nonvanishing or the Mordell–Weil ranks at the lower pure layers.
