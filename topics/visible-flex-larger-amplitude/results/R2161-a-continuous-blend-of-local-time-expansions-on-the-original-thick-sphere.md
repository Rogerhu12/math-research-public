# R2161. A continuous blend of local time expansions on the original thick sphere

**Constructed coefficient paths and numerical fixed-metric refinement.** On three spaces of tied polynomial splines, use local quadratic expansions fitted to the unchanged R2118 movie and blend their corrections at each time. Audits against the initial metric of that same movie give full-interval sampled peaks $.806754$, $.750855$ and $.736171$ ppm (rounded up). The labels, reference form and physical time interval are common. The three independent spatial audit grids change with the spline spaces. These tests leave continuous metric enclosure, tube control for the corrected maps and convergence to solver tolerance open.

## Construction

Whiten the two tangent vectors by the Cholesky factor of the initial form. At a temporal center choose the discrete normal matrix of the linearized Gram errors for the original position field $F$. Add the positive regularizer for component values and both spatial derivatives. Compute the coefficients of the solution through order two in time using the differentiated original rational Bernstein data. Repeat with the quadratic term of the first correction added to the right-hand side. Use one-sided data at the two interior time-slab boundaries. This yields two Taylor polynomials per side of each center in one fixed material displacement basis.

Use the exact centers $j/N$ to define the mathematical path at each level with $N$ intervals. The saved vectors are the center data and the audit evaluates the formula in binary64. Between centers, with $u=Nt-j$, form four candidates from the two neighboring centers, plus the uncorrected field. For a candidate whose whitened derivative is $D$ and original whitened first jet is $A$, write
$$
 L=AA^T-I+AD^T+DA^T,\qquad Q=DD^T.
$$
Its score $b$ on the fixed probe grid for this level is the maximum, in ppm, of $\lambda_{\max}(L+Q)$ and $\lambda_{\max}(-L)$. It bounds both signs of the actual quadratic Gram error there because $Q$ is positive semidefinite. Multiply the respective raw weights $(1-u,1-u,u,u,10^{-5})$ by $\exp[-\operatorname{clip}(200(b-b_0),-500,500)]$, where $b_0$ is the raw score, and normalize. The resulting convex combination defines one displacement field. On each open interval its coefficients are continuous because the finite spectral scores and the clipping map are continuous. At an interior center only its own two expansions and the zero field retain weight, and its left and right constant coefficients agree. At $t=0$ both constant fields vanish by the initial metric. Thus the construction defines a continuous spatial-$C^2$ position movie using the same initial position. The probe grid used in the blending weights is also the grid used for the reported spatial metric test.

## Actual quadratic metric measurements

Use the union of the 129 phases $j/128$ and the 128 interior phases $(j+.357)/128$. The training grid at each center uses the relative offset $.5$ and subdivision factor 3. The spatial probe uses offset $.319$ and factor 4. Peaking over the two welded material charts and all registered test phases gives:

| Spline intervals (shoulder, disk, quadrant) | Time intervals | Regularizer | Original ppm | Blended ppm | Largest sampled displacement | Largest sampled derivative correction |
|---|---:|---:|---:|---:|---:|---:|
| $(32,20,16)$ | 24 | $10^{-6}$ | .803118 | .806753 | .000009054 | .000044377 |
| $(48,32,23)$ | 32 | $3\cdot10^{-7}$ | .803326 | .750854 | .000009068 | .000177824 |
| $(66,44,31)$ | 40 | $10^{-7}$ | .805574 | .736171 | .000016268 | .000397041 |

The original peak increases slightly as more spatial points are tested. The derivative changes grow as the refined fits reduce the sampled peak. The second-jet diagnostic in the code is a pointwise estimate incorporating tangential and normal components of the correction. It is sampled and does not enclose reach or exclude a distant normal collision.

## Reproduction

Restore [the five programs](../notes/r2161-170.json) with the R1839 loader. Use Python 3.11 with NumPy 2.2.6, SciPy 1.15.3 and one BLAS thread. Supply the R2118 coupled-state.npz of run 48822680241, artifact 16543322183, and run blend.py. Run 48850452868, job 150214158314, artifact 16559207500. The SHA-256 values for trace0.json, trace1.json and trace2.json are respectively b3890a54a61e1f1325c2279eb3be48fdd5a2dde596fe72b5b31aee222e432ebf, a5ed51cd6a85fe08b8fe2e1d28c8eb59adde018b305424d92fe2cd32acb35309 and b9acff3e927eaf86359ed12909162c88faf2ad7a0700c18ec9041b0a92101f39. The full-time functions are regenerated from the saved or recomputed center tables by the weight formula above.
