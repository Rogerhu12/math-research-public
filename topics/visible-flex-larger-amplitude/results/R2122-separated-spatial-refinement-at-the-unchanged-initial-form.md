# R2122. Separate angular and radial normal equations on the fixed one ppm sphere

**Numerical refinement on a fixed input.** Use the exact same start, domain and time variable as [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md). Evaluate the finite reference by its stored physical jets, imposing the seam jets from the disk. In the first polar cell evaluate $p/r$ after removing the constant harmonic contribution to the angular derivative, and cancel the linear terms in the two regular second derivatives before division. No analytic meridian is re-solved. Each solve varies one actual map and compares with the same initial metric. Only six times are solved here.

### Separated normal equations

Add displacements in the nested [R2110](R2110-release-the-final-surface-at-fixed-metric-and-marked-trajectory.md) spaces. Use the stored physical radius and seam derivatives, shoulder Chebyshev degree $D$, angular degree $M$, and $K$ disk Jacobi terms for each mode. With $y$ the normalized disk radius the latter are $y^m P_j^{(0,m)}(2y^2-1)$. Impose all seam and waist two-jet constraints before training. Keep the waist half-chord fixed by imposing a single homogeneous row $b^Tz=0$ on the horizontal displacement at the mark.

In the frame obtained by Gram–Schmidt for the initial metric, write $u,v$ for the two current spatial derivatives. Set
$$
 r=(|u|^2-1,\sqrt{2}\,u\cdot v,|v|^2-1).
$$
Use the order sequence $2,2,2,3,4,6,8,10,12$. For order $p$ take $s=\max(10^{-25},\max |r|^2)$ and freeze the row multiplier $(|r|^2/s+.025)^{p/4-1/2}$ on that step. Measure acceptance by the sum of $(|r|^2/s+.025)^{p/2}$ with $s$ fixed.

For derivative $i$, coordinate $f$, mode $m$, write the basis evaluation as $B_{fim}(x)Q_{fim}(q)$, where $B$ is a row over radial coefficients, also defined on the disk. Write $L_{fi}$ for the vector of weighted local derivatives of $r$ with respect to this unwhitened column entry. The block between $(f,m)$ and $(g,n)$ is the sum over $i,j$ of
$$
 \sum_x B_{fim}(x)^TB_{gjn}(x)
 \sum_q Q_{fim}(q) Q_{gjn}(q) L_{fi}(x,q)^T L_{gj}(x,q).
$$
This permits batched matrix multiplication over the angular modes and avoids the tall full derivative. For the positively damped normal matrix $H$, use the constrained inverse
$$
 H^{-1} - \frac{(H^{-1}b)(H^{-1}b)^T}{b^TH^{-1}b}.
$$
Apply it first to the negative weighted gradient, obtaining $d$. Since the residual is an exact quadratic in positions, evaluate the pure quadratic remainder along $d$ by subtracting the original and linear terms. Apply the same constrained inverse to the negative weighted adjoint of that remainder, giving $v_2$. Test $\lambda d$ and $\lambda d+\lambda^2 v_2$ at the same halving steps, keeping only an improvement. The gradient, directional normal product and centered spatial derivative checks at the beginning of all 18 solves have scaled discrepancies below $1.47\cdot10^{-8}$.

### Actual independent checks

Use [the program](../scripts/r2122/fixed.py) directly as coupled.py, Python 3.12, NumPy 2.2.6 and SciPy 1.15.3, three BLAS threads. Run 48837383121 at 3c077dc51fe97032aab6940dcc219992e8895da9, SECTION 0 through 5 in table order. Each level starts with zero correction. The $(D,M,K)$ triples are $(31,29,16)$, $(43,41,22)$, $(56,55,31)$. The shoulder, disk and quadrant sample counts are respectively $(70,47,49)$, $(98,66,67)$, $(124,89,89)$ with endpoint aggregation by the cosine map in both radial coordinates. Check each result independently on $(259,162,166)$ including the two axes, waist, rim and pole. Report the true relative operator maximum in ppm on this grid, followed by final-grid root mean square of $|r|$ in ppm and the largest absolute principal curvature at the finest level.

| Time | Level 1 | Level 2 | Level 3 | RMS | Curvature |
|---|---|---|---|---|---|
| 0.125 | 0.187327 | 0.071526 | 0.055384 | 0.028617 | 2.968517 |
| 0.25 | 0.303785 | 0.115756 | 0.094617 | 0.033934 | 2.923640 |
| 0.40625 | 0.357834 | 0.136326 | 0.103170 | 0.035896 | 2.869591 |
| 0.75 | 0.288239 | 0.073777 | 0.040880 | 0.012940 | 2.913726 |
| 0.975 | 0.388542 | 0.085122 | 0.019378 | 0.006865 | 2.995286 |
| 1 | 0.427084 | 0.086891 | 0.022462 | 0.012241 | 3.012489 |

All six peaks fall twice. On level 3 the peak has moved into the disk near relative radius .819 to .835 at every time in this test. Maximum measured position changes are below .000021, while at time .40625 the first radial derivative changes by over .00059. Resolving the positions alone therefore says little about the remaining strain. These finite grids give no new all-time or reach bound. Time interpolation must be checked separately and the finest error is still much larger than $10^{-11}$.

All 27 updates per section were accepted. Uncommitted Actions artifacts with ZIP SHA256 in section order.

- 16550499472  7d6d853cc3d47d521a77a5d02f9def40ab37347d27897d971054b869f7bf15e9
- 16551479683  6e8a3166cf4d3aa65e8adcf5b7f0911abf05a6aff5035abec6ae09faec055294
- 16552039538  dcf7eb69ef631b36655a2cad6524173aee512817ea7f663ef1080f8b0687a62b
- 16551669576  da07901fd40e2aaec36c0635a7210e47f1e6aa0914c4128c2eab95364128c7a6
- 16550444382  ab3ad4fcf0424a34d4bffa7138899de031741ec5cabb0140b07cb353e3403c82
- 16552039445  073d7702949eb4cd59968c08c3539cbaf9e143c5794e7241cd891653816927ae
