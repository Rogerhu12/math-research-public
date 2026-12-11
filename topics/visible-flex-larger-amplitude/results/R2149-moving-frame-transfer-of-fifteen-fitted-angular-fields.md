# R2149. Routing the same fitted fields in the moving tangent frame

**Numerical test at fixed initial metric.** Start with all fifteen **given** angular spline fields from the fine R2087 experiment. Use the R2118 initial coframe to write the two derivative rows $D$ of the original $F_t$, with $N$ the unit normal of their cross product. Thus $R$ with rows $D,N$ is invertible even though the two tangent rows need not be orthonormal. At the disk pole use the R2125 two-jet. Use the ordinary polar Hessian away from the pole, with its first-order connection terms. At a label the material frame can be held parallel for this differentiation, using this same connection at every time.

Write $V_i$ for a given correction at a fitted time. With vector values as rows set
$$
 v_i=V_i R_i^{-1},\qquad
 v_{i,j}=(V_{i,j}-v_i R_{i,j})R_i^{-1}.
$$
For the derivative of the last row use $dN=-B(DD^T)^{-1}D$ where $B$ is the normal component of the same second derivative tensor. Let bars denote natural cubic interpolation in time of the indicated arrays, including the case of an entire product. Use target values $p=\bar v R$ on the new surface. Test two choices for the spatial derivative targets
$$
 d_j=\overline{v_{,j}}R+\bar v R_{,j},
 \qquad
 e_j=\overline{V_{,j}R^{-1}}R .
$$
The first is the derivative of $p$. The second transports the fitted gradients directly and need not be closed. Project either choice $a$ into the R2113 spatial space $(84,54,37)$ by minimizing
$$
 \sum_{\rm labels}(|Z-p|^2+|dZ-a|^2)
$$
on the three midpoint subdivisions including chart boundaries, using the fixed initial metric. These are the final smooth spatial fields. The raw function $p$ alone would ordinarily only be $C^1$. The constant matrices are positive definite. To verify this, consider a field of zero value and both zero first derivatives on the fit grid. At each sampled radius, each component is piecewise quintic in angle plus at most one nonconstant harmonic. On the first two angular cells this harmonic, if present, makes the fourth derivative strictly convex or strictly concave in each cell. But six angular zeros together with their first derivatives force at least eight distinct zeros of the continuous fourth derivative by Rolle's theorem, too many. Hence at each sampled radius the harmonic coefficient vanishes. On the cap the horizontal harmonic amplitudes come only from the first polar derivative, which already vanishes at the pole. The nonconstant vertical harmonic has amplitude a multiple of the third clamped radial B-spline, positive inside the first radial cell. Hence that amplitude vanishes identically too.

At every sampled angle, each radial quintic has three interior double zeros in its cell and vanishes identically. The remaining angular function at any fixed radius is a $C^4$ quintic spline vanishing at the three interior samples in each cell. This evaluation is injective. For the usual B-splines numbered $0,\ldots,n+4$, choose a sample strictly inside the support of each in increasing order. Use the first cell's three samples for the first three B-splines, one sample per intermediate cell and one extra sample in the second cell for the next $n-1$, then the last cell's three samples for the final three B-splines. Schoenberg–Whitney applies. This zero field has vanishing polar Taylor polynomial, removing the remaining low polar columns. All other coefficients vanish by linear independence in the two ordinary tensor spline bases and the full column rank of the explicit endpoint eliminations in R2113.

One further variant adds the projection of $sN$ to the first answer, this time weighting the derivative term by $2\cdot10^{-6}$ and using derivative target zero. Set
$$
 s=\frac{B:(E-\bar E_i)}{2|B|^2+.01},\qquad
 E=(D+d)(D+d)^T-I,\quad E_i=(D_i+dV_i)(D_i+dV_i)^T-I .
$$
The subtraction forces this correction to vanish at the input phases. In exact arithmetic both projections match all input fields and the zero initial field.

Test on four subdivisions per cell at offset .347 with chart boundaries and on all times $j/64$, the midpoints between successive input phases, .07736 and .833. The largest fitted coefficient discrepancy at the old knots is below $5.5\cdot10^{-16}$ before copying them exactly for evaluation. Peak and RMS are in ppm at the time of each peak. Curvature means the maximum absolute principal curvature at that time.

| Interpolation | Time | Peak | RMS | Curvature |
|---|---:|---:|---:|---:|
| Original world coefficients | .07736 | 18.54778 | 2.16575 | 2.98668 |
| Project $d$ | .07736 | 4.02758 | .45336 | 2.98668 |
| Project $e$ | .07736 | 1.78959 | .28721 | 2.98668 |
| Project $d$ and add the normal correction | .078125 | 2.39838 | .32319 | 2.98640 |

The raw peak occurs at the waist. The best peak moves into the band at $x=.49497,q=.13104$. Transport reduces the interpolation error but every construction still misses the one ppm target on this test.

Restore [transport.py](../notes/r2149-162.json), [physical_jets.py](../notes/r2125-156.json), [seam_sweep.py](../notes/r2113-154.json) and [angular_panels.py](../notes/r2101-151.json) using the R1839 loader. Use R2101 software and input, plus alltime-controls.npz from R2087 fine (artifact 16552970649, run 48837739053, SHA-256 `25fb193ba05dfed3fe80fbe86baea3ee681eb107f00b5199a5bea0323566e527`). Run transport.py. Run 48841402423, job 150182059045, artifact 16554635119. The SHA-256 values are `0f738a7186f396033375f8f60cf0d6e213849935a964b5b4d0bb1faa821c94b5` for routed.json and `b56513d481812b2323bd45afd36652752ba18f77d605b6c9fd3bc1ea56e3291a` for transported.npz.
