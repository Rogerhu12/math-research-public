# Regularity of the ten-variable shooting solution and its physical shell parameters

In the full closed $m=3$ tube of [R549](../results/R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md), the derivative of the entire nonlinear material operator differs from its original smooth-state derivative $L$ by less than $.000083366$ in the R512 product norm. The domain uses all radial $H^1$ directions in $E_3$ and the coordinates $(16\,\delta\eta,\delta\kappa)$, and the range uses the corresponding weak rows and both gauges. Consequently the exact R549 zero is unique in this tube, its full radial inverse costs less than $28621$, and it lies on a local $C^1$ graph of actual radial solutions over the two moderate physical shell parameters $(x,y)$. The width of this parameter graph and its two phase values away from the original smooth field require separate estimates.

## Variation of both independent weak directions

Let $h$ be any smooth displacement in the closed tube. Test $D\mathcal N(X_0+h)-L$ on an independent unit material product direction $(k,\mu,\sigma)$ and a unit output test. In the [directional Taylor bound](2026-12-07-e68bc6c3-R539-true-newton-remainder.md) the coefficients of the gradient matrix, $2k_{\rm metric}J$ and the differentiated metric row were bounded by $t$ times explicit state-change bounds. At $t=1$ multiply by $\|k\|_{H^1}\le1$ or $|\mu|\le1/16$ in place of $E$ or $E/16$. Thus the three corresponding operator costs are exactly bounded by twice their R549 recorded prices divided by $R=3.63\,10^{-9}$. For the complete $N=w^2FJ$ difference use the same unprojected divergence test; its multiplier now uses $k,\mu$ in place of the state $z,\delta\eta$ while the integrated density difference still acts on the bounded displacement $h$. The multiplier and its first derivative bounds divide by $R$; integration of the density variation up to one leaves the full first difference in place of its averaged value. The part with $N_0$ and the two explicit endpoint fluxes obey the same factor $2/R$ as an upper bound. This gives an interior cost $<.000041075$ and a separate two-cut density-flux cost $<.000000001$. This step uses full angular $H\phi$ before any projection. The material gauges and the frozen exterior column are linear.

## A response bound for arbitrary incoming traces at these caps

Keep the R484 weight $1.01^j$. The normalized high derivative bound $Y=\|z_{\theta\theta}\|_2/w_c^2$ and $A=1.031\sqrt{6}\,Y$ are the R549 tube bounds at each actual cut. On the complex state line of radius $4000$ the full angular trace size is bounded by $.00131+4002A/(.633\cdot2.06)$, strictly below $.002750$ at the south and $.002856$ at the north. The homothety exponent $4000|\gamma|$ is below $.00000113$. The physical mean after homothety changes by less than $.00003$. These leave the same analytic R514 mean disk and R484 full nonlinear cap as in R549. Here the state direction is $h$; the following test function $k$ is arbitrary in the physical incoming four-mode trace space.

Let $\mathscr Dk=\pm|D|k^\circ$ with the sign adapted to each cut. Uniformly on the complex line,
$$
 \|(DP_{w_\zeta}(v_\zeta)-\mathscr D)k\|_{L^2(d\theta/(2\pi))}
 <.683774\ \|k\|_{H^{1/2}} .
$$
Indeed the R484 angular correction has $L^2$ price $.0431/(3\sqrt2)$ and the scalar mean correction costs $.0141/.9997$, both multiplying $w\rho |d_0|\|U_k\|$. Their outputs are orthogonal. In the incoming $H^{1/2}$ norm the latter product costs at most
$$
 \left[2\sum_{n=3,6,9}\frac{(1.01^{n/3}n(n-.9997))^2}{\sqrt{1+n^2}}\right]^{1/2}
$$
on the nonconstant part. The mean-dependent terms of both R484 rows add below $.00018$ using $|d_0|>2.06$, $w<.018317$ and the complex scale change. This bound includes every outgoing harmonic.

Multiply this operator by the actual complex coefficient $D_c=Q/(wW)$, whose absolute value stays below $.24$. Cauchy's formula on $|\zeta|\le4000$ gives a change $\le.24(.683774)/3999$ for that entire product. Its removed principal part $D_c\mathscr D k$ changes only by $\|\Delta D_c\|_\infty\sqrt9$ in this norm. At a real endpoint use the already enclosed full slope change $P'_{\rm max}$ from the R549 unit-state calculation. Direct differentiation at fixed physical slope, followed by the change of slope, gives
$$
 \|\Delta D_c\|_\infty\le .60\|z\|_\infty+
 .002\|z_\theta\|_\infty/w_c^2+.121\|z_{\theta\theta}\|_\infty/w_c^2+
 51|\gamma|+.121 P'_{\rm max}/w_c^2.
$$
This is less than $1.074\,10^{-7}$ throughout. For $S_c=M_cJ$ use the **genuine cap slope** inside $M_c=(\partial_\theta P-u v_\theta)/w^2$. The angular derivative of the R484 differential yields
$$
 \|\partial_\theta(P_1-P_0)\|_\infty/w_c^2 \le 1.06 A+.002R+4|\gamma|.
$$
The principal response costs $A$, the full remaining derivative costs $.0431 A$ plus its scalar-mean contribution, and the twice-homothety response of the angular derivative costs $<4|\gamma|$ by the R484 slope and derivative formulas with $\|T\|<.003$. The cut has no $g'$ contribution. Multiplying by $J<.157$, allowing the variation of $J/w^2$, gives $\|\Delta S_c\|<1.317\,10^{-7}$. Its weak tangential column costs $\sqrt9$ times this estimate.

Use the actual integrated exterior identity from [R539](2026-12-07-e68bc6c3-R539-primitive-node-jacobian.md). The seam coefficients in addition to the preceding natural cap terms are the integrals of $J/w^2$ and $3CW^{-5/2}$ between the material slopes $p_a$ and $P$. On writing the first integral in $\sigma=p/w_{c,0}^2$, the fixed-position coefficient is $e^{-2\gamma}J$. Its change is below $.000002$ on the whole short segment, and its value is below $.111$. The change in both integration limits is bounded by $(\|z_\tau\|_\infty+P'_{\rm max})/w_{c,0}^2$. The original normalized gap is $<.000070$. The angular trace product costs $9$ in $H^{1/2}\times H^{1/2}$. For the remaining scalar seam use two absolute copies of $.60(.000072)w_c^2$; this gap includes both endpoint changes. The pure metric seam costs at most $2(1.234)(51)(.000072)w_c^2/16$. Its cap term $gD_c(2P-2DP[v])/16$ changes by at most $.24(1.234)w_c^2/3999$ by the same Cauchy disk and the previous full two-homothety estimate. The physical metric column vanishes at the south.

The two field blocks therefore cost $<.000042189$ and $<.000042229$, and the northern scalar column $<.000000061$. Take the larger field bound on the direct sum, add the shared northern physical column and use the combined two-cut material trace bound $1.000008^2$. Adding the body and its density flux gives the stated complete operator difference. All estimates first hold on smooth test and input fields and extend by density in the R512 product.

## Fixed controls and variable controls

Since $\|L^{-1}\|<8452.69$, the relative perturbation is $<.704665$. Neumann's estimate gives the full inverse bound. The physical strong jet and cut inequalities which define the R549 tube concern linear functions of $h$ in the initial metric. They and the energy inequality give a convex set of displacements. Integrating the just-proved derivative estimate on the segment between any two smooth solutions in the tube shows that their difference has norm at most $.704665$ times itself. Thus they coincide. At the actual zero the associated ten-variable shooting derivative is invertible by its linear IVP and this full material inverse. The two fixed bump profiles are smooth, and the shooting and boundary equations are $C^1$ in their coefficients. The finite-dimensional implicit function theorem now gives the claimed local graph. It does not determine a value of the nonlinear physical rotation or the finite-part coefficient on that graph.

[Exact price](2026-12-07-e68bc6c3-R549-regular-shooting-graph.mjs) · [Short receipt](2026-12-07-e68bc6c3-R549-regular-shooting-graph-receipt.json)
