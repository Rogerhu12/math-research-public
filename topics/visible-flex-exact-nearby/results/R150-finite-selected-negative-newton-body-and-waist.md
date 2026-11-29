# R150 finite. The selected negative Newton summand, including its measured signed waist

**Proved.** Fix the same implicit $\delta_*$, exact $\eta_0$ and repaired $Q_0+\delta_* Z$ as [ASQ26](R149-supplement-correlated-base-to-selected-negative-Newton-response.md). Use the full physical backward operator $\mathcal V_*$ at the selected member, with zero root trace and zero independent impulses. Put $h_*=\mathcal V_*(-f_{\delta_*})$. Its ordinary physical state satisfies
$$
 \sup_{0\le r\le r_*}\|h_*(r)\|_{L^2_\phi}<9.657\,10^{-7},\qquad
 \sup_{c\le r\le r_*}\|h_*(r)\|_{L^2_\phi}<1.152\,10^{-7},\qquad
 \|h_*\|_{L^2_rL^2_\phi}<4.620\,10^{-7}.
$$
Here $c=2333968743003/10^{13}$ and the true $r_*$ ranges over the original bracket. For the fixed full ASQ27R trial $L$, the same bounds $4.620\,10^{-7}$ and $9.657\,10^{-7}$ also bound $\|h_*-L\|_{L^2_rL^2_\phi}$ and $\|h_*(0)-L(0)\|_2$, respectively. All higher frequencies of the **response** and the original even mean are present. These estimates depend only on completed records; they do not require the subsequent finer row-by-row computation.

## Original completed trajectory and exact endpoint

Run [46152299586/1](https://github.com/Rogerhu12/math-research-public/actions/runs/46152299586) computed both [ASQ27](R149-supplement-fixed-affine-negative-Newton-trajectory-and-flat-quadrature.md) targets on 3073 original cells and 3550 analytic subcells, with science checkout `eeff9a433b878a5d2a4462df6a8f49576a30a447`. The [scientific record](../notes/fixed_negative_Newton_checkpoint_ci/run-46152299586-1/fixed-negative-Newton-trajectory.json) is 14272 bytes, SHA256 `64f6aa13c0d528f54ceda6744be66d825c43d11dc3fded6c83a2a6bcef61350f`; the [execution](../notes/fixed_negative_Newton_checkpoint_ci/run-46152299586-1/execution.json) is 26857 bytes, SHA256 `c348503bcab66f2c44399767ebd9f51e5d58523f13d330e2054d9bb7d7362d01`. Each of its 3550 residual integrals used the analytic fallback. None of its trial mass integrals did. The whole degree-eight trial, 49330800 bytes, has SHA256 `8f91157b1bf8a54eb55c69f9343852c7746daee14227955e7224649f30701ecf`. The published raw error upper at the waist is approximately $4734.699804$, and the published selected-body upper is approximately $1744.426667$. Its `body_below_2e_minus14` is false.

Decode the original `complete_suffix.physical_trace_f64_le_base64` as 193 little-endian binary64 dyadics in the original orthonormal order (96 odd, one even mean, 96 even nonzero). Its 1544 bytes have SHA256 `7a12b284f42755814363e75999f76409a8b0a1feca0c173518e6d2d911996d6b`. Direct integer addition gives
$$
 \|L(0)\|_2^2=2^{-304}\,
 8359906270668758667256409745445436520651406353540742763411959760956,\qquad
 L_{96}(0)=-6140808913236595\,2^{-100}
$$
with zero-based indices, hence $\|L(0)\|_2<5.065\,10^{-13}$. To verify the integer sum, write each dyadic as $m2^p$ by reading its sign, 11-bit exponent and 52-bit mantissa. For each nonzero entry accumulate $m^2\,2^{2(p+152)}$. The normalized exponent of the least such entry is at least $-152$ in the convention in which a normal mantissa includes its leading bit. The stored strict/root/bracket quadratic masses are below $1.175\,10^{-26}$, $2.435\,10^{-31}$ and equal to zero, respectively. Using the original full decimals (strict $<1.174583\,10^{-26}$, root $<2.434374\,10^{-31}$) yields $\|L\|<1.084\,10^{-13}$. The actual selected-operator change on this trial alone costs $<1.643\,10^{-18}$ in body and $<4.723\,10^{-18}$ at the waist. Indeed use [ASQ27.3](R149-supplement-fixed-affine-negative-Newton-trajectory-and-flat-quadrature.md) with $\epsilon_S=d\sqrt{1.175\,10^{-26}},\ \epsilon_R=10.484d\sqrt{2.435\,10^{-31}},\ \epsilon_B=0$, $d=1.049107\,10^{-5}$, omitting the separate source-change term when estimating this one operator difference.

## Physical compression of the full finite source, before propagation

Let $h_b=\mathcal V_*(-f_0)$. For the raw unscaled source on the old row containing $r$, let $a_u,a_v$ denote its two complete Wiener norm bounds in [CRA.4](R133-supplement-actual-complete-core-residual-restriction-and-selected-ordinary-source.md) and put $S(r)=|\alpha|(a_u^2+a_v^2)^{1/2}$. Specifically, the immutable [CRA science source](../scripts/fourfold_codazzi_complete_core_residual_restriction.py), function `restrict_core`, reads `r["complete_residual_A0"][k]` for each $k=U,V$ and adds the intersection width times the square of that stored directed upper. Its output bounds the integral of these **Wiener row envelopes**. The original [Fourier evaluator](../scripts/fourfold_codazzi_moving_continuous_residual.py), function `full_moving_residual_norm`, sums `wiener_upper(column)` over all radial powers, and adds `poly.error`, for each `complete_residual_A0` bound. These are coefficient $\ell^1$ norms before any angular $L^2$ estimate. The actual raw core record gives
$$
 \int_0^{9/10}S(r)^2\,dr < F^2,\qquad F=4.848887794\,10^{-8}.
$$
Here $\alpha$ has already been applied exactly once. On a real Fourier pair $j,-j$ with total Wiener mass $b=2|\widehat z_j|$, its $H^{1/3}$ norm equals $(1+16j^2)^{1/6}b/\sqrt2$. The physical mean of the even component has gain one. Since the raw source has $|j|\le96$, every one of these gains is less than $K=5.14$ (check $8K^6>1+384^2$). Triangle over the pairs and then the Euclidean sum of the two components show that the full raw root source has $H^{1/3}\oplus H^{1/3}$ norm at most $K S(r)$. Its strict ordinary norm is at most $S(r)$. In particular, this uses Wiener mass on the source and does not assign a parity gain to an arbitrary $L^2$ input.

The piecewise constant repair has zero ordinary derivative and cancels the exact old seam jumps. By CRA.5 and CRA.6 its ordinary source has the pointwise bound
$$
 d_0=883(3.861\,10^{-18})+155(1.970\,10^{-17})=6.462763\,10^{-15}.
$$
Its support also ends at $96$. Use the ordinary-to-$H^{1/3}$ gain $W=7.269$ on this repair, without treating the ordinary norm as a Wiener norm.

## Simultaneous body and waist on the selected physical flow

Use [NRO.1–2](R149-supplement-ordinary-negative-response-from-the-strong-positive-root.md) with strict propagator $U=8.22$, root propagator $C=6.531704$, root-impulse body cost $A=25.943$ and maximum root length $R=1/200$. Put $D_s=cU/\sqrt2$. On the two disjoint radial intervals $[0,c]$ and $[c,r_*]$ the squared $L^2_r$ budgets of **the same $S$** sum to at most $F^2$. Integrate the full physical propagator, using Cauchy–Schwarz on these input budgets. At the waist and in the ordinary body this gives, respectively,
$$
 \|h_b(0)\|_2
 \le U\sqrt{c+C^2RK^2}\,F+(Uc+UCRW)d_0,\qquad
 \|h_b\|_2
 \le \sqrt{D_s^2+A^2RK^2}\,F+
       (D_s\sqrt c+ARW)d_0 .
$$
The strict Cauchy propagator bound is valid on every subinterval, so the first line bounds $\|h_b(r)\|_2$ at every strict radius as well. At every genuine root radius Cauchy instead gives $C\sqrt R K F+CRW d_0$. All integrals can end at the true root. Restricting the upper bound to its full bracket incurs no missing interval.

ASQ26.1 adds $1.019\,10^{-15}$ to the body and $2.12\,10^{-15}$ to the waist. The second term also controls each strict endpoint: in ASQ26.5 its strict-domain length and ordinary input norm can only decrease on shortening the interval. On the root interval the full parameter transfer instead costs at most $C\sqrt R(7.269\cdot7.59\,10^{-17}+1.176\,10^{-19})$ by ASQ26.4 and its strong high-source bound. For direct scalar checks, the two source coefficients in the preceding display are $<19.915$ and $<9.527$; the two repair contributions are $<2.51\,10^{-14}$ and $<1.04\,10^{-14}$ in the same order. Even **after** adding the measured trial bounds at the waist and in the body, these yield the claimed strict inequalities. This argument derives an independent enclosure of the same signed trial error. It leaves the original ASQ27R upper endpoints and false small-body gate intact.

Finally take the complete linear physical receivers in [ASQ22](R149-supplement-small-true-Theta-reception-of-the-negative-parameter-defect.md) on $h_*(0)$, or on the signed error $h_*(0)-L(0)$. Keeping the same order of density, primitive and inverse, their norms are bounded by

| Receiver | Upper bound |
|---|---:|
| $x$ | $2.424\,10^{-7}$ |
| $P_{\ge97}x$ | $2.415\,10^{-8}$ |
| $\Theta x$ | $4.404\,10^{-7}$ |
| $T^{-1}\Theta x$ | $4.414\,10^{-7}$ |
| Each original characteristic mean, separately | $6.577\,10^{-7}$ |

These follow by multiplying the common $9.657\,10^{-7}$ by $.251,.025,.456,.457,.681$. The finite labels bound the known source only. The forced response includes the full PDE tail. The estimates here do not supply independent root, positive, interface, boundary, height or world data or reconstruct a matched closed surface.
