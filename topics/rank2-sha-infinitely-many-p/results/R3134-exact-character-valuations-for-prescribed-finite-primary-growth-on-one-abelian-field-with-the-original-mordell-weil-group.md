# R3134 — Exact character valuations for prescribed finite primary growth on one abelian field with the original Mordell–Weil group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-character-valuations-for-prescribed-finite-primary-growth-on-one-abelian-field-with-the-original-mordell-weil-group.md)。以下保留全部证明正文。

# Exact character valuations for prescribed finite primary growth on one abelian field with the original Mordell–Weil group

Fix $E=389{\rm a}1$. Use the primitive modular-symbol algebraic value $L_{\rm alg}(E,\chi,1)$ of [R2674](../notes/2026-12-12-exact-central-valuations-at-every-depth-and-the-full-trace-kernel-in-a-deeply-ramified-cyclic-block.md), with the primitive Gauss sum and real Néron period; outside the same finite denominator set a fixed rational rescaling is immaterial. At the ordinary nonanomalous primes of that result put $s_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. The construction below works at one such prime, and also at every new prime of the inductive old-field construction there.

Prescribe positive integers $c_1,\ldots,c_m$ and choose $a>\max c_i$ so that
$$
                         p^{a-\max c_i}>s_p+2m.                      \tag{1}
$$
For an empty list use just R2674. There is a cyclic degree-$p^a$ field $L/\mathbf Q$ with the point stability and all the exact usually locally soluble groups of [the prescribed finite-primary theorem](../notes/2026-12-13-prescribing-every-new-finite-tate-shafarevich-elementary-divisor-in-a-point-stable-cyclic-block-with-trivial-galois-action.md). For **every** character $\chi_j$ of its group of exact order $p^j$, $j>0$, let $\nu_j=\#\{i:j>a-c_i\}$. Then
$$
          v_p\big(L_{\rm alg}(E,\chi_j,1)\big)
                      ={s_p+2\nu_j\over\varphi(p^j)} .              \tag{2}
$$
In particular all of these central values are nonzero. Summing (2) over all nontrivial characters gives total valuation $a s_p+2\sum_i c_i$. If $F/\mathbf Q$ is the old cyclic field of degree prime to $p$ as in R2674, each product of a nontrivial old character with a new character of positive order has primitive central value a $p$-unit.

## Comparison of two genuine modular-symbol evaluations

Choose the core character $\psi$ of order $p^a$ and its core field using exactly R2674, with high-precision critical transvections, the silent primes, the pairwise coordinate-splitting conditions and an arbitrarily prescribed finite splitting set. Write $T_0$ for its entire core conductor support. In particular for every core character $\psi_j$ of exact order $p^j$ obtained as a power of $\psi$, the primitive value has valuation $s_p$ in the uniformizer $\pi_j=\zeta_{p^j}-1$. When an old $F$ is present the critical primes are Frobenius generators on $F$ and the silent primes split completely there.

Choose each extra prime $q_i$ with Frobenius the identity on $E[p^M]$, where $M\ge a$, and with Frobenius a generator on the cyclic core field. Impose the power conditions making every old prescribed splitting place split in its chosen degree-$p^{c_i}$ character field. With an old $F$ require also that $\operatorname{Fr}_{q_i}$ generate $\operatorname{Gal}(F/\mathbf Q)$. These prescriptions are compatible. The core field is totally ramified at the new core primes, while the old field, division field and splitting radicals are unramified there. The prime-to-$p$ old field, unramified at $p$, is disjoint from the relevant division and radical fields: every prime-to-$p$ abelian quotient of their group factors through the residual determinant, whose fields ramify only at $p$. This follows by killing the radical $p$-group and using perfection of the special linear group in the remaining division quotient. Thus Chebotarev allows all the Frobenius data together.

Form $\chi=\psi\prod_i\eta_i$ where each $\eta_i$ has exact order $p^{c_i}$ and conductor $q_i$. Its cyclic field is $L$. Every exact-order-$p^j$ character is a common power of the displayed factors. Denote its associated core power by $\psi_j$ and let $I_j=\{i:j>a-c_i\}$. These and only these extra primes remain in the primitive conductor; the core powers retain all their core conductors. Work with the integral plus modular-symbol element of the squarefree conductor
$$
                      \prod_{q\in T_0}q\ \prod_{i\in I_j}q_i .
$$
Its evaluation at the true character gives the primitive algebraic value up to a $p$-unit. First evaluate with the extra coordinates set to $1$ and with the core evaluation $\psi_j$. The horizontal modular-symbol distribution relation multiplies the primitive core value by
$$
             \prod_{i\in I_j}
              \left(a_{q_i}-\psi_j(q_i)-\psi_j(q_i)^{-1}\right).
                                                                    \tag{3}
$$
In taking successive projections all the other extra coordinates in this calculation are already evaluated at $1$, so only the core Frobenius remains. This is the unmodified weight-two distribution relation used in R2674; changing the Artin reciprocity convention interchanges the two reciprocal terms.

For each active $i$, $\psi_j(q_i)$ is a primitive $p^j$th root $\zeta$. Since $a_{q_i}\equiv2\bmod p^M$, the order of the Euler factor in $\pi_j$ is exactly two, by $2-\zeta-\zeta^{-1}=-(\zeta-1)^2/\zeta$ and $M\varphi(p^j)>2$. Thus the projected value has order precisely $s_p+2|I_j|$.

For the actual character, each formerly trivial extra coordinate is now a root whose difference from $1$ belongs to $(\pi_j^{p^{a-c_i}})$. Indeed the local component has exact order $p^{j-a+c_i}$ and this is the usual valuation of a smaller-order primitive root inside $\mathbf Q_p(\zeta_{p^j})$. Re-evaluation of an integral group-ring element at all these coordinates changes its value by a multiple of $\pi_j^{\min_{i\in I_j}p^{a-c_i}}$. By (1) this order is strictly greater than $s_p+2|I_j|$. The genuine primitive value therefore has the same leading order, proving (2) for every possible power, including all Galois conjugates. If $I_j$ is empty this is directly the core formula.

For a nontrivial old $\lambda$ the projected primitive core value for $\lambda\psi_j$ is already a unit by R2674. At each active extra the Euler factor reduces to $2-z-z^{-1}$ with $z=\bar\lambda(q_i)\ne1$: the $q_i$ are generators on $F$, and the old character order is prime to $p$. Hence the projected value is a unit. The re-evaluation is unchanged modulo the maximal ideal by the same calculation. The old, core and extra conductors are coprime, so the character evaluated is primitive at all stated support primes.

## An abelian field with point stability and prescribed finite summands

Let a list of integers $c_i(p)>0$ be prescribed for every sufficiently large prime (each list finite, with arbitrary size). There is a single totally real abelian field $M/\mathbf Q$, a union of cyclic fields, and an infinite sequence of distinct primes $p$, with the following properties.

* $E(M)=E(\mathbf Q)$ as actual groups. Every nonidentity finite character of $\operatorname{Gal}(M/\mathbf Q)$ has nonzero complex central value.
* At each selected $p$, the cyclic block has precisely the old primary shifts and all the additional pairs specified by that prime's list, at every layer as in (1) of the prescribed finite-primary theorem. Its nontrivial characters have the valuations (2), and products with nontrivial older characters have $p$-unit values. At the end of the block $\bigoplus_i(\mathbf Z/p^{c_i(p)})^2$ is a direct summand of the **finite reduced usual primary group** there. It stays a direct summand of the reduced primary group in $M$.
* For every rational prime $r$, the maximal divisible subgroup of $\Sha(E/M)[r^\infty]$ is exactly the restriction of the original $D_r(\mathbf Q)$. Every original primary group injects. The selected study primes split completely in $M$, every finite rational place has finite local degree, and $M$ is Northcott.

Use the induction of [R2670](../notes/2026-12-12-a-cyclic-tower-of-squarefree-degrees-with-exact-primary-growth-and-simultaneous-nonvanishing-at-every-nonidentity-character.md) with the above block replacing the pure core block. After each fixed old $F$ its nonidentity characters have nonzero central values. As in R2670, choose $p$ on the permitted density-one ordinary set, split in $F$ and outside the finite exceptional primes for the fixed old characters and their primary groups. Thus the entire nontrivial old $p$-Selmer components vanish, and all old primitive algebraic central values are $p$-units. An admissible $p$ always exists by Chebotarev and the exclusion of a zero-density set from the positive-density splitting class. Then choose $a$ satisfying (1) for its assigned list. Every nontrivial character on the next $F L$ is old, pure new, or a mixed character already treated, proving the induction on complex central values.

For completeness the usual $p$-groups over $FL_j$ at this same stage are exactly those over $L_j$ by restriction. Decompose by the prime-to-$p$ group $\operatorname{Gal}(F/\mathbf Q)$. On every nontrivial old residual character the base group over $F$ is zero. At a critical or extra prime the Frobenius residual eigenvalues of $E[p]$ are one, while $\bar\lambda(q)\ne1$. The singular quotient after old-character projection vanishes: the local test is whether $E[p]$ has eigenvalue $\bar\lambda(q)^{-1}$, using determinant $q$. At silent primes $F$ splits and Frobenius on $E[p]$ is $-I$, again with no singular quotient. The new extension splits at $p$ and at all bad and old conductor places. Inflation–restriction therefore forces its old-nontrivial projected residual invariants to vanish, and then the full residual component vanishes by the fixed-vector property of the cyclic $p$-group. There is no $p$-torsion by solvable base change. The integral $p^\infty$ statement follows. On the trivial old character, prime-to-$p$ descent identifies the whole component with the usual group over $L_j$ by restriction and normalized corestriction. This gives the precise finite groups and action, and in particular the rank stays constant. The same two totally ramified good silent primes exclude an enlargement of the integral Mordell–Weil lattice over the preceding field.

The arguments of R2670 for all other primaries now apply. A degree prime to $r$ gives a split injection on $\Sha[r^\infty]$ by normalized corestriction. Its complement at a stage with nontrivial new characters is finite because their complex central values are nonzero, using the abelian-twist rank-zero theorems invoked there. At the unique $r$-degree block, if present, the maximal divisible subgroup is unchanged by the explicit structure theorem. The infinite direct sum of the subsequent finite complements has zero divisible subgroup, by its individual finite-coordinate projections. This proves preservation of each original divisible group and of the chosen new reduced summands. To enforce the field conditions, freeze the first $j$ rational primes and all selected study primes at the $j$th step. In choosing the new core support avoid the finite set ramified in the normal field generated by the old stage and all numbers of bounded height $j$ and degree at most the next finite degree. Every nontrivial subextension of the new cyclic block ramifies at each totally ramified core prime, preventing a new element from this finite height list. This proves the Northcott property even for prime-power blocks. Finite local degrees identify the union of usual finite-stage groups with the locally defined groups as in R2666.

The increment $2\nu_j$ in the leading order is a known local Euler contribution. Removing it recovers the same rational $s_p$ in every such layer, so these equalities supply no independent upper bound on $s_p$.
