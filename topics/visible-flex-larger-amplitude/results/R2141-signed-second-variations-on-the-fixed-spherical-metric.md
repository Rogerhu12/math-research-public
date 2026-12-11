# R2141. Signed second variations on the fixed spherical metric

The last two R2133 levels have nearly the same endpoint peak. We test whether the full Hessian can reveal a direction missed by the positive Gauss–Newton model. This is a numerical test in finite subspaces.

Let $F$ denote the two rows of the corrected derivative whitened by the original R2118 initial metric, and $R=FF^T-I$. For coefficient variation $v$ with corresponding derivative $D_v$, write
$$
 Jv=FD_v^T+D_vF^T,\quad
 K_S[v,v]=2\sum S:(D_vD_v^T).
$$
The exact Hessian of $\sum|R|_{\rm F}^2/2$ is $J^T J+K_R$. The raw quotient $K_R[v,v]/|Jv|^2$ must therefore fall below $-1$ for a negative second variation.

Use the R2113 training points and put $A=J^T J+2\cdot10^{-13}D$ with $D$ the floored normal diagonal of R2101. Let $b=-A^{-1}J^TR$. Run separate Ritz tests with $S=R$ and $S=R+Jb$. The latter tests a linearly corrected stress. Form three ten-vector Krylov sequences for $A^{-1}K_S$ starting at $b$ and two separately drawn inverse images under $A$ of normal random vectors. Reorthogonalize twice in the $A$ form. Discard the relative Gram spectrum below $10^{-10}$. Select the lowest resulting generalized eigenvector and rescale so that the largest sampled $|D_v|_{\rm F}$ is .001. Re-evaluate the quotients by the physical derivatives directly.

For $w=-A^{-1}J^T(D_vD_v^T)$, also test the actual paths $hv$ and $hv+h^2w$. The latter residual coefficients through order four are
$$
 R,\quad Jv,\quad Jw+D_v D_v^T,\quad
 D_vD_w^T+D_wD_v^T,\quad D_wD_w^T.
$$
Find candidate real roots of the derivative of the squared norm polynomial on $[-2,2]$, including endpoints, zero and dyadic comparison steps. Select by direct objective evaluation.

## Measurements

Here the level refers to R2133. The first column of numbers is the lowest Ritz value for $S=R$. The next column uses the same vector on the five-subcell grid with the true undamped quotient. The last two columns are the independent peak errors in ppm at the selected curved steps for the raw and linearly corrected stress, respectively.

| Level | $t$ | Ritz | Independent quotient | Raw peak | Corrected peak |
|---:|---:|---:|---:|---:|---:|
|3|1|−.00875|−.00880|.055028|.055034|
|3|.40625|−.17397|−.10190|.117172|.117140|
|5|1|−.02135|−.02142|.025690|.025692|
|5|.40625|−.17377|−.17452|.070413|.069807|

None of the eight selected vectors reaches the negative full-Hessian threshold. The fine-grid corrected-stress trial at the intermediate phase lowers the old peak .070086 ppm slightly but raises the independent RMS from .01928831 to .01928897 ppm. The largest sampled principal curvature over these trials is below 3.010. The level 3 raw intermediate trial moves the marked waist from the uncorrected 1.09916 to 1.09930, outside the R2121 displacement budget. The absence of a useful direction here is not a bound on the full spectrum.

## Reproduction

Restore [buckling.py](../notes/r2141-160.json), [physical_jets.py](../notes/r2125-156.json), [seam_sweep.py](../notes/r2113-154.json) and [angular_panels.py](../notes/r2101-151.json) with the R1839 loader. Use R2101 software and input, plus sweep.npz from R2113 and deeper.npz from R2133. Run buckling.py, seed 248843. The eight tests are from run 48838369705, job 150171212574, artifact 16552326063. Output SHA-256 values are `2a472bd27c702e56c376b58b533c2dcdc1d555ff2b5e6ad9fa36c84ec7f73256` for modes.json and `158ed44a856702acd8669fc6675a520814b33160edd2b94a70c2f73d075ac203` for modes.npz.
