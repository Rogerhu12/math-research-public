# Full nonlinear polar fillings along the two entire projected Newton steps

For each complete radial correction from [R512](../results/R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md) with $m=3$ or $7$, both exact R484 caps exist on the unit segment $v_b+s z_m$, $0\le s\le1$, at the simultaneously changed physical amplitude $\eta_b+s\eta_m$. This sharpens the [earlier cap continuation intervals](./2026-12-07-e68bc6c3-R487-actual-two-cap-step-allowances.md). The functions inside the caps contain all their physical angular modes. On the bridge the correction is the stated angular projection.

Let $t$ run from each cut towards the bridge and use the southern collar $0\le t\le2.5$ and northern collar $0\le t\le4$. Set $n_j=3j$, $y_j(t)=(z_m)_j(t)$ in real cosine amplitudes. Define the two sums $X=\sum_{j>0}\sup_t n_j^2|y_j|/w^2$ and $R=\sum_{j>0}\sup_t n_j|y_j'|/w^2$. The order of the sum and supremum is part of the estimate.

| $m$ | Cap | $\max(X,R)$ | $\sup|y'_0|/w^2$ | Full shifted R484 trace through $s=1$ |
|---:|---|---:|---:|---:|
| 3 | South | $.000055786$ | $.000000929$ | $.001217$ |
| 3 | North | $.000032925$ | $.000001270$ | $.000167$ |
| 7 | South | $.000341927$ | $.000002773$ | $.001365$ |
| 7 | North | $.000121167$ | $.000001860$ | $.000239$ |

The R484 threshold is $.00296745$. The entries are upper bounds. The estimates of $X,R$ alone are larger than the intended $10^{-5}$ geometric field tolerance. They are used here to guarantee the full cap charts. Equality of the new normal derivatives and the remaining bulk equations are separate requirements.

## Actual projected Hamilton equations

Let $d=.225620999$ in the south and $.143429934$ in the north, interpreted as the frozen binary64 numbers of R512. The true raw conormal differs from $d|D_\theta|$ in $H^{1/2}\to H^{-1/2}$ norm by at most $\delta=.000948545,.000083153$. Write $N=\operatorname{diag}(n_j)$, $Y_j=n_j y_j$, and $p$ for the meridional flux divided by $d$ in the inward-from-cut clock. With the actual positive radial coefficient $D$, mixed coefficient $S$ and tangential coefficient $G$, define $e=y'-p$. The remaining angular flux divided by $d$ is $Y+g$, choosing sine signs so the constant diagonal operator has $g=0$. The weak equations then give for $j>0$
$$ Y'_j=n_j(p_j+e_j),\qquad p'_j=n_j(Y_j+g_j)+q_j .$$
The whole zero-order field potential, true body and two parameter columns enter $q$. At $j=0$ one has $p'_0=q_0$. These identities hold distributionally and then as ordinary equations on the finite material coefficient vector. The true projected $D$ is uniformly positive, so the flux and first derivative have continuous representatives for this smooth fixed forcing.

Let $E=\sum_{j>0}\sup n_j|e_j|/w^2$ and define $G_1$ similarly for $g$, $P$ for $p$, and $M_0=\sup |y'_0|/w^2$. The directed angular multipliers give
$$E\le E_R R+E_X X+E_0 M_0,\quad G_1\le G_R R+G_X X+G_0 M_0,$$
$$ \sup |e_0|/w^2\le d_0 M_0+d_R R+d_X X.$$
Here $d_0$ denotes a matrix error bound and is unrelated to the R484 support center. For example $E_R=\max_{k>0}\sum_{j>0}(j/k)\sup_t |(D^{cc}/d-I)_{jk}|$. The other three principal matrices are the cosine-from-sine and sine-from-cosine projections of $S/d$, and the sine-from-sine projection of $G/d-I$. The $E_0,G_0$ columns use the actual nonconstant weights $n_j$ and the mean rows use $1/n_k$. The observer takes a supremum of each individual matrix entry across *all* closed radial cells before the column sum. Signs of the mixed term can change when the clock is reversed and do not affect these absolute bounds.

Use the same full degree-96 balanced scalar and exact metric as in R497. The real material moments through index 14 use 512 samples in the Möbius angle with the established analytic projection weights and full strip remainder, and second order Taylor balls on each radial interval. Products of the exact trigonometric basis give the four matrices, with mass $1$ at zero and $1/2$ at positive frequency. The true type-fixed tangential correction costs at most $2\,10^{-8}$ in each required moment, as in R512. Both caps remain the original raw graphs. The selected collar lengths were included as exact splits in this new clock. Run 47702460895, job 146249372055, produced all 16 cumulative collars, with 79 and 406 closed cell pieces on the selected southern and northern collars. The observer's radius upper bound on a cell meeting the comparison boundary also encloses the endpoint. The joint meridional primitive uses the original $10^{-18}$ tolerance.

## The weighted Green bounds with the true boundary row

At $t=0$ set $b=\sum_{j>0}n_j|p_j-Y_j|/w(0)^2$, and at $t=L$ set $a=\sum_{j>0}n_j|Y_j(L)|/w(L)^2$. Put $Q=\sum_{j>0}\sup|q_j|/w^2$. The combinations $(Y\pm p)/2$ satisfy the two scalar exponential equations at rate $n_j$. Integrate the minus combination from zero, and the plus combination from $L$, using $(Y+p)(L)/2=Y(L)-(Y-p)(L)/2$. Because $w$ increases outwards from the polar cut and $0<(\log w)'\le1$, the weighted forward convolution costs at most one. The backward one costs $n_j/(n_j-2)\le3$. The reflected forward term appears once more in the backward boundary value. The resulting bounds, summed over the nonconstant modes, are
$$ \max(X,P)\le a+b+\tfrac52(E+G_1+Q),\qquad R\le P+E .$$
Specifically the minus combination costs $b/2+(E+G_1+Q)/2$, and the plus costs $a+b/2+2(E+G_1+Q)$. The same estimates hold for suprema on closed intervals.

Let $h=\sqrt{\sqrt{10}/2}/9$ and $T_m^2=2\sum n_j^2\sqrt{1+n_j^2}$. Then $\|y^\circ(0)\|_{H^{1/2}}\le h w(0)^2 X$, and $\sum n_j|a_j|\le T_m\|a\|_{H^{-1/2}}$. The nonconstant-input part of $b$ consequently has coefficient $b_X=T_m\delta h/d$ on $X$. Its mean-row counterpart has coefficient $b_0=\delta h/d$. All mean-input and true forcing contributions here are charged as data. The [actual complete constant cap row](./2026-12-07-e68bc6c3-R487-constant-port-angular-leakage.md) gives the much smaller $\|Q_{>0}\Lambda1\|$ needed for $b$.

Write $D_b^*$ for the remaining known contribution to $b$, and $M_b^*$ for the known contribution to $\sup|p_0|/w^2$. The latter includes $\sup |q_0|/w^2$ divided by $2u_*$ because $\int_0^t w(s)^2ds/w(t)^2\le1/(2u_*)$. The actual southern $u=\tanh(b_s+T_S-t)$ is $>.9$ up to length 3, and the exact northern $u$ in this orientation is $\ge.75$. Setting $L_*=\max(X,R,P)$ gives
$$ M_0\le [M_b^*+(d_R+d_X+b_0)L_*]/(1-d_0).$$
With $A=E_R+E_X$, $B=G_R+G_X$ and $M=(3.5E_0+2.5G_0)/(1-d_0)$, the feedback and data satisfy
$$
 (1-\beta)L_*\le a+D_b^*+2.5Q+M M_b^*,\qquad
 \beta=b_X+3.5A+2.5B+M(d_R+d_X+b_0).
$$
The two $\beta$ values on the chosen collars are below $.363479,.299637$ for $m=3$ and $.458582,.312787$ for $m=7$. These estimates close the polar inequality with every retained radial degree of freedom.

## Prices for the actual particular forcing

Use the actual full $H^1$ bounds of the [isolated left directions](./2026-12-07-e68bc6c3-R487-signed-source-on-the-two-actual-left-directions.md) for $a$. The angular endpoint Riesz kernels give $a\le w(L)^{-2}\|z\|_{H^1}(2\sum n_j^4\coth(6\omega_j)/\omega_j)^{1/2}$ as in the [tangential estimates](./2026-12-07-e68bc6c3-R487-particular-metric-and-tangential-jets.md). At the inner cut the mean $|y_0(0)|$ is bounded by $1.000007$ times the nodal norm since the radial complement vanishes there. Write $f_c$ for the actual whole cap source. Its physical Wiener norm is $<8.46263\,10^{-13}$ in the south and $<4.8289\,10^{-14}$ in the north. The northern physical metric column in the port costs $u_\eta=.000011165|\delta\eta|$ in $H^{-1/2}$ and the southern one is zero. Thus
$$
 D_b^*={n_m(\|Q_{>0}\Lambda1\|\,|y_0(0)|+\|f_c\|)+T_m u_\eta\over d w(0)^2},\quad
 M_b^*={\|\Lambda1\|\,|y_0(0)|+\|f_c\|+u_\eta\over d w(0)^2}+{q_*\over2u_*}.
$$
If $q_*$ bounds the physical absolute value of the total value-source divided by $d w^2$, take $Q\le m\sqrt2 q_*$, which permits the different modes to attain their radial maxima at different points. For this last coefficient bound use the normalized physical $L^2$ norm of each nonconstant cosine.

For completeness the checker uses $W_*=.631575$, $F_*=1.885\,10^{-9}$, $J=W_*^{-3/2}$, and the local intrinsic curvature bound $K_*$. The value-source before division by $d$ is bounded by
$$ J F_*+b_\eta|\delta\eta|+2J|\delta\kappa|+J(2K_*+3F_*/W_*)\|z\|_\infty.$$
The frozen KW factor is below $2$ and $\sqrt W/(2v)^2\le W^{-3/2}$. On the actual southern collar $b_\eta=0$. On the northern collar $\gamma/\delta\eta=\int c_1$ is constant and $<1.234$ in magnitude. Use $b_\eta=1.234J[2(15.677+4.425K_*)+70F_*]$. Indeed for a constant log scale $\dot F/\gamma=-4F-2(B_{ss}+B_{\theta\theta}+2Kv)$, $\dot C/\gamma=-2(C+1)$ and $\dot W/\gamma=2(2v-W)$. The R501 normalized area derivative adds $F(2\gamma-3\dot W/(2W)-\chi\dot C/C)$. The combined $F$ coefficient is bounded by 70 from $2v<4.425$, $W>W_*$, and $|C|>.1005324W_*^{3/2}>.05$. The potential shown above includes its off-shell $3F$ term. The product-space bounds give $|\delta\eta|\le N_m/16$, $|\delta\kappa|\le N_m$. The actual full scalar suprema were proved in R512. These costs yield the first two numerical columns in the table.

At each polar endpoint $n(n-u)\le n^2$, so the additional full R484 input costs at most $(1.01)^m X/(2.09(\rho/w))$, multiplied at the north by the already paid factor $1.000000003$ for the amplitude change. Add the complete old normalized inputs $<.001189087,.000140445$ (old high frequencies included). The same mean bracket and continuation proof as for the damped segments therefore works throughout $[0,1]$. No regularity of an arbitrary $H^1$ forcing is used.

[New polar matrix observer](./2026-12-07-e68bc6c3-R487-polar-first-order-green-multipliers.mjs) · [Actual full-field output and run identity](./2026-12-07-e68bc6c3-R487-polar-first-order-green-multipliers-receipt.json) · [Directed feedback calculation](./2026-12-07-e68bc6c3-R487-polar-first-order-green-feedback.mjs) · [Directed particular costs](./2026-12-07-e68bc6c3-R487-particular-polar-green-costs.mjs) · [Complete resulting bounds](./2026-12-07-e68bc6c3-R487-particular-polar-green-costs-receipt.json)
