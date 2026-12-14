# R4048. Uniform nonlinear interpolation budgets on five material arcs

For the R3924 test on the following R3800 strips, the extra signed contribution (R4040) costs less than $.00009$ in **chart ppb** for interpolation on the whole tensor. This includes the nonlinear inverse norm, all angles and all clocks on each strip.

Piece | Strips | Time degrees
---|---|---
20 | 0,58 | 14,14
33 | 0,6 | 15,15
38 | 11,185 | 13,13
42 | 0,13 | 13,13
61 | 0,318 | 24,23

Use [49275254756](https://github.com/Rogerhu12/math-research-public/actions/runs/49275254756). The strips lie inside single new radial cells. Use radial degree 16, each quadrant divided into 288 equal angular intervals of degree 18, and the displayed time degree on each R3924 interval. These are eighths on the first three pieces and sixteenths on the last two. They split the pressure cubics. Dilate the pressure grids to uniform angles as in R3964, hence the angular intervals also respect both spline grids. Only derivatives of the resulting polynomial pieces are used in the interpolation estimate.

Take R3800's uncompressed tangent power series after the absolute mass and integer precision tests. For the old initial Gram take row zero from its integer products. Its actual central eigenvalues exceed $.21^2$ by R3580, with R3800's errors. For the three entries of this Gram take the nonconstant weight of R4040, zero on constant powers, and use the larger eigenvalue of the three nonnegative sums with $5\cdot10^{-11}$ added before division by $.21^2$. For a time test this Gram is constant. For each tangent take the weighted absolute sum, and for the second jet count the radial derivative of the first column and twice the angular derivatives of both columns. This overcounts the mixed entry. For the radial derivative multiply by $j/d$ on radial power $j$, using power $j-1$, where $d$ is the radial half-width. For angular differentiation multiply by the mode.

Before weighting pressure, use $1.3\cdot10^{-6},.0009$ for the tangent and second jet by R3924's pressure control test. The first number dominates the Frobenius norm and the second includes the mixed entry twice in quadrature. Use the Bernstein factors of R4040 with widths $.00399,.0039$ for pressure and material in radius, respectively. In angle use widths $\pi/144,\pi/192$ and half-width $\pi/1152$. In time use $(1+r)^3$ for pressure on each restricted segment, and $1+r$ on the material line. The pressure derivative norm controls remain valid after restriction by positivity.

Use the recorded minimizing radii separately. The radial, angular and time upper bounds are below $1.5\cdot10^{-9},.000088,6\cdot10^{-15}$ respectively. For arithmetic, the coefficients bounded by R3800 are converted with absolute floor $2^{-142}$ and relative error below $10^{-14}$, or can be taken as the exported coefficients for this auxiliary test. The positive weights use fewer than $10^6$ summands. The values of expm1 and $\cosh(k\,\operatorname{arcosh}(1+r/N))$ may equivalently be bounded from above with $10^{-9}$ relative enlargement. In the first case use positive exponential series through term 48 at arguments below 4, adding twice the next term. In the second use the positive Taylor formula for $T_k$ at one. For these recorded radii $2\eta+\eta^2<.96$, so even $10^{-7}$ relative enlargement on the inputs costs less than a factor $1.001$ overall. The displayed bounds allow this increase. Telescope starting in angle, then radius, then time with both preceding norms below four as in R3964.

For restoring the differential series in a subsequent calculation, DROPPED_HESSIAN bounds the extra second derivative loss from truncating the tangents here by $2\cdot10^{-14}$ in all. Indeed this is the discarded first-column mass multiplied by its radial derivative factors before summing, plus twice 165 times the full discarded mass for angular derivatives. R3442's separate clock error remains available as in R3800. Numerical evaluation of the new field samples and the full price test are separate.

SHA-256

    bc53f108e8d052a562c5c8178049c0f8c119be52eda9e3d2f65189cd8bfcd212
    055133473478aeef0ac6e02a1e38b882dfc92f70ae2de435d6267dee17cce411
    203d2e4d2237dfff6055a9e600fc1172397e64831a64af914baeb9faedc76c23
    99f46f5f42b577d93adc41a46549477d5c1a3cc78440a4cccef029b6ec72f853
    d802fc0e89a9f49a318d0a98136b843274503dd398fd708d77ac440202e886a0
