# The opposite-cusp change of cyclic generators in the fixed split squareclass

**会话核验：2026-11-30。** 前件是[全局部化 proper Jacobian 谱](R1082-full-localized-proper-jacobian-spectrum.md)、[两完整 class-one 真包](R1082-two-class-one-actual-split-nonsplit-packets.md)、[原整 old/new 首位](R1082-integral-old-new-projector-first-carry.md)及[完整 136 标记](R1082-fixed-minus-two-complete-137-packet-and-odd-gradients.md)。本条仅讨论固定 (L=\mathbf Q(\sqrt{-2})) 平方类和同一真实 tame 模块中的生成元变化；根核所有分母与完整周期。

Use the two-edge constructions (F1)–(F3) and (K1)–(K4), with $p\equiv 11\bmod 56$, at the physical place of the Gaussian companion. In this note the field is $L=\mathbf Q(\sqrt{-2})$, and the toric datum at the tame primes is the one in *Two class-number-one evaluations on the fixed Hamilton algebra* and *The actual 137 descending packet*. In the twisted model the representation is $\pi_{g_p\otimes\chi_8}$ and the scalar reference is $E_{274}$. On untwisting use the original fixed quaternionic type at $2$, the true $\chi_{274}\circ N$ with its dyadic factor, and the complete transported Gauss test at $137$. We use the original maximal-order $L$-packet with its specified translates. At $137$ these are the 136 signed descending lattices, including all ring classes of the order of conductor 137. The positive indices in its fixed squareclass remain in that squareclass under all good-square Hecke operators used to transpose the projection. We make an assertion about the far **coefficient** of that packet. This fixed squareclass need not satisfy the uniform square-at-two ray condition in (V1).

Let $B_{\mathcal V}(L)$ be the leading residue of the opposite cusp evaluated on this packet, using the chosen generators $\mathcal V=\{v_A\}$ of the actual cyclic length-two flags. Apply the full original good-Hecke projector at the physical residual system, acting on the indicated fixed tame type. The source of the comparison is the entire permitted squareclass array before taking this coefficient. We allow two generator choices on the same edges that respect the fixed tame coefficient, including a finite stabilizer average as appropriate. More explicitly, the array obtained below by multiplying the transported endpoint values by the change-of-generator function must be taken in the same fixed scalar tame module. One sufficient choice is a mark-independent, tame-equivariant rule on the quaternionic midpoint with its ordered pair of edges. Arbitrarily altering a single $137$-weight in the period would change the test and is outside this statement.

For all sufficiently large study primes with the normalized two-packet and index comparisons, the following holds:
$$
 v_\lambda(t_p)\ge2\quad\Longrightarrow\quad
                B_{\mathcal V'}(L)=B_{\mathcal V}(L).
 \tag{1}
$$
Here $t_p$ is the original integral index, with $v_p(p)=1$ at the specified place. In particular the stated equality is a consequence of the original usual bad hypothesis there. We retain the possibility that both coefficients in (1) have the same nonzero value.

## The actual incidence

A genuine two-edge generator can only change by a unit $v_A'=u_A v_A$ modulo $p^2$. Its nonbacktracking path is $w_e\to w\to w_j$, where $e,j$ are distinct lines at the midpoint $w$. In the primitive inverse correspondence at unit norm the second line is exactly $j=\bar X e$. The local scalar in the opposite-cusp Fourier calculation changes from $t$ to $t/u_A^2$. With $q_p(u)=(u^{p-1}-1)/p\bmod p$, its change is $-2q_p(u_A)$. Including the minus sign in (F2), the change in $B$ is the reduction of the complete incidence
$$
 \mathcal L_L(C)=\sum_{\text{original marked }(w,X)}
       \frac{\phi^{(p)}_w(X)}{|\Gamma_w|}
          \sum_{e:\,\bar Xe\ne e} C_w(e,\bar X e),\qquad
 C_w(e,j)=2q_p(u_A)\,\iota_{w,j}h(w_j).
 \tag{2}
$$
The matrix $X$ runs over the actual norm in the original toric evaluation, with all tame translations and masses. Use any integral lift of the scalar coefficient on the right before reducing it. The prime $p$ splits in $L$, so here $\bar X$ has two distinct eigenlines. After transposing the common projector, (2) is evaluated on the projected scalar ordered-edge module. Incidence is compatible with this transposition: all good correspondences transport the midpoint, both of its edges and the whole tame test. The extra rescaled norm indices include the imprimitive terms in the same squareclass. This uses no unchanged weight at a lone translated point.

## One power of $p$ on the full scalar lattice

The module of ordered pairs $e\ne j$ is the finite split-Cartan module. The full inverse image of its stabilizer in $\mathrm {GL}_2(\mathbf Z_p)$ is conjugate to $K_0(p^2)$ by $\mathrm {diag}(p,1)$. At the chosen fixed tame type its full characteristic-zero localized scalar Brandt module consists of the three old vectors
$$
 h_-(w,e,j)=\iota_{w,e}h(w_e),\quad h_0(w,e,j)=h(w),\quad
 h_+(w,e,j)=\iota_{w,j}h(w_j)
$$
and one companion vector $g_D$. One can either apply the full localized proper-Jacobian result by characteristic-zero Jacquet–Langlands in the unshifted model and make the prescribed twists on both tests, or apply its finite-coefficient argument at the fixed untwisted type. In the latter argument the ordered-pair permutation module contains each of $\mathbf1,\mathrm{St}$ twice in its composition factors. The crystalline inertia calculation admits only these two Serre weights; this uses the full good Hecke system at the physical place. The original spherical space contributes a single $h$, and Iwahori level has its two old evaluations since a Steinberg lift has a residual local line. Thus the definite module with coefficient $\mathrm{St}$ has localized dimension one and the ordered-pair space has localized dimension four. Exactness of taking the fixed tame definite module holds by finite stabilizer averaging away from $p$. All four indicated characteristic-zero vectors exist. For the companion, take the actual integral vector-valued line of the two-packet comparison, normalized by its unit $I$-evaluation, and evaluate it against the transported primitive split functional $\lambda_D$ at each ordered pair. Its reduction is a common nonzero multiple of $h_0$: this follows from the true residual trivial functional on the cuspidal coefficient. In particular $g_D$ is primitive as a *scalar* function, too. The physical completion of its coefficient field is unramified, since $p$ acts trivially on the real character field, and all fixed tame scalars can be included unramified for large $p$.

Use the counting pairing on the ordered-edge space, with the original stabilizer masses and the dual tame coefficient if needed. On scalar functions it is integral. Pair every old vector with its true dual, normalized so that the fixed nonzero pairing of $h$ with its dual is $d$, a unit away from finitely many primes. Each old diagonal entry is $p(p+1)d$. The two pairings between a midpoint and an endpoint vanish by $a_p(h)=0$. The two different endpoint pairings are $-(p+1)d$. Indeed summing over the other endpoint gives minus the omitted back edge at the midpoint, with its inverse transport. The endpoint two-by-two block is invertible over the valuation ring. Consequently the rational old projection of an integral vector has integral endpoint coordinates and a midpoint coordinate in $p^{-1}\mathcal O$. Orthogonality of distinct characteristic-zero Hecke eigensystems gives that its complementary projection is a multiple of $g_D$. Multiplying by $p$ makes that projected function integral. Since $g_D$ is primitive, its scalar there lies in $p^{-1}\mathcal O$. No norm of $g_D$ is inverted, and no semisimplicity of an integral lattice is asserted.

## Complete periods

The midpoint $h_0$ gives $(p-1)$ times the old full period since the two eigenlines are omitted. For $h_-$, the full spherical neighbor sum is zero by $a_p(h)=0$; the two omitted horizontal translates have zero complete old periods. For $h_+$, $\bar X$ permutes the surviving lines and gives the same conclusion with transported flags. These vanishings use the original $L(E_{274},1)L(E_{137},1)=0$ over this field, including the fixed true tame tests. They also hold over the imprimitive orders appearing when one initially transposes a good projector. In all three cases the integral relation is zero before any denominator is used.

For $g_D$, the inner sum of functionals in (2) at the embedding of $L$ is
$$
              (p-1)\, e_{D_X}\lambda_{D(e_0,\bar X e_0)} .
 \tag{3}
$$
Here $D_X$ is the genuine split compact torus in the eigenframe of $\bar X$, and $e_0$ is any nonhorizontal line. Indeed $D_X$ acts transitively and freely on the $p-1$ nonhorizontal lines, and it commutes with $\bar X$. The split invariant functional space in the physical smooth cuspidal type has rank one. The integral line in (3) differs from the specified split test only by a unit: reduction of every transported $\lambda_D$ is the same invariant trivial functional, and reduction of (3) multiplies it by $p-1$. There is one common scalar for all conjugate embeddings, including simultaneous transpositions. In fact the projective trace-zero involution with given unordered eigenlines is unique, and the sum in (3) is independent of ordering the two eigenlines. The fixed normalized split functional is invariant under the normalizer: its action on the one-dimensional invariant line has sign $\pm1$, and reduction on the nonzero trivial functional forces sign $+1$. All these are statements about the compact split test. The original class-number-one marked comparison already includes the noncompact split-torus cosets, real factor, $2$-line and the full $137$ Gauss test. Thus $\mathcal L_L(g_D)$ is one unit times that complete $P_L^\tau$, with the primitive generator used above. Its valuation is $v_\lambda(t_p)$ because $P_I^\tau$ is a unit.

Applying these three zero relations and (3) to the old and companion components of the actual integral $C$ in (2) yields
$$
             \mathcal L_L(\mathcal P C)\in p^{-1}P_L^\tau\mathcal O .
 \tag{4}
$$
This proves (1). In particular, choosing generators to alter the unprojected Fermat digits at individual cyclic flags does not produce a second independent first-order detector under the bad hypothesis in this fixed packet. Equation (4) controls only changes in $B_{\mathcal V}(L)$, not its remaining invariant value. It uses neither an estimate on $P_L^\tau$ in other squareclasses nor an identification of the two distinct dyadic toric lines by the Gaussian self-twist.
