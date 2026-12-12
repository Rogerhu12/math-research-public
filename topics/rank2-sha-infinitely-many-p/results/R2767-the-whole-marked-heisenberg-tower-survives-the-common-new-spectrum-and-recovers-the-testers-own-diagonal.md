# R2767 — The whole marked Heisenberg tower survives the common new spectrum and recovers the tester's own diagonal

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-whole-marked-heisenberg-tower-survives-the-common-new-spectrum-and-recovers-the-testers-own-diagonal.md)。以下保留全部证明正文。

# The whole marked Heisenberg tower survives the common new spectrum and recovers the tester's own diagonal

Keep $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $B=E_{2025}$, the fixed finite Galois old field $F$, and the regular pairs of [the simultaneous cubic projection](../notes/2026-12-12-one-absolute-galois-element-projects-every-regular-tame-fold-onto-its-original-diagonal-across-all-large-study-primes.md). Include the old ray and the fields of definition of the original marked points and lift in $F$. For each retained study prime $t$ choose a compatible indexing of its groups of roots of unity of $t$-power order. There is a single absolute Galois element $\sigma$ for every tuple
$$
                         (u_t)_t\in\prod_{t\gg1}\mathbf Z_t
$$
with all the following properties. On every regular $q$-new constituent at every retained $t$ its matrix is the identity. On the original CM Tate modules its scalar is $[\zeta_3]$ in the fixed marking. At every $t$ the actual compact pairing of the marked points evaluated on $\sigma$ is $u_t$, compatibly at all depths. These are independent prescriptions on the very same element.

Consequently, for any finite list of regular strong rows $(q_i,t_i)$ and $m_i=t_i^{h_i}\mid q_i-1$, there are common strong good primes $s$ of positive density with
$$
 \begin{split}
 (T_s-2)F_{q_i}&=-3F_{q_i}^{\rm old}\pmod {m_i},\\
 \ell_s(Q_s)&=-(36d_0/k)c(t_i)\,u_{t_i}\pmod {m_i},\\
 \ell_s(x)&=0\pmod {m_i}\qquad(x\in\mathcal X).
 \end{split}                                                       \tag{1}
$$
Here $\mathcal X$ can be any fixed finite list in $F^\times$, the residue at a prime of $F$ above $s$ being used in the angular index. One may also prescribe the second and third lines at finitely many additional retained study primes and depths without selecting rows there. Take $u_t=-k/(36d_0)$ to recover the full original coefficient $c(t)$ in the tester's own diagonal together with every indicated Hecke projection. The $\ell_s$ at different depths use the chosen compatible indices; a common generator for the finitely many primary indices exists in the cyclic residue group. The orders $m_i$ divide $s-1$.

## Fields above the common new systems

Let $M_0$ contain all cyclotomic fields and all regular $q$-new representation fields of the simultaneous cubic projection. Write $P$ for the maximal Galois pro-prime-to-three extension of $M_0F$ in our algebraic closure, the compositum of finite Galois extensions of $M_0F$ of degree prime to three. It is Galois over $\mathbf Q$. Let
$$
        E=P\cdot F\big(A[t^\infty]: t\text{ retained}\big).
$$
The pro-$3$ element $\gamma$ in the simultaneous cubic projection fixes $M_0F$ and hence fixes $P$ pointwise. In particular it fixes every $t$-power radical of every element of $M_0F$ for retained $t$, since all roots of unity are already there. All CM multipliers of $A,B$ agree on $G_F$ after the fixed cubic twist has been trivialized. Thus $\gamma$ acts on $A[t^\infty]$ as $[\zeta_3]$ for every retained $t$.

For $m=t^h$ put $F_m=F(A[m])$. Conjugation by $\gamma$ on $\operatorname{Gal}(E/F_m)$ is trivial. Indeed it is trivial on the restriction to $P$ because $\gamma$ fixes $P$ pointwise. On the restriction to the full CM field it is trivial because that field is abelian over $F$. The two restrictions together are faithful. Although $\gamma$ need not fix $F_m$ pointwise, it normalizes all fields in this argument.

## Disjointness of the actual point divisions

Let $H_m/F_m$ be the marked Heisenberg field of [the directed norm-one product, Section 3](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md). In its construction one puts $Y=\sqrt{-3}P_1$ and clears the fixed denominator $d_1$ of the compact lift of $P_2$ to $G_Y$, giving a point $D$ above $d_1P_2$. Discard the primes dividing $d_1$. The group $\mathcal H_m=\operatorname{Gal}(H_m/F_m)$ is the full Heisenberg group with abelianization $A[m]^2$ and commutator $\mu_m$. The two abelianized coordinates are the Kummer coordinates of $d_1P_2$ and $Y$. Therefore conjugation by $\gamma$ acts as $[\zeta_3]$ on each of them, independently of the choices of division points.

We have
$$
                             E\cap H_m=F_m.                         \tag{2}
$$
Indeed the common extension is Galois over $F_m$ and stable under $\gamma$. Its group is a quotient of $\mathcal H_m$ on which conjugation by $\gamma$ is trivial by the preceding paragraph. If nontrivial it is a finite $t$-group with nonzero abelianization. That abelianization is a quotient of $A[m]^2$. But $[\zeta_3]-1$ is an automorphism of $A[m]^2$ since its norm is three. A quotient on which it is zero is trivial, giving (2).

Choose compatible division points for all $t$-power levels at each $t$. The transition maps on Heisenberg centers are the usual maps $\mu_{t^{h+1}}\to\mu_{t^h}$, raising to $t$, as follows from the central translations of the compatible divisions of the semiabelian point $D$. By (2) $G_E$ surjects onto each $\mathcal H_{t^h}$. It also surjects onto their product for distinct study primes at any prescribed finite list of depths: its image is subdirect and the group orders are pairwise coprime. The same-prime conditions are obtained by retaining the largest depth on a finite list. Compactness now gives a surjection of $G_E$ onto the product of the inverse limits over all retained primes. This argument concerns the full groups and includes their centers.

## Simultaneous specialization

On $\gamma$ the local Kummer value of $D$ in the coinvariants of $G_Y[m]$ is zero. In fact the Kummer cocycle restricted to a pro-$3$ group with these $t$-primary coefficients is a coboundary. The torus $\mu_m$ maps isomorphically to the coinvariants because $\gamma$ fixes $\mu_m$ and $\gamma-1$ is invertible on the elliptic quotient. A central element of $\mathcal H_m$ fixes the torsion of $G_Y[m]$ pointwise and adds its central translation to the Kummer value on $D$. After division by the fixed unit $d_1$, this translates the compact pairing for $P_2,Y$ by the corresponding multiple of $d_1^{-1}$. In particular this identification is compatible in $h$.

By surjectivity choose $z\in G_E$ with all its Heisenberg images central, with the central coordinates giving $d_1u_t$ at every depth in the common orientation. Then $\sigma=z\gamma$ still fixes $P$ pointwise and agrees with $\gamma$ on the entire CM tower. Its Kummer value in the torus coinvariants is precisely the prescribed $u_t$. In particular both the zero profile and the profile with every coordinate a unit have identical restrictions to $P$ and to the CM tower.

Use Chebotarev on any finite set of required precision quotients, including sufficiently many digits on the eigenpackets to descend to the integral lattices as in the simultaneous cubic projection. The restricted matrix at every indicated $q$-new system is the identity and the trace on the old twist span in $F_{q}^{\rm old}$ is $-1$. This gives the first line of (1). For each desired $m$ include the corresponding marked division fields, $\mu_m$, and the $m$th roots of all $x\in\mathcal X$. These radical fields lie in $P$. Use a prolongation at the selected rational prime which represents the chosen Frobenius in the finite composite, enlarging to a normal closure as needed. Its reduction has $\delta=1$, all three curves are nonanomalous, and $a_s(B)-2\equiv-3\bmod m$. The [directed product](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md) and [the original angular formula, (8)](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md) give
$$
 \ell_s(Q_s)=(12d_0/k)(a_s(B)-2)c(t)H_{{\rm int},s}\pmod m.
$$
This gives the second line, and the fixed radicals give the third. Extra finite Galois subfields of $P$ over $\mathbf Q$ may be required to split completely at $s$ in the same construction. The finite list may include all the $Q_n$ up to any fixed bound, independently of the values of $u_t$.

The free profile here is the compact pairing before multiplication by $c(t)$. If $c(t)=0$ its calibrated self reading remains zero at that prime for every choice of profile. Thus this independence gives the exact part of the original self reading missed by all the specified external data; proving that the original factor survives at infinitely many $t$ still requires an additional input.
