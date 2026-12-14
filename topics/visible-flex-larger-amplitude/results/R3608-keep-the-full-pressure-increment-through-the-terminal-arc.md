# R3608. Keep the full pressure increment through the terminal arc

Take R3532, removing the frozen return at knot 61. Traverse the whole final base arc with the increment interpolated between rows 61 and 62 from the same third block. All R3532 geometry conclusions persist. R3576 already includes the test for this choice on 61 and thus gives **the same upper bound below 311 ppb**. Its lower bound used the old final position and does not carry over.

On 61 retain both R3532 transfers, including the finer signs there. Among 39 strips sent to the second test, 20 still have margin less than $10^{-6}$ after charging. For those use [49215108387](https://github.com/Rogerhu12/math-research-public/actions/runs/49215108387). The remaining material on this arc is covered without change.

For each such strip take the R3516 derivative controls of the increment on each overlapping spline rectangle at both times. Restrict the radial coordinate of each derivative to the intersection with the strip before taking maxima. Indeed for a degree $n$ and normalized subinterval $[a,b]$ the restriction row $i$ consists of the coefficients of
$$
 (1-a+az)^{n-i}(1-b+bz)^i .
$$
This is the Bernstein blossom with $n-i$ copies of $a$ and $i$ of $b$. In the normalized parameters clip to $[0,1]$. Keep touching intervals with $10^{-12}$ overlap tolerance. Add $2\cdot10^{-10}$ in nanounits per component to the R3516 forward difference allowance before multiplying by degree factors and dividing by widths. Indeed the normalized endpoints cost below $10^{-13}$ on these inner strips by width at least $.00399$ and nearest conversion. Thus each restriction row costs below $2n\cdot10^{-13}$ in absolute sum by telescoping the factors, plus at most 100 roundings. Control norms below 7 by R3532 give absolute forward differences below 29 through order two.

Keep the 72 angular intervals separate. On each, take $g,H$ as in R3516. For the old map use its actual absolute coefficient masses in R3442 for the differential and Hessian norms $G,B$, adding $10^{-6}$ to each. These are the order-zero bounds in the old radial mass calculation, with mixed Hessian column weighted by $\sqrt 2$, valid because all three bases are bounded by one. Stretch exceeds $.206$ by R3442. Hence it suffices to charge
$$
 3.0238g(2G+g)+g B/(.206-g)+H+10^{-8}.
$$

At each old angular test node subtract from its smaller signed eigenvalue the maximum charge from all intervals intersecting its closed one-step neighborhood, enlarged by $10^{-12}$. The common dilation to true angular knots fits this enlargement. For any test box, every vertex then pays the charge for any given point of the box. Apply the old interpolation losses to the base signs alone and use R3516 at that point. This requires no differentiability of the charge. With the original $6\cdot10^{-6}$ reserve, the 20 strips retain margin above $.00002175$. The previously omitted displacement and differential bounds were already included in R3532.

SHA-256

    1efcc8337eb77d06cf282aa6fc1df1092f18ad29baf146b31781389884855cd9
