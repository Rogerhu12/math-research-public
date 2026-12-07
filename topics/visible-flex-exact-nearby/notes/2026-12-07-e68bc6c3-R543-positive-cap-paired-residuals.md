# Positive-cap flux residuals for the order-eight through order-twenty-four designs

Both fields of [R540](../results/R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md) equal $v_b+q_m$ on the positive annuli, with the original metric, $m=3,7$. Use the material probability measure $d\theta/(2\pi)$ and let $t=\sigma(\tau-\tau_e)$ increase from a turning circle toward its pole, $\sigma=-1,+1$ respectively. The degree-96 field $v_b$ has the state hash beginning `27cddcef` specified in [R542](../results/R542-complete-positive-cap-coercivity-at-both-physical-double-locks.md). This note gives a complete-cap error bound for compact trial columns and an effective change-of-coefficients estimate for both current fields. The finite-element values in the last section are numerical.

## A paired error bound

Write $b=-B_{\theta\theta}$, $M=B_{s\theta}$, $A=b/W^{3/2}$, $c=\sigma M/b$, $D=1/(w^2 b\sqrt W)$ and $V=(2k+3w^2F/W)/W^{3/2}$. On the support $0\le t\le1.25$ one has $\chi=1$. The bilinear density of the positive-cap equation there is
$$
 A(\partial_t+c\partial_\theta)h\,\overline{(\partial_t+c\partial_\theta)z}
     +kD\,h_\theta\overline{z_\theta}-Vh\bar z.
$$
Extend a trial $h$ and an auxiliary flux $P$ identically by zero before reaching the old polar cut. Assume $h,P$ are continuous and piecewise smooth in $t$, smooth in $\theta$. A jump in $h_t$ is allowed. Define
$$
 s=A(h_t+c h_\theta)-P,\qquad r=P_t+\partial_\theta(cP+kD h_\theta)+Vh .
$$
Let $\|\cdot\|_0$ be the natural energy on zero-turn tests from [R542](../results/R542-complete-positive-cap-coercivity-at-both-physical-double-locks.md). The same-turn zero-test residual for both the adjoint and the forward raw cap has norm at most
$$
 R(h,P)=\left(\int\|s/\sqrt A\|_2^2\,dt\right)^{1/2}
    +\int L(t)\{\|r\|_2+z_{\max}\|s\|_2\}\,dt ,
$$
where one may take $z_{\max}=1.276,3.043$, $m^{-1}=2.49,4.30$, $E=1.00002,6.80$, south and north in order, and
$$
 L(t)^2=24.1E\min\left\{\frac{e^{(1+2z_{\max})t}-1}{1+2z_{\max}},\ m^{-2}(e^t-1)\right\}.
$$
In particular there is no factor involving $1/k$ at the simple turning circle.

Indeed $f$ is the positive radial supersolution normalized to one at the small cut, $m\le f\le1$, $|(\log f)'|\le z_{\max}$. The ground-state identity controls the squared $L^2$ norm of $f\sqrt A(\partial_t+c\partial_\theta)(z/f)$ by $\|z\|_0^2$. Along its flow with Jacobian $J_t$, the true identity is $Q(t)J_t=Q(s)J_s\exp\int_s^t H$ with $Q=wb/\sqrt W$, $H=\sigma(u B_{ss}/B_{\theta\theta}+F v_\tau/(B_{\theta\theta}W))$. For $0<s<t$ the upper bound for $\int_s^t H$ is the negative-portion budget in the reversed cut-to-turn clock of [R544](../results/R544-the-complete-raw-polar-graphs-at-both-moderate-double-locks.md). The entire unfavorable portion is bounded by positive integrals, so the same number bounds every subinterval. The two exponent losses are $.000002000,1.913367853$. Cauchy–Schwarz for $z/f$ along each flow gives a squared trace constant bounded by the supremum of
$$
 \int_0^t \frac{f(t)^2}{f(s)^2}\frac{J_t}{A(s)J_s}\,ds
 =\int_0^t \frac{f(t)^2}{f(s)^2}
   \frac{w(s)W(s)\sqrt{W(t)}}{w(t)b(t)}e^{\int_s^t H}\,ds.
$$
Use $W<4.425$, $b>.38822$, $|u|\le1$, $f(t)/f(s)\le\min(m^{-1},e^{z_{\max}(t-s)})$ to obtain $L(t)$. Thus $\|z(t)\|_2\le L(t)\|z\|_0$. Integration by parts with $P$ then gives the zero-test residual as the sum of the two pairings with $sf(\partial_t+c\partial_\theta)(z/f)$ and $\{(f'/f)s-r\}z$. Radial jumps of $P$ vanish, as do the test at the turn and the trial and flux at the far end. Density extends both formulas to the complete energy space.

If $\mathfrak b$ is the full raw form and $\Lambda$ its actual turning response, two such columns give
$$
 \left|\langle\Lambda h(0),g(0)\rangle-\mathfrak b(h,g)\right|
 \le R(h,P)R(g,P_g)/(1-\delta),\qquad
 \delta_S<.047797,\quad\delta_N<.036196 .
$$
To prove this let $B$ be the raw zero-turn realization on the natural Riesz space. Its inverse has norm at most $1/(1-\delta)$ by R544. The exact trial is obtained by subtracting $B^{-1}\mathfrak b(h,\cdot)$ on that space. The graph error is its pairing with the independent adjoint residual $\mathfrak b(\cdot,g)$. The additional nonsymmetric raw form has zero pairing whenever one argument is one of the compact columns. All intervening angular orders and both regular inner caps remain in $B$.

## Both moderate fields from the base computation

Fix the same physical functions $h,P$ when changing $v_b$ to $v_b+q_m$. In the following table each entry is an upper bound for the absolute coefficient change throughout the two active collars.

|Coefficient|Uniform cost|
|---|---:|
|$A,\ Ac$|$4.502\,10^{-9},\ 2.384\,10^{-9}$|
|$c,\ c_\theta$|$1.022\,10^{-8},\ .000260948$|
|$kD,\ (kD)_\theta$|$2.126\,10^{-8},\ .000602440$|
|$V,\ Ac^2+kD$|$5.174\,10^{-7},\ 5.151\,10^{-8}$|
|$|\Delta A|/\min A$|$1.080\,10^{-7}$|

For example, the increments of $s,r$ are bounded in $L^2(d\theta/(2\pi))$, respectively, by
$$
 |\Delta A|\|h_t\|_2+|\Delta(Ac)|\|h_\theta\|_2,\qquad
 |\Delta c_\theta|\|P\|_2+|\Delta c|\|P_\theta\|_2+
 |\Delta(kD)_\theta|\|h_\theta\|_2+|\Delta(kD)|\|h_{\theta\theta}\|_2+
 |\Delta V|\|h\|_2 .
$$
For $\mathfrak b(h,g)$ one uses the four entries $\Delta A,\Delta(Ac),\Delta(Ac^2+kD),\Delta V$ against the corresponding first derivatives and zero orders. For its $L^2$ coefficient $1/\sqrt A$ use the actual bound $<4.897$ and the relative $A$ entry when transferring the base $s/\sqrt A$ term.

Here are details of the outward arithmetic. The R542 two-jet fees are $\epsilon=1.006\,10^{-9}$, $e_W=7.012482\,10^{-11}$, $e_F=1.824046\,10^{-8}$. The perturbations of $b,M$ have physical frequencies at most $21$, hence their first angular derivatives are bounded by $21\epsilon$. In the base Möbius variable $y$ the corresponding degrees are at most $98,97$, and $|dy/d\theta|<7.53$. Real Bernstein gives $|(b_b)_\theta|<5554$, $|(M_b)_\theta|<835$. The exact identity $W_\theta=-2(v_\tau M+v_\theta B_{\theta\theta})$ gives $|\Delta W_\theta|<7.164\,10^{-9}$. Apply the mean value inequality on the full segment using $b>.38822,\ W>.63157,\ |M|<1.142,\ b<7.526$, and differentiate $c=\sigma M/b$, $kD=K/(b\sqrt W)$. For the latter the absolute first derivative bounds of $f=1/(b\sqrt W)$ are $b^{-2}W^{-1/2}, b^{-1}W^{-3/2}/2$; its three second derivative bounds are $2b^{-3}W^{-1/2}, b^{-2}W^{-3/2}/2,3b^{-1}W^{-5/2}/4$. For the potential one bounds $\Delta(F/W^{5/2})$ by $e_F/W_{\min}^{5/2}+(5/2)|F_b|e_W/W_{\min}^{7/2}$ using difference of the exact endpoint products. The [integer source](r508_physical_material_integral/finite_cap_form_transfer.mjs) and [outward values](r508_physical_material_integral/finite_cap_form_transfer_receipt.json) give the remaining products. No high angular derivatives of a newly reconstructed $q_m$ are assumed.

## Numerical design

The [finite-element generator](r508_physical_material_integral/finite_cap_response_design.py) uses 259 radial elements, 64 angular cosine orders in the Möbius coordinate and 480 angular points. It uses a spherical inner boundary comparison to design the trial functions of the base field. The complete variational proof above allows any trial, including one with this origin. The refined projected $10,13$ blocks have diagonal/cross entries $(16.663099,20.012702,-.751312)$ south and $(3.397072,3.938985,-.149764)$ north. All 17 incident orders $8,\ldots,24$ are recorded in the [design reference](r508_physical_material_integral/finite_cap_response_design_reference.json). To construct compact columns, multiply their angular coefficients by the quintic smooth cutoff falling from one to zero on $[.55,1.25]$. In the preliminary floating [independent flux diagnostic](r508_physical_material_integral/finite_cap_flux_residual.py), the sampled values of $R$ on the $10,13$ columns were $.04842,.05482$ south and $.05097,.02105$ north. These samples leave the continuous numerical enclosure of these particular columns open. The independent raw interface bound, the analytic trace estimate and the coefficient transfer above already hold on the two actual fields.

## Full output of one column

The same residual fields give an error estimate on the entire conormal. Let $P_g$ be any bounded linear extension of turn data $g$ which vanishes at the old polar cut. Write $\mathcal E$ for the current natural form, $B_f$ for the boundary multiplier from the ground-state transform at the turn, and
$$
 G(g)^2=\mathcal E(P_g,P_g)-\langle B_f g,g\rangle .
$$
Define
$$
 M(t)^2=51.5E e^t\min\{m^{-2},e^{2z_{\max}t}\}.
$$
For the true raw turning Dirichlet-to-Neumann operator and every test trace in $H^{1/3}$,
$$
 |\langle\Lambda h(0)+P(0),g\rangle|
 \le R(h,P)G(g)+\|g\|_2\int M(t)(\|r(t)\|_2+z_{\max}\|s(t)\|_2)\,dt .
$$
All quantities multiplying $R$, $r$ and $s$ use the same actual cap as the Dirichlet-to-Neumann operator.

Indeed let $z$ extend $g$ by the natural equation. The raw adjoint extension is $z+d$, where $d$ has zero trace at the turn. The nonsymmetric perturbation observes only the old polar cut. There $z$ and $z-P_g$ have exactly the same trace, so by R544
$$
 \|d\|_0\le\frac{\delta}{1-\delta}\|z-P_g\|_0,\qquad
 \|z-P_g\|_0^2=\mathcal E(P_g,P_g)-\langle\Lambda_{\rm natural}g,g\rangle .
$$
The two summands $z,d$ are orthogonal for $\mathcal E$. Since $\delta/(1-\delta)<1$, the energy $\mathcal E(z+d,z+d)-\langle B_f g,g\rangle$ is bounded by $G(g)^2$. Its ground-state identity bounds the same transported derivative as above. The inhomogeneous initial trace contributes
$f(t)\sqrt{\sup J_t}\|g\|_2/f(0)$ to $\|(z+d)(t)\|_2$. The density identity gives $J_t=Q(0)\exp(\int H)/Q(t)$, with
$$
 \frac{Q(0)}{Q(t)}\le e^t\frac{7.526}{.38822}\sqrt{\frac{4.425}{.63157}}<51.5e^t .
$$
The old-cut forcing for $h,P$ is identically zero. Integrating their residual against $z+d$ leaves the turn term $-\langle P(0),g\rangle$ and the two bulk bounds above. This estimate contains no Fourier projection on $g$.

## Continuous quadrature

The [directed metric primitive](r508_physical_material_integral/positive_cap_trial_metric.mjs) anchors each active collar at its own true turn radius. It covers the full active intervals and stores temporary Taylor rows in either orientation. The [Bernstein trial generator](r508_physical_material_integral/finite_cap_trial_fields.py) produces shared endpoint coefficients for the trial and an auxiliary scaled flux, with exactly prescribed cosine trace and exact outer zero. Write $J=w^2$, $C=J B_{\theta\theta}<0$, $M=J B_{s\theta}$, $T=JW$, $f=J^2 F$, $p_0=\sqrt J/T^{3/2}$. The trial scalar $h$ and the flux numerator $L=P/p_0$ have degrees $64,144$ in $y$ and piecewise degrees $8,5$ in $t$. For transfer between the two physical fields keep the physical trial flux $P$ computed with the base $p_0$. The [$4096$-node enclosure](r508_physical_material_integral/verified_finite_cap_trial.py) uses
$$
 s=p_0(-C h_t+\sigma M h_\theta-L),\qquad D_1=-\sigma ML-kT h_\theta,
$$
$$
 r=\frac{p_0}{C^2T}
 \bigl\{C^2[(L_t+\sigma uL)T-\tfrac32\sigma T_\tau L]+CT(D_1)_\theta-
 (C_\theta T+\tfrac32 CT_\theta)D_1+JC^2(2kT+3f)h\bigr\}.
$$
Thus the base numerator of either residual is a finite trigonometric polynomial in $y$. The signed energy of $h,g$ has weight $p_0/(CT)$ and finite numerator
$$
 -C^2T h_tg_t+\sigma MCT (h_tg_\theta+h_\theta g_t)
 -(M^2+kT)T h_\theta g_\theta-JC(2kT+3f)hg .
$$
Here the integration weight includes $3/(dy/d\theta)$ in the normalized $y$ variable. Every unsquared numerator has degree below $664$ by the actual degree-$96$ scalar and first, second and third physical angular derivative degrees $97,98,99$. On the entire base strip $|\Im y|\le .045$ the existing full-field enclosure gives $\Re W>.568$, $-\Re(C/J)>.243$. On the active collars $w>.27$, by $|u|\le1$ starting from the known two turning radii. Every quadrature weight of these formulas, including the weights for squared residuals, is analytic there and bounded by $10^{18}$ from these denominators. For a polynomial $A$ of degree $\le664$, the discrepancy in its $|A|^2$ quadrature with such a weight is at most
$$
 (4\cdot664+1)\frac{2\cdot10^{18}e^{-.044(4096-1328)}}{1-e^{-.044\cdot4096}}\,\|A\|_{L^2(dy/2\pi)}^2 <10^{-25}\|A\|_2^2 .
$$
This follows by summing the aliased weight coefficients and using $|(\widehat{|A|^2})_j|\le\|A\|_2^2$. For a single signed numerator replace $\|A\|_2^2$ by $\|A\|_2$. The unweighted squared norm has exact trapezoidal quadrature. The time enclosure treats each material, metric and trial seam explicitly. A single common cubic Taylor variable retains cancellation between the terms of a residual on a closed radial cell. At the tiny seams whose position uses the exact turn, both adjacent polynomial extensions are enclosed. The compact first and last trace are also included. Only the actual computed continuous receipts determine how close each column is to its full-cap conormal.

## A change in turn Dirichlet data

For any two turn traces $e,g$ choose extensions vanishing at the old cut, with energies $G(e),G(g)$ as above. One has
$$
 |\langle(\Lambda_{\rm raw}-B_f)e,g\rangle|\le G(e)G(g).
$$
Indeed the natural positive excess of energy has norm $\sqrt{\langle(\Lambda_{\rm nat}-B_f)e,e\rangle}$. The complementary energy of the trace-zero correction equals the difference between $G(e)^2$ and the square of this norm. The difference of the raw and natural forms has the product bound $\delta/(1-\delta)$ on these complementary norms, by elimination in the complete zero-turn space. Apply Cauchy–Schwarz to the two complementary energies and use $\delta/(1-\delta)<1$. R542 also gives $\|B_f\|_\infty<1.72$.

Use $P_g=(1-t/\ell)_+g$ for $0<\ell\le1.25$. On the active collars $2A<30.1$ and $(2Ac^2+kD)/3<7.19$ since $b<7.526,\ |M|<1.142,\ |K|<2.477,\ W>.63156,\ b>.38822$. The unfavorable part of $-V$ is at most $3w^2|F|/W^{5/2}$ there, since $k\ge0$. The turning radii, $|u|\le1$, and $|F|<2.013\,10^{-8}$ imply that this is below $.001$ on the active collars. Consequently
$$
 G(g)^2\le (30.1/\ell+10.1\ell+1.72)\|g\|_2^2+7.19\ell\|g_\theta\|_2^2 .
$$
This intentionally loose bound suffices for the finite Fourier tails. If $b_j$ are physical-scalar cosine coefficients in the Möbius coordinate $y$, then $\|g\|_2^2\le2.51\,(\sum b_j^2+b_0^2)/2$ and $\|g_\theta\|_2^2\le22.59\sum j^2b_j^2/2$. The latter estimates follow by changing variables before integration, including the factor three in the physical derivative. The [trace checker](r508_physical_material_integral/finite_cap_trace_error.py) includes the shift to the exact turning time by evaluating the full two-row cubic Hermite polynomial there, and adds the entire finite tail through degree $268$ to the first-row truncation error.

For the physical-wave designs the signed energy and the two residual numerators have maximum degrees $518$, $162$, $552$, respectively, since $h$ has degree $64$ and $L$ degree $144$. For the $2048$-point rule use $|\Im y|\le .044$, where the coordinate weight has modulus $<2.6$. The complex weights multiplying $E^2$ are bounded by $26J^{-2}$ and the one multiplying $R^2$ by $13000J^{-8}$, using $-\Re(C/J)>.243$ and $\Re(T/J)>.568$. For example the latter bound follows from $2.6/(.243^4\, .568^5)<13000$. The signed energy weight is bounded by $2.6/(.243\, .568^{5/2}\, .27^6)$. Summing the aliased Fourier coefficients by the preceding geometric series at degrees $162,552,518$ gives the respective costs $10^{-24}J^{-2}$, $6.4\,10^{-11}J^{-8}$ times the flat squared numerator norms, and $10^{-17}$ times the flat unsigned $L^2$ norm of the signed numerator. These are the smaller-grid bounds used in the complete-column computation.
