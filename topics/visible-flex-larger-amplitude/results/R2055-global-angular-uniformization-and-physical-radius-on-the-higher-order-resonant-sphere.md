# Global angular uniformization and physical radius on the higher-order resonant sphere

**Numerical result.** The actual initial Gram tensor and four material waist marks of R2082 were held fixed on the continuous R2043 starting motion. Reconstructing the two spherical direction angles reduced the coarse independent whole-sphere maximum from 23.9841 to 23.3122 ppm. Allowing the radius to vary on the finer solve gave 28.3653 ppm on its independent 37-time grid. The two runs use different time samples. Neither reaches the full metric target.

For the actual radial coordinate $\rho=|P|$, write the unit direction as $(\operatorname{sech} W\cos U,\operatorname{sech} W\sin U,\tanh W)$. In $x=-\log\tan(\theta/2),q$, write $(a,b,c)$ for the entries of $g_0-d\rho^2$ after applying the same positive scalar frame normalization on both sides. Its two angle equations are
$$
 W_x=(a U_q-bU_x)/\sqrt{ac-b^2},\qquad
 W_q=(b U_q-cU_x)/\sqrt{ac-b^2}.
$$
These equations impose conformality to the given positive tensor. The scale must also agree. The physical readback uses all three entries of $d\rho^2+\rho^2\operatorname{sech}^2W(dW^2+dU^2)$ relative to $g_0$. The angular linear least-squares solve runs on both joined material regions for each trial radius. The nine radial control derivatives on the fine run include the change of the entire angular solve. Perform at most two radial steps. The radial and angle cutoffs preserve both polar regularity through order two and the specified waist marks. The reflected motion uses natural cubic time splines of the returned coefficients.

| Radial spline intervals per region, maximum angular mode | Training knots | Independent radii per region and angles | Independent times | Incoming motion, ppm | Reconstructed motion, ppm |
|---|---:|---:|---:|---:|---:|
| 4, 10 | 9 | 42, 112 | 17 | 13.30966 | 13.16579 |
| 4, 10 | 9 | 61, 148 | 25 | 23.98409 | 23.31221 |
| 6, 16 | 13 | 42, 112 | 25 | 22.04337 | 24.57938 |
| 6, 16 | 13 | 61, 148 | 37 | 26.91581 | 28.36529 |

The finest angular and time readback peaks at $t=2/9$. Five separate Cartesian finite-difference checks at $t=0,1/4,1/2,3/4,1$ give fine maxima $.000451,3.43589,2.46689,1.76557,5.54492$ ppm on their own radial grid. The largest pointwise disagreement of the Cartesian and chart spectral norms is below $.000451$ ppm in both runs. On the fine run, the greatest measured absolute principal curvature at those checks is approximately $3.0111$. These are sampled measurements. The R2074 uniform reach and error proof applies to its own positions.

## Original runs and precise recovery

The original producer is the literal global_chart.py in .github/workflows/larger-6b811939-uniformize-directions-on-the-complete-resonant-sphere.yml, 11804 bytes, SHA-256 aa96a59c44bbd25c732bd50ab3c92d18b20ce8bc7d95a8106f2919389c892bd2. The workflow restores the exact source and input artifacts from its registered predecessor runs. Run 48819587699 job 150104495024 completed the 13-knot case. Its spherical-chart.npz is 25606 bytes, SHA-256 5f8cad21e043c1d1c1fa79e665fcdbf0b77c5cd167d5994c2ec39666be8e7e4d. Its spherical-chart.json is 35376 bytes, SHA-256 449ac9578f7ed5dce4e443ccf74d4b57b3671f09dd46634829920170a4888df4.

On the original coarse job 150104495726, extracting a true incoming Fourier mode exceeded the representable modes on 52 angles. No optimization knot ran. Its source-only artifact is 16539253227. The literal correction in .github/workflows/larger-6b811939-recover-the-original-coarse-angle-grid.yml recovers that 52-point grid by evaluating the original incoming position on 104 angles and taking every second sample. All nine requested knots and both independent readbacks were retained. The corrected producer is 12032 bytes, SHA-256 eff4e19112d238e68d5d413bb5d8a49a376ac29d32e76f62b8f11254b6f168ad. Run 48820814954 job 150108821103 completed that case. Its spherical-chart.npz is 8465 bytes, SHA-256 0d9a9efd61f8454bf4848659c4e99275b9b1ad80072c923e86eaad2c85a0c609. Its spherical-chart.json is 23814 bytes, SHA-256 22f70255934fec12e23e3bb80da0c12efcb6bc5be99f5f747489bc164ff3debc. None of these runs produced a sub-ppm closed motion.
