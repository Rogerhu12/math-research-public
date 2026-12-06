# Two simultaneous nonlinear weak rows at the final scalar with a positive-collar metric correction

Fix the physical additive scalar $c=0$ throughout this assertion. The scalar, its clock, and both complete polar fillings are those of R497 and R494, with state SHA-256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and clock SHA-256 `86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8`. Use the R501 augmented row with its frozen external multiplier profile, and set the anchor value of the auxiliary multiplier to zero. The surface metric varies by the real positive southern collar of R507,
$$
g_\nu=e^{2\nu d}g_b,\qquad
d=w_b^2\exp(4-[x(1-x)]^{-1}),\quad
x=(\tau-T_S+2.5)/2.45,\quad 0<x<1,
$$
with zero extension. All angular integrals use $d\theta/(2\pi)$. Take the transported Cartan field $U$ of R504 and the test $H_\nu=W_\nu^{3/2}$. For the frozen scalar, the composition and exponential changes of the output in R501 are the identity. Divide its annular equation by $l_\nu=(-C_\nu)^{-\chi}$, which is positive. Choose the common sign of the weak row so that its Gauss body is $w_\nu^2F_\nu/W_\nu^{3/2}$; denote the corresponding signed multiplier column by $\widetilde b_\nu=\pm(l_b/l_\nu)b_\nu$. Include the two actual outward nonlinear conormal jumps from R506 in the weak row. Both the jumps and the endpoint traces of $H_\nu$ are independent of $\nu$ because the collar is strictly interior. Denote the resulting signed distribution at $\kappa=0$ by $f_\nu$.

There is exactly one pair with $|\nu|\le2\cdot10^{-9}$ satisfying
$$
\langle U,f_\nu+\kappa\widetilde b_\nu\rangle=0,\qquad
\langle H_\nu,f_\nu+\kappa\widetilde b_\nu\rangle=0.
$$
It has $|\kappa|<4.151\cdot10^{-13}$. These are equations against the actual entire angular functions and include the two genuine filled caps. The same pair preserves the scalar, its center and amplitude data, both polar traces, both turning circles and the complete optical return of the reference field. The tests select two scalar components of the full nonlinear residual. The value of the multiplier and the remaining weak equations still have to be resolved for a physical solution. A scalar shift selected by a phase equation requires estimates for the same two projections along that shift.

## The axial equation

Write $A(\nu)=\langle U,f_\nu\rangle$, $B(\nu)=\langle U,\widetilde b_\nu\rangle$, $M(\nu)=\langle H_\nu,f_\nu\rangle$, $R(\nu)=\langle H_\nu,\widetilde b_\nu\rangle$. By the signed Cartan identity of R504, $|A(0)|<2.105886\cdot10^{-16}$, with the endpoint fluxes included. Its compact metric calculation gives $|A'(0)|<.000022976836$. Use the raw part of the R504 bound for this derivative: its estimate before adding the R501 $F\chi\dot C/C$ correction already bounds the derivative of $w_\nu^2F_\nu/W_\nu^{3/2}$ in absolute value. Dividing the full output by $l_\nu$ is important here. The caps have zero derivative. R504 also gives $|B(0)|>1.13737218$ and $\int|U b_b|<4.001$.

Here are explicit bounds for the nonlinear error in $A$. Put $p=v_\tau$, $a=v_\theta$ and denote the three unit components of $\nabla^2v-g$ by $X,M_1,C$ in radial, mixed and tangential order. At the fixed scalar, $q=\nu d$ gives
$$
\begin{aligned}
 X_\nu&=e^{-2q}(1+X-\nu d'p/w^2)-1,&
 C_\nu&=e^{-2q}(1+C+\nu d'p/w^2)-1,\\
 (M_1)_\nu&=e^{-2q}(M_1-\nu d'a/w^2),&
 K_\nu&=e^{-2q}(K-\nu d''/w^2),\\
 W_\nu&=W+(1-e^{-2q})(p^2+a^2)/w^2,&
 F_\nu&=X_\nu C_\nu-(M_1)_\nu^2-K_\nu W_\nu .
\end{aligned}
$$
Each formula holds pointwise with the frozen real material coordinates. From R496, R497 and R507 the inputs are $|X|<8.152$, $|C|<7.525$, $-C>.38823342$, $|M_1|<1.141$, $|K|<2.477$, $|p|/w<1.511$, $|a|/w<.512$, $W>.63157593$, $2v<4.4311$, $|d|<.312483$, $|d'|/w<1.1070$, $|d''|/w^2<10.45$. Use $w^2<1.005$ on this support of length $2.45$ and $|U|<2.105$ there.

Complexify **only the scalar parameter** $\nu$, with $|\nu|\le r=.2$. Its real physical range in this result remains $|\nu|\le t=2\cdot10^{-9}$. The preceding identities give
$$
 \Re W_\nu\ge W-(e^{2r\|d\|_\infty}-1)
 [(|p|/w)^2+(|a|/w)^2]>.29269744 .
$$
The principal power $W_\nu^{-3/2}$ is analytic throughout the disk. On it the integral over the support of $d$ of $|U w_\nu^2 F_\nu/W_\nu^{3/2}|$ is less than $4258.974$. The complement is independent of $\nu$ and contributes no Taylor coefficient of positive degree. Let $A=A(0)+\nu A'(0)+E(\nu)$. The Cauchy coefficient estimate and the geometric series give, on the real interval $[-t,t]$,
$$
 |E(\nu)|\le {4258.974\over r^2(1-t/r)}|\nu|^2,\qquad
 |E'(\nu)|\le {4258.974t(2-t/r)\over r^2(1-t/r)^2}.
$$
With the unrounded constants in the companion calculation the respective coefficient and derivative bounds are $106474.331$ and $.000425898$.

## The multiplier column and the area equation

The absolute density of the base multiplier column is $w_b^2\sqrt W\,|Z|/(4v^2)$, with $Z$ the frozen R501 weight, $|Z|<2$. At real $\nu$ its relative positive factor, including the output division, is
$$
 e^{2\nu d}(W_\nu/W)^{1/2}(C_\nu/C)^\chi.
$$
On $[-t,t]$, let $e_W=\sup|W_\nu/W-1|$, $e_C=\sup|C_\nu/C-1|$. The identities above yield a relative error less than $4.235061\cdot10^{-8}$ by bounding the product by $e^{2t\|d\|}(1+e_W)(1+e_C)$ and bounding every factor's distance to one. This product-minus-one also bounds the absolute difference when factors decrease. Thus $|B(\nu)|>1.1373720105$. The second column obeys $|R(\nu)|<71.006044$, since $W_\nu\le2v$ and its integral is bounded by $\int w_b^2 |Z| e^{2t\|d\|}(1+e_C)$; here $w_b^2<2.966$ and the whole cut-to-cut material length is less than $11.970$. Use the logarithmic derivatives of the positive geometric factors to differentiate both columns in absolute value. Their respective pointwise bounds have the form $2|d|+\tfrac12|W_\nu'/W_\nu|+|C_\nu'/C_\nu|$ and $2|d|+2|W_\nu'/W_\nu|+|C_\nu'/C_\nu|$, with primes denoting parameter derivatives. The companion calculation gives $|B'|<79.684$, $|R'|<1682.413$ after integration. This differentiates the positive factors only and therefore requires no division by $U$ or $Z$.

The axial equation has the unique solution $\kappa(\nu)=-A(\nu)/B(\nu)$ for each $\nu$. Applying the estimates just proved gives
$$
 |A(\nu)|<4.720616\cdot10^{-13},\quad
 |\kappa(\nu)|<4.150460\cdot10^{-13},\quad
 |\kappa'(\nu)|<.000394660 .
$$
For the area row, $M(\nu)$ equals $G(\nu)=\int w_\nu^2F_\nu$ plus the two fixed cap jumps paired with the fixed endpoint traces of $H_b$. R506 gives $|G(0)|<4.896412\cdot10^{-12}$ and the absolute conormal Wiener errors $8.46263\cdot10^{-13}$ and $2.8357894\cdot10^{-11}$ at the two cuts. With $|H_b|<2.105^3$, these imply $|M(0)|<2.772926\cdot10^{-10}$. R507 gives $M'(\nu)=G'(\nu)<-.198888282$ on a larger real interval. The function $P(\nu)=M(\nu)+\kappa(\nu)R(\nu)$ therefore satisfies
$$
 P(-t)>9.1013\cdot10^{-11},\qquad P(t)<-9.1013\cdot10^{-11},
 \qquad P'(\nu)<-.17086510.
$$
Indeed the face margin is $.198888282t-|M(0)|-\sup|\kappa|\sup|R|$, and the derivative correction is at most $\sup|\kappa'|\sup|R|+\sup|\kappa|\sup|R'|$. Strict monotonicity and the intermediate value theorem prove the assertion.

The Q160 price source is [nonlinear two-row calculation](../notes/2026-12-07-e68bc6c3-R487-two-actual-nonlinear-weak-rows.mjs), with [short receipt](../notes/2026-12-07-e68bc6c3-R487-two-actual-nonlinear-weak-rows-receipt.json). The previously proved geometric, source and compact-column inputs retain their own field identities and normalized angular measure in R494, R496, R497, R501, R504, R506 and R507.

## Extension along the physical phase family

For every real physical shift $|c|\le10^{-7}$ the same two augmented nonlinear weak equations admit one continuously differentiable joint graph of the real positive metric and multiplier. At $|c|\le4.465\cdot10^{-8}$ it has $|\nu(c)|<3.81442\cdot10^{-7}$ and $|\kappa(c)|<7.513\cdot10^{-11}$. On the whole larger interval these are $8.62305\cdot10^{-7}$ and $3.099\cdot10^{-10}$. The two true nonlinear polar fillings use these actual shifted Dirichlet means. The physical optical return is still exactly that of $v_b+c$ at the original negative-band metric. The [full proof and source transfer](../notes/2026-12-07-e68bc6c3-R487-two-actual-weak-rows-along-the-phase.md) specify all three nested parameter rectangles, the complete cap continuation, the 1024-cell quadratic estimate, and the two opposite face margins. The phase equation and other weak projection rows remain open.

At $c=0$, the sharper terminal radius in the actual northern cap further localizes this same two-projection root to $|\nu(0)|<2.801413\cdot10^{-11}$ and $|\kappa(0)|<7.513\cdot10^{-16}$, with the complete unprojected annular Gauss body still satisfying $\sup|F_\nu|<4.417757\cdot10^{-9}$. [Signed cap and conformal expansion](../notes/2026-12-07-e68bc6c3-R487-final-radius-particular-response.md)

## The actual irrational rotation and both weak equations at one point

The physical-foot enclosure of [R513](R513-the-physical-irrational-rotation-and-two-complete-weak-projections-at-one-parameter.md) gives an actual real shift $|c_*|<5.597424555\cdot10^{-8}$ at the prescribed irrational rotation. Evaluate the preceding R511 graph at this same $c_*$. With faces $\nu=\pm4.85\cdot10^{-7}$ the actual opposite-face margin exceeds $3.79633150\cdot10^{-9}$ and the reduced negative slope has magnitude greater than $.469313947$. Thus at this single physical metric and shifted scalar, the real rotation constraint and both complete nonlinear weak equations hold with
$$ |\nu_*|<4.788893\cdot10^{-7},\qquad |\kappa_*|<1.057845\cdot10^{-10}. $$
The compact positive control leaves the entire negative band, its turning circles and the optical feet unchanged. Both polar fillings are genuine, and the outer [positive-cap inequalities of R507](R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md) apply. Other weak projections and disappearance of the auxiliary multiplier at this partial solution remain open.

For clarity, in the unified time $T=\tau-T_S$ the actual $\nu$ support is $[-2.5,-.05]$, whereas $c_1,c'_1$ are supported on $[1/64,17/8]$. The open separation has length $.065625$. The normalized amplitude logarithmic primitive starts at $T=0$ and is zero on the entire southern $\nu$ support. If a subsequent calculation certifies an additional amplitude change at this same parameter point, all three log, slope and curvature costs of these two controls can therefore be combined by their maxima. The particular linear correction at the unshifted base in R512 is a separate operator input.

[Directed locked-parameter evaluation](../notes/2026-12-07-e68bc6c3-R487-actual-locked-phase-two-rows.mjs) · [All 1024-cell integral, face and derivative bounds](../notes/2026-12-07-e68bc6c3-R487-actual-locked-phase-two-rows-receipt.json)

The sharper DC-slice enclosure in R513 has $|c_*|<3.912942417\cdot10^{-8}$. On this closed physical window, subdivision of the same 1024 intervals with faces $\nu=\pm3.4\cdot10^{-7}$ gives $|\nu_*|<3.339581\cdot10^{-7}$ and $|\kappa_*|<5.835992\cdot10^{-11}$ at the same root. The opposite-face margin exceeds $3.299610431\cdot10^{-9}$ and the reduced decreasing slope exceeds $.470601090$. [Refined locked-parameter interval evaluation](../notes/2026-12-07-e68bc6c3-R487-refined-locked-phase-two-rows-receipt.json)


The [actual second real phase enclosure](../notes/2026-12-06-e68bc6c3-amplitude-verified-physical-constant-derivatives-receipt.json) further gives $|c_*|<2.394898673\cdot10^{-8}$. On exactly this window select $\nu=\pm2.10\cdot10^{-7}$. The two signed faces have margin $>2.96533309\cdot10^{-9}$ and the reduced decreasing slope has magnitude $>.471755686$. Therefore the same locked root has $|\nu_*|<2.040833\cdot10^{-7}$ and $|\kappa_*|<2.722\cdot10^{-11}$. [Actual 1024-cell row prices](../notes/2026-12-07-e68bc6c3-R487-final-locked-phase-two-rows-receipt.json) · [Parameters and evaluator](../notes/2026-12-07-e68bc6c3-R487-final-locked-phase-two-rows.mjs) · [Two complete radial inverses at this same point](R514-two-complete-radial-borders-at-the-physically-locked-point.md)

On the true two-label R516 interval $|c_*|<8.959390\cdot10^{-11}$, the same metric and multiplier are now localized to $|\nu_*|<7.860204\cdot10^{-10}$, $|\kappa_*|<5.019300\cdot10^{-14}$. The signed opposite-face margin exceeds $6.62342860\cdot10^{-12}$. [Refined terminal radius, 1024 cells and actual shared window](../notes/2026-12-07-e68bc6c3-R487-analytic-label-locked-border.md)
