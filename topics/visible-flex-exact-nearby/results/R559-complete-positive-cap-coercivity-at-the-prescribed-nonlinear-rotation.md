# Complete positive-cap coercivity at the prescribed rotation of the nonlinear four-mode solution

Fix the actual [R556 projected nonlinear solution](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) with $\rho=\alpha_{1693}$ and $|x|<3.25\cdot10^{-6}$. Its two entire **natural self-adjoint positive-cap forms**, with the genuine nonlinear polar caps at its actual traces and physical radii, have the R495 positive radial supersolutions. In the original material boundary measure, their Dirichlet-to-Neumann forms at the two **actual moving turns** satisfy
$$
    \Lambda_S\succeq-1.718929900\,I,\qquad
    \Lambda_N\succeq-1.398126854\,I.
$$
The transformed far-cap energy is nonnegative, with coercivity on the zero-turn energy space. The tests, extensions and boundary data for these form inequalities have all angular orders. The base scalar solves its four projected equations through physical frequency nine. Its higher nonlinear scalar equations are still open. The final section converts both complete natural forms to their actual raw slope-matching graphs. The stored multiplier is allowed to be nonzero; the form compared here is the Gauss principal/self-adjoint form with the auxiliary profile frozen.

## Meridional data and a bound for the comparison slope near each polar cut

The actual additional scalar has $\|(z,16\delta\eta,\delta\kappa)\|<2.135727\cdot10^{-9}$. For all 96 middle meridional groups its six measured jets are bounded by $2.24$ times the original R539 first-direction table. The two positive collars and their cuts use $2$ times the individual R539 prices. The first three quantities are $|z|,|z_\tau|/w,|z_\theta|/w$, and the others are the three unit-frame Hessian entries. The collar estimates solve separately for the mean meridional derivative and for both nonconstant Dirichlet and reflected Green components. At the old cuts the genuine R484 polar graph retains all output harmonics. On each positive annular piece the upper shell $xd_1$ is identically zero, including neighborhoods of both shifted turns. Relative to the original R497 field $v_b,w_b$, the new data on these two pieces are $v_b+q_3+z,w_b e^{g\,\delta\eta}$. The meridional clock is the original fixed physical clock. [Original component and mean polar estimates](../notes/2026-12-07-e68bc6c3-R539-outer-polar-strong-recovery.md) · [Regularity of the total field](../notes/2026-12-07-e68bc6c3-R556-total-field-meridional-regularity.md)

Use the piecewise affine R495 logarithmic slope $\zeta$, increasing from each small polar cut toward its turn. In its verified recurrence every selected slope is nonnegative, including on its subcells. The sample at original cell $i$ is an upper bound after that whole cell. Thus it bounds the slope on its entire preceding segment. The original 7232-node clock gives the following convenient outward-time bounds.

| Side | Distance from the small cut at most | Upper bound on $\zeta$ | Saved R495 panel |
|---|---:|---:|---:|
| South | $2.1504$ | $.028177$ | $64$ |
| South | $3.9149$ | $.465527$ | $128$ |
| North | $1.3999$ | $.006179$ | $7168$ |
| North | $3.0166$ | $.025067$ | $7104$ |
| North | $4.0833$ | $.123323$ | $7040$ |
| North | $4.8666$ | $.475080$ | $6976$ |

The two remaining portions use $\zeta<1.275516,3.042810$. The south sample is taken at node $i+1$, and the north sample at node $i$. The six checks use the full clock with JSON SHA256 $86\mathrm{e3bde}\ldots\mathrm{b8b8}$ and the successful R497 supersolution receipt; the checker accepts the hash-verified physical cache to reproduce them. The old southern terminal node is beyond $4.67252$ and the northern one below $6.23019$. They contain both entire new positive branches because the new root half-widths are below $10^{-10}$ and $10^{-9}$. [Old comparison, terminal extent and monotone samples](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) · [Directed transfer and clock check](../notes/2026-12-07-e68bc6c3-R556-complete-positive-cap-transfer.mjs) · [Transfer receipt](../notes/2026-12-07-e68bc6c3-R556-complete-positive-cap-transfer-receipt.json)

Throughout, unadorned variables refer to $v_b,w_b$. Use $X=B_{ss},C=B_{\theta\theta},M=B_{s\theta}$, $b=-C$, $p=(v_b)_\tau$, $W=2v_b-|dv_b|_g^2$ and $u=(\log w)'$. In a fixed outward orientation $\sigma=\pm1$ let $e=w^2+|p|\zeta$. Relative to the original right side at potential $2K$, the separate R495 angular upper bounds on its two Riccati coefficients allow an additional
$$
 .005\,e/(Wb).
$$
This is the signed budget in [R542](R542-complete-positive-cap-coercivity-at-both-physical-double-locks.md), before paying any changes in the scalar or the meridional metric. We compare directly to this original reference, paying $q_3,z,\delta\eta$ together.

## Transfer of the whole Riccati inequality

Let $dW,dX,dM,dC,dK$ denote absolute change bounds. In a cell sum the old $q_3$ component bounds with the R556 $z$ jets, denoting the resulting six bounds by $h,h_p,h_a,h_{ss},h_{s\theta},h_{\theta\theta}$. Use $|g|\le1.235$, $|g'|\le13.261$ and $|g''|/w^2\le2499.092$ on the active middle windows. The derivatives vanish on the polar collars, where $g=0$ on the south. Put $d_s=2.00001|g\,\delta\eta|$ and $d_u=|g'\delta\eta|$. Examples of the exact frame-expansion majorants are
$$
 \begin{aligned}
 dW&\le 2h+(1+d_s)(2\cdot1.512h_p+2\cdot.513h_a+h_p^2+h_a^2)+2.55d_s,\\
 dC&\le d_s(1+|C|)+(1+d_s)\{h_{\theta\theta}+d_u(1.512+h_p)/w\},\\
 dM&\le d_s|M|+(1+d_s)\{h_{s\theta}+d_u(.513+h_a)/w\},\\
 dK&\le d_s|K|+(1+d_s)|g''\delta\eta|/w^2.
 \end{aligned}
$$
For $dX$ use the $dC$ formula with $X,h_{ss}$. These follow from $\widetilde w=w e^{g\delta\eta}$ and the exact orthonormal Hessian formula of R549. Hence
$$
 F_+=1.885\cdot10^{-9}+|C|dX+|X|dC+2|M|dM+dX\,dC+dM^2+
 |K|dW+dK(W^*+dW)
$$
bounds $|\widetilde F|$ and its sum of determinant-change terms. Here $W^*=4.4243$. Use $W_*=.6444,b_*=.5507$ south and $W_*=1.1246,b_*=.4724$ north, from the original complete cap enclosures.

Let $R=\zeta/w^2$, $d_p=w h_p R$, $Q=(1-dC/b_*)^{-1}$ and $V_d=2dK+3F_+/(W_*-dW)$. Directly subtract
$$
 \frac{\widetilde V(\widetilde w^2+\sigma\widetilde p\,\zeta)+
  \sigma\widetilde u(\widetilde X-\widetilde C)\zeta}{\widetilde b}
 -
 \frac{2K(w^2+\sigma p\zeta)+\sigma u(X-C)\zeta}{b}.
$$
The following sum bounds its absolute value after division by $e/(Wb)$:
$$
 \begin{aligned}
 T_{\rm pot}&=Q\left[W^*(2dK+2|K|d_s)+
 \frac{3F_+}{1-dW/W_*}+2|K|W^*d_p+W^*V_d(d_p+d_s)\right],\\
 T_{\rm drift}&=QW^*R\{d_u|X-C|+(|u|+d_u)(dX+dC)
                   +|u|\,|X-C|dC/b\},\\
 T_{\rm den}&=QW^*\,2|K|dC/b_* .
 \end{aligned}
$$
For example $|\widetilde p-p|\zeta/e\le w h_p R$ and $W/\widetilde W\le(1-dW/W_*)^{-1}$. The last term of the drift estimate retains $|X-C|/b$ on the same closed cell. This matters at a small polar radius. The two actual small-cap mean normal components enter $h_p$.

Each of the 96 middle sections overlapping the positive domains supplies the R539 complete angular bounds on $JX,JM,-JC$, $J(X-C)/\inf(-JC)$, $w,1/w$ and $|u|$. On each outer positive collar use 240 separate jet sections. The first two of the six measured flat elliptic ratios on each nested collar bound $|X-C|/b$ and $2|M|/b$; the old coefficient input was padded symmetrically by the $q_3$ bounds so it includes the original base. There $d\log w/dt>.97$ for time increasing outwards from the cut. At the left endpoint of each new section $1/w\le e^{-.97t}/w_{\rm cut}$; use the reciprocal of the positive exponential series through degree 24 as a directed upper bound. This computation gives:

| Closed region | Maximum $\zeta/w^2$ | Upper bound on $T_{\rm pot}+T_{\rm drift}+T_{\rm den}$ | Upper bound on $|\Delta(b/W^{3/2})|$ |
|---|---:|---:|---:|
| Southern middle | $11.883$ | $.001021638$ | $.0000220760$ |
| Southern polar collar | $83.995$ | $.001638970$ | $.0000458221$ |
| Northern middle | $2.945$ | $.000283861$ | $.0000059852$ |
| Northern polar collar | $65.224$ | $.000731569$ | $.0000095202$ |

The last column uses
$$
 J_*\left[dC+(|C|+dC)\frac{1.501\,dW}{W_*-dW}\right],\qquad J_*=W_*^{-3/2}.
$$
All four complete costs are below $.005$. Thus the old positive radial functions remain supersolutions on the entire new positive pieces. The copy of the old path is truncated at the actual turn. Its positive lower bounds $f_S>.40214326728$, $f_N>.23261053485$ remain valid because the original calculation extended past those turns. The changing time orientation on the northern side is retained within the absolute transfer.

## Full true polar extension and the outer conormal

Where the fixed cutoff differs from one, the original determinants exceed $3.94422168,1.71908719$. The maximum determinant-change terms in the displayed estimate for $F_+$ are below $.000065$. Thus the new determinants stay positive there. The other principal determinant in the interpolation is $\widetilde K\widetilde W>0$ on the open positive intervals. It has the new simple-metric degeneracy at the actual turns.

The annular input to each genuine cap is the actual Dirichlet trace of $v_b+q_3+z$. R556 verifies the R484 full analytic trace domain, including the mean, along each entire real segment (the larger directional complex trace norms are below $.001697$). The tiny northern homothety is already included in the R549 cap computation. The centers stay in the original R484 mean chart: $2.087<|d|<2.123$, $.9803H_0<\kappa_i<1.02H_0$, $H_0<1$ and $w_c<.01832$. In the genuine polar metric the R495 function $1-1.2s^2$, normalized at its outer trace, is then still a supersolution with interface flux at most $2.41(.235)\widetilde w_c^2$. At the annular cut the old slope is at least $16w_c^2$ and the old conormal coefficient exceeds $.06$. After the loss in the last column of the table,
$$
 16(.06-.000045823) >
 2.41(.235)\exp\left(2\cdot1.235\frac{2.135727\cdot10^{-9}}{16}\right).
$$
This gives the required conormal sign, including the northern change in the physical cut radius. The polar and annular ground states therefore join as a weak supersolution for the full energy. At the possibly shifted turning boundary the old upper bounds on the normal form coefficient are $1.347589683,.459475923$ on the full terminal enclosures. Add the corresponding last-column loss and multiply by the original terminal upper slopes $1.275515444,3.042809897$. The resulting two form lower bounds are the ones in the statement. The integration-by-parts ground-state identity applies first to smooth functions and then to the full form domain by closure. No projection is made in this final comparison.


## The complete raw response at the same two turning circles

Let $\Lambda$ denote one of the two natural forms above, $\Lambda_{\rm raw}$ the raw graph with the actual R484 outward slope at the old polar cut and the actual annular conormal there, and $\Lambda_P$ the form of any extension of the turning datum that vanishes at this old cut. For all complex turning data $h,k$ in the natural energy trace space,
$$
 |\langle(\Lambda_{\rm raw}-\Lambda)h,k\rangle|
 \le e\,\langle(\Lambda_P-\Lambda)h,h\rangle^{1/2}
          \langle(\Lambda_P-\Lambda)k,k\rangle^{1/2},
 \qquad e_S<.050813,\quad e_N<.041275.
$$
The full zero-turn relative perturbations satisfy $\delta_S<.048356,\ \delta_N<.039639$. The raw graphs include the cut mean, the genuine polar response at all output frequencies, and every intermediate angular and radial mode.

**Moving cut data.** Put $G=0$ in the south and $G=g\delta\eta$ in the north, where $|G|<1.65\cdot10^{-10}$. By the R484 homothety pull the northern scalar back to $\widehat v=e^{-2G}(v_b+q_3+z)$ at the original cut. The normalized differences $(p_{\rm ann}-P_w(v))/w^2$ and their material angular derivatives are unchanged by this pullback. In the pulled-back chart $\rho=\sqrt{1-u^2}$ is unchanged. In the physical chart the signed center is multiplied by $e^G$ and $\rho/w$ by $e^{-G}$. The directed calculation covers both charts with the same padded radius and ratio intervals.

At each cut the R556 proof bounds the following four normalized $L^2(d\theta/(2\pi))$ quantities of $z$ by twice the listed numbers, in order:
$$
 w^{-2}(\|z_\tau\|_2,\|z_\theta\|_2,\|z_{\theta\theta}\|_2,\|z_{\tau\theta}\|_2).
$$

| Cut | $p$ | $a$ | $Y$ | $Z$ |
|---|---:|---:|---:|---:|
| South | $5.9891714\,10^{-8}$ | $3.0954569\,10^{-8}$ | $9.2863707\,10^{-8}$ | $9.7199893\,10^{-8}$ |
| North | $5.2011703\,10^{-8}$ | $3.3236510\,10^{-8}$ | $9.9709530\,10^{-8}$ | $1.00594822\,10^{-7}$ |

These are the four entries of the south and north **cut** rows of the R539 meridional Green bound. They precede the pointwise embedding applied to its six bulk jet rows. They have frequencies through nine. With the physical Wiener weight $1.01^{|j|}$ at frequency $3j$, Parseval and Cauchy–Schwarz cost at most $1.01^3\sqrt7$ for a full row, and $1.01^3\sqrt6$ for a row without the mean. The trace mean itself costs $1.000008(2.135727\cdot10^{-9})$. The quintic contributes $|q_3|<2.849424\cdot10^{-12}$ and pointwise derivative bounds $|q_{3,\tau}|/w<2.047814\cdot10^{-11}$, $|q_{3,\theta}|/w<2.436718\cdot10^{-12}$. Its differentiated Wiener bounds use its actual frequency limit nine.

For the homothety contribution $(e^{-2G}-1)(v_b,p_b)$ we keep the full angle series. Since $n\ge3$, $.9997<u\le1$ and the base R484 input is below $.00297$, its nonconstant trace obeys
$$
 \|v_{b,\theta\theta}\|_{\cal A}\le1.5 T,\qquad
 \|v_{b,\theta}\|_{\cal A}\le.5 T,\qquad T=.00297\,w\rho(2.12).
$$
Indeed its input multiplier is $n(n-u)/(w\rho d_0)$. The base mean is below $2.21212$. The complete bound $\|p_b\|_{\cal A}\le.08w+w^2\Delta_{0,b}$ follows from the original cut receipt and the R484 normal cap bound. Also $\|p_{b,\theta}\|_{\cal A}<1.001w^2$. For this last estimate integrate the differentiated R484 normal graph from constant data at the same mean to the actual trace. The initial cap is rotational, so the principal term costs $1.5T$ and the remainder at most $.0431(.00297)w\rho(2.12)$, since the mean derivative vanishes along this segment. Add $w^2\Delta_{1,b}$. The mean and input stay within the R484 chart by its uniform mean ratio and its first-exit estimate.

Write $h=\widehat v-v_b$. Along the straight trace segment use the nonconstant normalized input $U=(\|h_{\theta\theta}\|_{\cal A}+\|h_\theta\|_{\cal A})/(w_-\rho_-2.09)$ and $t=|\langle h\rangle|/(2.09)^2$. Equation (4) of R544 transfers the center and the full angular shape, with the additional physical center change $2.12(e^{|G|}-1)$. This gives $2.1031<|d_0|<2.104$ everywhere on the segment. Its complete shape input is below $.001194432$ in the south and $.000141557$ in the north. The genuine normal change is bounded by $P_0+\|h_\theta\|_{\cal A}+R_1/3$, and its angular derivative by $\|h_{\theta\theta}\|_{\cal A}+R_1$, with
$$
 P_0=\frac{2.12w_+\rho_+}{.9997}(1.001t+.0141U),\qquad
 R_1=2.12w_+\rho_+(.0431U+.00027t).
$$
This retains the entire differentiated polar graph. Adding the corresponding annular changes and original cut mismatch gives the first two columns below. The common chart bounds also give the current natural small-cap norm at most $1.024a_*$, where $a_*\le.2258,.1437$ respectively, using $H_0/d_0^2$ with the current center and scale. The R484 ground-state comparison still supplies the $.13$ principal lower bound.

| Cut | $\Delta_0$ | $\Delta_1$ | Full cut operator | Constant column |
|---|---:|---:|---:|---:|
| South | $.000069270$ | $.000107370$ | $.000153871$ | $1.19247\,10^{-9}$ |
| North | $.000007675$ | $.000009072$ | $.000014621$ | $2.36604\,10^{-11}$ |

Here $\Delta_0=\|(p_{\rm ann}-P_w(v))/w^2\|_{\cal A}$, $\Delta_1$ is the analogous differentiated norm. The last two columns use the exact R519 identity $T=m\Lambda_c+n\partial_\theta$, keeping its generally nonsymmetric multipliers on the appropriate side. The chart reciprocals and change of $W$ are evaluated at each new cut by the formulas in R544.

**The full radial propagation.** On the positive pieces the preceding closed region bounds give $|F|<.000064895$, $.6315<W<4.427$, $-C>.388$, $|M|<1.142$, $|p|/w<1.513$, and $w<1.724$. The north turning radius exceeds $1.54$ and its positive-end slope there has absolute value below $.38956$, including the allowed moving root and metric. Apply the R519 exact $QJ$ drift identity with these data. In the south the adverse logarithmic action is below $.006454$, in the north below $1.925059$. In the latter case the additional terms in the action bound are $(1.142/.388)^2\log(1.724/1.54)+4.427(.38956)^2/[2(.388)^2(1.54)^2]$. With the R559 ground states and the new cut lower bounds $Q_S>.01825613,\ Q_N>.00617278$, the zero-turn trace inequalities give full $L^2$ constants squared $U_S<12165$, $U_N<905524$, and mean-free $H^{1/2}$ constant squared $V<8.108405$. Using unrounded values in
$$
 \delta=(\|T\|\sqrt V+\|T1\|_2\sqrt U)\sqrt{U+V}
$$
gives the two stated contractions. The full zero-turn Riesz equation is consequently invertible by a Neumann series, including its nonsymmetric part. The R519 two-sided Poisson form identity then gives $e=\delta/(1-\delta)$ and the asserted mixed pairing. The interior auxiliary profile remains frozen in this form. The total nonlinear residual outside the four retained angular equations is still unquantified at this solution.

[Full Q160 cut and trace calculation](../notes/2026-12-07-e68bc6c3-R556-raw-polar-response.mjs) · [Directed receipt](../notes/2026-12-07-e68bc6c3-R556-raw-polar-response-receipt.json) · [Exact cut identity and complete zero-turn inverse](R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md) · [Unperturbed interface data and analytic conventions](R544-the-complete-raw-polar-graphs-at-both-moderate-double-locks.md).

## Current turning circles and positive collars

At the same nonlinear solution the southern and northern weighted turning averages lie respectively in $(1.0070033318,1.0070051536)$ and $(.9195268678,.9195279245)$. The directed curvature-angle calculation encloses the principal normal coefficients, their four angular derivatives, and the two Liouville potentials. On the complete positive collars of lengths $.001,.003,.006$, differentiating the full projected four-mode equation bounds the third meridional derivative on both sides. For example, on the longest collars $|a''/a|<130.462,109.297$ and $|d''/d|<126.593,125.786$, in southern and northern order. The northern large derivative is retained in the whole-form comparison. [Turning circles and complete angular derivatives](../notes/2026-12-07-e68bc6c3-R556-current-two-turns.md) · [Whole positive-collar rates and receipt](../notes/2026-12-07-e68bc6c3-R556-positive-collar.md).
