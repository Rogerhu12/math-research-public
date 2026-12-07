# Material variation through both turning collars at the R580 solution

At the [R580 solution](../results/R580-the-prescribed-physical-rotation-at-a-twenty-five-mode-meridional-zero.md), keep the actual two labels, frozen column and R518 row used in [R584](../results/R584-an-effective-mixed-frequency-inverse-at-the-twenty-five-mode-rotation-root.md). The complete first residual after subtraction of the directed phase has double-halfweighted norm \(<.218423,.136356,.053853,.033901\) at \(J=2^{40},2^{42},2^{46},2^{48}\), respectively. This includes the sum-frequency planes on both Hardy copies and the difference between the exact cosecant waves and directed planes. Repeated interactions and polar closures are priced in their own rows.

Use the [turning observer](r508_physical_material_integral/p24_turning_shoulders.py), the [exterior observer](r508_physical_material_integral/p24_wave_exterior.py) and its [closed metric slices](2026-12-07-e68bc6c3-R580-exterior-wave-clock.mjs). The same positive mass \(P_{24}(-C/W^{3/2})P_{24}\) occurs after one and two material differentiations of the projected equation. Isolate the new top time derivative, bound the remaining projected right side in normalized angular \(L^2\) by its physical supremum, then use \(\sqrt{49}\) to return to the pointwise norm. The source uses the full \(w^2F/W^{3/2}\), the frozen original signed column with its first two derivatives, the prescribed pulse and all 97 original scalar coefficients. On either side of an original scalar knot differentiate on the closed individual element. The actual total field is \(C^3\), so there is no jump measure in the first variation of the potential.

The independent two-job read-only [run](https://github.com/Rogerhu12/math-research-public/actions/runs/47913549635) verified the scalar input hashes. The .0008 inward collars used 512 closed angular cells and respectively 160/163 closed material slices, intersected with 1/4 active original scalar elements. The following columns are outward bounds. \(Y=v-v_b\), \(D_u\) differentiates along either material characteristic.

| end | mass lower | \(|Y_{\tau^3}|\) | \(|Y_{\tau^4}|\) | \(|B|\) | \(|D_u B|\) | \(|H|\) | \(|D_uH|\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| S | .86278658 | 7.475 | 3860.210 | 60.627 | 8939.670 | .022919 | 18.788 |
| N | .39793420 | .608 | 192.032 | 4.150 | 327.854 | .026125 | 2.266 |

The overlapping exterior starts at nominal distance .00079799 at each end and includes the pulse and every intervening material knot. On 1617/1696 closed radial pieces and 256 closed angular cells the integrals of the angular supremum satisfy
\[
 \int |P|<13271.475,\ 133400.280,\qquad
 \int |D_uP|<37658044,\ 1190229917.
\]
Here \(q=-k,\ P=-q''/(4q^2)+5(q')^2/(16q^3)-Hq'/(4q^2)+B/q\). In particular its \(q'''/(4q^2)\) term is integrated through the actual curvature transitions.

Write \(t\) for positive inward material distance. Apply the [twice-subtracted pole identity](../results/R566-an-effective-inverse-for-the-complete-high-angular-block.md) with \(D=r_+r_-\), \(\mu=q/t,\ l=\mu'/2\mu,\ h=\pm H\). The actual metric boxes give \(\mu>20.35,2.1964,\ |\mu'|<115.62,47.861\), and the bounds on \(|\mu''|,|\mu'''|\) in that identity. Together with the table and \(|h_\theta|<.189\) they give \(|l-h|<12,\ |(l-h)'|<270,\ |l''|/2+|ll'|/2+|(hl)'|/2<20000\). Thus the same positive \(3\sqrt y/2\) averaging kernel, with opposite-leg rate correction \(1600t^{3/2}\), gives \(|P_0/t^2|<223.59,\ |(P_0/t^2)'|<1264/t\). In the actual coordinate \(U=N/(qD)+\Delta\), where
\[
 N=(5/16)P_0/t^2-l'/2+l^2/4-hl/2+B .
\]
Using the two ends separately gives \(|N|<282,\ |D_uN|<(5/16)1264/t+20000+|D_uB|\). The [earlier pole estimate](2026-12-07-e68bc6c3-R580-counterpropagating-wave.md) bounds \(\Delta,\Delta'\) and \(|D_u\log D|\); the new real density comparison in R584 gives \(1/D<1.861\).

On the exterior the derivative of \(P/D\) costs at most \(1.861(1.228\,10^9+90000\cdot146672)\). To bound the derivative of the subtracted cosecant potential, let \(A_e=\int_e^\tau z\,|d\tau|\), \(z=\sqrt q\). On either foot \(s_*\), the distance to the nearer optical end, is at least \(.733\min(A_S,A_N)\), and \(|D_u s|\le1.223z\). At each exterior end \(A_e\ge A_{\min}=(2/3)\sqrt2(.0007979)^{3/2}\). Integration of \(z/A_e^3\) gives at most \(1/(2A_{\min}^2)\) per root. The remaining derivative therefore costs at most \(1.223(5/18)(\pi/2)^3/(.733^3 A_{\min}^2)\). This uses the actual monotone action variable through the shoulder.

The [directed arithmetic](2026-12-07-e68bc6c3-R580-material-variation-prices.mjs) integrates the bounds on each retained interval \([t_0,.0008]\), charges both endpoint values and both omitted half-collars, then uses the same \(1/(18\sqrt{.30}J)\) integration-by-parts coefficient as the earlier first-wave proof. The R584 graph evaluation estimates give 1.21583 for the exact waves and 1.166 for the planes. Every row uses its stated positive \(t_0\); optimization of that choice is unnecessary.

## The real density and exterior action

On either characteristic \(D_+\log(r_+r_-)=-2H+(2z/Q)\partial_\theta\log r_-\), up to exchanging the two signs. At fixed material time \(r_-=h'(v_0)b^0_-(u_0)\), with opposite finite foot \(u_0\). The two normalized foot derivatives are \(3Q r_+/h'(u_0)\) and \(3Q r_-/h'(v_0)\). The real [two-primitives estimate](2026-12-07-e68bc6c3-R580-two-material-primitives.md) gives \(|(b^0_-)'|\le.257\operatorname{arsinh}[(2.168+.981)/.257]/.010\). Use \(b^0_->.724,\ r_\pm<1.223,\ h'>.989718,\ |h''|<4.31,\ z<1,\ |H|<24\). Both real characteristic derivatives of the logarithmic density product have absolute value below **923**.

For \(0<y\le\pi/2\), \(\cos y/\sin^3y\le y^{-3}\). The logarithmic derivative of \(\sin^3y/(y^3\cos y)\) has the sign of \(y(1+2\cos^2y)-3\sin y\cos y\), whose derivative is \(4\sin y(\sin y-y\cos y)\ge0\). For each end take \(A_{e,0}\ge (2/3)\sqrt{\mu_{e,\min}}(.0007979)^{3/2}\), using 20.35 and 2.1964 separately. Since \(dA_e=z\,|d\tau|\), the exterior cosecant pole costs at most the sum of \(1.223(5/36)/(.733^3A_{e,0}^2)\), below 963652647. The total exterior variation costs less than 3500899582. A change of nearest pole inside an element is allowed since the inverse cube of the minimum of the two actions is bounded by the sum of their inverse cubes.

The directed source option <code>--real-density</code> retains both Hardy signs, both full end collars, exact cosecant waves and all material pieces. At exponents 18, 19, 20, 21, 22, 23, 24 and 26 the first residual costs less than 1505.409, 763.083, 389.724, 201.329, 105.784, 56.949, 31.691 and 11.222 respectively.
