# R2153. Projected normal displacements of the fixed material movie

**Analytic pointwise minimizer and numerical whole-movie test.** Starting with the saved 21-knot, eight-field motion on the R2118 first metric, project a bounded normal displacement onto the globally tied quintic spatial splines. On an independently shifted grid at 257 times the full quadratic metric peaks at $.750901$ ppm (rounded up), with $.770658$ ppm for the input on that grid. Using the whole projected displacement gives $1.032415$ ppm. The optimum among the nine tested fractions is $1/8$. Continuous metric and reach enclosures for the projected movie remain open.

## Choosing the displacement

In a $g$-orthonormal frame let $E$ denote the current Gram error in ppm and $B$ the current second fundamental form using the signed unit normal $N$. The linearized Gram change from displacement $10^{-6}sN$ is $-2sB$ in these units. Write the half trace and traceless plane coordinates of $E$ as $p,a$ with $a=(x,y)$. Use $P,d$ for the analogous quantities of $2B$. The norm to minimize over $|s|\le2$ is
$$
 f(s)=|p-sP|+|a-sd| .
$$
If $|P|\ge|d|$ and $P\ne0$, the first term can be zeroed at $s=p/P$ and its decrease dominates the possible increase of the second term. When $P=d=0$ choose $s=0$. For $|d|>|P|$, write $m=(a\cdot d)/|d|^2$ and
$$
 h=\frac{|P|\,|\det(a,d)|}{|d|^2\sqrt{|d|^2-P^2}} .
$$
For $P\ne0$ the minimizer is the projection of $p/P$ onto $[m-h,m+h]$. Indeed the slope of the Euclidean norm term has magnitude $|P|$ at $m\pm h$, with the corresponding limiting subgradients when $a$ is parallel to $d$. For $P=0$ minimize the Euclidean term at $m$. Finally clamp the result to $[-2,2]$ by convexity. The implementation verifies the resulting linearized error does not increase at any training node.

At 129 uniform times fit the resulting vector values $10^{-6}sN$ in Cartesian components, with a squared spline-derivative penalty, then interpolate the saved displacement coefficients linearly in time. The initial field is zero. The domain, welds and initial form come from the input. Independent audits use the full quadratic metric of the displaced maps, including the effect of spatial variations of the realized normal displacement.

| Penalty | Uncorrected | Fraction $1/8$ | Full step |
|---|---:|---:|---:|
| $.00001$ | .770657 | .750900 | 1.032415 |
| $.000225$ | .770657 | .760180 | .891513 |

## Interpolation using derivatives at the 21 original knots

A second calculation differentiated the degree-25 rational input on each time slab, included the actual derivative of the downloaded piecewise-linear control field, then solved both the linearized spatial normal equations and a second pass including the quadratic Gram term. On the same spline space $(60,38,27)$ it produced one-sided quadratic Taylor data for each knot and penalty. Independent coordinate and first-metric evaluation included all original knots, the 257 uniform phases, and $.07736,.833$. The largest errors for the first-pass positional field are in ppm.

| Penalty | Linear interpolation | Cubic Hermite | Quintic Hermite |
|---|---:|---:|---:|
| $10^{-5}$ | 1.599079 | 5.689138 | 4.033422 |
| $3\cdot10^{-7}$ | 2.888490 | 11.635869 | 9.901743 |

On this differently shifted audit grid the seed peaks at $.765885$ ppm. The cubic and quintic interpolants attain the displayed high errors at $.96875$. The numbers give a reproducible failure of interpolating independently selected time derivatives, even with the original moving controls present.

## Reproduction

Restore [the programs](../notes/r2153-168.json) with the R1839 loader. Use the R2118 coupled-state.npz and the phase-span.npz and loewner.json from run 48839765030, artifact 16553571161. The two latter inputs have SHA-256 values 0d28d61605e783a665c5b26c3101f1c067a27578458f3efdc8d40c4047ca6dfa and 702abfa1b276af52496c62a03e45912e464f63d2435de2972a8b3210c2f83734. Use Python 3.11, NumPy 2.2.6 and SciPy 1.15.3 with one BLAS thread. Run normal.py and implicit.py. Run 48844768098, job 150194026229, artifact 16554824593. The principal outputs have SHA-256 values e8db4a5683f21a1e99894b49751190e123b223d8a2a38232a70e3e84489dd923 for normal.json and 034bda6c28b1b9a5934d1aea2f9114732c9c2de7e3c963241f59a67904d5ecf0 for jet-report.json.
