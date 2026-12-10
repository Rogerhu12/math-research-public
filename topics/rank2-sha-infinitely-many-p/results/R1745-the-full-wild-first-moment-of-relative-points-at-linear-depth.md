# R1745 — The full wild first moment of relative points at linear depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-wild-first-moment-of-relative-points-at-linear-depth.md)。以下保留全部证明正文。

# The full wild first moment of relative points at linear depth

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$. Use the large nonanomalous ordinary primes and **any fixed** abelian tame $p$-extension $D/F$ with acyclic split conductors of [the universal norm theorem](../notes/2026-12-10-the-universal-compact-norm-and-the-entire-divisible-capitulation-kernel-in-a-fixed-wild-tower.md). Allow $D=F$. Put $G=\operatorname{Gal}(D/F)$, $L_m=DF_m$, and let $\gamma$ generate the anticyclotomic tower. Write $K_m=T_p\operatorname{Sel}_{p^\infty}(E/L_m)$, $M_m=E(L_m)^\wedge_p$, and $\mathcal U=\bigcap_m N_{m/0}K_m$.

There are constants $a_0,c\ge0$ depending only on the fixed tower such that whenever
$$
                    a\ge a_0,\qquad b\ge1,\qquad m-a\ge b+c,
$$
the following equality holds in the ordinary finite Selmer group of $L_m$.
$$
 \boxed{\quad
  \left\{\operatorname{Kum}_{p^b}
       \left(\sum_{h=0}^{p^m-1}\left\lfloor h/p^a\right\rfloor\gamma^h V\right)
      \ \middle|\ V\in E(L_m),\ N_{m/a}V=0\right\}
             =\operatorname{res}_{L_m/D}(\mathcal U\bmod p^b).
       \quad}                                                       \tag{1}
$$
Here $\mathcal U\bmod p^b$ means the image in $K_0/p^b$, embedded in the usual finite Selmer group. The inclusion from left to right holds even for $a<a_0$ at the same depth bound. The opposite inclusion holds for $a\ge a_0$ already at $m-a\ge b$.

Thus the classes downstairs obtained from the whole relative point lattice stabilize for every fixed $b$ with a **single additive loss** in the depth valid for all $a,b$. In particular the finite nondivisible part of the original Selmer group cannot occur in the descended wild moments at this depth. Their images in the usual primary, as $b$ tends to infinity, exhaust exactly the divisible restriction kernel of the tower. All assertions concern the usual point condition, including at $p$.

## Division at full precision

Use the compatible alternating matrix $A$ of the universal norm theorem over
$$
       R=\mathbf Z_p[G][[X]],\qquad X=\gamma-1,\qquad
       \omega_t=(1+X)^{p^t}-1 .
$$
Let $B=R^{d+1}$ denote the free parameter module. The compact kernels at level $m$ use $B/\omega_m B$. For an arbitrary relative point take its integral parameter $x$ there. Put $z=\omega_a$, $H=\langle\gamma^{p^a}\rangle$ at level $m$, and
$$
       Q_{m,a}=\sum_{j=0}^{p^{m-a}-1}\gamma^{jp^a}
                    =\omega_m/\omega_a .
$$
The zero trace gives $Q_{m,a}x=0$. On every $H$-coset the zero-sum vectors are precisely the differences, so choose $y\in B$ with $x=zy\bmod\omega_m$. Since $Ax=0$, we have
$$
                         Ay\in Q_{m,a} B.                           \tag{2}
$$
Indeed $z$ is a nonzerodivisor on $B$ by freeness over $\mathbf Z_p[[X]]$, and $\omega_m=zQ_{m,a}$. The class of $y$ modulo $Q_{m,a}$ is unique by the same cancellation. The floor-weight operator in (1) is
$$
          \left(\sum_{i=0}^{p^a-1}\gamma^i\right)
                 \left(\sum_{j=0}^{p^{m-a}-1}j\gamma^{jp^a}\right).
$$
Its action on $x$ at precision $b\le m-a$ gives the negative of the wild norm times $y(0)$ by the first-difference identity. By (2), $y(0)$ is a finite Selmer parameter modulo $p^b$. Insertion by that norm is restriction, as in [the mixed moment calculation](../notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md).

## Uniform approximation

Take $\mathfrak a=(p,X)R$. Every factor $\Phi_{p^j}(1+X)$ of $Q_{m,a}$ has constant coefficient $p$. Thus $Q_{m,a}\in\mathfrak a^{m-a}$. For the fixed submodule $AB\subset B$ choose $c$ with
$$
             AB\cap\mathfrak a^l B\ \subseteq\
                     \mathfrak a^{l-c} AB\qquad(l\ge c).
$$
For completeness the graded module with degree $l$ term $AB\cap\mathfrak a^lB$ is a submodule of the finite Rees module for $B$. The Rees ring is Noetherian since $R$ is finite free over $\mathbf Z_p[[X]]$ and the Rees ring is generated over $R$ by the two degree-one generators of the ideal. Taking $c$ to bound the generator degrees gives the inclusion.

Consequently (2) gives $y'=y-u$ with $Ay'=0$ and $u\in\mathfrak a^{m-a-c} B$. When $m-a\ge b+c$, $y(0)$ is congruent to $y'(0)$ modulo $p^b$. The latter is a universal compact norm by the compatible presentation. This proves the upper inclusion. The argument avoids a surjectivity assumption on the trace maps between finite Selmer groups.

## Realization and projection

For any $U_0\in\mathcal U$ choose a compatible family $U_m\in K_m$. For $a\ge a_0$ from [high wild multiplicity one](../notes/2026-12-10-exact-compact-selmer-multiplicity-one-for-every-high-wild-character-over-each-fixed-split-field.md), $V'=-zU_m$ lies in $M_m$ by saturation, and is of trace zero to $L_a$. Its weighted moment is the restriction of $U_0$ modulo $p^b$ whenever $m-a\ge b$. The kernel of trace on completed points is the completion of the integral kernel by flatness, so there is an integral $V$ with the same moment modulo $p^b$. This proves the reverse inclusion.

Restriction is injective on these finite classes by vanishing of coefficient invariants. Therefore we may take the unique descended classes in (1), project them to $\Sha(E/D)[p^b]$, and form their union over $b$. It is the image of $\mathcal U\otimes\mathbf Q_p/\mathbf Z_p$ in the usual primary. The universal norm theorem identifies exactly that image with the maximal divisible subgroup killed in the direct limit. For $D=F$, the compact image has rank one and all sufficiently deep moments at each precision descend to the same cyclic module. For example its order is $p^{\max(0,b-e)}$, where $p^e$ is the index of $\mathcal U$ in its saturation in $K_0$. This index is finite by the rank-one assertion. The module need not be assumed to consist of points over the base.
