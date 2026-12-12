# R2136. The continuous radial trial carries a strict waist-only load excess at its terminal circle

**Proved for the specified trial.** Use the piecewise polynomial and Fourier Cauchy trial of [run 48903575927](https://github.com/Rogerhu12/math-research-public/actions/runs/48903575927) with 64 radial pieces, degree 10 and 144 angular modes on $0\le x\le27/16$. At the two stored clocks, its full terminal traces violate the R2116 necessary condition for ceiling 3.014, independently of the polar data. The excesses exceed .0556 and .0727, respectively.

At the terminal circle write $a=\sqrt{EG-F^2}$, $p$ for one of the two trial Fourier polynomials in the stored area-weighted increment, and $f$ for the corresponding trigonometric interpolant of the 768 original R2016 dyadic samples. Both full tensors add their increments to the same affine endpoint interpolation. The component error is therefore $|p-af|/a$.

For an angular cell of width $\ell$ let $q_c$ be its midpoint and let $a_c$ be the midpoint of an outward enclosure of $a$. Split $f=f_{\le144}+f_{>144}$. The pointwise numerator is at most
$$
 |p(q_c)-a_c f_{\le144}(q_c)|
 +\tfrac{\ell}{2}(\|p'\|_\infty+|a_c|\|f'_{\le144}\|_\infty)
 +\sup|a-a_c|\,\|f\|_\infty+|a_c|\|f_{>144}\|_\infty .
$$
The norm bounds use sums of the real harmonic amplitudes and the differentiated amplitudes. The directed discrete Fourier transform includes the single Nyquist cosine. The area factor is evaluated from the original material endpoint jets after 1080 radial steps of width $1/640$. On 65,536 closed angular cells its minimum exceeds .41769. Dividing each cell numerator bound by its own area lower bound gives the following outward estimates.

| Clock | Angular component error | Mixed component error | Load loss upper bound |
| --- | ---: | ---: | ---: |
| 30 | .000770 | .000290 | .00266 |
| 32 | .000640 | .000255 | .00244 |

Indeed, the [R2108 weight bounds](R2108-a-physical-diameter-chord-and-curvature-thresholds-for-the-frozen-waist.md) give $1.822778(.000770)+4.313759(.000290)<.00266$ and $1.945793(.000640)+4.650188(.000255)<.00244$. Subtraction from the [R2116 strict excesses](R2116-a-certified-waist-only-obstruction-independent-of-every-polar-trace.md) .05835 and .07518 gives the stated bounds. Thus any exact shoulder at these clocks also has to move the incoming trace away from this particular continuous terminal trial in the indicated load direction.

The residual of the trial inside the strip was measured on independent samples. A certified interior residual and continuation tube would be needed to transfer this result to the exact evolution of the original waist. The redesigned waist curves of R2132 prescribe different initial data.

[Directed terminal run 48907232094](https://github.com/Rogerhu12/math-research-public/actions/runs/48907232094) used [the terminal enclosure workflow](https://github.com/Rogerhu12/math-research-public/blob/b59c96b91c267829870a6d1c8ef5b310237c92e1/.github/workflows/larger-6b811939-osc-frozen-metric.yml). The two terminal reports are in archives with SHA-256 c025fe85031d4ee613fb4eb9086e93f771e3e1db96a577a2fc4639e08f05c38f and ba284dd542988b1967a1718adfda6e80308dc91a62143ebfc5ccb37371a5009f.
