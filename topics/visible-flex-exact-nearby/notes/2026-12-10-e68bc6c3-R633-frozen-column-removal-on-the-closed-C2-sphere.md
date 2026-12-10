# Removing the actual frozen column on a C² closed sphere, including after both grip insertions

This gives a quantitative compatibility estimate and an exact elimination for the [bounded R607 output](2026-12-10-e68bc6c3-R633-a-bounded-output-with-the-exact-physical-derivative.md). It uses only **first jets** in the material comparison. In particular it does not require the \(10^{-5}\) neighborhood in all second jets of the earlier physical profile. We also avoid assuming classical smoothness of the derived spherical metric across a C² seam.

Use the [R497/R501 reference](../results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) \(b\), and write \(V=2v,\ p=(v_\tau,v_\theta)/w,\ W=V-|p|^2\), \(r=\sqrt V\). The norm of the pair \(p\) is Euclidean. On the original material annulus require
\[
 |V-V_b|\le .0022,\qquad |p-p_b|\le .004,\qquad
 |\log(w/w_b)|\le .0011.                                      \tag{1}
\]
Only on this annulus is comparison to \(b\) required. Let the closed regular threefold sphere have C² \(g,v\), \(V,W>0\) in invariant notation, and rotation of order three fixing both poles. The surfaces here are before inserting the three asymmetry markers. Use
\[
 \gamma=V^{-1}(g-dr^2),\quad d\mu=dA_\gamma/(2\pi),\quad
 Z=-a_0\chi_b F_0,\quad 1.99947<a_0<2
\]
with the *original* taper and smoothed profile \(F_0=\tanh(H_0-h_0)\) of [R502](../results/R502-a-uniform-threefold-axial-field-and-two-energy-tests-for-the-physical-border.md). Continue the taper by zero on the two caps. Assume their total normalized \(\gamma\)-area is \(<.001\) and the continued \(F_0\) has cap Dirichlet energy \(<.001\), using \(d\mu\). These relaxed prices allow the two [actual gripped cap estimates](2026-12-06-e68bc6c3-R473-two-open-grips-and-positive-overlapping-cuts.md): their joint area is below .000051275, and the original smoothing collar and affine continuation give total energy below .000001. This use requires those donor and collar hypotheses. No cap profile is zeroed before smoothing.

Form the continuous scalar \({\cal K}=1-V^2 F/W^2\) with \(F=\det_g(\nabla_g^2v-g)-K_g W\). Set
\[
 e^j=\frac{w_b^2}{w^2}\frac{\sqrt{W_b}}{\sqrt W}\frac{V^2}{V_b^2},
 \qquad E={\cal K}-1-\kappa e^j Z.
\]
The product \(e^jZ\) is taken as zero on the caps. Suppose \(|\kappa|\le .000098\) and \(\|E\|_\infty\le10^{-6}\). Then
\[
                2.10\,|\kappa|\ \le\ 2.00153\int |E|\,d\mu .      \tag{2}
\]
In particular \(\kappa=0\) at a complete augmented zero. On the annulus \(E=V^2R/(w^2\sqrt W)\) for the **raw** frozen-column row \(R=-w^2W^{-3/2}F+\kappa b_b\); on the caps require the true equation for this zero conclusion. At simultaneous sewing use the corrected physical exterior and actual donors, not an intermediate receiving trial. Under the real output hypotheses, (1) of the bounded-output proof gives precisely that raw row at a zero. No output flow acts on the frozen profile here.

## Comparing the annulus without differentiating its Hessian

Use \(V_b>1.174,\ W_b>.6315,\ |p_b|<1.60\) from [R501](../results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) and [R503](../results/R503-the-physical-border-vanishes-at-every-complete-augmented-root-in-the-final-neighborhood.md). Thus \(|W-W_b|\le.015016\). The area density is \(\omega=w^2\sqrt W/V^{3/2}\). With \(a=.0022/1.174,\ b_1=.015016/.6315\),
\[
 |\log(\omega/\omega_b)|\le .0022+\frac{b_1}{2(1-b_1)}
                 +\frac{3a}{2(1-a)}<.018,\qquad |j|<.019
\]
where the last bound replaces \(3/2\) by 2. In particular \(|{\cal K}-1|<.000201\), since \(.000196/(1-.019)+10^{-6}<.000201\).

The conformally relevant matrix is \(G=I-pp^T/V\). Relative to \(G_b\) the two eigenvalues differ from one by at most
\[
 \frac{.004(3.204)+a(1.60)^2}{.6315(1-a)}<.029.
\]
Indeed \(\lambda_{\min}(G_b)=W_b/V_b\); compare the two outer products first and the denominators second. The Dirichlet tensor is \(\sqrt{\det G}\,G^{-1}\), so either relative energy factor is at most \(\sqrt{1.029/.971}<1.031\).

The 20,328 material boxes in R503 contain the reference on the annulus independently of the caps. Its annular mass is \(>1.9102551-.000052\), its absolute first moment \(<.084604\), its second moment \(>.60184146\), and its energy \(<1.644\). Here the original first moment interval already widens in both directions by the cap allowance, and the lower second moment adds no positive cap contribution. Thus its annular variance, defined by the infimum over *all* constants of the unnormalized square integral, exceeds .598. Taking this infimum **after** the lower density comparison, then adding the caps, proves
\[
 V_\gamma(F_0)>.598(1-.018)=.587236,\qquad
 {\cal D}_\gamma(F_0)<1.644(1.031)+.001<1.696 .
\]
The normalized \(\gamma\)-area where the frozen taper can differ from one is at most
\(.001+(.000208954+.000058640)/(2(1-.018))\) by R502's original half-unit prices on the reference. No near-isometry of the new cap scalar to an old one enters these inequalities.

## Smooth comparison, then C² passage

Approximate \(g,v\) in C² on the smooth marked material sphere by smooth metrics and scalars, averaging under the prescribed material order-three rotation. The action is smooth in the polar charts. Positivity persists by compactness. Put \(\gamma_i=(g_i-dr_i^2)/V_i\). For the smooth approximants the [spherical projection identity](../results/R482-the-northern-scalar-mean-row-follows-from-threefold-spherical-holonomy.md) gives \(K_{\gamma_i}=1-V_i^2 F_i/W_i^2\). The right sides converge **uniformly** to \({\cal K}\) by C² convergence. The metrics themselves converge in C¹. It is unnecessary to pass a classical curvature identity through a third derivative of the sewn scalar.

For all sufficiently large \(i\) the smooth metrics therefore meet R502's curvature pinching. Use its own axial field \(X_i\) and round coordinate \(Y_i\) for each metric, without passing these fields to a limit. The preceding strict variance, energy and taper estimates survive with infinitesimal errors since the fixed \(F_0\) belongs to \(H^1\). Write \(d\mu_i=e^{2d_i}d\mu_{R,i}\). Then
\[
 6e^{-.001314}V_{\gamma_i}-{\cal D}_{\gamma_i}>1.81,\quad
 \mu_{R,i}(\chi_b\ne1)<.0012,\quad \mu_i(S^2)<2.004.
\]
Indeed \(2|d_i|<.001314\); use the taper allowance with this density ratio. R502's round spectral comparison implies \(|\int F_0Y_i\,d\mu_{R,i}|>\sqrt{1.81/6}\). As \(\int |Y_i|d\mu_{R,i}=1\) and \(\|\operatorname{div}_i X_i+2Y_i\|_\infty<.00153\), the difference between the physical pairing divided by \(a_0\) and \(2\int F_0Y_i\,d\mu_{R,i}\) costs at most
\[
 2\big[(1-.020314)^{-1}-1\big]+.0024+
             .00153(2.004)/(1-.019)<.047 .
\]
Thus \(|\int e^jZ\,\operatorname{div}_i X_i\,d\mu_i|>
 1.99947(2\sqrt{1.81/6}-.047)>2.10\). This comparison uses the **fixed** modified profile, not a profile recomputed on the smooth approximants.

For completeness the smooth axial identity used here follows in the R502 coordinates \(e^{2f}(dH^2+d\phi^2)\): the integral of \(K\operatorname{div}(\partial_H)\) has integrand \(-2 f_H(f_{HH}+f_{\phi\phi})\). Integration over the periodic angle followed by \(H\) gives the difference of the two endpoint integrals of \(-f_H^2+f_\phi^2\), zero by regularity of the two poles. The constant curvature term pairs to zero separately. Apply this to each \(K_{\gamma_i}\), subtract \(1+\kappa e^jZ\), and use \(\|\operatorname{div}_i X_i\|_\infty\le2.00153\). Uniform convergence of curvature and convergence of measures now prove (2).

## Relation to the actual real material tube

One sufficient input for (1) is
\[
 |v_A-v_b|,\quad |\log(w_A/w_b)|,\quad
 |(d v_A-d v_b)/w_b|_{\mathbb R^2}<10^{-5}
\]
followed by the eight real scalar and three real metric slots of the bounded output at .001. Indeed the new pair differs from \(p_b\) by less than
\[
 1.60\,\frac{.00101}{1-.00101}
 +\frac{10^{-5}}{1-.00101}+\frac{\sqrt2\,.001}{1-.001}<.004 .
\]
For the R607 anchor the first allowances follow directly from its [real interpolation](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md): the quintic first derivatives are below \(3.530\,10^{-11},1.296\,10^{-12}\) before division by \(w_b>.00972\), the narrow first slots are below \(3.300\,10^{-9}\), the held field uses \(|\xi|<2.171\,10^{-7}, |d_1'|\le7/2048, |d_1|\le(7/2048)^2, |A_3|\le2.32, |D A_3|\le.789,\ w_b>1.58\) there. The two [polar lifts](2026-12-08-e68bc6c3-R606-explicit-polar-family.md) are supported on width \(2^{-16}\); even their quoted .000159 radial Hessian times this width with the frame factors costs far less than the remaining first-jet allowance. For example in the indicated frame \((L_\tau/w)'=w H_{ss}(L)\) starts at zero, and \(w<1.726\); a factor two covers the tiny metric normalization changes. In particular the full radial change \(|(v_A-v_b)_\tau/w_b|\) is below \(4\,10^{-8}\) and the full value change below \(10^{-8}\) from the same inputs. The log-radius change is below \(10^{-10}\) and \(|u_A-u_b|<10^{-8}\) by \(|g_{\rm control}|\le1.235,\ |g_{\rm control}'|\le24.2\) and the displayed pulse and amplitude bounds.

To see the angular allowance without relying on any differentiation of a real pointwise trace bound, [R608](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) gives \(|C_A-C_b|<.000010\) including both full polar lifts. Use \(D^2v=w^2(1+C)-u v_\tau\), the preceding radial change, \(w_b>.00972,\ |u_A|<5,\ |C_A|<12.252,\ |(v_b)_\tau/w_b|<1.511\). Even with all maxima taken separately, \(|D^2(v_A-v_b)|/w_b^2<.00004\). The elementary real difference quotient estimate \(\|Df\|_\infty\le2\sqrt{\|f\|_\infty\|D^2 f\|_\infty}\) on each periodic circle now gives the asserted \(10^{-5}\) first-jet margin.

The implication concerns *any* actual closed root in this domain. The selected 355-plus-two linear response is not itself a closed root. Nor does (2) establish a solution of the forced equation on the collar-source ball.

[Exact rational comparisons](r508_physical_material_integral/r633_closed_profile_comparison.py)
