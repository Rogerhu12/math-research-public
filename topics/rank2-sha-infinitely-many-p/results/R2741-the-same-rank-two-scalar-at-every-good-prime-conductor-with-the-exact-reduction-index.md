# R2741 — The same rank-two scalar at every good prime conductor with the exact reduction index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-same-rank-two-scalar-at-every-good-prime-conductor-with-the-exact-reduction-index.md)。以下保留全部证明正文。

# The same rank-two scalar at every good prime conductor with the exact reduction index

Take $E=389\mathrm a1$ with $P_1=(0,0),P_2=(1,0)$ and let $M=\mathbf ZP_1+\mathbf ZP_2=E(\mathbf Q)$. Fix the integral Poincaré sections $U(P,Q)$ of [R2694](../notes/2026-12-12-one-integral-poincare-point-reads-the-entire-prime-power-tame-point-pairing-and-its-regulator.md), in the extension of $E$ by the torus indexed by $Q$, over the point $P$. For every good odd prime $q$ put
$$
  N_q=\#E(\mathbf F_q),\qquad M_q=\ker(M\longrightarrow E(\mathbf F_q)),
       \qquad i_q=[M:M_q].
$$
Let $Q_1,Q_2$ be an oriented integral basis of $M_q$ with coordinate determinant $+i_q$ in the $P$ basis. Put $C_q=\mathbf F_q^\times/\{\pm1\}$ and
$$
 r_{ji}=U(Q_j,P_i)\bmod q\in C_q,\qquad
 R_q=\frac{N_q}{i_q}(r_{11}\otimes r_{22}-r_{12}\otimes r_{21})
                       \in C_q^{\otimes_{\mathbf Z}2}.              \tag{1}
$$
The section specializes into the torus since $Q_j$ reduces to zero. The factor $N_q/i_q$ is an integer. Addition of integral sections agrees with the chosen section of the sum up to a unit of $\mathbf Z$, killed in $C_q$. The biextension laws give bilinearity in the indicated lattices; symmetry of the tensor factors in a cyclic group makes (1) independent of the oriented basis.

**Theorem.** With $D_E$, the actual symbol tensor $T_q$ and the scalar $\gamma_p$ of [R2725](../notes/2026-12-12-a-single-integral-scalar-for-all-silent-modular-symbol-quadratics-and-the-actual-poincare-regulator.md), one has
$$
                      T_q=-2D_E\gamma_p R_q
                          \quad\text{on the full }p\text{-part}       \tag{2}
$$
for every sufficiently large ordinary nonanomalous $p$ and **all** $q$ as above. Thus no factor of $N_q$ is needed on the left. This includes $E[p]\subset E(\mathbf F_q)$ and arbitrary $p$-adic valuations of the reduction index. In particular
$$
 v_p\operatorname{ord}T_q=
      \max(0,v_p\operatorname{ord}R_q-h_p),
 \quad
 h_p=\log_p|\Sha(E/\mathbf Q)[p^\infty]|
$$
with $h_p=\infty$ allowed. No value is asserted here for the unit part of $\gamma_p$ in terms of the real BSD quotient.

## Free lattices for a full local condition

Assume $a=v_p(q-1)>0$, since otherwise the assertion is empty. Add a silent prime $s\ne q$ and take the cyclic quotients at $q,s$ of orders $p^a,p^b$ respectively, with $b$ to be chosen. Use the global complex with full conditions at $q,s$ and the appended finite condition at $p$ of [R2737](../notes/2026-12-12-a-unit-kato-cofactor-on-unsieved-tame-group-rings-and-the-integral-sum-over-all-imprimitive-faces.md). In its augmentation, $s$ has acyclic local complex and $q$ is still relaxed. Denote the resulting complex by $C$ and its compact dual with strict condition at $q$ by $C'$. They are in duality shifted by three. The assertion about $C'$ is on the entire local complex, so a local degree-zero term is retained before taking cohomology.

The augmented degree-one group of $C$ is the ordinary compact Selmer lattice. Indeed the singular quotient at $q$ has first group the invariants of $T_pE(-1)$ under Frobenius, zero since no Frobenius eigenvalue equals $q$ in characteristic zero. If the primary group is infinite this augmented lattice has rank greater than two; consequently every quadratic coefficient of the determinant vanishes. R2737, with the conductor-one central value zero and hence $Z_q=\Theta_q$, proves (2) with $\gamma_p=0$ in this case.

Assume henceforth the primary group finite. Then $H^1(C)=M\otimes\mathbf Z_p$. At $q$ we have $H^0(\mathbf Q_q,T_pE)=0$ and the unramified $H^1$ is the $p$-part of $E(\mathbf F_q)$ under Kummer. Hence
$$
                H^1(C')=M_q\otimes\mathbf Z_p .                    \tag{3}
$$
The free quotient of $H^2(C)$ pairs perfectly with (3) by compact duality, without any factor of $i_q$. Equivalently the dual differential of a presentation identifies the integral dual of its cokernel with the dual-complex kernel. The torsion in $H^2(C)$ is allowed throughout.

Put $X=g_q-1$, $Y=g_s-1$ with generators of index one. For a one-axis quotient with generator $g$ of order $p^d$, read degree two in $(\mathbf Z/p^d)[g-1]/(g-1)^3$. In particular we read the $Y^2$ term at precision $b$ even when $b>a$. In a single choice of bases for the full presentation, choose the kernel columns $P_i$ and the free cokernel rows dual to $Q_j$, and keep the complementary constant block. By determinant expansion and the integral cofactor identity of R2737 there is a **single** $A\in\mathbf Z_p$ such that
$$
     [X^2] Z_{qs}|_{Y=0}=A\det B_q\pmod {p^a},\qquad
     [Y^2] Z_{qs}|_{X=0}=A\det B_s\pmod {p^b}.                       \tag{4}
$$
Here $A$ is the augmented unit, including the normal-basis localization normalization, times the determinant of the complementary constant block, up to sign. Each direction contributes its first lifting form on the two compact lattices. In particular the complementary block can have nonunit entries. No division by it is needed. The linear coefficient of either axis pairing the two kernels is well defined modulo the respective order, by the map to dual numbers and the invariance under changing lifts by constant images. These axis calculations use the same augmented scalar before reduction.

## Exact entries via the strict side

Compute the Bockstein by deforming the **strict** class $Q_j$ and testing against the relaxed class $P_i$. This gives the transpose of the linear entry in (4), up to the common sign: duality of the full and strict fibers interchanges the two maps, with group inversion negating the deformation parameter. Chain comparison maps for this duality may themselves have linear terms, but these multiply constant differentials on the two kernel vectors and contribute zero. Thus the determinants are unchanged.

Let $t$ be the Kummer representative of $Q_j$, $x$ that of $P_i$, at precision $m=p^a$ or $p^b$ as appropriate. At $q$ choose the division of $Q_j$ in the formal group, where multiplication by $m$ is invertible. This fixes the strict trivialization and gives $t=0$ as a local cocycle. One can take this choice as the global division point using the fixed embedding. In particular the local lift in the two-step calculation at $q$ can be taken identically zero, even for the ramified character there. The strict trivialization is important: reducing just the vanishing cohomology class without the compact trivialization can lose a local invariant. The compatible formal divisions realize the unique compact trivialization because $T_pE$ has no local invariant vectors.

Now apply the cochain calculation (5)–(8) of R2694 with $t$ the first class and $x$ the second. The global lift obstruction is locally zero, at $q$ by the chosen zero representative, and the global degree-two local kernel vanishes as there. The pair of complementary conditions in the local-defect formula is zero/full at $q$. At $p$ the same finite flat fiber product makes the invariant zero, and at $389$ the integral section is locally divisible. At the other unramified places the invariant of the unramified two-cocycle is zero.

For the $q$ direction the only surviving term is at $q$, the invariant of $\chi_q\cup f_{t,x}$, where $f_{t,x}=-k-e(t,x)$ in the cochain notation of R2694. Here $k$ is the torus coordinate of the Kummer cocycle of $U(Q_j,P_i)$. Since $t=0$ locally, the term involving $e(t,x)$ vanishes. Take an $m$-division of the section above the chosen formal division of $Q_j$. It exists over an unramified extension by étaleness. Its reduction lies in the rigidified torus and is an $m$-th root of $r_{ji}$. Therefore $k(\operatorname{Fr}_q)$ is the actual Kummer value of this residue. This uses a chosen division over the zero reduction, without invoking injectivity on toric $H^1$ at a split place. Local reciprocity now gives, up to the single sign convention,
$$
                (B_q)_{ji}=\operatorname{ind}_{q,p^a}(r_{ji}).       \tag{5}
$$
For the $s$ direction the character is unramified at $q$ and the invariant there is zero. Since $s$ is silent the answer is exactly the ordinary point pairing at $s$ restricted to $M_q\times M$. In particular
$$
                \det B_s=i_q \det B_s^{\rm pts}\pmod {p^b},         \tag{6}
$$
where $B_s^{\rm pts}$ uses $P_1,P_2$ on both sides. This argument remains valid when the class of $Q_j$ in the unrestricted mod-$m$ Selmer group is zero: the strict trivialization can still give a nonzero entry in (5).

## Comparing different depths before cancellation

Choose $b\ge a+v_p(i_q)$ and $s$ of depth at least $b$ such that $\det B_s^{\rm pts}$ is a unit by R2694. In the two one-prime fields, $Z_q=\Theta_q$ and $Z_s=\Theta_s$ by (2) of R2737 and vanishing at conductor one. Projection from $qs$ to $s$ multiplies the latter element by $a_q-q\sigma_q-\sigma_q^{-1}$, of augmentation $-N_q$. Each one-prime element has zero constant and linear terms at the corresponding precision by the rank-two bound. By (4) of R2725,
$$
           [Y^2]\Theta_s=(a_s-2)\gamma_p\det B_s^{\rm pts}
                  =-N_s\gamma_p\det B_s^{\rm pts}\pmod {p^b}.
$$
Hence (4) and (6), cancelling only a unit, give
$$
                   A i_q\equiv N_q N_s\gamma_p\pmod {p^b}.
$$
Since $i_q\mid N_q$ as rational integers, the chosen extra precision yields
$$
                  A\equiv (N_q/i_q)N_s\gamma_p\pmod {p^a}.          \tag{7}
$$
In the other projection $[X^2] Z_{qs}|_{Y=0}=-N_s[X^2]\Theta_q$ modulo $p^a$. Here $N_s$ is a unit. Combining (4), (5) and (7) proves
$$
          [X^2]\Theta_q=-\gamma_p(N_q/i_q)
                    \det(\operatorname{ind}_{q,p^a}r_{ji})
                                   \pmod {p^a}.
$$
As the linear term vanishes, the tensor $T_q$ has coordinate twice this coefficient times $D_E$. This proves (2) on the whole $p$-part, with exactly the same $\gamma_p$ as at the silent primes.

For example the remaining geometric factor at a split conductor is a unit precisely when the two rational points generate the $p$-primary part of the reduction and the two by two toric matrix in (5) is nonsingular modulo $p$. The argument has not determined that $\gamma_p$ survives at infinitely many distinct $p$.
