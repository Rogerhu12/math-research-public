# R2745 — A four by four Frobenius determinant for the entire integral tame regulator and its exact square on split division fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-four-by-four-frobenius-determinant-for-the-entire-integral-tame-regulator-and-its-exact-square-on-split-division-fields.md)。以下保留全部证明正文。

# A four by four Frobenius determinant for the entire integral tame regulator and its exact square on split division fields

Use the curve $389\mathrm a1$ and the basis $P_1,P_2$ of [R2741](../notes/2026-12-12-the-same-rank-two-scalar-at-every-good-prime-conductor-with-the-exact-reduction-index.md). At each good odd $q$, let $N_q=\#E(\mathbf F_q)$, $i_q$ the order of the reduction image of the rational group, and $R_q\in C_q^{\otimes2}$ the toric tensor of that note, including its factor $N_q/i_q$. Write $C_q=\mathbf F_q^\times/\{\pm1\}$. The construction below uses a fixed system of integral sections over the four original pairs of points. It does not require an index computation at $q$.

Let $p$ be sufficiently large, $m=p^a\mid q-1$, $a\ge1$. Orient by a compatible system of roots of unity and a place over $q$. Identify the Weil pairing on $T_pE$ with the alternating matrix $J$ of determinant one in a symplectic basis. Write $F$ for arithmetic Frobenius on $T_pE$. Take compatible divisions of the two points, with Kummer columns $v_j$ at this Frobenius, and let $V=(v_1,v_2)$. For the extension $G_{P_i}$ by the multiplicative group choose compatible divisions of $U(P_j,P_i)$ projecting to those of $P_j$. In the coordinates from the division of $P_i$ let $C_{ij}$ be the torus entry of this Kummer cocycle at the same Frobenius.

**Theorem.** For the index defined by $b^{(q-1)/m}=\zeta_m^{\operatorname{ind}(b)}$,
$$
       \operatorname{ind}^{\otimes2}(R_q)
          =\det\begin{pmatrix}F-I&V\\ V^tJF&C\end{pmatrix}
                              \pmod m,\qquad C-C^t=V^tJV\pmod m.    \tag{1}
$$
No inverse of $F-I$ is taken in the residue ring. In particular
$$
       F\equiv I\bmod m\quad\Longrightarrow\quad
                    \operatorname{ind}^{\otimes2}(R_q)=\det(V)^2
                                    \pmod m .                       \tag{2}
$$
These are identities of geometric quantities, including at supersingular study primes. At the ordinary nonanomalous primes of R2741 the second coefficient of the true plus element on the cyclic quotient of order $m$ is the negative of (1) times the common scalar $\gamma_p$ of R2725.

## Removing the reduction lattice without dividing in the residue ring

Write $A=F-I$. Give $G_{P_i}[p^\infty]$ its Tate lattice. In the split coordinates of [R2694, (5)](../notes/2026-12-12-one-integral-poincare-point-reads-the-entire-prime-power-tame-point-pairing-and-its-regulator.md), the Frobenius action on this lattice is
$$
                 (z,w)\longmapsto(qz+v_i^tJFw,Fw).
$$
The extension, the points and the chosen sections are integral at $q$, and all division data are unramified there. The compatible division of a section with prescribed image exists by divisibility of the geometric torus. In the local Kummer group the two point columns have classes $v_j\bmod AT_pE$, since the unramified Kummer map identifies the completed points with the Frobenius cokernel.

Let $W$ be the matrix with columns the oriented basis of $M_q$ in $M$, so $\det W=i_q$. The columns of $VW$ belong to $AT_pE$. Put
$$
                         AY=VW
$$
over $\mathbf Z_p$. There is a unique integral solution because $\det A=N_q\ne0$. Combining the original sections using a column of $W$ gives an integral lift of the corresponding $Q_j$, up to sign. In the compatible divisions subtract a torsion vector with elliptic coordinate the corresponding column of $Y$ and toric coordinate zero. This changes the Kummer vector by subtracting Frobenius minus identity on that torsion vector, in the Tate-module notation. Its elliptic Kummer entry becomes zero and its toric entries for the two extensions are the column of
$$
                          B=CW-V^tJFY.                            \tag{3}
$$
The resulting elliptic divisions are the formal ones locally: they are Frobenius fixed and the difference between two compatible rational divisions would lie in $T_pE^{F=1}=0$. Equivalently their reductions are a compatible system of divisions of zero in the finite group $E(\mathbf F_q)$. Thus the adjusted section divisions reduce into the torus. The toric entries modulo $m$ equal the index of the actual rigidified residues by the finite-field Kummer map. Different choices in the toric coordinate change them by multiples of $q-1$.

Consequently the left side of (1) is $(N_q/i_q)\det B$ modulo $m$, with a transpose of the two-by-two residue array immaterial. Over $\mathbf Q_p$ the Schur determinant identity yields the integral equality
$$
 \frac{N_q}{i_q}\det B=
        \det A\cdot\det(C-V^tJF A^{-1}V)=
                  \det\begin{pmatrix}A&V\\ V^tJF&C\end{pmatrix}.
$$
Both outside expressions are integral **before** reduction. In particular when $A=0\bmod m$ the block determinant reduces to $\det V\det(V^tJ)=\det(V)^2$, even when $\det V$ is a nonunit.


## The alternating part of the toric entries

The following integral check also records the dependence on choices of lifts. Work at level $m$. Write $x_i$ for the Kummer cocycles of $P_i$ and $k_{ij}$ for the torus cochains defining $C_{ij}$. Then
$$
       d k_{ij}=-e(x_i\cup x_j),\qquad
    \eta_{ij}(h)=k_{ij}(h)-k_{ji}(h)-e(x_i(h),x_j(h))
$$
defines a $\mu_m$-cocycle, by the coboundary identity for the alternating pairing. Its class over $\mathbf Q$ is zero. To see this, first note it is unramified at good finite places away from $p$ by integral division, so its Kummer valuation there is zero modulo $m$. At the only bad place $389$, choose all divisions locally rational using divisibility on the integral extensions as in R2694. This is possible for the prescribed projections because both the point group and integral torus have no $p$-torsion and are $p$-divisible for the retained $p$.

At $p$ the class is flat over $\mathbf Z_p$. Here are details both for this assertion and for changing the choices. Use a flat cover on which simultaneous $m$-divisions of the points and of all integral sections above the chosen point divisions are defined. Such a cover exists by finite flat multiplication on the good abelian scheme and the torus, and the projection can be fixed by lifting kernel elements flat locally. Write $x_i^{01}$ for the difference of point divisions on an overlap and $k_{ij}^{01}$ for the toric coordinate of the difference of section divisions in the splitting determined by the first division of $P_i$. The splitting is the Cartier dual of the splitting of the torsion of $[\mathbf Z\to E]$ by that division, so it works over the flat cover just as in R2694 (5). On triple overlaps,
$$
 k_{ij}^{02}=k_{ij}^{01}+k_{ij}^{12}
                                      +e(x_i^{01},x_j^{12}).
$$
Indeed the last term converts the coordinate based at division 1 to the one based at division 0. Subtract the transposed identity and expand $e(x_i^{02},x_j^{02})$. The result is exactly the Čech cocycle law for $\eta_{ij}$. In particular it defines a class independent of the splitting choices: one can take the disjoint union of two covers with their choices and use the same law on mixed overlaps. The construction on the generic field, using the geometric divisions, gives the stated Galois cocycle. This also justifies the local rational choices at $389$.

Flat Kummer over $\mathbf Z_p$ now gives zero valuation modulo $m$ at $p$ too. Hence the global class has an everywhere-unit representative up to an $m$-th power, and $\{\pm1\}$ consists of $m$-th powers. On Frobenius at $q$ a $\mu_m$ coboundary vanishes because $m\mid q-1$. Thus $C-C^t=V^tJV$ modulo $m$, proving the other statement in (1).

## Simultaneous split normalization

For any finite list of distinct sufficiently large $p$ and positive integers $a_p$ we can choose a positive-density set of common $q$ split on all $E[p^{a_p}]$, with oriented Kummer matrices $V=I$ modulo these powers. Indeed the full division image away from fixed exclusions is a product by Serre's open image theorem. Over the single division field the joint translations of $P_1,P_2$ modulo $p$ fill the two copies: restriction is injective by the central scalar, the point classes are independent, and the natural module generates its full matrix algebra. This is still true after including all the indicated division fields, by the same central scalar acting as minus one on this copy and trivially by conjugation on the extra kernel. For example on restriction from the mod-$p$ division field to the joint field the lift with component $-I$ at $p$ and identity elsewhere centralizes the kernel, killing any loss of translation image. Nakayama then gives the complete two-column group modulo $p^{a_p}$, and their different prime powers are independent by coprimality. Use Chebotarev and choose a prolongation realizing the specified element. The orientation and the symplectic basis are transported with that prolongation.

For these $q$, simultaneously $\operatorname{ind}^{\otimes2}(R_q)=1$ at all the prescribed depths. At each eligible ordinary prime the normalized quadratic symbol coefficient is exactly $-\gamma_p$ modulo the prescribed power, by R2741. In particular this normalization is possible at completely split places regardless of the original primary group. It is the nonvanishing of the resulting **symbol** coefficient at infinitely many study primes that remains to be established.
