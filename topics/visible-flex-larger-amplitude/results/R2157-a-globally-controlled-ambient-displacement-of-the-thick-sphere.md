# R2157. A globally controlled ambient displacement of the thick sphere

**Proved geometric estimates and numerical fixed-metric test.** On the original R2118 sphere the coordinate correction below gives a continuous movie of closed embedded spheres with the original initial metric. Throughout the movie its reach exceeds $.3307$. The material and unlabelled displacements exceed $.664875$ and $.066575$. In a 257-phase independent grid test the relative Gram peak falls from $.803684$ ppm (rounded up) to $.760793$ ppm (rounded up). A continuous metric bound at this improved value and convergence under further refinement remain open.

## Ambient map and geometry

Write $F_t$ for the R2118 motion. In coordinate $i$ of the displacement, take

$$
\phi_{i,k\ell m}(p)=\frac{\sin(kp_i)\cos(\ell p_j)\cos(mp_h)}
 {\sqrt{k^2+\ell^2+m^2}}e_i
$$

with $(i,j,h)$ cyclic, $k$ positive odd, $\ell,m$ nonnegative even, and $k+\ell+m\le5$. At $a/128$, $a=0,\ldots,128$, use the saved vector $b_a$ of fitted coefficients. Take $b_0=0$ and interpolate linearly. The motion is

$$
G_t=(I+v_t)\circ F_t,\qquad v_t=.75\,10^{-6}\sum_\nu b_\nu(t)\phi_\nu .
$$

The fitter explicitly checks an absolute coefficient sum below $32.001$ at each knot. Interpreting the stored binary64 entries as dyadics permits the exact common bound $32.002$ (at most 168 nonnegative summands in binary64, summed with relative error below $168\,2^{-53}/(1-168\,2^{-53})$). Convexity extends this to the entire interval.

A product of the three trigonometric factors is the average of four sines with signed frequencies, all of Euclidean length $|\nu|$. Hence its normalized basis field satisfies $\|\phi_\nu\|\le1$, $\|D\phi_\nu\|\le1$, $\|D^2\phi_\nu\|\le|\nu|\le5$. In the last inequality use the bilinear Euclidean operator norm. For all $t$ this gives
$$
 \|v_t\|_\infty<.000025,\qquad L=\|Dv_t\|_\infty<.000025,\qquad M=\|D^2v_t\|_\infty<.000125 .
$$
The ambient map is bi-Lipschitz onto its image with lower Lipschitz constant $1-L$. The family is continuous in spatial $C^2$. Its initial map is $F_0$, so the diameter and first metric stay fixed. The two displacement functionals are 1-Lipschitz under this uniform perturbation of the moving endpoint with the initial endpoint fixed. Apply R2118's lower bounds $.6649$ and $.0666$.

For distinct points $p,q$ on one original surface, its reach $r\ge.3308$ bounds the normal component of the chord by $|q-p|^2/(2r)$ (Federer's characterization of reach, *Curvature measures*, 1959, Theorem 4.18). The linear image of its tangential component lies in the new tangent space. Taylor's formula therefore bounds the distance of the new chord from that tangent space by
$$
 \left(\frac{1+L}{2r}+\frac{M}{2}\right)|q-p|^2 .
$$
The new chord has length at least $(1-L)|q-p|$. Applying the characterization in the other direction yields
$$
 {\rm reach}(G_t)\ge \frac{(1-L)^2}{(1+L)/.3308+M}>.3307>.1D_0 .
$$

## Fitting and independent measurement

Use the actual initial R2118 metric. On one radial point per original cell, the radial endpoints and 52 angular interior points plus the boundaries of the reflection quadrant, use a cutting-plane linear program on the signed spectral supports. Fit independently at the 128 noninitial times and interpolate the coefficient vectors. The independent audit doubles the interior radial samples, uses 95 shifted interior angles plus the two boundaries, and evaluates the full quadratic metric at all $a/256$. The audit reported the following largest absolute generalized Gram errors in ppm.

| Fraction of fitted displacement | 0 | .25 | .5 | .75 | 1 |
|---|---:|---:|---:|---:|---:|
| Frequency sum at most 5 | .803683 | .788892 | .774124 | .760792 | .796522 |
| Frequency sum at most 11 | .803683 | .803683 | .803683 | .803683 | .803683 |

The $.75$ peak is on the shoulder, at time $184/256$, meridian $1.2678205$ and angle $1.3600285$. The uncorrected peak occurs at $250/256$. The fixed iteration budget in the larger space did not improve this audit. The all-time geometry estimates above apply independently of the finite spatial and temporal measurement.

## Reproduction

Restore [the programs](../notes/r2157-169.json) with the R1839 loader. Supply the R2118 coupled-state.npz and use Python 3.11, NumPy 2.2.6 and SciPy 1.15.3, with one BLAS thread. Run ambient.py. Run 48844783353, job 150194077771, artifact 16556691653. The SHA-256 values are 26ff155eb7eddea30676a24a4933509b4b79586dc97ee5348b73a54e1f58521b for ambient.npz and 7a59a0a74dd89e6ca2bdcbeb67fc3605642d4dae4c96ac575a0cb757f01ef436 for ambient.json.
