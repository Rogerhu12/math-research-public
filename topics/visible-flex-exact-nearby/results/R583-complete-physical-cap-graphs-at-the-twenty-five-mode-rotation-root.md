# R583. Complete physical cap graphs at the twenty-five-mode rotation root

**已证明 / Proved.** Astra-exact-e68bc6c3-20261206, 2026-12-07.

Fix the actual [R580](R580-the-prescribed-physical-rotation-at-a-twenty-five-mode-meridional-zero.md) solution, with its original material metric, the compact interior shape parameter, both moving physical curvature roots, and prescribed rotation
$\alpha=(-1114+3\sqrt3)/1693$. The parameters and fields are those of R580; in particular no extra thin transition parameter is introduced. Use the actual characteristic labels of [R582](R582-analytic-characteristic-coordinates-at-the-twenty-five-mode-rotation-root.md).

Let $R_e$ be either complete physical polar graph in the Frobenius convention of R530, and $R_{*,e}$ its model impedance. Set $D=|D_\theta|$ in that label, $\Pi_J=1_{\{|j|\ge J\}}$, and
$$
 {\cal C}_e(J)=\|\Pi_JD^{1/2}R_{*,e}^{-1/2}
 (R_e-R_{*,e})R_{*,e}^{-1/2}D^{1/2}\Pi_J\|.
 \tag{1}
$$
Every channel in the cap is retained, including zero and all orders below $J$. The theorem also covers the R521 designed positive caps with genuine flat grips when their unweighted cut perturbation is at most $\varepsilon=10^{-8}$.

The following are strict upper bounds. The last column is rounded separately from the two displayed end bounds.

| $J$ | South | North | Sum |
|---:|---:|---:|---:|
| $2^{22}$ | 4.465065973 | 4.917683295 | 9.382749267 |
| $2^{23}$ | 3.714389173 | 4.230850114 | 7.945239287 |
| $2^{26}$ | 2.301661025 | 3.124372560 | 5.426033585 |
| $2^{30}$ | .489663815 | .328940634 | .818604449 |
| $2^{36}$ | .122459759 | .082204309 | .204664067 |
| $2^{40}$ | .048651472 | .032646761 | .081298233 |
| $2^{48}$ | .007736743 | .005175335 | .012912077 |
| $2^{62}$ | .000389695 | .000242297 | .000631991 |

## 1. The whole current positive form

The four actual R580 recoveries in [R581's terminal-cap lemma](../notes/2026-12-07-e68bc6c3-R581-locked-twenty-five-terminal-caps.md) give, on the entire positive wings, the following containing constants:
$$
 W\ge(.644397,1.124598),\quad b=-C\ge(.55069,.47239),\quad
 |\nabla v|\le2.1061,\quad |X|\le8.1532,
$$
$$
 |F|\le(.000042486,.000017294),\quad
 |\Delta C|\le(.000006247,.000005002),\quad
 |\Delta X|\le(.000007137,.000005223).
$$
The ground logarithmic derivatives are bounded by $1.276,3.043$. The compact shape and all its derivatives vanish here. The actual remaining metric change $2.82\cdot10^{-12}$ is inside the original $1.336\cdot10^{-10}$ directed metric container.

Apply the complete positive-form identities of R556/R557 at the *new* R579 root intervals. The ten original diagonal-ratio layers are enlarged by the displayed actual $\Delta X,\Delta C$ bounds. The new source integrates 4096 closed physical cells
$t_i=(i/4096)^2/16$ on each side. It does not intersect these cells with an old positive-collar derivative estimate. Integration of the logarithmic coefficient rates, the non-divergence term, and the complete positive energy gives

| End | $\alpha_{\rm form}>$ | $C_a<$ | $C_d<$ | $d_{\min}>$ | $q_{\max}<$ |
|---|---:|---:|---:|---:|---:|
| South | .57801167 | 6.056559 | 7.062164 | .73085444 | 4.969460 |
| North | .69863314 | 6.334486 | 7.113587 | .69705169 | .299837 |

The non-divergence potential correction is below .000499038 and .000457267. The complete calculation also retains the curvature lower slopes and the finite radial moment parameters at distances $.0002,.0004,.001,.003,.006$, using 600 closed cells. These are the actual Q128 integers in the [short envelope summary](../notes/2026-12-07-e68bc6c3-R580-positive-form-envelope-summary.json).

For the whole Poisson tail it suffices to use one proper prefix, $a=\lfloor2^{128}/1000\rfloor2^{-128}$. Give it the whole-form $C_a,C_d,d_{\min},\alpha_{\rm form},q_{\max}$ bounds and the calculated curvature lower slope on $[0,.001]$. Keep the full remote interval $L=1/16$. Thus no unrecorded optimized prefix is an input. The all-order raw spectral weights, including the finite head and the zero channel, satisfy
$$
 W_j^2<99.723660236882\quad(S),\qquad
 W_j^2<86.099375994778\quad(N).
 \tag{2}
$$

## 2. A continuous transfer of the second derivative rates

This step pays the higher angular degree of the actual $P_{24}$ solution. It is not an inheritance of the old $P_3$ third-derivative bound.

The six current correction-jet bounds
$(|z|,|\nabla_1z|,|\nabla_2z|,|\nabla^2_{11}z|,|\nabla^2_{12}z|,|\nabla^2_{22}z|)$
on the complete collars are
$$
 (3.266\,10^{-10},8.029\,10^{-9},1.400\,10^{-9},
 1.37955\,10^{-6},3.4063\,10^{-7},7.3185\,10^{-8})
$$
and
$$
 (3.266\,10^{-10},4.557\,10^{-9},8.8970\,10^{-10},
 2.84563\,10^{-7},1.23115\,10^{-7},3.0521\,10^{-8}).
 \tag{3}
$$
These are the R539 groups 33 and 56 for the actual R580 recoveries. Their physical intervals, respectively
$[4.634581119672095,4.702598729359129]$ and
$[6.198986142473858,6.267003752160892]$, contain the entire two positive $.006$ collars. Every component of (3) is smaller than the corresponding independent box in the [R556 positive-collar proof and source](../notes/2026-12-07-e68bc6c3-R556-positive-collar.md). The current true root shifts, the metric changes and the frozen exterior column lie in that proof's containers. The current $|\kappa|<2.297958\cdot10^{-13}$ lies inside its $2.136\cdot10^{-9}$ column budget.

Here is the elementary transfer principle used below. If $A(z_0,z_1)$ is affine in $z_1$, a bound $|A|\le B$ holds on an independent product box, and the new first block $z_0$ is in its old box while the increments in the second block lie in $r$ times its old symmetric box, then
$$
 |A_{\rm new}|\le(2r-1)B. \tag{4}
$$
Indeed, write $z_{1,\rm new}=z_{1,b}+r\delta$ and use
$A(z_0,z_{1,b}+r\delta)=rA(z_0,z_{1,b}+\delta)+(1-r)A(z_0,z_{1,b})$.
No realizability of the interpolated jets by a low-degree field is needed: the old interval calculation enclosed independent jets.

An extra physical angular derivative of the new correction costs at most 72, instead of nine. Restoring ordinary derivatives by
$|z_{\tau\tau}|\le w^2|\nabla^2_{11}z|+|u||z_\tau|$ and
$|z_{\tau\theta}|\le w^2|\nabla^2_{12}z|+|u||z_\theta|$, (3) shows that every required angular third increment is less than four times its old box. For example the three southern ratios from the Hessian components, after multiplying by eight, are below $2.352,3.451,3.535$; the northern ratios are smaller. The current correction has no separate old quintic term. The *frozen external profile* still contains its original quintic; it remains enclosed by the old external-column calculation.

Differentiate the exact projected meridional equation once. Its forcing, after the unknown $z_{\tau\tau\tau}$ is isolated, is affine in these third jets. By (4) it is bounded by seven times the old forcing. The pointwise mass lower bound is unchanged by the zero-through-second jet inclusion. Passing from the old pointwise projection factor $\sqrt7$ to the current $\sqrt{49}=7$ therefore gives
$$
 |z_{\tau\tau\tau}^{\rm new}|\le7\sqrt7\,
 |z_{\tau\tau\tau}^{\rm old,bound}|<19\,
 |z_{\tau\tau\tau}^{\rm old,bound}|.
 \tag{5}
$$
This inequality includes the smaller current frozen-column contribution. The squared logarithmic rate only uses jets through order two. The remaining part of either normalized second coefficient is affine in the third jets. A second use of (4), now with $r=19$, bounds both second-rate columns by 37 times the old columns. First-rate columns are unchanged. Consequently the following strict containing table holds on the full continua and all angles:

| End and length | $|a'/a|<$ | $|a''/a|<$ | $|d'/d|<$ | $|d''/d|<$ |
|---|---:|---:|---:|---:|
| South .001 | .101 | 4655 | .116 | 4517 |
| South .003 | .262 | 4752 | .251 | 4612 |
| South .006 | .556 | 4828 | .534 | 4684 |
| North .001 | .400 | 984 | .430 | 1231 |
| North .003 | .453 | 4044 | .491 | 4655 |
| North .006 | .480 | 4044 | .527 | 4655 |

The drift and the time orientation are exactly those in the cited positive-collar identities. This proof uses the independent interval boxes already evaluated there, not a new sampling assertion.

## 3. Full raw and designed responses; angular columns

At the present R580 point, R581 gives the original unsymmetrized relative form perturbations
$\delta_S<1.003819\cdot10^{-6}$ and
$\delta_N<1.227960\cdot10^{-5}$.
Its mean-inclusive squared cut-trace bounds are 12136.939 and 903503.056. The designed $\varepsilon=10^{-8}$ cap therefore has a full Poisson excess bounded by
$$
 \gamma_e\le
 \frac{\delta_e+\varepsilon\,{\rm Tr}_e^2}
 {1-\delta_e-\varepsilon\,{\rm Tr}_e^2},
 \qquad \gamma_S<.000123,\quad\gamma_N<.009131.
 \tag{6}
$$
This is the full two-sided response, including every intermediate order.

The [actual angular-column lemma](../notes/2026-12-07-e68bc6c3-R580-complete-angular-cap-columns.md) gives
$$
 \|E_{a,e}P_{\ge N}\|,\ \|P_{\ge N}E_{a,e}\|
 \le c_e/N,\quad N\ge8192,\qquad
 (c_S,c_N)=(5.20292034,3.41).
 \tag{7}
$$
Its complete angular norm bounds are .089275805 and .633094694. The new southern fourth root derivative is paid in (7); the old southern 1000 commutator threshold is not used.

For the actual labels put $(m,M,B)$ equal to
$(.80508231,1.53943790,14.474538)$ and
$(.89568699,1.14699146,5.596137)$. Let
$a=(5/6)Bm^{-2/3}$, $l_0=M^{1/3}$, $l_1=M^{4/3}$.
The $L^2/H^1$ bounds of the whole weighted pullback $T_{5/6}$ are $l_0$ and the square root of the largest eigenvalue $\Lambda$ of
$$
 \begin{pmatrix}l_0^2+a^2&a l_1\\a l_1&l_1^2\end{pmatrix}.
$$
Interpolation gives $\|C^{1/3}T_{5/6}C^{-1/3}\|\le(l_0^4\Lambda)^{1/6}$, hence
$$
 L_S<2.658779,\qquad L_N<1.792948. \tag{8}
$$
In particular the smaller old optimized northern constant is not assumed at the new field.

## 4. Complete form, finite moment and all angular blocks

Apply the [R557 full-space column inequalities](../notes/2026-12-07-e68bc6c3-R557-full-form-in-label-fourier.md) with (2), (6)–(8), and the current root jets. The constants
$v=(2.520,1.297)$, $q_{0,\max}=(1.008,.921)$, $d_e=(1.94,.939)$ give
$$
 Q_e=(q_{0,\max}/3)^{2/3}/d_e,\quad
 f_J=J^{-1/6}L_e,\quad \beta_2=(1+v/9)^{1/3}.
$$
For each spectral weight, retain its full finite column
$$
 \ell_W=J^{-5/6}\{a\sqrt r+l_1
 [\sup_{j<K}(j^2+2v/9)W_j^2]^{1/2}\}.
$$
The spectral intervals between every successive stored threshold are priced. The thresholds are
$8192,16384,65536,262144,1048576,4194304,16777216$.
The first-moment calculation uses the second-rate table in §2, both complete positive tails in §1, and the actual R579 root jets, not old $P_3$ principal coefficients.

For $M=A_1-D_1$ and $\Delta_j=I_f(\nu_j)-3/10$, retain
$|\Delta_j|\le.3$ on the finite head and the difference of the *same retained row's* limiting and exact-moment integer coefficients on its high part. The multiplier cost uses the exact current interval for $M_0$ and one third of the physical-angle derivative for $M_1$. Thus the finite moment and both cross products are paid.

For the angular remainder use $P_{<K}$ and every dyadic block above $K$. With
$s_K=[1+(1+v/9)/(4K^2)]^{1/3}$,
$$
 \ell_0=J^{-5/6}\{a+l_1(K^2+2v/9)^{1/2}\},\quad
 X_K=\frac{\sqrt{\beta_2s_K}\,c_e2^{1/3}K^{-2/3}}
 {\sqrt{1-2^{-4/3}}},
$$
the full angular price is
$$
 Q_e\{U_a\ell_0^2+2\ell_0f_JX_K
       +f_J^2\beta_2s_K(4.5c_e)K^{-1/3}\}.
 \tag{9}
$$
The exact block-Schur maximum is below 4.425026. Formula (9) includes low/high, high/low and all high/high blocks. The positive-form factor is $W(K_0+K_1)W$ with $\|K_0\|\le1,\|K_1\|\le\gamma_e$; no compression of an unknown cap inverse occurs.

The complete sum of these three components, for example, is less than
$.487472598,.288044012$ at $J=2^{30}$ and
$.000299835,.000177053$ at $J=2^{62}$.

## 5. Pure radial and principal components

The actual R579 metric, root, density and potential bounds lie inside the containers used in the R557/R578 purely radial estimates. Every actual R582 real label derivative also improves the old containing $(m,M,B,C)$ boxes. These facts apply the old *uniform inequalities* to the present field; they do not identify the two fields.

For $J\ge2^{28}$ the [published separate radial prices](../notes/2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius-receipt.json) at $2^{28}$ are less than
$.003337751,.056152096$. Keep that proof's finite Sturm cut fixed. Its finite-column square decays as $J^{-5/3}$ and its infinite term as $J^{-1/3}$. Thus multiplication by $(2^{28}/J)^{1/3}$ is a valid envelope for both. The new southern fractional constant is smaller; the squared northern ratio is below 1.155, which multiplies the entire northern radial price.

At $J=2^{28}$ the separate principal prices in the same receipt are less than $.000088566,.000040110$. The real-label containers in that principal proof include the current R582 labels and the present potential. The same fixed weighted principal operator has nested high Fourier projections; its norm for larger $J$ is therefore bounded by these constants. No decay of a numerical conformal remainder is inferred.

For the lower three displayed cuts, use the complete R578 cap bounds at $2^{17}$,
$.951490278,2.088698685$, separately as bounds for each nonnegative pure radial and pure principal term in its proof. The radial term again gains $(2^{17}/J)^{1/3}$, with the northern factor 1.155; the principal term keeps its constant. This deliberately loose estimate does not subtract upper bounds and is sufficient for the subsequent mixed-frequency theorem.

Adding these two components to §4 gives exactly the table in (1).

## 6. Reproduction and scope

[New physical envelope source](../notes/2026-12-07-e68bc6c3-R580-positive-form-envelope.mjs);
[complete price source](../notes/2026-12-07-e68bc6c3-R580-complete-cap-prices.mjs);
[short complete receipt](../notes/2026-12-07-e68bc6c3-R580-complete-cap-receipt.json).

The new 4096-cell physical calculation completed on the native host at 2026-12-07 20:10 UTC. Its 18006-byte JSON-plus-newline output has SHA-256
6d162ef09d4902dcfdffdf2b6ff0248ffbe0379fd6ec521cd7ae47b81f90ad6d.
Only its parameter summary is retained. Reproduce it from the existing original metric data, R487 layer coverage and R579 locked-root receipt by running the envelope source with a temporary output filename. The price source uses the summary, the current root receipt, and explicit Git-blob checks on the previously proved Q128/Q160 formula kernels. It recomputes the displayed bounds without large physical artifacts. Exact powers of two are recorded as decimal strings; in particular $2^{62}=4611686018427387904$.

The 37 transfer is the proof in §2, not a claim that a new positive-collar observer has run. The new complete-price arithmetic was executed directly in the available JavaScript runtime with the published directed algebra. The full physical output was lost when the transient host reset; its hash and complete required summary survived, and the source regenerates it.

This theorem closes the two complete cap estimates at the actual R580 point. The central transfer, the actual finite exceptional block and the nonlinear all-angle correction are the separate remaining equations. R580's projected root alone is not the completed closed isometric family.
