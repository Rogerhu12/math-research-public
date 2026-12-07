# Analytic characteristic coordinates at the nonlinear meridional rotation root

At the actual [R556](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) solution with \(|x|<3.25\,10^{-6}\), both projected filled polar boundaries, both gauges, and the exact rotation \(\alpha=(-1114+3\sqrt3)/1693\), there are genuine odd analytic coordinates \(H_S,H_N\) for its two physical characteristic feet. In normalized physical angle \(X=3\theta\),
\[
 H_N\circ f_\pm=H_S\pm\pi\alpha .
\]
For the 76-term R516 finite northern polynomial \(H_0\), write \(H_N=h\circ H_0\). The normalized lift \(h(0)=0\) is analytic on \(|\Im u|<.00691\). On the real circle
\[
 .9744<h'<1.0258,\qquad |h''|<7.56,\qquad |h'''|<2679 .
\]
At each actual turn set \(\Phi_e'(X)=Q_e(X)/\bar Q_e,\ \Phi_e(0)=0\), with \(Q=-wB_{\theta\theta}/\sqrt W\). For \(H_e\circ\Phi_e^{-1}\) and its inverse the real whole-circle bounds are

| Map | Lower first derivative | Upper first derivative | Absolute second | Absolute third |
|---|---:|---:|---:|---:|
| South forward | .60375 | 1.53114 | 39.608 | 10284 |
| South inverse | .65310 | 1.65630 | 179.97 | 136057 |
| North forward | .71284 | 1.38969 | 34.392 | 7838 |
| North inverse | .71958 | 1.40284 | 94.95 | 49631 |

These are coordinates of the same field as the actual [signed R560 diagonal gap](R560-an-all-frequency-signed-half-turn-gap-at-a-nonlinear-meridional-zero.md). Evaluating wave and polar graphs in these coordinates still requires the corresponding operator estimates.

## Complex comparison with the physical reference

Interpolate on the full closed band from \(v_b+c_*\) to \(v_b+q_3+xd A+z\), varying the intrinsic metric by \(xd+\delta\eta\,g\) in log-radius. The positive outer bump of R516 vanishes identically on this band. Use the two genuine moving roots throughout. The [complex-return domain proof](../notes/2026-12-07-e68bc6c3-R556-supremum-labels.md) applies on each interpolation meridian. It uses the exact flow density \(D_\pm\log(QJ)=H=uB_{\tau\tau}/B_{\theta\theta}+pF/(WB_{\theta\theta})\); the southern density cancels between the two legs. The [complex variation observer](../notes/2026-12-07-e68bc6c3-R556-complex-foot-variation.py) includes every angular harmonic of the original field and the entire four-mode correction tube. With 2952 closed material cells and 512 angular nodes plus the signed second-derivative interpolation error on the boundary of each strip, it gives

| Material tube \(|\Im y|\) | North \(Q\) modulus, lower/upper | Bound on \(|\partial y/\partial X_N|\), two legs | Bound on \(|P'(X_N)|\) | Bound on \(|P_1-P_0|\) in \(X\) |
|---|---|---:|---:|---:|
| .060 | .738552 / 1.118153 | 3.426294 | 1.969462 | \(4.83180\,10^{-7}\) |
| .185 | .723233 / 1.120707 | 3.765903 | 2.174251 | \(9.64663\,10^{-7}\) |

The physical launch radius may be any value strictly below the material radius divided by the third column, provided the launch is in the material tube. The first return derivative is in \(X\) at both ends. For clarity, the volume is the signed foot variation in [the meridional formula](../notes/2026-12-07-e68bc6c3-R549-projected-rotation-drift.md). On a complex trajectory take the absolute values of its three scalar coefficients \(B_z,B_p,B_a\) and integrate \(7|B_z|^2+7|B_p|^2+6|B_a|^2\), including \(\exp(6|\Im X|)\). This is a bound in the actual material \(H^1\) norm. The regular amplitude terms use both physical metric columns; the absolute singular amplitude integral is below 45.458, as in the R556 8726-cell enclosure. Include \(e^{\int\max(0,\Re H)}\) for each forward variation. On the .060 tube these charges are \(4.894\|z\|_{H^1}+51.255|\delta\eta|\); combine the two terms in the product norm with \(16\delta\eta\).

For the fixed pulse the signed radial number \(|\int d''/(2\sqrt{-k})|\) is below .0071. Indeed the R549 enlarged smooth column bounds the full real foot by .006784, the other real parts by .000062524, and its exponent differs from one by less than .0004 on the pulse support. The absolute singular integral there is below .26: the common quadratic north germ gives \(-k>.001\) throughout the support, whose length is less than .016, and \(|d''|\le1\). The change of intrinsic curvature when inserting the amplitude is less than \(2040(1.3351\,10^{-10})\); the absolute integral therefore changes by less than .000036. Along a complex foot retain this radial integral and charge \(.26(\exp\int_{\mathrm{support\ to\ }N}|H|-1)\) separately. Add the \(d A,d'A,dA'\) and remaining radius terms. The full pulse price is below .007246 on the .060 tube. The fixed polynomial \(q_3-c_*\) is included separately. Finally the moving endpoints contribute \(e_N(P)-P'e_N\), where \(e_N=\delta v_\theta/(-w^2B_{\theta\theta})+c_0\dot t_N\). The southern endpoint cancels exactly. The .060 root bound on \(|e_N|\) is \(1.627\,10^{-8}\) in physical radians. The two volume numerators together have multiplier at most \((1+\exp(L_-+L_+))/\inf|Q_N|\), where \(L_-,L_+\) are the adverse exponent integrals on the reciprocal and direct leg. Multiplication by three converts to \(X\). All these bounds concern the raw physical return, without requiring a parameterized conjugacy.

In the \(H_0\) coordinate let \(P_s=H_0 f_{+,s}f_{-,s}^{-1}H_0^{-1}\). At the old lock [R516](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) gives even one-foot defect at most \(2.305018\,10^{-10}\) on width .00271220. The negative foot reads \(u-\pi\alpha-d(u)\) and the positive foot \(u+\pi\alpha+d(u)\). Inverting the former on width .00270 gives \(\|P_0-\mathrm{Id}-2\pi\alpha\|\le4.62\,10^{-10}\) there. At width .042 the same quantity is below .164: the finite cosine sum bounds \(|H_0'-1|<.13750\) for \(|\Im X|\le.05\) and \(<.140\) for \(|\Im X|\le.12\). The inverse image of .042 is inside .04870, the .185 material tube contains the two legs, and the output physical ordinate is below .106. Integrating the derivative vertically from the real line costs at most \(.042(1+1.140\cdot2.174251/.86250)\).

The three-lines estimate in the upper and lower strips bounds the old error at .014 by
\[
 (4.62\,10^{-10})^{1-t}(.164)^t,\qquad t=(.014-.00270)/(.042-.00270).
\]
The preimage of .014 lies in \(|\Im X|<.01624\). The .060 tube of the table suffices; the output ordinate is below .034, where \(|H_0'|<1.138\). Adding \(1.138(4.83180\,10^{-7})\) gives
\[
 \|P_1-\mathrm{Id}-2\pi\alpha\|_{.014}<6.85\,10^{-7}.
\]

## Direct full-return Newton estimate

Write \(P(u)=u+\omega+a(u)\), \(\omega=2\pi\alpha\), with the actual rotation \(\alpha\). For a loss \(\sigma\) solve \(g(u+\omega)-g(u)=\bar a-a(u)\) with zero mean. On the smaller strip, the value and first derivative of \(g\) cost at most \(\epsilon\sqrt{S_0},\,\epsilon\sqrt{S_1}\), respectively, where \(\epsilon=\|a\|\) and \(S_j=\sum_{n\ge1}n^{2j}e^{-2\sigma n}/\sin^2(\pi n\alpha)\). Orthogonality on a strip boundary controls the positive Fourier coefficients with their full exponential weights; reality pairs the negative frequencies and the divisor is \(2|\sin(\pi n\alpha)|\). Put \(v=\epsilon\sqrt{S_0},\ d=\epsilon\sqrt{S_1}<1\). Conjugation by \(\mathrm{Id}+g\) gives a new error equal in the old argument to \(\bar a+g(u+\omega+a)-g(u+\omega)\). Its nonconstant remainder is bounded by \(d\epsilon\). The fixed real rotation implies \(|\bar a|\le d\epsilon\) by ordering lifts. The inverse of \(\mathrm{Id}+g\) exists after the additional loss \(v+\epsilon\), by the contraction for the inverse lift. Thus the next error is at most \(2d\epsilon\), with total width cost \(\sigma+v+\epsilon\).

The [160-bit calculator](../notes/2026-12-07-e68bc6c3-R556-full-return-kam.mjs) sums the first six losses to \(n=\lceil31/\sigma\rceil\) using the exact quadratic root and a lower Taylor bound for the sine. For the rest, \(n\|n\alpha\|>.09615\) and the decreasing exponential tail integral suffice. At all later losses use the R509 counting estimate \(\sqrt{S_0}\le6.68/\sigma,\ \sqrt{S_1}\le11.56/\sigma^2\), halving \(\sigma\) each time. Then \(q=8(11.56)\epsilon/\sigma^2\) satisfies \(q_{\rm next}\le q^2\). The limiting real derivative is bounded below by the product of \(1-d\); the complex derivative difference from one is at most the product of \(1+d\) minus one. Dividing the remaining strip by \(\prod(1+d)\) bounds all successive input arguments. The normalized limiting conjugacy is unique by irrationality and odd by reflection. Consequently four loss schedules bound the very same \(h\); Cauchy's inequalities applied to \(h'-1\) give the displayed second and third derivative prices.

## The two curvature coordinates

Let \(a_N=H_0\circ\Phi_N^{-1}\) and \(a_S=H_0\circ f_+\circ\Phi_S^{-1}\). At the south the factor \(Q_S\) cancels: \(a_S'=H_0'(f_+)\bar Q_S e^{\int H}/Q_N(f_+)\). At the north the analogous derivative is \(H_0'\bar Q_N/Q_N\). The actual [two-turn data](../notes/2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json) cover both means. The finite real derivative has \(.8896<H_0'<1.0881\), also obtained from the R516 true material slope and the R516 real correction. For real bounds use the .060 row, \(L_-<.256965,\ L_+<.006055\). Both \(a_e'\) are holomorphic and bounded on the curvature strip of width .073: in the .185 tube the material derivative with respect to \(\Phi_S\) is at most \(\bar Q_S\sup| (dy/dX)/Q |e^{.020056}<2.49\); the north requires only \(\bar Q_N\sup|(dy/dX)/Q|\). These same continuation bounds justify the starting inverse charts. The north output ordinate in \(X\) is below .105 at these launches. Hence \(|a_S'|<1.62,\ |a_N'|<1.46\) there, by the finite polynomial and the north modulus lower bound. Apply Cauchy's inequalities to \(a'_e\) and the chain rule to \(h\circ a_e\); the constant southern shift has no derivative. For the inverse use \(1/M,1/m,B/m^3,C/m^4+3B^2/m^5\) with the unrounded direct bounds. This gives the table.

[Directed numerical receipt and four schedules](../notes/2026-12-07-e68bc6c3-R556-analytic-labels-receipt.json)


## Comparison with the original curvature coordinates on both moving circles

Let \(R_e=\Phi_{e,0}\Phi_{e,1}^{-1}\), where 0 denotes the R516 reference and 1 the R556 solution. The [root density observer](../notes/2026-12-07-e68bc6c3-R556-root-density-ratio.py) compares the fields at the same physical angle on their respective true turning circles. On \(|\Im y|\le .12\) the raw relative errors in \(Q\) are below \(3.816846\,10^{-6}\) south and \(1.115359\,10^{-6}\) north. The observer uses the complete derivative of \(B_{\theta\theta}\) and \(W\) in material time over the two root brackets. A relative error \(\epsilon\) gives \(2\epsilon/(1-\epsilon)\) for the normalized ratio, including the two different circle means. On \(|\Im\Phi_1|\le .05\) this gives
\[
 \|R'_S-1\|<.000007634,\qquad \|R'_N-1\|<.000002231 .
\]
Indeed the supremum of \(|(dy/dX)/Q_1|\) is below 1.395037 and 2.257559 respectively; multiplication by the actual means places these input strips inside \(|\Im y|<.12\). Cauchy's inequalities give the real second and third derivatives of \(R\) by multiplying its derivative error by \(1/.05\) and \(2/.05^2\).

Put \(D_S=(H_0 f_{+,1}-H_0 f_{+,0})\Phi_{S,0}^{-1}\), \(D_N=0\). Then \(\|D_S\|_{.023}<5.963\,10^{-7}\). Along the whole interpolating south-to-north leg in the .060 tube, its material derivative with respect to the old launch curvature angle is bounded by \(1.007006(1.000004)(2.4)e^{.006055}\); the last material bound follows from the one-leg Jacobian divided by the north density in the receipt above. The corresponding physical north output derivative is below \(1.007006(1.000004)e^{.006055}/.738552\). These bounds continue the entire .023 input strip into the .060 material tube and give physical output ordinate below .035. Before the last \(H_0\), the physical-radian leg variation is at most
\[
 1.633\,10^{-8}
 +\frac{2.225011e^{.006055}}{.738552}(3.606\,10^{-8})
 +\frac{3.620\,10^{-8}}{.738552}.
\]
Here the first two terms use the complete north/south moving-circle terms, and the last uses the full volume numerator from the .060 observation. Multiplication by \(3(1.138)\) gives the claimed normalized error.

Write \(h_* H_0\) for the original northern label and \(h_{e,*}\) for the old curvature-coordinate labels. Up to the respective fixed translations inside and outside the composition the new maps are
\[
 h\circ\big(h_*^{-1}\circ(h_{e,*}+\text{constant})+D_e\big)\circ R_e .
\]
For \(h_*\), the original receipt gives \(.9999728693<h_*'<1.0000271307\), \(|h_*''|<.054035\), \(|h_*'''|<79.78924\). Apply the first three inverse and composition derivative formulas to this factorization, with \(j!\|D_S\|/.023^j\) for the new leg. This sharpens the derivative bounds on the real circles.

| Actual map | Lower first derivative | Upper first derivative | Absolute second | Absolute third |
|---|---:|---:|---:|---:|
| South forward | .63957 | 1.26107 | 13.664 | 5534 |
| South inverse | .79298 | 1.56354 | 52.224 | 38303 |
| North forward | .85835 | 1.13360 | 9.634 | 3905 |
| North inverse | .88214 | 1.16503 | 15.233 | 7790 |

The two root widths .060 and .120 were independently observed in run 47785516081, job 146514678825. The live pull was 38ce606e842b6d028cbab2a1e691765f284db35c at 08:59:58 UTC.

### The signed shooting polynomial in the foot estimate

The true total field is expressed around \(v_b-q_3+xd_1a_3\); its correction \((\widetilde z,16\delta\eta,\delta\kappa)\) has norm below \(2.135727\,10^{-9}\). The frozen auxiliary profile uses the original plus-quintic input. In the complex-foot observer the scalar comparison to \(v_b+c_*\) uses \(2.85\,10^{-12}+8.960\,10^{-11}\) and the absolute quintic derivative bounds. The moving northern endpoint uses \(6.021\|\widetilde z\|_{H^1}+9(2.85\,10^{-12})\). The same unsigned bounds occur in the shell-free real comparison, its \(Q_N\) coordinate ratio and the wide shell slope. Thus both the four schedules and the two density comparisons apply in these signed shooting coordinates with the constants above.
