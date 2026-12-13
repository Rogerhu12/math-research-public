# R3057 — Direct points on the fixed coefficient-225 curve generate the specified global Heegner orbit at every wild depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md)。以下保留全部证明正文。

# Direct points on the fixed coefficient-225 curve generate the specified global Heegner orbit at every wild depth

Let $A=E_{225}$ and $R=E_{5625}$, and use the **fixed** old maps on the common indefinite quaternionic curve for $(-3,10)$ in the [split Serre–Tate calculation](../notes/2026-12-10-the-split-serre-tate-logarithm-of-the-tame-heegner-point-and-its-exact-local-index-on-the-original-curve.md). Use its full old toric projection, with the rational test choices giving the [real structure on the two differentials](../notes/2026-12-10-the-real-structure-on-the-two-heegner-differentials-and-their-single-place-katz-comparison.md). Keep the same spherical vectors outside the fixed old level. Enlarge the fixed splitting conditions if needed so the old data are split, the good ideal generators act trivially on the old markings, and the two targets are identified locally with $E_1$ by integral CM isomorphisms. Such simultaneous ray and finite splitting conditions contain a positive-density set. At a sufficiently large prime of this strong split ray both ordinary roots are $\alpha=\bar\pi$ with $p=\pi\bar\pi$.

For $W=A,R$ let $P_{W,b}$ be the raw point at distance $b$ on the common split-torus path below, with these old projectors and the tame projector onto
$$
             \theta_W=[\psi_W/\bar\psi_W\bmod\pi]
$$
on the **point** action, using the connected $\pi$ coefficient. Write $P_{W,0}=0$ after projection. Fixed old denominators can always be cleared by a fixed integer. Put
$$
          y_{W,b}=\alpha^{-b}(P_{W,b}-\alpha^{-1}P_{W,b-1}) .
$$
Let $z_{B,b}$ be the [original integral global Heegner vector](../notes/2026-12-13-no-global-denominators-for-the-normalized-heegner-tensors-and-an-integral-trace-compatible-pair-over-the-original-coefficient-integers.md), and $s,\gamma,T_b,R_b,M_b$ be as in the [global index factorization](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md). Then, in the actual completed point group of the same character,
$$
        y_{A,b}=u_b z_{B,b}\qquad
                (u\in\mathbf Z_p[[s-1]]^\times,\ b\ge1).                \tag{1}
$$
Consequently
$$
            [M_b:R_b y_{A,b}]^2=|H_b|,\qquad
  |\Sha(A/\mathbf Q)[p^\infty]|<\infty
       \ \Longleftrightarrow\ (y_{A,b})_b\notin (s-\gamma)\mathcal M .    \tag{2}
$$
Here $H_b$ is the full usual primary on the coefficient component of the rank-one holomorphic companion, and $\mathcal M=\varprojlim_{\rm Tr} M_b$. The tame bottom index in (2) was already proved in the split Serre–Tate calculation. The comparison here concerns the **one compatible unit on the whole tower** and every integral orbit, including imprimitive summands. No moving modular quotient occurs in the direct system.

## The point character and the common descending path

Choose the vertex given by adjoining to the original lattice the vector $p^{-b}(e_2+e_1)$ in a split integral basis of its Morita factor, with $e_1$ connected and $e_2$ étale. Its translates are obtained by replacing $e_1$ in this vector by $a e_1$, $a\in(\mathbf Z/p^b)^\times$. The action on $a$ is by the connected-to-étale ratio; $s$ multiplies it by $\gamma=1+p$. The level-$b$ stabilizer is the ratio congruent to one modulo $p^b$. Keep the old compact torus marking on these points and its fixed character at every level, as in the tame calculation. The whole point component corresponds to $\psi_W\theta_W^{-1}$ with its wild twists. Indeed the full torus action on the graph is the ratio, and the tame and old factors giving this character at level one are unchanged by passage to the higher wild quotient. In particular for $W=A$,
$$
    (\psi_A\theta_A^{-1})((\beta))=
       \epsilon_A(\beta)^{-1}\beta\,\omega(\bar\beta/\beta)
       =\Phi((\beta))
$$
since $\epsilon_A=\epsilon_B\Omega$. One can realize both models inside the same old and tame extension by prime-to-$p$ idempotents. The isomorphism from $E_1$ to $A$ is over the fixed old field and preserves the integral point lattices. Thus the target $M_b$ really is the same lattice.

At a vertex of depth $b\ge1$ the old Hecke relation has one parent and $p$ children. This is the [direct point trace calculation](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md) before the optional reflection sum. The $p$ lifts of the graph numerator are exactly the children, with no extra old degree, and constants disappear under the nontrivial tame projector. In particular
$$
          \operatorname{Tr}_{b+1/b}P_{W,b+1}
                    =a_p(W)P_{W,b}-P_{W,b-1}.
$$
The returning axis at the first step is killed by the tame projector. As $\alpha+p/\alpha=a_p(W)$ the $y_{W,b}$ are trace compatible.

For each level $b$ the direct graph points in the Serre–Tate coordinate at the quotient by the étale axis have parameters
$$
                         q_{\rm ST}=\zeta_{p^b}^{\,k_b a}
$$
with one unit $k_b$ common to the two target maps. To see this at all depths, pulling back the quotient extension along $p^b$ on its étale part gives the split source, and the lift of an étale generator of order $p^b$ has the connected value prescribed by the graph. This is the Kummer description of the extension, exactly as at the first level. Changing the two framing generators or the sign of the extension multiplies the exponent by a unit. Identifying the axis quotient back with the original CM center by the étale ideal power transports the old markings unchanged on our ray. The change in the Serre–Tate frame affects the **input** of both maps in the same way. The projected primitive uses the old translates on this same source disk, with the $p$-frame transported through the old correspondences. No compatibility of the individual $k_b$ is needed.

## The two derivative measures

Let $G_W$ be the fixed old projected abelian primitive at the CM center with constant term zero. As in the split Serre–Tate calculation the bounded integral transform
$$
          (q_{\rm ST}\,d/dq_{\rm ST})G_W
                    =\int_{\mathbf Z_p}q_{\rm ST}^{\,x}\,d\mu_W(x)
$$
comes from the pullback of the Néron differential. Write $M_W(X)$ for its unit Mellin series on the trivial tame branch, with value $\int_{\mathbf Z_p^\times}\langle x\rangle^v\,d\mu_W$ at $X=\gamma^v-1$. The coefficient ring may be extended to the completed unramified integers $O$. Then
$$
                  M_R\in O[[X]]^\times,\qquad
                  (M_A)=(V)\quad\text{in } O[[X]].                    \tag{3}
$$
The reference assertion follows at $X=\gamma^{-1}-1$ from the tame Gauss formula and the reference primitivity at level one in the split Serre–Tate calculation.

For the second assertion write $J_{W,n+1}$ for the coefficient of the projected primitive in its algebraic horizontal coordinate. Here that coordinate is $c_W\log q_{\rm ST}$ as a germ, with $c_W$ a unit. Thus the full moment of $\mu_W$ at $n$ is $c_W^{n+1}(n+1)!J_{W,n+1}$. For $6\mid n$ the real-structure identity (1) cited at the start gives the algebraic cross-product of these two squares against the physical derivatives $u_{A,n},u_{R,n}$ in the common degree-$360$ chart. Multiplying the common factorial and frame factors into that identity gives
$$
 \left(\int x^n d\mu_A\right)^2(\Omega_{1,p}^{\,n}u_{R,n})^2
    =a_0 a_1^n
       \left(\int x^n d\mu_R\right)^2(\Omega_{1,p}^{\,n}u_{A,n})^2 ,
$$
where $a_0,a_1$ are unramified units after the fixed exclusions and $\Omega_{1,p}$ is the common formal period. As the old algebraic coordinates can also be taken proportional on the same disk, the ratio $c_A/c_R$ is a fixed algebraic number. No claim is made that the individual periods are algebraic.

Approach each $v\in\mathbf Z_p$ by unbounded positive $n$ divisible by $6$, $p-1$ and the prime-to-$p$ order of the residue of $a_1$. On both rows the full moment differs from the unit moment by an element of $p^nO$; the same applies to the physical moments with the displayed period, by the [signed Hermite calculation](../notes/2026-12-13-one-fixed-signed-hermite-sequence-approximates-the-genuine-inverse-heegner-point-quotient-at-arbitrarily-many-primes.md). Hence
$$
             M_A^2 U_R^2=a_0(1+X)^d M_R^2 U_A^2,
                \qquad d=\log\langle a_1\rangle/\log\gamma .
$$
Here the formula can be read pointwise on integral weights. To justify the series unit even when $d$ is initially taken over $O$, in the common horizontal coordinate $a_1$ is algebraic in the fixed old field. Require complete splitting of that field as above, so $d\in\mathbf Z_p$. Equality on the weight disk gives the series identity. The [full angular convolution square](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) makes $U_R$ a unit, and $U_C$ for the coefficient-$25$ row is a unit as well. Since $V=U_A/U_C$, factoriality proves (3).

## From the exact-order shell to the full integral orbit

Let $\chi$ be of order $p^{i-1}$ on the wild group. At depth $i$ take the Fourier sum with inverse character convention on the point orbit. The primitive character $\omega\chi$ has conductor $p^i$, including $i=1$. In the primitive discard the average under the $p$ translations of $q_{\rm ST}$ by $\mu_p$; this does not affect the Fourier sum. For $i>1$ it cancels on the last $p$ lifts by primitivity. At $i=1$ it is constant on the translated arguments. The remaining primitive is the bounded integral of $q_{\rm ST}^x/x$ over the units up to a constant, by differentiation and uniqueness on the disk. Its transform against $(\omega\chi)^{-1}$ equals
$$
            G_{i,\omega\chi}(\zeta_{p^i}^{\,k_i})\,
                           M_W(\chi(\gamma)/\gamma-1),
$$
because $(\omega\chi)(x)/x=\chi(x)/\langle x\rangle$. Any projector normalization is the same on both rows, up to the fixed old units. The parent in the stabilization contributes zero at exact order. The remaining factor $\alpha^{-i}$ is common. At every higher layer the same Fourier sum is obtained by trace compatibility. In particular the ratio is given, on **all** characters of the finite group, by the same operator $M_A(T_b)/M_R(T_b)$ up to a fixed unit from the differential identifications. The Gauss factors and the $k_i$ cancel at their own conductor.

Identify the two local groups with the common torsion-free tame logarithm lattice of the [ratio-field theorem](../notes/2026-12-13-the-anticyclotomic-local-field-whose-entire-tame-logarithm-lattice-is-generated-by-one-top-heegner-orbit.md). The reference $y_{R,b}$ generates that whole free $R_b$-lattice: its projection to level one does so by the old tame calculation, and trace is group-ring projection in compatible reference bases. A coefficient whose augmentation is a unit is a group-ring unit. Fourier inversion and (3) now show that the local orbit of $y_{A,b}$ is exactly $V(T_b)$ times the full lattice, first over $O$ and then by faithful flatness over $\mathbf Z_p$.

This is the local orbit of $z_{B,b}$. Both points belong to $M_b$ and localization there is injective, so their global orbits coincide. Since $V(T_b)$ is rationally invertible they are free orbit generators and the relating unit is unique. Tracing to lower layers gives compatibility of the units, proving (1). Formula (2) follows from the [full index square](../notes/2026-12-13-the-square-of-the-full-global-heegner-orbit-index-equals-the-entire-usual-coefficient-primary-order-in-every-layer.md) and the [purely global criterion](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md). The construction fixes the curve and the old maps simultaneously for varying study primes. It still requires nondivisibility of this particular marked system for infinitely many of them.
