# R2137. Continuous affine changes at fixed reference

**Numerical test with geometric bounds.** R2129 gives a direction on the whole fixed-metric sphere. Here we measure two implementations using only the ambient first degree. For the R2118 map $F_t$ let
$$
 G_t=\operatorname{diag}\big(\sqrt{1+10^{-6}h_i(t)}\big)F_t,
 \qquad |h_i|\le 2,\qquad h_i(0)=0 .
$$
Use piecewise linear interpolation of the three $h_i$ at $j/128$. The first position and metric target stay unchanged. At every time the map is an embedding. For a linear map with singular values between $m$ and $M$, the normal dot product in the two-point test grows by at most $M$, since the normal transforms by the normalized inverse transpose. The squared distance decreases by at most the factor $m^2$. Thus the new reach is at least
$$
 .3308(1-2\cdot10^{-6})/\sqrt{1+2\cdot10^{-6}}>.33079 .
$$
The central antipodes remain and the terminal witnesses of R2118 give the same strict thresholds using $1.3751-.7102M$ for the material displacement and $1.72m-1.6534$ for the image difference.

Write $B$ for the two tangent rows of the original map whitened by the original initial metric. The new relative discrepancy in ppm is exactly
$$
 Z+B\operatorname{diag}(h_i) B^T,\qquad Z=10^6(BB^T-I).
$$
If $P$ is the largest signed upper error and $N$ the largest negative of the lower eigenvalue, balancing the signs by a single $h$ gives
$$
 h=(N-P)/(2+10^{-6}(P-N)).
$$
For unequal $h_i$ solve the convex minimax problem on a grid by exchange. At each trial take an eigenvector for each sign at the ten most restrictive points of that sign. Each supplies a linear cut in the three parameters and the epigraph variable. Include the scalar trial, retain the best feasible upper value, and use at most twelve exchanges with LP gap tolerance $10^{-6}$ in ppm units. At zero time set the controls to zero directly. The scalar controls satisfy the box by R2118. In the diagonal experiment the box is explicitly imposed.

## Measured extrema

Use one midpoint of each R2118 radial cell, 62 midpoint angles per quadrant, both chart endpoints and both angular endpoints to fit. Test at all $j/256$ on two subcells per radial cell and 97 angular subcells with offset .423, also including both endpoints. The maximum absolute eigenvalue in ppm, time and material location of each independent-grid peak are

| Film | Peak | $t$ | Band $x$ | $q$ |
|---|---:|---:|---:|---:|
| Unchanged | .802365 | .9765625 | 1.50974 | 1.30235 |
| Scalar | .784138 | .72265625 | 1.29691 | 1.46429 |
| Diagonal | .781534 | .9765625 | 1.59586 | 1.43190 |

At the old peak time the original signed extrema $P,N$ on the test set are .758458 and .802365. The diagonal trial gives .781534 and .776720. At the intermediate $t=.40625$ the diagonal trial reduces the peak from .721830 to .680545. A uniform decrease over all labels and times for these particular controls still requires enclosure. Neither the linear programs nor these samples constitute that proof.

## Reproduction

Restore [diagonal_trials.py](../notes/r2137-159.json) and [angular_panels.py](../notes/r2101-151.json) with the R1839 loader. Run diagonal_trials.py with the R2101 software and unchanged initial motion. Run 48837442952, job 150167921815, artifact 16551904249. The two outputs are linear_clip.npz with SHA-256 `cc5801f6b71c40e69ae1dd49caf41bef8ae95267c6553adcfca157bf371dff63` and clip.json with SHA-256 `b67e4033efcfba97b2dcd1425bb7df9e6a1bd6eb679ef5897549a324caef7075`.
