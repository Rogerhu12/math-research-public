# R520. Complete raw and gripped cap reflections at the physical lock

**已证明。** Fix the R516/R511 point and the R517 annular row. The estimates are uniform for $|c|\le8.959390\cdot10^{-11}$ and $|\nu|\le7.860204\cdot10^{-10}$. They apply to the complete natural caps, the actual R519 raw interfaces and the two R521 genuinely gripped **designed** interfaces. Every cap inverse retains all intermediate angular orders.

The reference below remains the true common radial impedance $D_0$, with the first multiplier and exact moment correction retained. Conversion to the pure Airy/cosecant Frobenius line is a further estimate. This result is not a complete inverse for the closed annulus.

[Actual raw interface](R519-the-raw-polar-interface-as-a-relative-perturbation-of-the-complete-positive-cap.md) · [Two genuine grips](R521-the-full-weak-outer-response-of-two-threefold-caps-with-genuine-open-grips.md) · [True labels](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md)

## The same physical coefficients

The fixed state SHA-256 is 27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203; the clock SHA-256 is 86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8. Constant scalar displacement leaves the Hessian entries and drift unchanged, and changes $W$ to $W+2c$ and $F$ to $F-2Kc$. The $\nu$ control vanishes on both entire turning collars of length $1/16$. Consequently, there
$$
 |F|<2.33\cdot10^{-9},\qquad W_S>.6443999998,\quad W_N>1.1245999998.
$$
This follows from the established $|F_b|<1.885\cdot10^{-9}$, $|K|<2.476492$ and the old collar lower bounds for $W$. These small residual constants are not used on the distant support of $\nu$.

The [positive-parameter transfer](../notes/2026-12-06-e68bc6c3-amplitude-positive-cap-parameter-transfer.md) keeps the same complete far-cap supersolutions on a larger rectangle. Their logarithmic bounds at the collar ends therefore remain $\zeta_S<1.276$ and $\zeta_N<3.043$. These include the distant caps and the constant channels.

New run **47714810046**, triggered by ce9c3aacd14a571d0b4dc9cc921b46546872ea1b, encloses this entire parameter box using the verified original cache. It uses 1024 closed half-angle root cells, 256 collar cells and 2048 root Liouville cells, and verifies that the old broad mean-$Q$ boxes contain the new means. All old Liouville potential/derivative bounds, the second through fourth angular derivatives required for the full-column argument, and the near-collar Taylor bounds still pass.

One old gate fails: the new direct southern upper endpoint for $|A_1-D_1|$ is $.0188882076114992\ldots$. Use $.018889$, not $.0188$. The optional Airy-limit moment calculation now takes the actual interval endpoint. The retained exact-moment bounds below do not use that failed gate.

[Principal receipt](../notes/2026-12-07-e68bc6c3-R508-locked-principal-cap-receipt.json) · [Liouville receipt](../notes/2026-12-07-e68bc6c3-R508-locked-turning-liouville-receipt.json) · [All gates](../notes/2026-12-07-e68bc6c3-R508-locked-local-coefficients-receipt.json)

## Whole natural forms at this point

Use the actual curvature-angle Sturm basis, $Ne_j=je_j$, and its high projection $P_J$. Let $D=D_0(L_0/q_0^2)$ be the exact radial reference on $[0,1/16]$ with a Dirichlet far end. Set
$$
 B_{\rm nat}=\widehat\Lambda_{\rm nat}-M_{C_1}-K_\Delta,\qquad
 T_j=\begin{cases}65536,&j<4096,\\D_j,&j\ge4096.\end{cases}
$$
$K_\Delta$ is the actual finite-frequency moment operator. All these objects use the same new parameter point.

Re-evaluating the established whole-form proof with the new coefficients gives zero-trace reserves greater than $.5418935323$ and $.5764684129$. The all-order radial majorants before normalization are less than $110.849933$ and $176.401519$. On $j\ge4096$ the normalized bounds are less than $.000021733$ and $.000172706$. Thus the whole-space bound remains $U=.00271$.

The calculation uses 4096 closed graded cells per collar, the existing ten genuine physical layers and the new local coefficients. Directed prefix accumulation performs the identical estimates once for all requested stopping points. For clarity the all-order raw majorant is
$$
 3\left[L\max(C_A^2/\alpha,C_D^2/d_{\min})
 +\frac{q_{\max}^2L^3}{2\alpha}+\frac1{\alpha L}\right]
 +\frac12\max(C_A+\|A_1\|,C_D+\|D_1\|)+q_{\max}L .
$$
Its denominator products are rounded down. All finite and high-order gates are checked separately.

The previous variational factorization and angular estimate therefore hold at this point:
$$
 G_{\rm nat}=T^{-1/2}(B_{\rm nat}-D)T^{-1/2}
 =R^{1/2}K_0R^{1/2}+G_a,\quad
 R\ge0,\quad\|R\|\le U,\quad\|K_0\|\le1 .
$$
$R$ is diagonal in the current Sturm basis and $G_a$ is self-adjoint. For $j\ge J_0$, $R_j\le p_{J_0}j^{-4/3}$ with the following strict upper numerators:

| $J_0$ | $d_Sp_{J_0}$ | $d_Np_{J_0}$ |
|---:|---:|---:|
|8192|2.741|4.355|
|16384|2.717|4.323|
|65536|2.560|4.282|
|262144|2.557|1.191|
|1048576|2.499|1.190|

Here $d_S=1.94$, $d_N=.939$. The unchanged metric lower bounds and the valid new mean-$Q$ intervals preserve $D_j\ge d_e\nu_j^{2/3}$. The complete angular columns satisfy $\|G_aP_J\|\le .64J^{-4/3}$ for $J\ge8192$. Their commutator proof uses precisely the derivative/potential bounds checked by the new run, and not the failed southern zeroth-order gate.

[Whole-form proof](../notes/2026-12-06-e68bc6c3-R498-whole-positive-cap-form-in-the-curvature-angle.md) · [Intermediate orders](../notes/2026-12-06-e68bc6c3-R508-complete-cayley-with-intermediate-angular-orders.md) · [New complete prices](../notes/2026-12-07-e68bc6c3-R520-locked-whole-cap-prices-receipt.json)

## Raw and genuinely gripped interfaces

Use the same radial Poisson trial $P$, extended by zero before the old polar cut. The positive Poisson excess in R519 is one of the nonnegative pieces of the variational majorant $R$. In this normalization,
$$
 0\le T^{-1/2}(\Lambda_P-\Lambda_{\rm nat})T^{-1/2}\le R.
$$
Its two-sided bilinear estimate gives
$$
 T^{-1/2}(B_{\rm raw}-B_{\rm nat})T^{-1/2}
 =R^{1/2}K_1R^{1/2},\qquad\|K_1\|\le\gamma_e,
$$
where $\gamma_S=.050162$, $\gamma_N=.037017$. Factoring through the quotient of the range of $R^{1/2}$ proves this statement even if $R$ is not invertible. No symmetry of $K_1$ is assumed.

For R521's two gripped designed responses one may instead take
$$
 \gamma_S=.05030,\qquad\gamma_N=.04673.
$$
Indeed an old-cut perturbation of norm at most $10^{-8}$, including its constant input and raw-coordinate conversion, adds at most $12084.61\cdot10^{-8}$ and $894275.42\cdot10^{-8}$ to the complete zero-turn relative form errors. The factors are then $\delta/(1-\delta)$. All exterior collar coefficients remain those above. The interior Hu metric is selected with the cap input; this statement does not assume an arbitrary fixed planted metric has the same Jacobi map.

Put $G=G_{\rm nat}+R^{1/2}K_1R^{1/2}$ and $A_0=T^{-1/2}DT^{-1/2}$. The natural $A_{\rm nat}=A_0+G_{\rm nat}$ is self-adjoint and its resolvent at $-i$ has norm at most one. The actual operator can be non-self-adjoint. The full-space Neumann identity gives instead
$$
 \|(A_0+G+i)^{-1}\|\le(1-\gamma U)^{-1}.
$$
For the gripped south/north maps these upper bounds are $1.000136332$ and $1.000126655$.

## Two halfweights and complete low-frequency return

Write $W_J=N^{1/2}P_J$. The radial factorization gives both left and right column bounds
$$
 \|W_J(G-G_a)W_J\|\le(1+\gamma)pJ^{-1/3},\qquad
 \|(G-G_a)W_J\|,\ \|W_J(G-G_a)\|
 \le(1+\gamma)\sqrt{Up}\,J^{-1/6}.
$$
The existing [dyadic two-halfweight proof](../notes/2026-12-07-e68bc6c3-R508-weighted-complete-cap-cayley.md) gives
$$
 \|W_JG_aW_J\|\le3.035J^{-1/3},\qquad
 \|G_aW_J\|,\ \|W_JG_a\|\le1.094J^{-5/6}.
$$
The single-sided estimates retain every output frequency.

Let $\mathcal R_B=(A_0+G-i)(A_0+G+i)^{-1}$, and let $\mathcal R_D$ correspond to $G=0$. Since $(A_0+i)^{-1}W_J=(1+i)^{-1}W_J$, the resolvent identity applied twice proves
$$
 \boxed{
 \|W_J(\mathcal R_B-\mathcal R_D)W_J\|
 \le [(1+\gamma)p+3.035]J^{-1/3}
 +\frac{\left[(1+\gamma)\sqrt{Up}\,J^{-1/6}+1.094J^{-5/6}\right]^2}{1-\gamma U}.
 }\tag{1}
$$
The squared norm of the two outer scalar resolvent factors cancels the factor two in the Cayley identity. For the non-self-adjoint middle term use the separate left and right column norms, each bounded as above. No high compression is inverted in place of the full cap.

Outward bounds in the gripped case are:

| $J$ | South, Sturm weights | North, Sturm weights |
|---:|---:|---:|
|8192|.224396|.392091|
|16384|.177585|.309785|
|65536|.109754|.194010|
|262144|.069115|.068226|
|1048576|.043230|.042969|

Each row's formula applies for every larger $J$ with its stated $p$.

## Actual locked labels

Let $\mathcal L$ multiply by the square root of the current curvature-angle density. In normalized period-$2\pi$ coordinates let $x=\varphi(y)$ map the true locked label to the current curvature angle, and set $U_\varphi f=\sqrt{\varphi'}f\circ\varphi$, $C=(1-\partial_y^2)^{1/2}$. The true R516 inverse-map bounds are
$$
 (m,M,B)_S=(.81348742,1.52339064,7.414657),\quad
 (m,M,B)_N=(.90493466,1.13516476,.474707).
$$
The current Liouville bounds are $M_{V,S}=2.519494$, $M_{V,N}=1.295743$. The $L^2$ unitary and $H^1$ derivative estimates, interpolated by the finite-section three-lines argument, yield
$$
 \|C^{1/2}U_\varphi\mathcal LP_JN^{-1/2}\|^2\le K_J,\qquad
 K_J=\left[J^{-2}+
 \left(M\sqrt{1+\frac{2M_V}{9J^2}}+\frac{B}{2mJ}\right)^2\right]^{1/2}.
$$
The adjoint has the same norm. Multiplying (1) by $K_J$ bounds the actual-label double weights of the transported high-Sturm portion of the complete error:

| $J$ | South, true-label weights | North, true-label weights |
|---:|---:|---:|
|8192|.341968|.445101|
|16384|.270581|.351662|
|65536|.167206|.220234|
|262144|.105290|.077448|
|1048576|.065855|.048777|

The internal projections are the actual cap Sturm projections. Their finite-dimensional complements must remain in the eventual Schur calculation; after changing angle they are not finite Fourier bands.

The full error is compact after the two halfweights. Indeed $R^{1/2}$ maps $L^2$ into the index space $H^{2/3}$. Dyadic summation of the left and right angular tail bounds gives that same property for $G_a$ and its adjoint. The resolvent identity therefore places each finite-column vector of the whole Cayley difference and of its adjoint in $H^{2/3}$. All complementary finite-rank parts have finite halfweighted norm; (1) makes their complements converge to zero in that norm. The actual change of angle is bounded on the two half-order spaces. This proves compactness without claiming a numerical actual-Fourier cutoff for the finite terms.

## Reproduction and the next boundary step

The directed sources are the [locked form envelope](../notes/2026-12-07-e68bc6c3-R520-locked-positive-cap-form-envelope.mjs), [prefix calculation](../notes/2026-12-07-e68bc6c3-R520-locked-polar-prefixes.mjs), [whole first-correction prices](../notes/2026-12-07-e68bc6c3-R520-locked-whole-first-prices.mjs), [all-order checks](../notes/2026-12-07-e68bc6c3-R520-locked-cap-majorants.mjs) and [raw halfweights](../notes/2026-12-07-e68bc6c3-R520-locked-raw-half-weights.mjs). The exported calculations were actually run in V8 at Q128/Q160 on the new local receipts and immutable metric. The original physical field was not rebuilt. The [replay entry](../notes/2026-12-07-e68bc6c3-R520-locked-whole-cap-replay.mjs) writes the two short receipts and their SHA-256 values. [Halfweight output](../notes/2026-12-07-e68bc6c3-R520-locked-raw-half-weights-receipt.json).

To reach the R518/R523 Frobenius normalization, separately pay the actual radial-curvature correction to $D_0$, the exact-moment correction, the two opposite order-zero shifts and the conformal principal change. Equation (1) does not combine different impedance conventions. Effective central remainders, the complete intermediate Schur complement, the real phase row, a sufficiently strong nonlinear zero and the final single-family geometry remain to be proved.
