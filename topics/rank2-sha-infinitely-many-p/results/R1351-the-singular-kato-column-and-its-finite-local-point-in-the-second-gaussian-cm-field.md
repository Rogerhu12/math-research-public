# R1351 — 第二高斯 CM 域的奇异 Kato 列及唯一局部有限类

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-singular-kato-column-and-its-finite-local-point-in-the-second-gaussian-cm-field.md)。以下保留全部证明正文。

# The singular Kato column and its unique finite local representative in the second Gaussian CM field

Use the curves $E=C_{34},B=C_3$ with $C_d:y^2=x^3-d^2x$, the split study primes, and the global $z_B$ normalized as in the [cyclotomic comparison at the crossing](../notes/2026-12-08-the-cyclotomic-beilinson-flach-classes-at-the-gaussian-weight-one-crossing.md). In this note $z_B$ denotes the classical bottom specialization of that class. Write $K=\mathbf Q(i)$, $F=\mathbf Q(\sqrt{102})$, $K'=\mathbf Q(\sqrt{-102})$. Put $s=\dim H_f^1(\mathbf Q,V_E)$ over the chosen $p$-adic coefficient field $L$. One has $H^1(\mathbf Q,V_E)=H_f^1(\mathbf Q,V_E)$ and $H^2(\mathbf Q,V_E)$ has dimension $s-1$. The ordinary interpolation of $L(B,1)\ne0$ and global duality give $H^1(\mathbf Q,V_B)=Lz_B$, $H^2(\mathbf Q,V_B)=0$, and $\exp^*(\operatorname{loc}_p z_B)\ne0$. Indeed $B$ has zero rational Selmer dimension by analytic rank zero and the CM rank-zero theorem; global Euler characteristic and duality then give dimensions one and zero. All global cohomology is over the same set $S$ of primes containing the archimedean, bad and $p$-adic places. Invariants at the finite places in $S$ for either elliptic representation or its Tate dual vanish, and local $H^1$ vanishes away from $p$.

Consider on $K'$ its anticyclotomic additive character $a'$, with any nonzero common scaling. It is a class in $H^1(\mathbf Q,L(\chi_{K'}))$: this is the anti-invariant part of the restriction to $K'$, by inflation–restriction for the quadratic extension after inverting $2$. Over $K'$ the curve $B$ has quadratic twist $B^{(\chi_{K'})}\simeq E$ over $\mathbf Q$, since twisting $C_3$ by $-102$ gives $C_{-306}$ and $-306/34=-9$, whose sign does not affect the short coefficient and whose square factor is $3^2$. Equivalently the twist map for $\chi_F$ may be composed with the CM automorphism $[i]$ to change the twisting character by $\chi_K$. Thus the off-diagonal map between $V_B,V_E$ has Galois character $\chi_{K'}$, distinct from the real quadratic character $\chi_F$ of the direct isomorphism over $F$. Fix one twist isomorphism and write $a'_{E,B}$ for the resulting class with values in $\operatorname{Hom}(V_B,V_E)$.

Under Shapiro and the $+$ and $-$ eigenspaces for the nontrivial automorphism of $K'/\mathbf Q$ at the augmentation, the unrestricted $a'$-Bockstein on $H^1(K',V_B)$ has a single possible column:
$$
 H^1(\mathbf Q,V_B)\oplus H^1(\mathbf Q,V_E)
  \longrightarrow H^2(\mathbf Q,V_B)\oplus H^2(\mathbf Q,V_E),
 \qquad (c\,z_B,x)\longmapsto(0,c\,a'_{E,B}\cup z_B).               \tag{1}
$$
In fact the coefficient short exact sequence modulo the square of the augmentation gives cup with the defining additive character, with a common sign for inverse universal action. This switches the two signs since $c(a')=-a'$. Its component from $V_E$ lands in $H^2(\mathbf Q,V_B)=0$. If one uses the central two-dimensional Artin induction for the other CM pair of the crossing, restricting the anti-variable to the inducing subgroup gives the diagonal entries $a',-a'$. In the sum-and-difference basis they are exchanged by the off-diagonal matrix. Tensoring by $V_A$ and projecting to the two identified elliptic summands gives (1), up to the fixed nonzero scalar of each chosen twist map. More explicitly the inducing-field self-twist of $\rho$ supplies a $\chi_{K'}$ endomorphism; it exchanges the two $K$-induced tensor summands since its restriction to $K$ is the nontrivial character of $KF/K$ and its square is a nonzero scalar. One can equivalently compute (1) directly on the anticyclotomic unrestricted cohomology of $B/K'$ without any Hida-family specialization.

There is an exact finite local point for testing (1). For any strict $w\in H^1(\mathbf Q,V_E)$, let $\widetilde w\in H_c^1(\mathbf Q,V_E)$ be its unique compact-support lift. Existence and uniqueness follow from strict localization and the vanishing of all local $H^0$, using modified archimedean conditions. Compose cup with the transpose $a'_{E,B}^\dagger$ for the Weil pairings to obtain $a'_{E,B}^\dagger\cup\widetilde w\in H_c^2(\mathbf Q,V_B)$. In the compact-support exact sequence the surrounding maps give an isomorphism
$$
 H^1(\mathbf Q_p,V_B)/L\,\operatorname{loc}_p z_B
                 \xrightarrow{\sim} H_c^2(\mathbf Q,V_B),            \tag{2}
$$
using $H^2(\mathbf Q,V_B)=0$ and no other finite local $H^1$. In the two-dimensional local $H^1(\mathbf Q_p,V_B)$ the finite line and the image of $L z_B$ are complementary: the latter has nonzero dual exponential. Define $u_p(w)$ as the unique representative of the class on the right of (2) in the finite line. It is the Kummer class of an element of $B(\mathbf Q_p)^{\wedge p}\otimes_{\mathbf Z_p} L$, with rational completion at $p$ understood. The projection has a concrete cochain description. Lift the compactly supported cup using a global cochain primitive of its unrestricted degree-two component (one exists since $H^2=0$); subtract its local restrictions to obtain a local degree-one class $v$ representing (2). Replace $v$ by
$$
           v-\frac{\exp^*(v)}{\exp^*(\operatorname{loc}_p z_B)}
                       \operatorname{loc}_p z_B .
$$
The ratio here is in the one-dimensional filtered de Rham line, and changing the global primitive changes $v$ by a multiple of the class subtracted. This proves the independence of the prescription.

Associativity of the compact-support cup, the definition of transpose and the local invariant map now give
$$
 \langle a'_{E,B}\cup z_B,\widetilde w\rangle_{\rm PT}
 =\pm\left\langle\exp^*(\operatorname{loc}_p z_B),\
                            \log_{\rm BK}u_p(w)\right\rangle_{\rm dR}. \tag{3}
$$
The sign uses the conventions for cup order and for the compact-support boundary and is common to all $w$. For this equality pair $z_B$ with (2), use the compatibility of the boundary with the sum of local invariants, and apply duality of the local Bloch–Kato exponential and dual exponential. The formal-group logarithm on the good elliptic curve is the finite Bloch–Kato logarithm in the chosen invariant differential. The scalar in the dual line is nonzero. This tests (1) without treating $z_B$ as a geometric point: even $H_g^1(\mathbf Q_p,V_B)=H_f^1(\mathbf Q_p,V_B)$ because $D_{\rm cris}(V_B^*(1))^{\varphi=1}=0$, by the two Frobenius complex absolute values. Thus the singular class itself is not a de Rham extension.

Let $R=L[[t]]$ for this anticyclotomic direction, $M^j=H^j_{\rm Iw}(K',V_B)_{(t)}^\wedge$. Then $M^2/t\simeq H^2(\mathbf Q,V_E)$ is entirely of negative sign. The action of complex conjugation is semilinear on $R$ and sends $t$ to $-t\bmod t^2$. Choose the additive parameter $T=\log(1+t)$, so that $cT=-T$ exactly. There is at most **one** odd exponent among all the finite elementary divisors $R/(T^m)$ of $M^2$, counting multiplicity. To verify the signs without presuming an equivariant decomposition, filter $M^2[T]$ by its intersections with $T^{j}M^2$. On the grade for exponent $m=j+1$, multiplication by $T^{m-1}$ identifies it with a subquotient of $M^2/T$ tensored with the sign $(-1)^{m-1}$: explicitly take the preimage of $M^2[T]\cap T^{m-1}M^2$ by $T^{m-1}$, reduce modulo $T$, and then quotient its kernel on the indicated grade. Hence the sign on that grade is $(-1)^m$. In the exact sequence
$$
 0\longrightarrow M^1/T\longrightarrow H^1(K',V_B)
  \longrightarrow M^2[T]\otimes{\rm sgn}\longrightarrow0
$$
the final sign is from division by $T$. This follows by lifting a cocycle and dividing its coboundary by $T$. The part of positive sign in $H^1(K',V_B)$ has dimension one, generated by $z_B$. Every odd exponent contributes one positive dimension on the right, proving the claim, including when a free part of $M^2$ is present.

The column in (1) is nonzero exactly when an exponent equals one, since the complete first Bockstein factors through $M^2[T]\to M^2/T$. In this case the exponent one is the only odd exponent. If $s=2$, its presence is equivalent to $M^2=R/T$, and the image of $M^1/T$ consists of the entire negative two-dimensional $H^1(\mathbf Q,V_E)$. The strict dual then is a line; its marked generator is $\ell_P Q-\ell_QP$ for the rational points on $E$ and rational elliptic logarithms, so (3) is a single finite-point test in that case. In general the other $s-2$ residual directions may remain. Nonzero (3) for just one strict input proves a simple summand, and by itself gives no upper bound on $s$. No algebraic global origin or nonzero value of $u_p(w)$ is supplied by the local exponential calculation.
