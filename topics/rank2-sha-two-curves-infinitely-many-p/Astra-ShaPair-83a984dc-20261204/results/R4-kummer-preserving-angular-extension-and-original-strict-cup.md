# Which mixed extensions preserve the two original local Kummer conditions?

**Proved intermediate result.** Let $a=137$, $b=219$, $p\nmid 2\cdot137\cdot219$, $V_d=T_p(E_d)\otimes\mathbf Q_p$ and $W=\operatorname{Hom}(V_a,V_b)$. By [R1](R1-full-mixed-finite-selmer-and-relaxed-hom.md) the global space $H^1_{\rm rel,p}(\mathbf Q,W)$ is a direct sum of one line on $\xi=\chi_{-30003}$ and one on the two-dimensional non-Artin CM constituent $B_p$. Write $z=z_\xi+z_B$. Let $X_z$ denote the original coefficient extension
$$
 0\longrightarrow V_b\longrightarrow X_z\longrightarrow V_a\longrightarrow 0
 \tag{1}
$$
represented by $z$. For every representation $Y$ in (1) use the actual finite local group $H^1_f(\mathbf Q_p,Y)=\ker[H^1(\mathbf Q_p,Y)\to H^1(\mathbf Q_p,B_{\rm cris}\otimes Y)]$. The two elliptic endpoint groups are their usual Kummer spaces. Then
$$
 \operatorname{im}\!\left(H^1_f(\mathbf Q_p,X_z)\to H^1_f(\mathbf Q_p,V_a)\right)
 =\begin{cases}
 H^1_f(\mathbf Q_p,V_a)&z_\xi=0,\\
 0&z_\xi\ne0.
 \end{cases} \tag{2}
$$
The kernel in both cases is exactly $H^1_f(\mathbf Q_p,V_b)$. In particular if $z_\xi\ne0$, the Kummer class of every nontorsion $P\in E_a(\mathbf Q)$ has no global lift through (1) satisfying the finite condition at $p$. This conclusion holds for good ordinary and good supersingular $p$.

For $z=z_B$, including the fixed Kato generator of [R2](R2-weight-three-kato-class-on-the-angular-line.md), the coefficient sequence gives an exact sequence on **the two usual global Selmer spaces**
$$
 0\longrightarrow H_f^1(\mathbf Q,V_b)\longrightarrow H_f^1(\mathbf Q,X_z)
 \longrightarrow H_f^1(\mathbf Q,V_a)
 \xrightarrow{\partial_z} H_f^1(\mathbf Q,V_b)^* .
 \tag{3}
$$
Here $^*$ denotes the linear dual. Thus $\dim H_f^1(\mathbf Q,X_z)=s_b+s_a-\operatorname{rank}\partial_z$, with $s_d=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$. This formula concerns the entire usually conditioned spaces. We do not compute the rank of $\partial_z$.

## The finite condition for the possibly non-de Rham middle representation

Write $G=G_{\mathbf Q_p}$. Use the Hodge–Tate convention in which the two characters of $\mathbf C_p\otimes V_d$ are $\mathbf C_p,\mathbf C_p(1)$. For each of $Y=V_a,V_b,X_z$ set $t(Y)=((B_{\rm dR}/B_{\rm dR}^+)\otimes Y)^G$. Fontaine's fundamental exact sequence
$$
 0\to\mathbf Q_p\to B_{\rm cris}
 \xrightarrow{x\mapsto((1-\varphi)x,\bar x)}
 B_{\rm cris}\oplus B_{\rm dR}/B_{\rm dR}^+\to0
$$
gives a functorial presentation of the finite local condition as the cokernel of $D_{\rm cris}(Y)\to D_{\rm cris}(Y)\oplus t(Y)$. See S. Bloch and K. Kato, *L-functions and Tamagawa numbers of motives*, The Grothendieck Festschrift I (1990), Proposition 1.17 and Remark 1.18 (continuity after tensoring); the standard de Rham specialization is §3.8. This step tensors the period-ring sequence with $Y$ and takes cohomology, so it does not require $Y$ to be de Rham. [Bloch–Kato](https://virtualmath1.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf)

The two elliptic endpoints have no $\varphi=1$ period by good-reduction purity. By left exactness of the invariant functor, neither does $X_z$. The endomorphism $1-\varphi$ is therefore bijective on each of these finite-dimensional $\mathbf Q_p$-spaces; here the base field is $\mathbf Q_p$ so $\varphi$ is linear. The map from $t(Y)$ into the cokernel using the second summand is a functorial isomorphism
$$
 H_f^1(\mathbf Q_p,Y)\simeq t(Y)\simeq (\mathbf C_p(-1)\otimes Y)^G . \tag{4}
$$
The other fundamental sequence $0\to\mathbf Q_p\to B_{\rm cris}^{\varphi=1}\to B_{\rm dR}/B_{\rm dR}^+\to0$ identifies $H^1_e$ with the image of $t(Y)$ under the same boundary. Its map to the displayed fundamental sequence is the natural inclusion on the middle term and $\bar x\mapsto(0,\bar x)$ on the right. Hence $H^1_f=H^1_e$ on all three representations, including the possibly non-de Rham middle one.

For the second isomorphism, filter $B_{\rm dR}/B^+_{\rm dR}$ by the increasing pole order. The first piece is $\mathbf C_p(-1)$, and for each $j\ge2$ the new graded piece is $\mathbf C_p(-j)$. After tensoring with either elliptic endpoint it has no invariants since its two weights are $-j,1-j$. The exact sequence (1) shows the same vanishing after tensoring with $X_z$. Every individual period has finite pole order; induction therefore shows that every invariant already lies in the first piece. In particular we did not replace $t(X_z)$ by $D_{\rm dR}(X_z)/\operatorname{Fil}^0$.

## The two directions on the Hodge–Tate period line

The obstruction for a nonzero $v\in(\mathbf C_p(-1)\otimes V_a)^G$ to lift under (4) is the connecting map for (1) tensored by $\mathbf C_p(-1)$, hence the evaluation of the image of $z$ in $H^1(G,\mathbf C_p\otimes W)$ on $v$. The line of possible $v$ is one-dimensional. The CM splitting of R1 gives the two Hodge–Tate weights $-1,1$ of $B_p$: the two diagonal CM summands have weight zero, leaving the two off-diagonal weights in $W$. Since $B_p$ is crystalline at any common good $p$, $\mathbf C_p\otimes B_p$ is a direct sum of these two twists. Tate's local cohomology calculation gives $H^1(G,\mathbf C_p(n))=0$ for $n\ne0$. The entire angular direction therefore acts trivially on the period obstruction. With $z_\xi=0$, the $\mathbf C_p$-extension splits, and (4) yields the short exact sequence of finite local spaces. [J. Tate, *p-divisible groups*, Proc. Conf. Local Fields (1967), §3, Theorem 2 and its corollary](https://doi.org/10.1007/978-3-642-87942-5_12)

Suppose $z_\xi\ne0$. Its finite local condition fails at $p$, since R1 identifies its singular localization with a generator. For this unramified Artin character $H^1_f(\mathbf Q_p,\xi)=H^1_{\rm ur}(\mathbf Q_p,\xi)$. This can also be checked by restriction to the unramified extension of degree at most two killing $\xi$ and the finite-condition formula for $\mathbf Q_p$. Restrict there. The resulting additive character is nonzero on inertia since the restriction has the same inertia group; an unramified class is precisely one vanishing on inertia in this description. The unipotent two-dimensional representation associated to this additive character thus has infinite inertia image. Sen's theorem that a $\mathbf C_p$-admissible representation has finite inertia image now shows that its extension does not split over $\mathbf C_p$. If the original class vanished in $H^1(G,\mathbf C_p\otimes\xi)$, its restriction would split. Thus the original image in this group is nonzero. See S. Sen, *Lie algebras of Galois groups arising from Hodge–Tate modules*, Ann. of Math. 97 (1973), 160–170. [Sen](https://doi.org/10.2307/1970879)

The inclusion $\xi\hookrightarrow W$ is generated by $[i]\phi$, where $\phi$ is the fixed quadratic-twist isomorphism over $\mathbf Q(\sqrt{30003})$. It gives an isomorphism $\xi\otimes V_a\to V_b$. Tensor with $\mathbf C_p(-1)$ and evaluate on $v$. The induced map $\mathbf C_p\otimes\xi\to\mathbf C_p(-1)\otimes V_b$ identifies its domain with the weight-zero summand: $v$ spans the weight-zero $\mathbf C_p$-line of $\mathbf C_p(-1)\otimes V_a$, and the remaining summand has weight $-1$. The injection is split as a semilinear $\mathbf C_p$-map because $V_b$ is Hodge–Tate. Its map on $H^1$ is injective. The nonzero Artin class evaluated on $v$ is consequently nonzero, and its contribution cannot cancel with the angular one, whose $\mathbf C_p$-image vanishes. This proves (2), including the description of its kernel by the left exactness in (4).

The local Kummer class of a nontorsion rational point is nonzero: over $\mathbf Q_p$ a sufficiently large multiple lies in a torsion-free open formal subgroup on which the formal logarithm is injective, and a nontorsion rational multiple cannot become zero as a local algebraic point. Formula (2) proves the asserted failure of lifting for these specific global classes when $z_\xi\ne0$. For comparison, [#17 R22](../../Astra-ShaPair-4ec5e805-20261203/results/R22-derived-original-beilinson-flach-class-and-mixed-hom-heights.md) constructs a nonzero global class in this Artin line on its ordinary branch. Here the local condition on (1) is the kernel for $B_{\rm cris}$, which is defined even when $X_z$ is noncrystalline.

## The global connecting homomorphism for the angular class

Take $z_\xi=0$ and any fixed finite set $S$ containing $p$, the archimedean place, and the primes of bad reduction and ramification. For a finite $v$ let $Z_f^1(\mathbf Q_v,Y)$ consist of continuous cocycles representing finite classes. The local finite cochain complex in degrees zero and one is
$$
 L_{f,v}(Y)=[C^0(G_v,Y)\longrightarrow Z_f^1(\mathbf Q_v,Y)] .
$$
Use its inclusion in the local continuous cochain complex. At $p$ these finite complexes for (1) form a short exact sequence: exactness on classes follows from (2),(4); to lift a specified cocycle, lift its finite class and adjust the representative by a coboundary lifted from $C^0$. The same argument gives exactness on the kernel. At $v\in S$, $v\nmid p\infty$, the full $H^0,H^1,H^2$ vanish for both endpoints by potentially good purity, local duality and local Euler characteristic. They also vanish for the extension by its long exact sequence. These finite complexes are therefore exact as a sequence there too: every degree-one cocycle is a coboundary. Use modified archimedean cochains, acyclic at the given odd $p$.

Take the shifted cone of the map from global cochains plus $L_{f,v}$ at the finite places in $S$ to the corresponding sum of local cochains, with the standard difference of restriction and inclusion. The unrestricted continuous cochains of the finite-dimensional representations in (1) are degreewise exact using continuous linear sections of their underlying vector spaces. The preceding local calculation hence gives a short exact sequence of the cone complexes. Their degree-one cohomology is the stated finite Selmer group: degree-zero cohomology of each $L_{f,v}$ maps isomorphically onto local invariants. For the elliptic endpoint $V_b$, the resulting degree-two cohomology is $H_f^1(\mathbf Q,V_b)^*$ by Poitou–Tate duality and the Weil pairing, since its local finite conditions are self-annihilating. More explicitly the endpoint local degree-zero and degree-two groups vanish at all $v\in S$ (using modified cochains at infinity), and the finite line at $p$ is self-annihilating inside its local $H^1$. Thus the local finite complexes and their orthogonal quotients give the usual dual localization triangles without an extra degree-zero term. Apply the long exact sequence in cohomology. Since $H^0(\mathbf Q,V_a)=0$, its first four terms give precisely (3).

The formula for $s_d$ follows from the ordinary Kummer exact sequence and the two established Mordell–Weil ranks. Local preservation of the Kummer conditions and nonzero localization of the coefficient class are independent of the global rank of $\partial_z$. Relating that rank, or ranks under iteration, to the excess Selmer dimensions for infinitely many $p$ remains open.

## The obstruction on the strict row of the two original Mordell–Weil spaces

Use modified compact support at the real place as above. The two elliptic local invariant spaces vanish at every finite place in $S$. Thus every $x\in H_f^1(\mathbf Q,V_a)$ with $\operatorname{loc}_p(x)=0$ has a unique lift $x_c\in H^1_c(G_{\mathbf Q,S},V_a)$. For any $y\in H^1_f(\mathbf Q,V_b)$ consider the canonical angular component
$$
 \mathcal C_B(x,y)=\operatorname{pr}_{B_p(1)}(x_c\smile y)
 \ \in H^2_c(G_{\mathbf Q,S},B_p(1)).                                      \tag{5}
$$
Here $\operatorname{pr}_{B_p(1)}$ uses $V_a\otimes V_b=W^\vee(1)$, with the Weil pairing on $V_b$, and the intrinsic dual of the decomposition of $W$. In particular the coefficient pairing identifies $B_p(1)$ with $B_p^\vee(1)$. At every finite $\ell\ne p$ all local classes on $B_p$ are finite, as proved in R2. Hence $H^1(G_{\mathbf Q,S},B_p)=H^1_{\rm rel,p}(\mathbf Q,B_p)$ is the line of R1. Global compact-support duality shows that the target in (5) is one-dimensional. The compact-support boundary with only a $p$ component induces an isomorphism
$$
 j_p:H_f^1(\mathbf Q_p,B_p^\vee(1))\ \xrightarrow{\sim}\
 H_c^2(G_{\mathbf Q,S},B_p^\vee(1)).                                         \tag{6}
$$
Indeed its transpose sends the global line to the singular local quotient via localization, by compatibility between local and global duality, and this is the localization isomorphism of R1. Define $\lambda(x,y)=j_p^{-1}\mathcal C_B(x,y)$ independently of a choice of $z_B$.

For clarity, for a pure angular class $z$ the connection in the compact-support triangle and the connection in (3) commute with the map from compact support to finite conditions. In the compact-support triangle the connection on $x_c$ is cup product against $z$, using the action $\operatorname{Hom}(V_a,V_b)\otimes V_a\to V_b$. Cochain verification is by choosing a linear section of (1) and using the inhomogeneous differential: the excess of the coboundary of the lifted $x$ over the lift of its coboundary is precisely the cocycle $z\smile x$, and the identical computation with the restricted section gives the corresponding term for the local trivialization of $x$. Adjointness of compact support to unrestricted cohomology shows that evaluating its image in $H_f^1(\mathbf Q,V_b)^*$ on $y$ is its cup against the unrestricted image of $y$, followed by the global invariant. Associativity of the relative cup and direct-sum orthogonality therefore give
$$
 (\partial_zx)(y)=\pm \langle z,\mathcal C_B(x,y)\rangle_{\rm PT}
                  =\pm\langle\operatorname{loc}_pz,\lambda(x,y)\rangle_p .    \tag{7}
$$
The signs here and below depend only on ordering the compact-support factors and the Weil pairing and can be fixed once throughout. Purity on the good tensor $V_a\otimes V_b$ excludes a $\varphi=1$ eigenvalue on $B_p^\vee(1)$. Its Bloch–Kato exponential is therefore an isomorphism from its one-dimensional tangent space to its local finite group; denote the inverse by $\log_{\rm BK}$. By the defining adjunction of the dual exponential and R2, the original Kato generator satisfies
$$
 (\partial_{z_p}x)(y)=\pm c_g\frac{p^2-a_p(g)+\chi_K(p)}{p^2}
       \langle g,\log_{\rm BK}\lambda(x,y)\rangle_{\rm dR}.                  \tag{8}
$$
The modular de Rham vector $g$ uses the same comparison and normalization as R2.

For example let $P_1,P_2$ be independent rational points on $E_a$ and choose an invariant differential to write $\ell_i=\log_{E_a,p}(P_i)$. Then $x=\ell_2\kappa(P_1)-\ell_1\kappa(P_2)$ is a nonzero element of the strict Selmer group in (5), since its local Kummer logarithm vanishes, the elliptic finite logarithm is injective, and the global rational Kummer map after tensoring with $\mathbf Q_p$ is injective. Thus (8) computes the obstruction on this particular strict line vs. either of the two original independent points on $E_b$, up to the compact cup (5). The original cross unit is in $\eta(1)$, with zero angular projection, so its nonzero scalar logarithm cannot be substituted for $\log_{\rm BK}\lambda(x,y)$. No nonvanishing of (5) on these points has been shown.

