# R3860 — Four central commutators on the true two-point division fibers and the exact quadratic regulator in the angular group ring

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-four-central-commutators-on-the-true-two-point-division-fibers-and-the-exact-quadratic-regulator-in-the-angular-group-ring.md)。以下保留全部证明正文。

# Four central commutators on the true two-point division fibers and the exact quadratic regulator in the angular group ring

Use the [ordinary Poincaré family](../notes/2026-12-14-the-original-angular-trace-and-both-true-point-kummer-rows-in-one-ordinary-poincare-family-with-unit-trace-factor.md). Write $K=\mathbf Q(\sqrt{-3})$, $n=p^a$ at a sufficiently large split $p$, $\alpha=\pi^a$, $\beta=\bar\pi^a$, $N=90q$, $\varphi=[N\beta]$, and $\mathcal L=(1\times[N\alpha])^*\mathcal P$. Here $n\mid q-1$. Suppose the rational conductor is on the identity branch for $E[n]$. Choose a lift $s$ of arithmetic Frobenius at $q$ in $G_K$ and put $s'=csc^{-1}$ for complex conjugation $c$. We describe a global geometric scalar action on the line bundle itself. Thus it applies to conjugated sections even if their $q$ markings have ramification, and to arbitrary fixed old sections on this same bundle.

## The central element on four true division fibers

Choose $v_i\in[\alpha]^{-1}P_i$ for the true rational points. Use $z_i=cv_i\in[\beta]^{-1}P_i$. For $s$ write its translations on $v_i,z_i$ as $a_i U,b_i T$ in fixed generators $U\in E[\alpha]$, $T=cU\in E[\beta]$. Since $s$ and $s'$ fix $E[n]$, their translations are well-defined and independent of the choices of $v_i$. On the same two division fibers the translations of $s'$ are $b_i U,a_i T$. The principal polarization identifies the Cartier pairing $\langle T,U\rangle_\beta$ with a primitive $n$th root. Use this root as the intrinsic scalar coordinate until the final change of frame.

For every ordered pair $(j,i)$ take the point $(z_j,v_i)$ of the Poincaré surface. The horizontal translation by $t\in E[\beta]$ uses the frame $\mathcal L\simeq([N\beta]\times1)^*\mathcal P$, the vertical translation by $u\in E[\alpha]$ uses the displayed frame for $\mathcal L$. Let $L(t,u)$ denote their ordered composition. These are genuine line-bundle automorphisms over translations of the base; the lifts in each individual direction form a commuting group. Choose the commutator order such that
$$
 [L(t,u),L(t',u')]
        =\langle t,[N]u'\rangle_\beta\,\langle t',[N]u\rangle_\beta^{-1}.
                                                                         \tag{1}
$$
Indeed the two cross commutators are the Cartier pairing of $\ker\varphi,\ker\varphi^\vee$ in the rigidified biextension, with inverse for the opposite order. Its restriction to these two subgroups is $\langle t,[N]u\rangle_\beta$ by functoriality for $\varphi=[N]\circ[\beta]$. This also proves that the commutator acts over the identity by the same scalar on the whole bundle. Formula (1) is a commutator of the canonical translation **lifts** for the displacements of Galois elements. Identifying it with the action of a bare absolute Galois commutator on arbitrary fiber trivializations would require additional descent data, and is unnecessary here.

Use for $(t,u)$ and $(t',u')$ the actual displacements at $(z_j,v_i)$ for $s$ and $s'$. In the intrinsic root coordinate the four central exponents are
$$
       C_{ji}=N(b_j b_i-a_j a_i),\qquad
       -\det(C)=N^2(a_1 b_2-a_2 b_1)^2\quad\bmod n.                  \tag{2}
$$
The second identity is the two-by-two determinant of the difference of two rank-one symmetric matrices. It has no inverse determinant or regularity hypothesis. In the corresponding CM bases the full point Kummer class is the pair of coordinates $(a_i,b_i)$, up to the fixed comparison between $\alpha$- and $\beta$-division and multiplication by $n$. To specify this comparison, choose a division $w_i$ with $[n]w_i=P_i$. Then one may take $v_i=\beta w_i$, $z_i=\alpha w_i$ up to elliptic $n$-torsion changes; $z_i=cv_i$ can be used because their difference is $\beta$-torsion and is fixed by $s,s'$. In the respective full Tate lines use generators $\beta^{-1}U$ inside $E[\alpha]$ and $\alpha^{-1}T$ inside $E[\beta]$, where both inverses are units on these groups. They are conjugate bases. Thus the determinant on the right of (2) is the native two-point wedge in these full Tate bases. If the desired Weil/discrete-log frame differs, insert the squared determinant of the specified basis change, a unit. Reversing the convention in (1) negates every entry of $C$ and leaves its determinant unchanged. Finally $N\equiv90\bmod n$. The displayed factor after matching the frames is independent of the conductor and depth.

## An actual angular shift on all labels at once

Let $\Delta=\langle g\rangle$ be the cyclic quotient of $\mathbf F_q^\times$ of order $n$. Identify its dual generator by $\delta(g)=\langle T,U\rangle_\beta$, and use this to record the same four exponents. For the $\delta^h$-label use the horizontal displacements in (1) multiplied by $h$, keeping the vertical displacements unchanged. Its central action is then $\delta^h(g)^{C_{ji}}$. For any collection of character evaluations of one group table, performing this action simultaneously on all labels is **exactly** multiplication by $g^{C_{ji}}$ on the group table, by Fourier inversion. The recipe explicitly couples the horizontal displacement to the angular label. The scalar of a single label held constant over the character space would not effect that group translation.

Consequently the genuine integral operator
$$
 \mathscr W_{q,n}=
    (g^{C_{11}}-1)(g^{C_{22}}-1)
      -(g^{C_{12}}-1)(g^{C_{21}}-1)
       \ \in I^2\subset\mathbf Z_p[\Delta]                            \tag{3}
$$
acts on any normalized old elliptic table in this manner. Its class in $I^2/I^3$ is $\det(C)(g-1)^2$. For a table $R$ the corresponding coefficient of $\mathscr W_{q,n}R$ is $\operatorname{aug}(R)\det(C)$ in $\mathbf Z/n$. This is a coefficient identity even when $\det(C)$ is nonprimitive or zero. The construction does not divide by $n$.

For instance choose one rank-zero CM reference in the [fixed two-source projection](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md). Its actual imprimitive norm-angle table has unit augmentation outside fixed primes if its $q$-Euler factor is a unit. The fixed central value is nonzero and the old depletions have nonzero augmentation. A sufficient condition on a split identity-branch $q$ is that the cubic twist ratio at a prime of $K$ above $q$ be nontrivial, for then the two twisted eigenvalues modulo $p$ are inverse nontrivial cube roots and the omitted Euler factor is a unit. At such a conductor divide by the actual augmentation of this reference, using its $p$-integral inverse. Equations (2) and (3) then give a reference whose quadratic coefficient is minus $90^2$ times the squared native wedge in the stated intrinsic bases. The comparison with the old curve's original quadratic coefficient is still the undetermined arithmetic scalar, up to this explicit unit. For the centered original curve itself the entire table lies in $I^2$; (3) sends it to $I^4$.

The old isogeny and pole projection proves the meromorphic identity $\Pi(AB)=C_0G_{225}$. The new translations (3), once coupled to the angular label, act by the same scalar on every section value in that label of their Poincaré line. Applying them *after* forming the true projected angular table therefore has zero quadratic coefficient, whereas on a unit-augmented rank-zero reference it gives (2). Establishing that the original **unshifted** projected pointwise product equals such a commutator difference on a normalized reference in degree two is an additional comparison between the coefficients of two evaluations. It does not follow from the central deck actions or the nonzero Jacobi projection constant. This isolates the remaining comparison on a concrete integral operator with genuine point displacements.
