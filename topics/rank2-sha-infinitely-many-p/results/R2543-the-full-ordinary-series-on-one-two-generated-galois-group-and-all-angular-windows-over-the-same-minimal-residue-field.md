# R2543 — The full ordinary series on one two-generated Galois group and all angular windows over the same minimal residue field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-full-ordinary-series-on-one-two-generated-galois-group-and-all-angular-windows-over-the-same-minimal-residue-field.md)。以下保留全部证明正文。

# The full ordinary series on one two-generated Galois group and all angular windows over the same minimal residue field

Keep the fixed field $L_*$, $G_*=\overline{\langle g_1,g_2\rangle}$, the fixed inert external prime $q$, its residue field $k_0$, $m=(-q)^f$, and the two canonical division sections of [the simultaneous fixed-field calculation](../notes/2026-12-12-one-two-generated-fixed-field-with-zero-whole-weil-chatelet-primary-and-prime-supported-division-differences-of-the-original-points.md). In particular $g_2=h^{-1}g_1h$, with the paired tame weight-zero local readers in $h$, and $q^{2f}=\#k_0$. At every sufficiently large strong ordinary study prime $r=\alpha\rho$ the following assertions concern the original sections $C=s_{225}$ and $V=s_{5625}/s_{5625}(0)$ at their original marked ordinary place.

Let $\Lambda=\mathbf Z_r[[T]]$ in the tame exponent-one component and use the genuine $\Lambda$-adic coefficient module and point classes
$$
 \mathcal T=T_\alpha E_1\otimes [\bar\vartheta]^{-1}(1+T)^{-\ell(\vartheta)},
 \qquad z_C,z_V\in H^1(F,\mathcal T),\qquad
 \ell(a)=\frac{\log(a^{r-1})}{\log(1+r)}.
$$
Here $\vartheta=\Psi_\alpha/\Psi_\rho$ and $[\bar\vartheta]$ is the Teichmüller character, with all old markings from [the global point tower](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md). Then
$$
 \begin{split}
 H^1(G_*,\mathcal T)&=\Lambda\operatorname{res}_{G_*} z_V,\\
 \operatorname{res}_{G_*}z_C&=
       \frac{I_C(X)}{I_V(X)}\operatorname{res}_{G_*}z_V,\qquad
             1+X=\frac{1+T}{(1+r)^{1/(r-1)}} .                         \tag{1}
 \end{split}
$$
The first line is free of rank one. Both equations are integral in the point-tower marking, with the common scalar extension for the physical comparison when used. In the true center coordinate $X$, every finite angular window modulo $(r^N,X^k)$ is read from actual point divisions over the same extension of $k_0$ of degree $\operatorname{ord}_{r^N}(m)$, **independently of the width $k$**. That degree is minimal even for the reference constant. The absolute places and $G_*$ are independent of $r,N,k$.

## A constant action and a genuine generator in all weights

The entire orbit compositum is in $L_*$, so $\vartheta=1$ on $G_*$. In particular both generators act on $\mathcal T$ by the single scalar $m$ for all $T$. Evaluation of continuous cocycles by $z\mapsto z(g_2)-z(g_1)$ induces an injection into $\mathcal T$, a free rank-one $\Lambda$-module in a Tate basis. Indeed coboundaries cancel; subtracting a coboundary to kill a common value uses the unit $m-1$, after which a cocycle vanishes on both generators. Its continuity kills it on their closed generated group. The argument also applies in every quotient $\mathcal T/(r^N,X^k)$.

On $H=G_{F^{\mathrm{ab}}}$ the full coefficient is trivial, so $z_S|_H$ is an additive homomorphism into the pro-$r$ additive group $\mathcal T$. The two-generator evaluation is $(m-1)z_S(h)$, also before truncating the weight. In the adelic product defining $h$ only the two local factors at $r$ contribute. The conjugate factor gives zero by the integral opposite-place calculation on the full original Iwasawa class. At the marked factor, the exact local ratio of the two classes over $\Lambda$ is $I_C(X)/I_V(X)$, as in (6) of the global point tower. The weight-zero tame product stays in the local commutator and the coefficient is trivial on this subgroup, so the identity holds for the actual evaluations. Its evaluation on $z_V$ is a unit: the residue at $(r,X)$ is the primitive reference of the local construction, and $(r,X)$ is the maximal ideal of $\Lambda$. Consequently the image of the injection contains a generator. This proves (1) for the whole measure rather than a prescribed finite-order character.

There is also one actual point in the pure tame orbit field $F_{r,1}$ whose $\alpha$-component generates the point quotients of $E_1(L_*)$ at every depth. In the reference constant reading at precision $r$, the inverse principal labels $a_\delta^{-1}$ are one modulo $r$. Thus the sum on the conductor-$r^2$ orbit reduces to the norm of the stabilized point $Y_{V,2}$. Its norm is $Y_{V,1}$ by the true stabilization and tame projection. Replace all its completed coefficients modulo $\alpha$ by integral representatives on the actual old maps in $E_1(F_{r,1})$. The resulting point gives the primitive first digit in the canonical division difference and hence is primitive at every depth. Conjugation gives the companion $\rho$-component generator. The degree $[F_{r,1}:F]=r-1$ is prime to the study prime, by surjectivity of tame inertia on the full primitive label. The generating assertion is over $L_*$, and it makes no descent assertion for the tame character over $F$.

## Every angular coefficient to the specified precision

Set $R_{N,k}=(\mathbf Z/r^N)[X]/(X^k)$. For $k=1$ take $a\ge N-1$. For $k\ge2$ one may take
$$
                   a=N+\lfloor\log_r(k-1)\rfloor .                     \tag{2}
$$
In this ring $(1+T)^{r^a}=1$. Indeed the constant multiplier $(1+r)^{r^a/(r-1)}$ is one modulo $r^N$. For $1\le j<k$ the valuation of $\binom{r^a}j$ is $a-v_r(j)$, since all coefficients of $(1+X)^{r^a-1}$ are units modulo $r$. Formula (2) ensures $j<r^a$ and that the displayed valuation is at least $N$. This proves the claimed factorization of the specialization through the finite wild group of order $r^a$.

Take the true tame-projected stabilized point $Y_{S,a+1}$ and the wild labels $\delta$, with principal representative $a_\delta$ modulo $r^{a+1}$. For each translate let $d_N$ be its $\alpha^N$-division difference for the two canonical sections, reduced at the first fixed place. Compute the vector in $E_1[\alpha^N]\otimes_{\mathbf Z/r^N}R_{N,k}$ given by
$$
       Z_{S,N,k}=\sum_\delta
         a_\delta^{-1}(1+X)^{-\ell(a_\delta)}
                               d_N(\delta Y_{S,a+1}).                   \tag{3}
$$
The weight in (3) is well-defined in this quotient by (2), including the principal multiplier in the constant part. The finite Shapiro formula on $h$, which fixes all orbit and torsion data, uses the inverse group action of $\delta$ with no division by the wild group order. This gives exactly (3). Thus $Z_{V,N,k}$ generates the free rank-one $R_{N,k}$-module and $Z_{C,N,k}/Z_{V,N,k}$ in that module is the reduction of $I_C(X)/I_V(X)$. For $k=1$, the choice $a=0$ when $N=1$ simply gives the tame-level point already discussed.

Every undivided CM point at every depth reduces in $X(k_0)$, its fixed finite supersingular fiber for these orbits. The $\alpha^N$-divisions of its elliptic image lie over $k_0$ in degree $\operatorname{ord}_{r^N}(m)$ by the [supersingular canonical-division proof](../notes/2026-12-12-one-fixed-supersingular-fiber-two-canonical-division-sections-and-the-optimal-residue-degree-for-every-ordinary-tangent.md). This proof applies unchanged no matter how high $a$ in (2) must be. The constant reference in (3) has exact order $r^N$, so its residue degree is already exactly this order of $m$. For fixed $N$, passage to arbitrary $k$ reads the entire reduced series coefficient by coefficient in the same finite residue field. It still requires the two fixed absolute places and successively higher conductor operands. Establishing infinitely many $r$ for which its linear coefficient is nonzero in characteristic zero remains open.
