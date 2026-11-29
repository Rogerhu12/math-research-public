# The entire finite incoming Cauchy trace on a curvature-matched over-hemisphere

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-29 UTC. Numerical work on the R327 meridian and the coast cut $Y=.196171875$. The inlet is the 65-mode physical jet with raw floating-point hash `659364cd1373e32f37795bb1c3b44e81dd2488c8c84e7d1d66e6c546f31721cb`. The analytic normalization and all higher physical Fourier components of the historical R350 inlet are additional matching data for a full closed surface.

### Boundary construction

The pole-to-rim normal coordinate has velocity $V$ opposite to the outgoing sleeve velocity. For $P=X-C$, the prescribed data are $\rho=P\cdot P/2$, $a=P\cdot V$; the source also determines $|V|^2+P\cdot X_{ss}$. The three component pairs have cosine/cosine, sine/sine and cosine/cosine parity in the rotating frame. Their double products give every output through mode 130. The source forms them by finite product-to-sum and independently checks the first two quantities with a 385-point cosine transform. Their maximum discrepancy here is $1.93\cdot10^{-15}$. The finite lift hash, including the measured second radial derivative for identification, is `8fa4958412752b6f1ad281df7f60ec81477c68ad918a5a8be21ff80f0cf0312a`.

Write $t\in[0,1]$ for the regular polar parameter, $k=3m$ and $A(t)=ds/dt$. With $b_m$ and $a_m$ the deviations of Dirichlet and outward Neumann data from the reference, the inhomogeneous scalar trial is
$$
 b_m t^k+\frac{k b_m-A(1)a_m}{2}t^k(1-t^2).
$$
The free modes are $t^k(1-t^2)^2 P_j^{(2,k)}(2t^2-1)$. They vanish with their first derivative at the rim. The complete trial therefore carries both boundary rows, including their means. The physical reference $f$, radial arclength, curvature-matching profile, centre $C_z=.24$ and original metric are held fixed through the three levels below. Each Gauss–Newton operation uses the actual Monge–Ampère differential, with mode-block preconditioning. After solving the scalar equation in least squares, each ray integrates the full skew frame in physical space. The measured first fundamental form differentiates the positions angularly. Algebraic assignment of the scalar boundary numbers alone would give no estimate of this metric.

| Free harmonics / radial functions | Accepted | Common physical Gram peak | Scalar RMS | Sampled curvature of reconstructed form | Physical position / radial velocity discrepancies |
| --- | ---: | ---: | ---: | ---: | ---: |
| 7 / 8 | 3 | .02610490989 | .07675349 | 5.44794 | .00289136 / .00590629 |
| 12 / 11 | 2 | .02407834287 | .07511389 | 5.47809 | .00279095 / .00572804 |
| 18 / 14 | 1 | .02327171083 | .07481949 | 5.47794 | .00276201 / .00573351 |

The common observer has 65 radii and 145 angles, with 384 integration steps per ray. The three raw scalar-field coefficient hashes are
`61ee9c4807a09331f1c9d1fdd94c32249f397cbced070f22205c20c45589ebf1`,
`43a8e93013594f455bcb139349e1334d979203b16d9e302e0a3edb2361458c9c`, and
`6358df11bbb4830cc56dcb88c73456f901cd41fa75f5fa188f88f4ea2346da18`.
Every reconstruction exports all 145 resolved rim coefficients, and an independent 513-point transform measures the complete degree-288 product. At 18/14 the physical $\ell^1$ angular derivative bounds for these finite differences are $(7.265\cdot10^{-9},2.477\cdot10^{-7},1.564\cdot10^{-5})$ for $\rho$ and $(4.332\cdot10^{-7},1.616\cdot10^{-5})$ for $\rho_s$. This is compatible with the visible physical discrepancies above because the two candidate first fundamental forms have differing actual values. R356's exact interface matching assumes two isometric sides. No exact closure or global reach follows from this experiment.

~~~sh
node scripts/3f95_strong_oblate_full_cauchy.cjs
~~~

### Perturbation of the interior metric

Four normalized terms $y^j(1-y)^k$ in the reference height with exponent pairs $(3,9),(3,4),(4,2),(7,3)$ leave the prescribed position, tangent and curvature at the circular material boundary. They change the interior radial metric. Each parameter derivative includes an implicit scalar Gauss–Newton response and the subsequent integration of physical positions. The line search recomputes the cap and measures the Gram of these positions. With eight free scalar harmonics and nine radial functions, five such design steps on the 19-radius, 73-angle design grid reduced the observed physical Gram peak $.025233970\to.024400659\to.023595912\to.022783259\to.022379756\to.022220462$. The last curvature of the reconstructed second form was $8.57715$. The final four coefficients, in order of normalized peak height, were `-0.024441445208036632`, `-0.0031967926668418417`, `0.0045923380145471366`, `0.003993035872071151`. This changes the metric from step to step. Its residual is larger than the established R338 branch. These data identify the radial shape sensitivity and the approach to the curvature budget, without an improved full closed candidate.

~~~sh
node scripts/3f95_strong_oblate_full_cauchy.cjs --design
~~~

### Joint changes to source, hyperbolic sleeve and cap

The source `3f95_strong_oblate_coupled_cauchy.cjs` computes an eight-variable design from the central curve. Two shape coefficients of the return move together with its shoulder-centre constraint, two coefficients and the physical length determine the negative-curvature coast, and the cap has a drop and two independently normalized interior height profiles. Each step resolves the full nonlinear Cauchy cap. Seven accepted designs reduced the sampled cap Gram peak $.0261175663\to.0135490526\to.0082133152\to.0063295048\to.0062948461\to.0059693471\to.0059837537\to.0058769323$. The joint least-squares objective also measures all three actual seam coordinates and their first two outward derivatives. All eight changes define different metric candidates.

At the last candidate the design grid measured curvature $8.69272$. The independent 65-radius, 145-angle recheck of the reconstructed second form found $9.44645$, above the strong curvature budget, so this candidate is rejected. Keeping that terminal metric fixed and increasing the scalar orders to 12/11, 18/14 and 25/17 gave common physical Gram peaks $.00766108,.00748690,.00772277$ and observed curvature above $9.30$ throughout. The physical position / velocity mismatch at 7/8 was $.00093774/.00351450$. The fine-grid check identifies both obstacles and prevents reporting a coarse-grid design decrease as an admissible closed geometry.

~~~sh
node scripts/3f95_strong_oblate_coupled_cauchy.cjs
~~~
