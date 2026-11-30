# The divided weight-four graph as a complete genus divisor on the weight-two three-edge Jacobian

**已证明。** 原判别式 $-959$ 权四图的首个整商，在实际 $J_0(32p^3)$ 上等于一条带两个端点权的完整属除子的 Kummer 类。每个非零乘积标对应导子 $p$ 的完整环类轨。两端遗忘映射的迹分别精确为零，原权二旧项以固定主除子消去。该类模 $p$ 非零恰等于 $t_p$ 在原 Bloch–Kato 格中恰可被 $p$ 整除一次。与[原中央周期比较](R1082-the-divided-negative-heegner-graph-and-the-original-central-period.md)合用即检测同一个 $u_1$。这条等式并未证明非零素数有无穷多个。

Use the original study ray and exclude the fixed exceptional primes of the [primitive negative-seven graph](R1082-a-primitive-physical-weight-four-heegner-cycle-of-discriminant-minus-seven.md) and of the [entire negative Selmer lattice](R1082-full-negative-weight-four-selmer-lattice-and-the-divided-minus959-cycle.md). Keep $N=32$, $X=X_0(N)$, $\eta=\chi_{-7}$, $K=\mathbf Q(\sqrt{-7})$, $D=\mathbf Q(\sqrt{-959})$, both choices of horizontal prime at the chosen $2,p$ markings as in those proofs, and the negative physical $W_p$-component of $h=h_1$ at level $Np$. Denote by $\delta_1,\delta_2:X_0(Np^3)\to X$ the two true middle vertices of an oriented cyclic three-edge path, with the full $N$-structure transported. Let $J=\operatorname{Jac}X_0(Np^3)$ and $d_+=\delta_1^*+\delta_2^*$ on the actual elliptic Jacobian $X$. We use $Z_7$ normalized by $1-c$, $Z_{959}$ by the averaged $\eta$-projector of the biquadratic genus field, and $Z_{959}=t_pZ_7$. Write $m_7,m_D$ for the root of $-7,-959$ on the selected forward $p$-CM line. All Tate twists on the Jacobian below use the ordinary point Kummer convention. Let $e$ be the integral good primary projector at the $X[p]$ system and $e_+=(1+W_{p^3})/2$ on the scalar Jacobian. We write the normalized sign descent of Kummer classes equally over $\mathbf Q$ with coefficient twisted by $\eta$ or by restriction to $K$ in its negative eigenspace.

### The two extra flags and the genuine coefficient map

At the central edge the determinant-normalized lattice is
$$
 L_\cap=\left\{U=\begin{pmatrix}a&b\\pc&-a\end{pmatrix}:a,b,c\in\mathbf Z_p\right\}.
$$
The Iwahori $I$ preserving the oriented edge acts by conjugation. The common stabilizer $K_3$ of fixed nonbacktracking continuations on both sides is the subgroup of matrices $\left(\begin{smallmatrix}d&e'\\p f&g\end{smallmatrix}\right)\in I$ with $p\mid e',f$. Indeed one condition fixes the starting transverse line in the first vertex and the other its transverse line in the quotient vertex. It is conjugate to $K_0(p^3)$ by moving to the starting vertex of that path. It preserves the functional $U\mapsto a\bmod p^2$: in the conjugated matrix the two off-diagonal errors in the first diagonal entry have factors $e'pc$ and $pfb$, both multiples of $p^2$, and the correction from the determinant is also divisible by $p^2$. Consequently evaluation gives an $I$-equivariant homomorphism
$$
 E_2:L_\cap/p^2\longrightarrow
                \operatorname{Map}(I/K_3,\mathbf Z/p^2).
$$
For a frame in which $(0,0)$ is the chosen pair of continuations, one can use $g_{ij}=\left(\begin{smallmatrix}1&i\\pj&1\end{smallmatrix}\right)$ for $i,j\in\mathbf F_p$. Choose any integer lifts of the two residue coordinates. Computing the first entry of $g_{ij}^{-1}Ug_{ij}$ gives
$$
 E_2(U)(i,j)=a+p(jb-ic+2ija)\pmod {p^2}.
 \tag{1}
$$
The kernel is given by $a=0$ modulo $p^2$ and $b=c=0$ modulo $p$. Its two composition characters on the remaining $pb,pc$ have opposite nonzero exponents for the ratio of diagonal entries. The good normalized system kills both by the same full determinant calculation as [the intersection-lattice result](R1082-integral-fixed-weight-components-before-division-by-p2.md). For the argument below only the following simpler residual fact is needed. The coefficient map $E_1$ obtained by reduction is the true middle-coordinate map followed by the inclusion of constant functions on both affine fibers. Reversal of an extended path induces the Weyl action on $U$, interchanging its two diagonal entries, so $E_j$ takes the physical negative sign to positive scalar reversal for $j=1,2$. This holds on the whole coefficient map by equivariance and checking the reversed reference frame at the origin. The determinant normalization leaves genuine good correspondences acting equivariantly. Shapiro for the actual finite cover, followed by localization at $e$, sends degree-two supported arithmetic classes to the ordinary divisor Kummer classes on the proper modular curve. This is functoriality of point Gysin, including every point of the geometric fiber, with the original section evaluated at that very flag. The boundary terms at the cusps have Eisenstein systems as in [(25)](R1082-proper-three-edge-heegner-primitivity-and-common-negative-twist.md). No averaging over the $p^2$ paths occurs.

In particular the previously computed middle degree-one class gives
$$
 E_{1,*}(Z_7\bmod p)
       =d_+\!\left(\frac{m_7}{p+1}\kappa_p(P_-)\right),
 \qquad P_-=x-\bar x .
 \tag{2}
$$
Indeed the middle old extraction $(\pi_{1*}+\pi_{2*})/(2(p+1))$ is inverse to the sum of the two positive old pullbacks, by the actual Gram with off-diagonal $a_p(X)=0$. The inclusion of literal constant functions is injective on localized proper geometric cohomology by (25). It is still injective on the arithmetic $H^1$ in (2). All composition factors of the characteristic-$p$ localized Tate module of $J$ are $X[p]$, by the weight-two Eichler–Shimura realization at all the good primes and the proper calculation (25)–(27). These factors have no invariants over $K$, also after the indicated sign descent. One may equivalently use the explicit proper-path filtration in that calculation. Thus the quotient by the indicated residual submodule has no invariants either. The same fact for $eJ[p]$ shows that multiplication $J[p]\hookrightarrow J[p^2]$ is injective on the localized arithmetic $H^1$: the kernel in its long exact sequence is a quotient of $H^0(K,eJ[p])$. This last assertion is about the coefficient inclusion, which identifies a mod-$p$ Kummer class with $p$ times any compatible mod-$p^2$ Kummer lift.

### The universal integral correspondence and the complete genus sum

Let $Y_D$ be the horizontal level-$Np^3$ Heegner divisor summed over every class of $\mathrm{Pic}(\mathcal O_D)$ with weight $\gamma=\chi_{137}\circ N$, using the original full $32$ marking. Choose the central edge to be the specified $\mathfrak p$ horizontal edge, and both other edges to continue on its same oriented apartment. The first endpoint may start one horizontal step earlier than the convention using the first vertex as $\mathfrak a$. On the complete sum the reindexing multiplies by $\gamma(\mathfrak p)=+1$. Let $Y_D^\eta$ denote its normalized $\eta$ sign projection in the genus field. This is an actual divisor class with coefficients in $\mathbf Z_p$ on the signed Mordell–Weil groups. The complete packet has degree zero.

Use the following single integral correspondence on three-edge paths, with $[\,]$ the Teichmüller lift, $[0]=0$:
$$
                  S=\sum_{i,j\in\mathbf F_p}[i][j]\,\tau_{i,j}.
 \tag{3}
$$
Here $\tau_{i,j}$ denotes translation by $(i,j)$ in the two extension charts on a fixed central edge. The sum is defined over $\mathbf Q$ with $\mathbf Z_p$ coefficients. Indeed the two changes of chart are affine with inverse linear parts. On a pair of paths over the same edge the product of the two coordinate differences is therefore intrinsic. For each $c\in\mathbf F_p^\times$ the condition that this product be $c$ defines a genuine finite flags correspondence, and its coefficient is $[c]$. This constructs (3) without separately asking for each translation to descend. It extends as proper push-pull, commutes with good Hecke and full reversal, and is self-adjoint under interchange of the two paths. The sum of each row and each column is zero over $\mathbf Z_p$, because $\sum_i[i]=0$. Both endpoint degeneracies therefore kill $S Y_D^\eta$ integrally. It lies in the rational conductor-three part. We retain its image in the entire integral Jacobian, including its congruence with old components.

For each CM parent, choose the local basis diagonalizing $\sqrt{-959}$ in its specified orientation. It has $(0,0)$ as its entirely horizontal extension. Formula (1) gives $m_D(1+2pij)$ at every extension. Changing diagonal bases multiplies the two increments inversely and preserves $ij$. For each $ij=c\ne0$ the $p-1$ extensions form one orbit of the local split torus: the ratio of its two residue units scales the first increment and acts inversely on the second. The common stabilizer in the unit torus has congruent diagonal residues; its ring order is $\mathbf Z_p+p(\mathcal O_D\otimes\mathbf Z_p)$. All the other finite markings are unchanged. Thus the full ideal class action on each such fiber packet is the one of $\mathcal O=\mathbf Z+p\mathcal O_D$, with exact sequence
$$
 1\longrightarrow\mathbf F_p^\times
    \longrightarrow\operatorname{Pic}(\mathcal O)
    \longrightarrow\operatorname{Pic}(\mathcal O_D)\longrightarrow1 .
$$
Here the units of both orders are $\{\pm1\}$. The sign weight is $\gamma$ pulled back from the maximal class group. This proves that $S Y_D^\eta$ sums complete conductor-$p$ ring classes, with every $c\ne0$ included and weight $[c]$. It also identifies their residue relative to each individual actual horizontal path. No chosen labeled point from a proper class replaces its orbit.

Let $\Pi:X_0(Np^3)\to X_0(Np)$ retain the middle edge and let $D_1^\eta$ be the weighted scalar horizontal divisor on that edge before the two extensions. Its class after $e$ is zero in the completed Mordell–Weil group. Its two pushforwards to $X$ are the fixed torsion $D_0$ and $\gamma(\mathfrak p)D_0$, with the same sign projection, and the two old arrows give an integral isomorphism onto the localized middle level by their unit Gram. This is the fixed principal-divisor vanishing of the negative Selmer result and also kills the pullback $e\Pi^*D_1^\eta$. In particular the constant $1$ in (1) has been accounted for globally, including the two types of horizontal/vertical extensions with $ij=0$.

Applying (1) to the actual supported arithmetic class yields the following equality modulo $p^2$:
$$
 E_{2,*} Z_{959}
     =2p m_D\, e e_+\kappa_{p^2}(S Y_D^\eta).
 \tag{4}
$$
The erased constant was $m_D\,e e_+\kappa_{p^2}(\Pi^*D_1^\eta)$. The graph and scalar sign conventions agree because (1) on the conjugate coefficient is the actual Galois transport at the conjugate marked point; the sign projectors remain on the full right side of (4). Teichmüller lifts may replace integers multiplying the $2p$ correction because the two lifts agree modulo $p$.

Finally substitute $Z_{959}=t_pZ_7$, with $p\mid t_p$. Cancel the coefficient inclusion on localized arithmetic $H^1$, as justified after (2). In the same signed group with coefficient $eJ[p]$ this gives
$$
 2m_D\,e e_+\kappa_p(SY_D^\eta)
     =\frac{t_p}{p}\,
        d_+\!\left(\frac{m_7}{p+1}\kappa_p(P_-)\right).
 \tag{5}
$$
The second factor on the right is primitive by (2). Consequently the entire ring-class sum on the left is nonzero precisely when $v_p(t_p)=1$. All actions in (3) preserve the actual 2-adic marking; in particular there is no independent relabeling of the two ends or substitution of the unweighted class-group trace for the specified genus.

For the local price of (3), on an additive character with frequencies $a,b\in\mathbf F_p^\times$ its eigenvalue is exactly $G(\omega)^2/[ab]$, where $G(\omega)=\sum_{u\ne0}[u]\zeta_p^u$. The opposite Fourier convention negates both frequencies and hence gives the same product. If either frequency vanishes, the eigenvalue is zero. With $\varpi=\zeta_p-1$, expand $(1+\varpi)^u$: for $0\le j<p-2$, the coefficient $\sum[u]\binom uj$ vanishes modulo $p$, and for $j=p-2$ it is a unit since the highest power $u^{p-1}$ has sum $-1$. As $v_\varpi(p)=p-1$, this proves $v_\varpi(G(\omega))=p-2$. The square lies in the real cyclotomic completion since $\zeta_p\mapsto\zeta_p^{-1}$ negates $G(\omega)$. Its valuation in the real uniformizer $\lambda_0=\zeta_p+\zeta_p^{-1}-2$ is $p-2$. This explains why passing to one rational new quotient and discarding the integral old/new intersection does not preserve the test (5).
