# R3045 — The entire capitulation group is isotropic and the bottom global point detects simultaneous vanishing throughout the tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-entire-capitulation-group-is-isotropic-and-the-bottom-global-point-detects-simultaneous-vanishing-throughout-the-tower.md)。以下保留全部证明正文。

# The entire capitulation group is isotropic and the bottom global point detects simultaneous vanishing throughout the tower

Use the [global divisibility theorem](../notes/2026-12-13-a-purely-global-heegner-divisibility-criterion-and-the-two-localization-factors-in-the-original-selmer-module.md) at the same split study primes. Keep the usual groups $H_b=\Sha_b$ on the full-order coefficient slot of the tame holomorphic point character $\Phi=\Phi_B$ over $K_{b-1}$, $H_\infty=\varinjlim H_b$ and $Z=H_\infty^\vee$. Write $B_b=\ker(H_b\to H_\infty)$, $D=Z[p^\infty]$ and $Z_0=Z/D$. The group $D$ is finite. Use the precomposition convention on duals and the balanced Cassels–Tate pairing on each $H_b$. Put $w_b=s^{p^{b-1}}-1$ as before.

The correction $C_*=\Lambda/J$ in the [integral orbit index](../notes/2026-12-13-exact-separation-of-the-global-heegner-index-and-localization-including-the-entire-finite-capitulation-correction.md) determines the torsion of $Z$ including its cyclic action. At every depth one has
$$
 \begin{gathered}
         D\simeq C_*^\vee,\qquad
         B_b\simeq D/w_bD,\qquad B_b\subset B_b^\perp,\\
         B_b^\perp/B_b\simeq Z_0/w_bZ_0,\qquad
         |H_b|=|C_*[w_b]|^2\,|Z_0/w_bZ_0|.                             \tag{1}
 \end{gathered}
$$
In particular, writing $z_{B,b}$ for the specified integral global Heegner vector and $M_b$ for the full global point lattice, the following are equivalent:

1. $z_{B,1}$ is nonzero modulo $p$ in the rank-one global lattice $M_1$.
2. $R_b z_{B,b}=M_b$ at some depth.
3. $R_b z_{B,b}=M_b$ at every depth.
4. $H_b=0$ at some depth.
5. $H_b=0$ at every depth.
6. $H_\infty=0$.

These conditions imply finiteness of the whole original $p$-primary group by the global criterion. Finiteness alone does not enter the proof of (1).

## Recovering the entire finite error by restriction control

Use the compact module $X'$ of the opposite conditions in the global divisibility theorem and put $Y=(S_\infty^0)^\vee$. That theorem gives
$$
   0\to\Lambda/g\Lambda\to X'\to Y\to0,\qquad
   0\to Z\to Y\to J/g\Lambda\to0.
$$
At level $b$ the opposite discrete Selmer group $S_b^-$ is finite. Indeed the strict subgroup $S_b^0$ is finite: the localization of divisible points of the holomorphic group is surjective with finite kernel by the finite index of $I_b$, and the quotient by those points is $H_b$, finite. The image of $S_b^-$ at the other place has dual $R_b/I_b$ by the finite part of the same theorem.

There is exact control $(S_\infty^-) [w_b]=S_b^-$ by restriction. The full condition imposes nothing, the zero condition is detected by injectivity of local restriction as the residual invariants vanish at both places throughout the tower, and away from $p$ inertia is unchanged. Global inflation-restriction gives the assertion since the global invariants vanish as well. Thus $X'/w_b X'$ is finite. Since $X'$ is free of finite rank over $\mathbf Z_p$, it has zero $w_b$-kernel. The module $J/g\Lambda$ also has zero $w_b$-kernel: it embeds in $\Lambda/g\Lambda$ and $g_b$ is invertible over $R_b[1/p]$.

Taking kernels and cokernels of $w_b$ in the preceding two sequences now gives
$$
    Z[w_b]=Y[w_b]\simeq
             \ker\big(R_b/g_bR_b\longrightarrow X'/w_bX'\big).
$$
The arrow is the dual of the finite-layer opposite localization, with its local quotient written first modulo $g_b$. This follows from the trace-restriction compatibility in the construction of the first sequence. Its kernel is $I_b/g_bR_b$. Since $I_b=g_b(J_b)^\#$ this last group is the dual of $R_b/J_b$ via extraction of the identity coefficient. Consequently
$$
              Z[w_b]\simeq (C_*/w_b C_*)^\vee .                         \tag{2}
$$
All identifications are equivariant with the stated dual action. In particular $Z[w_b]=D[w_b]$ and $Z_0$ has no $w_b$-kernel. Taking $b$ so large that $w_b$ kills both finite groups proves $D\simeq C_*^\vee$.

## Universal norms and the alternating pairing

Restriction $H_b\to H_\infty[w_b]$ is surjective. Indeed the holomorphic discrete Selmer group has exact control by the [infinite-layer theorem](../notes/2026-12-13-the-entire-infinite-layer-usual-sha-at-inverse-weight-has-the-original-excess-corank-and-bounded-capitulation.md). Its point subgroup $P_\infty$ has surjective $w_b$ action, because the point dual $hJ$ embeds in $\Lambda$. The assertion follows on taking $w_b$-kernels of the Kummer sequence at infinity. Thus $H_b/B_b=H_\infty[w_b]$.

Use the same [balanced Cassels–Tate duality](../notes/2026-12-13-the-second-wild-layer-already-detects-every-rational-primary-thickness-in-the-opposite-rank-one-sha-tower.md) on all layers, using one fixed scaled polarization and complex conjugation. Its restriction and corestriction maps are adjoint by the projection formula for the Cassels–Tate pairing, with conjugation commuting with these maps. It identifies $Z$ with the inverse limit of the $H_b$ under corestriction. The image of projection to $H_b$ is $B_b^\perp$, and the induced map
$$
                        Z/w_bZ\ \simeq\ B_b^\perp
$$
is an isomorphism by the preceding surjectivity and duality.

The image of $D$ under this projection is contained in $B_b$. Indeed restrict its projected element back up to $H_a$ for $a>b$. This gives $N_{a/b}=w_a/w_b$ applied to its projection at $a$. The norm operator kills $D$ for sufficiently large $a$ at fixed $b$, because $s$ has finite $p$-power order on $D$ and eventually each summand of a full period occurs with multiplicity divisible by the exponent of $D$. Moreover $D/w_bD$ injects in $Z/w_bZ$ by the absence of a $w_b$-kernel on $Z_0$. This image has order $|C_*[w_b]|$ by (2) and duality. The integral orbit index theorem identifies $B_b^\vee=C_*[w_b]$. Hence the image is **all** of $B_b$. In particular it is isotropic, and taking the quotient by it proves (1), including the induced perfect alternating pairing on the central quotient.

## A test at the tame bottom

If $H_b=0$ at one level, (1) implies $C_*[w_b]=0$ and $Z_0/w_bZ_0=0$. The first forces $C_*=0$ since $w_b$ belongs to the maximal ideal and $C_*$ has finite length. The second forces $Z_0=0$ by Nakayama. Conversely $Z=0$ implies both vanish by (2), and then $H_b=0$ at every level. These arguments use $Z$ finitely generated over $\mathbf Z_p$ as proved in the global divisibility theorem.

That theorem gives $\operatorname{rank}_{\mathbf Z_p} Z=2\lambda(h)$, where $h$ has content zero. Thus $Z=0$ is equivalent to $h$ a unit and $J=\Lambda$. But the global orbit quotient at any level has dual $R_b/h_bJ_b$. Its vanishing is precisely this same pair of conditions, since $\Lambda$ and $R_b$ are local with the same residue field. At $b=1$ it is equivalent to primitivity of the single indicated point. This proves all the equivalences. The result uses the genuine original normalized Heegner system; a different nontorsion family on the same rational line need not have this property. Infinitude of distinct primes satisfying the bottom test has not been proved.
