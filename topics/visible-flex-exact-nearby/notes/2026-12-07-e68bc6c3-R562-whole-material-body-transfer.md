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
