# The best common metric at a material point of an unchanged resonant film

**Status.** The reduction to convex inequalities and the smooth-center assertion below are exact. The reported optimizations are floating-point tests on the frozen section-two R2106 trajectory. All spatial positions, control coefficients, time nodes and material labels were kept fixed.

For a compact time interval, let $A_t(p)$ be its positive definite induced forms. A metric $g$ can satisfy $(1-\epsilon)g\le A_t\le(1+\epsilon)g$ at a fixed material point, with $0\le\epsilon<1$, precisely when there is a symmetric $X$ such that
$$
(1-\epsilon)A_t\;\le\;X\;\le\;(1+\epsilon)A_t\qquad\text{for every }t.
$$
The substitutions are $X=(1-\epsilon^2)g$ and $g=X/(1-\epsilon^2)$. Testing each pair of inequalities on unit vectors makes them affine in the three coefficients of $X$ and in $\epsilon$. For a finite list of directions the largest and smallest time values of the corresponding quadratic form provide all inequalities in each direction. An eigenvector where a missing matrix inequality fails supplies a new direction.

This pointwise test also gives a global existence criterion with a strict margin. Suppose every point of a compact smooth material surface admits some form obeying the displayed inequalities strictly at the prescribed $\epsilon$. Extend the form at each point as a constant matrix in a local coframe. Joint continuity and compactness of time give a neighborhood on which the same extension still satisfies all times. A smooth partition of unity on a finite cover assembles the local extensions. Convexity preserves the full set of inequalities and positivity pointwise, hence gives one global smooth $g$. In the presence of a finite group preserving the input family, averaging the result gives an invariant metric with the same strict bound. A finite spatial grid still requires control between its nodes to invoke this criterion.

## What the original film permits

Run 48821861620 consumes the R2106 analytic state in artifact 16539471788, SHA-256 `3b557c5ad81404635f5dda00b078f72cef66bd8ea7a102839497063e0d167053`, with $(D,M,K)=(28,25,14)$, degree-21 rational time interpolation, ten denominator parameters and eleven paid iterations. The fine calculation used 241 shoulder radii, 115 polar radii, 125 angles per quarter and 1345 times. It evaluated all three Cartesian Gram components. It searched for an independent metric at each sampled material point.

| Center | Maximum sampled error, ppm | Temporal interpolation estimate on the same spatial nodes, ppm |
|---|---:|---:|
| Actual initial metric | 1.063537138 | 1.063544771 |
| Mean over 85 time samples | 1.249400816 | 1.249409231 |
| Half the shift toward the mean | 1.156405968 | 1.156413992 |
| Pointwise directional optimization | 1.005015371 | 1.005108333 |

The temporal estimate uses the degree-42 cosine numerator of each Gram entry multiplied by the squared denominator. On a cosine-angle interval of width $h$, the interpolation error of a matrix trigonometric polynomial with coefficients $T_j$ is bounded in spectral norm by $h^2\sum j^2\|T_j\|/8$. The code applies the same estimate to the positive squared denominator and uses the nodal endpoint errors. The evaluated coefficient arithmetic is floating-point. Those estimates give neither an interval certificate for the coefficients nor a spatial continuum upper bound.

At one disk point $y=.9969653386589747,\ q=1.292106655911931$, the times $1$ and $.4058960795336999$ constrain the same material tangent. If their two squared lengths are $a,b$, any admissible common metric must have $\epsilon\ge|a-b|/(a+b)$. The fine calculation gives $1.005015370276113$ ppm from this quotient. In the frame whitened by the initial metric the coefficients of the directional quadratic test were $(.612701726167312,.9742655098460752,.38729827383268794)$; the middle coefficient multiplies the single stored off-diagonal entry. The original frame has initial $E,F,G=(6.285951647228855,-.08939619322560477,1.2475219489095195)$. The result concerns this material film irrespective of the reference metric. [R2079](R2079-one-enclosed-two-time-polar-tangent-rules-out-a-one-ppm-centre-for-the-original-resonant-film.md) subsequently certified a lower bound greater than 1.0010177 ppm from the same point and paired times by directly enclosing the original physical tangent.

## Reproduction and original returns

Use `.github/workflows/larger-6b811939-common-metric-centres-of-the-unchanged-resonant-motion.yml` with the two frozen `LEVEL` values. The complete fine output archive has 1054967 bytes, SHA-256 `41abce81fe7fa934524b4fc834985cb37080b98b45b7e27b382eaf5039c375c9`. The original coarse HiGHS cut solver stopped on a near-repeated inequality after completing the shoulder and four polar radii. The largest optimized errors seen there were $0.93189$ and $0.98299$ ppm, respectively. Run 48834373891 retained the original fine result and skipped its computation. With the same coarse input it read back all 129 completed shoulder radii and four completed polar radii, solved only the remaining 61 polar radii, and combined the recorded center diagnostics. Its full original coarse center maximum is 0.982624821 ppm on the sampled times and its temporal interpolation estimate is 0.982988386 ppm on the sampled spatial nodes. Thus the coarser material grid missed the conflict subsequently located on the finer polar grid. The coarse suffix uses a second LP solver on nearly duplicated angular cuts and retains a direct physical upper and a two-time lower even when an optimization does not converge. The recovery archive 16551365908 is 113432 bytes, SHA-256 `7810d3152a3fc5d3a182a6304367e64130cc8d6e6e3200167df68af5b5d36f8f`. Its `centres.json` is 8179 bytes, SHA-256 `592da83b90d52536d80e621050fec578e0618e0e526f9293373dded9023ef382`.
