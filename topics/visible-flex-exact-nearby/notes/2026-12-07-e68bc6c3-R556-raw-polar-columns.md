# Complete raw polar conormal defects at the physical \(P_3\) rotation lock

Take the nonlinear \(P_3,\alpha_{1693}\) solution of R556, with its moving simple turns and its full raw polar interface from R559. Evaluate the original R547 material incident cubic at each actual turn, including the full angular orders up to 268 and the actual \(1/(w^2W^{3/2})\) conversion of the prescribed momentum numerator. In the R558 orientation let \(\Delta_S=\Lambda_S h_L-p_L\) and \(\Delta_N=\Lambda_N^*h_R+p_R\). In normalized material \(L^2\), the following bounds include every output order.

| Physical turn | Input 10 | Input 13 |
| --- | ---: | ---: |
| South | .01320993 | .01488276 |
| North | .03257280 | .03367449 |

On each outer positive annulus use the compact degree-84 angular lift of the prescribed height and restore its exact trace through degree 268 with the square cutoff of width .001. At each actual turn \(e\), integration by parts against an arbitrary unit adjoint raw Poisson extension bounds the full conormal discrepancy by
\[
 e_0+e_h+P_{\rm raw}(I+J+I_h).
\]
Here \(e_0\) is the turning momentum error, \(e_h\) the turning contribution of the trace repair, \(I\) the volume residual, \(J\) the sum of the material flux jumps and \(I_h\) the residual of the trace repair. The lift has zero support on the far polar neighborhood. The two raw Poisson multipliers from run 47783365911 are below 6.707250 and 10.523659, respectively, including the complete polar interfaces. The transpose has the same relative perturbation bound.

The [strong conormal checker](r508_physical_material_integral/strong_polar_conormal.py) and [projected coefficient bound](r508_physical_material_integral/projected_polar_coefficients.py) cover the R556 parameter and field enclosure on every material leaf. The observer includes actual turn displacements below \(2.501\,10^{-11}\) and \(4.501\,10^{-10}\) south and north in the radial integration, the seams of the compact lift and the incident traces. It splits each terminal interval at all intersecting scalar and metric nodes. The complete material quadrature uses 4096 angular evaluations with an analytic remainder. The north volume and trace passed all 5136 closed cells. The [receipt](2026-12-07-e68bc6c3-R556-raw-polar-columns-receipt.json) records both sides, the five separate costs, the input and trial digests and the two successful jobs.

These four column bounds price one component of the R556 full Wronskian comparison. The product of the two conormal bounds with the present momentum-to-height price is too large to transfer the R558 determinant directly. The R540 determinant remains a conclusion at its original two media.
