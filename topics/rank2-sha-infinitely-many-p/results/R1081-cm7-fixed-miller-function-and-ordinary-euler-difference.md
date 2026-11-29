# R1081续：The actual Euler difference on one fixed pair of units

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是以下完整恒等式及其所明示的后果。** 固定曲线输入见[CM−7原曲线、角色与旧上同调](../notes/2026-11-29-cm7-real-characters-and-old-cohomology-line.md)。坏通常 Sha 到原完整双杯积消失的包含仍未证明，主目标未完成。

本文接续[原单轴公式 Q](R1081-cm7-single-ordinary-axis-and-complete-boundary-elimination.md)。

Continue with (Q). The reusable second-slot function is defined over the first research $\beta$-division field, independently of the auxiliary $\lambda,\eta$:
$$
 h_\beta(W)=\prod_{b/\{\pm1\}} (x(W)-x(4bB_p))^{m_b},
 \qquad H(Z)=h_\beta(T_0+4Z).
$$
Its normalization is $h_\beta(O)=1$, from the zero total exponent; in general $H(O)=h_\beta(T_0)$. The function $H$ is even since $T_0$ has order two and $h_\beta$ is even. Transport $B_p\mapsto uB_p$ multiplies the unit tensor $H$ by $u^2$ modulo $p$, by the full reindexing of $b$. The rational two-torsion $T_0$ is fixed over $K$. Thus the multiplication angle of the second function is $e_B^2$, with no $\theta$ or $\pi$ angle on its coefficients. It still varies with the point $J$ on the $\pi$ tower. The first function $U$ has the actual character $\theta$, and the additive $a^{-1}$ interpolation carries one $\pi$ weight. The total multiplication-frame angle is $\theta d_B e_B^2$, so the old double Kummer cup has coefficient $\chi^2/(\theta d_Be_B^2)=d_B\theta$.

Let $Z'=T_0+4J$. On the elliptic curve apply Weil reciprocity to $h_\beta(P)$ and $\Psi_\alpha(Z'-P)$. Their divisors are disjoint: any intersection would identify the nonzero two-torsion component with points of $p$-power and $\lambda$-power order. The second divisor is $\sum_{D\in B[\lambda]}[Z'-D]-q[Z']$. This gives the exact normalization-independent equality of units
$$
 \sum_bm_b\Psi_\alpha(Z'-4bB_p)=
 ([\alpha]_*h_\beta)(\alpha Z')-q h_\beta(Z').
$$
Because $\alpha\equiv1\bmod\beta$, the pushforward $[\alpha]_*h_\beta$ has the same divisor as $h_\beta$. Their quotient is a field constant $c_\alpha$ in additive notation and is not presumed to be one. Since $\alpha T_0=T_0$, the second-slot sum in (Q) is
$$H(\alpha J)-qH(J)+c_\alpha.$$
The entire constant contribution is zero **for every** $i,j$: by the transfer projection formula its first argument is the sum of the first units over all geometric $J$ and all $a$, computed as actual closed-point norms down to $M$. For each $a$, $J\mapsto\beta(\eta^iJ+aA)$ permutes $B[\pi^{s_0j+1}]$. Thus the full norm is independent of $a$ and $\sum_a r_a=0$. This also explains cancellation if written before reducing modulo $p$.

Modulo $p$ we have $q=1$. The actual ray extension $M(J)/M$ admits the automorphism multiplying $J$ by $\alpha$ (fixing the first-level frame because $\alpha\equiv1\bmod\pi$). Indeed the CM image on the higher $\pi$ tower over the frame contains all principal units, by CRT on principal generators which are $1$ at all the other fixed labels. All constants, the point $A$ and the function $H$ are fixed by this automorphism. The transfer is invariant. Therefore define for a scalar $x\in\mathcal O_\pi^\times$, read modulo the finite order of $J$,
$$
 \mathcal V_s(x)=\sum_{J\in B[\pi^{s+1}]/G_M}\sum_{a\ne0}r_a
 \operatorname{Cor}_{M(J)/M}
 \{U(\beta(xJ+aA)),H(J)\}.
$$
The exact form of (Q) is now
$$
 \sum_{t\ne0}\ell(t)K(t)=
 -{c_\kappa\over16}\sum_{i=0}^{m-1}\sum_{j=0}^{p-1}\ell(n_j)
 \big(\mathcal V_{s_0 j}(\alpha^{-1}\eta^i)-\mathcal V_{s_0 j}(\eta^i)\big).
 \tag{R}
$$
Here $\alpha^{-1}$ is the actual local inverse on the research $\pi$-primary points; no global inverse isogeny or division by $p$ occurs. After the $b$-sum both functions $U,H$ in (R) are independent of $\lambda,\eta$. Only the outer slopes, cutoffs, and the explicitly displayed ordinary-unit action depend on the auxiliary choice. The elementary consequence of increasing $v_\pi(\alpha-1)$ is the vanishing of the differences at those $J$ whose order divides $\alpha-1$. The proof gives no bound placing every $J$ in those layers.

For clarity put $T_\delta U(P)=U([\delta]P)$ for another genuine helper prime $\delta$ as at the end of (Q), with $\delta_\pi$ its nonzero residue at the first $\pi$ level. Reindexing $a'=\delta_\pi a$ gives
$$
 \mathcal V_s^{T_\delta U}(x)=\delta_\pi \mathcal V_s^U(\delta x).
$$
For any fixed finite list of helpers and powers the same $s_0$ can be chosen at the outset. Equation (R) is invariant under applying those helpers to $x$ in the first slot; equivalently the whole functional on their finite first-slot pullbacks has the actual residual eigenvalue $\delta_\pi$, rather than an untwisted trivial angle. This statement is proved for the geometrically supplied units. Extending this functional through a global $I^3$-divisor of the true native Euler source would require extra work: the finite level cutoff needed to kill every helper divisor depends on the list, while the reciprocal second-slot data remain at the same varying $J$. The old bad criterion by itself kills the first three native scalar coefficients; it does not automatically kill (R).
