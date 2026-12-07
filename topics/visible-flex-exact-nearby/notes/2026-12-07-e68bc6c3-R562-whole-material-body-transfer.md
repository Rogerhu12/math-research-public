# Whole-angular annular Jacobi transfer at the two projected locks

On the common material cylinder compare the symmetric Gauss body at the R497 anchor to the same body at each of the distinct nonlinear physical locks R556 and R562. The bilinear norm on the full material $H^1(d\tau\,d\theta/(2\pi))$, with unrestricted angle and free traces, changes by less than $.000068896$ at the four-mode lock and $.000276597$ at the eight-mode lock. This estimate also applies after any common angular compression. It covers the raw symmetric body and the type-fixed symmetric body with the same admissible fixed $0\le\chi\le1$ at both endpoints. The two genuine cap graphs, parameter columns, rotation and possible auxiliary first-order terms require their separate estimates. [True four-mode solution](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) · [True eight-mode solution](../results/R562-eight-nonlinear-material-modes-on-the-complete-meridian-and-both-true-caps.md) · [Shooting coordinates and the fixed auxiliary profile](2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md)

| Actual solution | Radial coefficient difference | Mixed coefficient difference | Angular coefficient difference | Potential difference, supremum | Potential threshold | Integrated excess above threshold |
|---|---:|---:|---:|---:|---:|---:|
| R556 | $.000003964$ | $.000001997$ | $.000015651$ | $.000167576$ | $.000024$ | $.0000448960$ |
| R562 | $.000017359$ | $.000015481$ | $.000067520$ | $.000562981$ | $.000109$ | $.0001675964$ |

The potential is $V=J(2k+3w^2 F/W)$, $J=W^{-3/2}$, and the radial, mixed and raw angular coefficients, up to their pairing signs, are $CJ$, $MJ$ and $XJ$. Here $F=XC-M^2-KW$, $k=w^2K$. In the type-fixed part the angular coefficient is $J[(1-\chi)X+\chi (M^2+KW)/C]$. That identity allows a sharper estimate on each material interval.

## Field and metric changes

The 96 middle groups and the 240 subintervals of each outer collar use the six physical jet estimates of R539, multiplied by the already validated nonlinear tube factors $2.24$ and $2$. At the two locks, respectively use $|\delta\eta|<(2.135727\,10^{-9})/16,(3.465329\,10^{-9})/16$. The negative-quintic correction adds absolute jet bounds $2.85\,10^{-12},2.048\,10^{-11},2.437\,10^{-12},1.006\,10^{-9},1.006\,10^{-9},1.006\,10^{-9}$. The remaining field increment is the actual shell shape times $A_m$. At the first lock its amplitude is bounded by $3.25\,10^{-6}$ and its derivative scale is $7/2048$. At the second these are $3.30\,10^{-6}$ and $1/2048$. Both have $|A_m|<2.32$, $|A_m'|<.789$, $|A_m''|<3.132$. Use $w_b>1.58$, $|u_b|<.4$ on either support. The included shell time covers are $[6.212,6.231]$, $[6.23048,6.23300]$. The full support is inside a single middle group, which is split for the potential integral. The exterior and middle groups overlap by a positive time interval, so summing all their upper costs is valid. [Six-jet bounds and metric controls](2026-12-07-e68bc6c3-R562-two-projected-locks-on-one-clock.md) · [Middle coefficients](2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json) · [Polar coefficients](2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json)

Write $\gamma=\log(w/w_b)$, and take absolute upper bounds $g,s,b$ for $|\gamma|,|\gamma'|/w_b,|\gamma''|/w_b^2$. The amplitude contributions are $1.235|\delta\eta|$, $14|\delta\eta|$, $2499.092|\delta\eta|$; add the actual compact shell only on its support. For example the change in $X$ is bounded by
$$
 (e^{2g}-1)(1+|X_b|)+e^{2g}\bigl(|\delta H_{ss}|+s(|P_b|+|\delta v_\tau|/w_b)\bigr),
 \qquad P_b=(v_b)_\tau/w_b .
$$
The $C$ entry uses the angular Hessian and the same slope. The mixed entry uses the mixed Hessian and the angular slope. The identity for $W=2v-P^2-A^2$ is applied after the conformal scaling of both slopes. For $K$ the change is bounded by $(e^{2g}-1)|K_b|+e^{2g}b$; for $k$ the change costs $w_b^2b$. Throughout $W_b<4.426$ by the real bound on $v_b$. The exterior intervals use $W_b>3.46$, $|P_b|<.794$, $|A_b|<.015$, $|C_b|<3.860$, $|X_b|<4.274$, $|M_b|<.071$, $|X_b/C_b|<1.107$, $|M_b/C_b|<.0182$. The middle groups use the measured ratios $|X_bJ_b|/\inf(-C_bJ_b)$ and $|M_bJ_b|/\inf(-C_bJ_b)$. The true middle coefficient enclosures include the numerical anchor since all shell, quintic and intermediate field changes in their kernel are symmetric enclosures containing zero. [Outer-region coefficient proof](2026-12-07-e68bc6c3-R539-outer-polar-strong-recovery.md)

## Angular and potential forms

Set $T=(M^2+KW)/C$. An exact subtraction gives
$$
 T-T_b=\frac{2M_b\Delta M+(\Delta M)^2+\Delta(KW)-T_b\Delta C}{C}.
$$
Use $T_b=X_b-F_b/C_b$, $|F_b|<1.885\,10^{-9}$. The middle estimates bound $J_b$, $|C_bJ_b|$, $|X_bJ_b|$, $|M_bJ_b|$ separately on each group. Set $r=(1-|\Delta W|/\inf W_b)^{-3/2}$. Then $J\le rJ_b$ and $|J-J_b|\le(r-1)J_b$. In the zero-order term bound $J|F|$ using the same local coefficients:
$$
 J|F|\le r\{J_b|F_b|+|C_bJ_b|\,|\Delta X|+|X_bJ_b|\,|\Delta C|
 +2|M_bJ_b|\,|\Delta M|+J_b(|\Delta X\Delta C|+|\Delta M|^2+|\Delta(KW)|)\}.
$$
This gives the two complete interval tables summarized above. A switch from the raw body at one endpoint to the type-fixed body at the other can instead be paid by comparing like bodies and adding the anchor price $\sup J_b|F_b/C_b|<10^{-8}$, choosing the like comparison on the side of the nonlinear solution.

Finally let $g_0$ denote the maximum over all intervals of the radial or angular gradient-coefficient bound plus the mixed bound, using their full-cylinder maxima. Let $d(t)$ bound the pointwise change of potential. For any real or complex field, the gradient part of the difference on its diagonal is bounded by $g_0\|\nabla u\|_2^2$. Split $d$ at the displayed threshold $\lambda$. The material evaluation estimate is $\sup_t\|u(t)\|_{L^2_\theta}^2\le\coth(T_{\rm ann})\|u\|_{H^1}^2$ with $\coth(T_{\rm ann})<1.000000001$. Thus the full form norm is at most
$$
 \max(g_0,\lambda)+1.000000001\int(d(t)-\lambda)_+\,dt .
$$
The symmetric forms are bounded self-adjoint forms in the real or complex $H^1$ inner product, so this diagonal estimate gives the two-sided operator norm. The calculation uses 160-bit directed arithmetic and the complete angular coefficient bounds. [Source](2026-12-07-e68bc6c3-R562-whole-material-body-transfer.mjs) · [Short receipt](2026-12-07-e68bc6c3-R562-whole-material-body-transfer-receipt.json)


## The two physical columns and the actual 16-mode bordered forms

On angular indices $0,\ldots,15$, with **all meridians** and both genuine cap primitives, the operator from the R512 center to the true four-mode lock changes by less than $.000082465$. At the true eight-mode lock the change is less than $.000309455$. The directed receipt gives $.00008246444107896758$ and $.00030945410423881405$, respectively. The column variables are $(16\,\delta\eta,\delta\kappa)$. The shooting equations, both gauges and the fixed auxiliary profile are those of the sign correction above. The statement compares operators at the two distinct solutions separately to the R512 center. A lower bound for the sixteen-mode singular gap at that center is a separate question.

For the amplitude column let $g' = c_1$, $\partial_\eta\log w=g$. Compare the raw physical derivative at the solution to the physical type-fixed derivative at the anchor. The differentiated-test coefficient up to sign is $c_1 W^{-1/2}$ and the value-test coefficient is $c_1 D_g+gG_g$, with
$$
 D_g=-J[pC-aM+\chi Fp/C],\quad
 G_g=-2w^2J(X+C+2Kv)+w^2FJ(1-6v/W+2\chi(C+1)/C).
$$
Set $\chi=0$ for the new raw equation. On each of the same complete six-jet intervals we charge $|\Delta W^{-1/2}|\le J_{\rm upper}|\Delta W|/2$. In $D_g$, separate $\Delta(CJ),\Delta(MJ)$, pair them with the base slopes, and pair the new coefficient bounds with the slope changes. Include the original $F_b/C_b$ term. In the first part of $G_g$ use the already priced raw differences $\Delta(XJ),\Delta(CJ)$, and telescope $KJv$ using the true $|\Delta K|$, $|\Delta J|$, and $|\Delta v|$. The remaining terms use the local full $|FJ|$ enclosure above. In particular no unmeasured third derivative occurs. The true amplitude slope vanishes off $\tau\in(4.6473,6.757)$ and $g=0$ to its left, as follows from the actual bridge cutoffs $1/64,17/8$ and the recorded southern join. Elsewhere $|c_1|\le13.261w_b$, $|g|<1.235$. The source integrates both squared coefficient bounds against material time. Cauchy–Schwarz on $(\phi_\tau,\phi)$ gives the annular column differences before adding the genuine boundary terms.

At the north use the homothety $2g_N D(P)(P-DP[v])$ and the corresponding base expression. The two principal $|D_\theta|v^\circ$ terms cancel identically. In the R484 chart $|t_0|=|\langle v\rangle/d_0^2|\le2.213/2.09^2$ and $t_0\ge1/2$ by its exact mean identity. The direction $v$ itself has normalized nonconstant input $U=T$ with $\|T\|<.00297$. From the mean and nonconstant rows of R484, respectively,
$$
 \begin{aligned}
 |\langle P-DP[v]\rangle|&\le
 [w^2+w\rho|d_0|(1.004-.5+.0141\|T\|+.001|t_0|)]/.9997,\\
 \|(P-DP[v])^\circ\|&\le (w\rho |d_0|/3)(.00014+.0431\|T\|+.00027|t_0|).
 \end{aligned}
$$
The factor $1.004$ bounds $1+a_0+\langle AD\rangle$, whose lower bound exceeds $.996$. Both ends of the comparison have $w<.009734,\rho<.00619,|d_0|<2.12$, and normal multiplier $<.145$. The northern primitive also has the metric integrand $gJ[-2(C+1)-3C(2v-W)/W]$ across the true slope gap, bounded by $50|g|$ there. Its length is below $8.3\,10^{-9}w^2$ by the complete projected-gap estimate. The original northern cut uses its R512 raw normalization. The southern metric column vanishes. The jointly estimated northern difference divided by $16$ is below $.000007131$. An additional $5\,10^{-8}$ covers the R501 reparametrization allowance $6.847\,10^{-7}/16$ at the comparison anchor. [Original northern column and R484 differential](2026-12-07-e68bc6c3-R536-recentered-radial-inverses.md) · [Complete primitive and actual cap derivative differences](2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.md)

The unchanged external profile uses the historical positive-quintic smooth field and $\ell_b/\ell_x=(C_x/C_b)^\chi$. It has no dependence on the new field variable. Its base magnitude is at most $2w_b^2 J_b<12$ from $2v_b\ge W_b$. Since $0\le\chi\le1$ and the ratio stays positive, $|(\ell_b/\ell_x)-1|\le |\Delta C|/|C_b|$. Outside the shell $|\Delta C|<1.006\,10^{-9}$; inside, include the actual shell derivative and angular Hessian of its finite cosine factor in $|\Delta C|$ at the smooth reference. Sum squared over the full cylinder. The resulting column differences are $<1.286\,10^{-7},1.078\,10^{-7}$. The two gauge rows agree. Combining the scalar field block, amplitude column and frozen column differences in quadrature gives the stated full bordered estimates. The root and angular return equations are not rows of this operator. [Physical-column calculation](2026-12-07-e68bc6c3-R562-complete-border-transfer.mjs) · [Short directed receipt](2026-12-07-e68bc6c3-R562-complete-border-transfer-receipt.json)
