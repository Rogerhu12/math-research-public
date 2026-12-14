# R4024. Angular and time estimates for the two cubic continuations

In piece order $34,38,33,20$, [49272258284](https://github.com/Rogerhu12/math-research-public/actions/runs/49272258284) uses all 892 pressure strips. Use the R3732 displacement at $s=1$, with both pressure squares. Take the chart price before conjugating by R3964's $W$. Write $m$ for its operator bound and $\delta$ for the initial frame defect.

Use an auxiliary **exact** transfer $P_*$ from the converted R3740 coefficients. Keep radial powers to six and time to eight in the tangent, Taylor-expand angular factors to degree ten at the middle of each cell, and use the converted degree-six pressure position controls. Map the stored angular intervals to equal intervals as in R3964. This defines the same polynomial on an entire time half by the spline law, of degrees $11,12,16$ in time, radius and local angle. The discarded tangent mass in ANGULAR_FULL is below $2.527\cdot10^{-12}$. Hence the uniform difference from true transfer is below $.000127$ by R3740, including $.00001$ for the coordinate change as in R3964. A direct R3968 node in this setup can use $.00014 m^2+.000001$ ppb for the error against $WP_*W^t$.

**Angle first.** For a fixed time use R3964 on its quarter. The recorded DCT polynomial differs from $P_*$ by less than $.00024$ in chart norm, since $.000010$ at the nodes is amplified by less than 22 and R3964's transform cost is below $.00002$. Here the mixed transfer before conjugation has entries below 5 by R3740, R3768 and R3684 or their enclosing estimates, and the direct DCT cost allows even 20. Use either quarter at a break. For R3964's $(12,128,2048,32768)$ the fourth derivative costs with angular step $\pi/1440$, including the factor $1/24$, are below
$$
 (.000298,.000486,.000291,.000442)(1+\delta)/1.01 .
$$
Thus for interpolating $WP_*W^t$ by R3968 on a closed angular sector, add $2.65(.00024)m^2$ to these costs. The $2.65$ allows a direct restoration and a restoration on the one-sided cubic.

**Time.** In each piece use both time halves. On either half extend only its pressure cubic to the whole interval, leaving the R3740 retained tangent unchanged. In quarter units this is R3828 with either zero or $(t-2)^3$ in place of $(t-2)_+^3$. Apply the same DCT as in R3964, now on the entire time interval. CUBIC_CAPS uses the same center-metric test and the sum of the norms of the transformed coefficients weighted by the fourth powers of the **time** indices. These bound the fourth derivative in the full time cosine angle. The four upper bounds are
$$
 (145,221,178,480)(1+\delta)/1.01 .
$$

The absolute time row sum on the conversion grid is at most $29.001$. This includes the affine terms. R3740's nodal error argument with the new row gives less than $.0002$ in chart norm. Indeed $2(30.01)(2100)10^{-9}$ covers tangent errors and
$$
 2(1.6)(30.01\cdot4\cdot10^{-8}+5\cdot2100\cdot10^{-10})
$$
covers the derivative entries and row errors. Use $10^{-10}$ for the row since the formula has at most 60 elementary operations on the exact integer differences with $|t|\le4$, each absolute expansion sum below 1000 and phase error below $10^{-15}$. The residual budget covers the quadratic terms and products. The raw time samples now have entries below $210000$. R3964's DCT budget with that raw bound multiplied through the following two transforms costs below $.0002$, using also the reported maximum $7.018$ after time transformation. Thus $.005$ covers the difference from $P_*$ **on this continuation**. By Bernstein's inequality, add $11^4(.005)m^2$ to the displayed derivative bounds. In particular for time step $h$ use these enlarged bounds times $h^4/24$ even in the one-sided intervals adjacent to the middle clock. No derivatives across that clock are used.

SHA-256

    3250d7e86e3387c5ebf3a975392c2663f885a7af9581460817bc66b020f48d0f
    59cd8ffbdb6cb11c88ec22ea2f3432db84588d4973b8ba1323980f23d25a03ed
    7070c6ae7a4fd379d10ffb9c716befaafb70e1885e925344b7da79f99f730249
    be9b7b4269cab198bdc940f29409f379d138bbd8e03d1170beaa5363d7480608
