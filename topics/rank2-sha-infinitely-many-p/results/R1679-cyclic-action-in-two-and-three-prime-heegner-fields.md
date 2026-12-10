# R1679 — Cyclic action in the two-prime and three-prime Heegner fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-cyclic-action-on-the-entire-usual-group-in-the-two-prime-and-three-prime-heegner-fields.md)。以下保留全部证明正文。

# The cyclic action on the entire usual group in the two-prime and three-prime Heegner fields

Let $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, and let $G=\langle\sigma\rangle$ be the cyclic group of a ring class field $B/F$ of degree $p^a$ at a sufficiently large good odd prime. We determine its action in the following two situations for the same curve. Assume the positive original Selmer space has dimension four, the cubic scalar is a unit, and the original positive usual primary group is infinite. Its positive part is then $(\mathbf Q_p/\mathbf Z_p)^2$ and the negative twist contributes zero over $F$.

* For a two-prime unit slope take exactly the hypotheses on the old tower of [the two reflection parts theorem](../notes/2026-12-10-both-reflection-parts-of-the-usual-group-over-the-old-two-prime-field-and-the-integral-cubic-slope-on-the-original-curve.md). In particular the old rational rows are independent, its initial order is two, and the initial relative finite divisors have lengths one on both signs.
* For a three-prime unit slope take any equal-depth tower from [the integral three-prime construction](../notes/2026-12-10-a-prescribed-primitive-shafarevich-class-as-the-entire-kernel-over-one-dihedral-ring-class-field-of-minimum-degree.md) for which the actual cubic projects to an element of the original usual group of exact order $p^a$. Thus the row of the third prime is nonzero on the two-place strict plane, all negative-generator localizations are primitive, and the first two positive rational rows are independent.

Write $\mathcal D=\Sha(E/B)[p^\infty]$ and use the same reflection on every layer. In both cases
$$
     \mathcal D^+=(\mathbf Q_p/\mathbf Z_p)^2,\qquad
     \mathcal D^-=(\mathbf Z/p^a)^2.                                \tag{1}
$$
In the three-prime case the entire cyclic group acts trivially on $\mathcal D$. In the two-prime case $\sigma$ fixes $\mathcal D^+$, and its difference on $\mathcal D^-$ has the exact kernel and image
$$
  \begin{split}
    \ker\bigl((\sigma-1)|_{\mathcal D^-}\bigr)
           &=\langle\operatorname{res}_{B/F}u_{jk,a}\rangle,\\
    (\sigma-1)\mathcal D^-
           &=\operatorname{res}_{B/F}\Sha(E/F)[p^a]
             =\ker\bigl(N_{B/F}:\mathcal D^+\to\Sha(E/F)[p^\infty]^+\bigr).
                                                                    \tag{2}
  \end{split}
$$
In the first line one takes the Weil–Châtelet image of the true transverse class. Both the kernel and the image in (2) are cyclic of order $p^a$.

## Comparing the two conductors

For two primes, (1) and the exact positive restriction kernel of order $p^a$ are proved in the two reflection parts theorem. For three primes we record the argument since the contributions to the signs differ. In the relative norm exact sequence for each step, the primitive trace-kernel abelian variety has zero usual primary group, by the integral three-prime construction. At all three conductor primes there is one totally ramified place at each step, with local norm quotient $E(\mathbf F_{\ell^2})/p$ having one dimension of each sign. Good unramified places have surjective norm and the fixed bad places contribute no primary norm quotient for the retained primes. The global images cover at least two positive directions and one negative direction from the independent rational rows and the primitive negative generator $T$. As for two primes, lifting a locally trivial norm-kernel class through the relative trace sequence bounds its kernel by the product of these local norm quotients divided by the image of global rational points, multiplied by the relative usual group. Thus the two norm kernels have orders at most $p$ and $p^2$ on the positive and negative signs respectively.

The positive norm is onto on divisible subgroups, since the composite of restriction followed by norm is multiplication by $p$ and the norm has finite kernel. Its corank remains two. The finite positive quotient has square order at every step by the alternating Cassels–Tate pairing on that sign modulo the divisible subgroup. Starting at order one, an increase by at most $p$ leaves that order one. The negative groups are finite and their order at the $a$th step is at most $p^{2a}$.

For the converse bound, choose two independent negative classes on the three conductor primes, for instance the two global classes $u_{ij,a}$ and $u_{ik,a}$ with singular coordinate pairs $+1,-1$ normalized against $T$. Their ordinary elliptic cohomology images span a free $(\mathbf Z/p^a)^2$: restriction to the separate singular coordinates at $j$ and $k$ detects each coefficient. Over $B$ every singular localization disappears, since at each of the three primes the local unit-slope extension is precisely the ramified cyclic field defining the transverse line. The other finite classes remain finite. Both restrictions thus lie in the negative usual group. On the entire elliptic Weil–Châtelet group the restriction kernel to $B$ is the positive line of the prescribed original class, by the integral three-prime construction. Hence the two independent negative elements retain their orders and independence over $B$, and exhaust the upper order bound $p^{2a}$. They are restrictions from $F$ and consequently fixed by $G$. This proves the second equality of (1) at three primes. The divisible subgroup is exactly the positive part, so is stable under $G$. On this subgroup the reflection is the identity; its conjugation of $\sigma$ to $\sigma^{-1}$ implies that $\sigma$ acts trivially, since $|G|$ is odd. This proves triviality on the whole group in the three-prime case.

## The remaining cyclic difference at two primes

For the two-prime field the same reflection argument fixes the divisible subgroup pointwise. On $\mathcal D/\mathcal D_{\rm div}$ the reflection is minus the identity and the cyclic group again acts trivially. Consequently $\sigma-1$ induces a homomorphism from the finite negative group into $\mathcal D^+[p^a]$. We compute its kernel.

Let $\eta\in\mathcal D^-$ be fixed by $G$. Its inflation–restriction obstruction to descending as a global elliptic cohomology class lies in $H^2(G,E(B))$. Since $\eta$ is locally zero, the obstruction maps to zero in every corresponding local $H^2$. The primary part of the global obstruction group is $M(F)/N M(B)$, where $M$ denotes the completed Mordell–Weil group. The old integral splitting or the exact norm formula gives $N M(B)=p^a M(F)$. The localization of this quotient at just $j,k$ is injective: the positive rational plane fills the two positive residue directions modulo $p^a$, and the negative generator has a primitive direction. Thus the obstruction vanishes. Since elliptic Weil–Châtelet groups are torsion, descent may be taken in the $p$-primary part and then projected to the negative sign.

A negative descending class is locally trivial except possibly at $j,k$. Indeed it localizes in the local restriction kernel and all other norm quotients vanish on the $p$-part. At the two old places the negative local restriction kernels are cyclic of order $p^a$ and global reciprocity against the primitive negative point $T$ imposes one primitive relation on their two coordinates. The remaining cyclic group has order $p^a$. The negative usual group over $F$ is zero, so there are at most $p^a$ global classes satisfying these conditions. The primitive transverse class $u_{jk,a}$ already gives this full order over $B$ by the two reflection parts theorem. This proves the first line of (2).

It follows from (1) that $(\sigma-1)\mathcal D^-$ has order $p^a$. Its kernel in the negative group is a primitive cyclic summand, so the image is cyclic. It is contained in the kernel of the norm on $\mathcal D^+$. The restriction on the original positive divisible group is an isogeny onto $\mathcal D^+$ with cyclic kernel of order $p^a$: surjectivity follows either from equal corank and finite kernel, or from norm and restriction on the divisible subgroup. Since $N\circ\operatorname{res}=[p^a]$, the kernel of this norm has order $p^a$ and equals the restriction of the original $p^a$-torsion. This proves the second line of (2). In particular the nonzero difference at two primes lands in precisely the finite-level image of the original usual group, even though the finite quotient itself carries trivial cyclic action.