# R2110. Release the final surface with prescribed initial form and waist marks

**Numerical evidence.** Use the third state in [R2106](R2106-the-complete-prescribed-node-kernel-on-four-physical-films.md), with its original denominator, material coordinates, initial surface and marked trajectory. Lift each spatial coefficient through the physical polynomial basis, zero padding the radial blocks before resolving the new rim kernel. Add to the position
$$
 \frac{1}{d(t)}\sum_{j=1}^k(\cos(j\theta)-1)\Pi Z_j,\qquad
 1-2t=\cos\theta .
$$
If $b$ is the horizontal evaluation row at the positive waist mark and $p$ indexes its largest absolute entry, set $\Pi z=z-e_p bz/b_p$ on that component. Symmetry fixes the other components there and supplies the opposite mark. Thus all correction modes vanish at both marks at every time and on the whole surface at time zero. Hold the full lifted form at zero fixed throughout each solve. The change in the marked row was below $7.1\cdot10^{-21}$ on the final projected coefficients. Distinguish the exact inclusion of nested spaces from the rounding of the basis lift. The three lifted initial diameters agree to within $10^{-13}$ on this grid.

Use [the source expansion](../scripts/r2110/source.py) in run 48819902914 at b74ffdd638b13ca0ec08c1228460c8a6406d4358, with R2106 dependencies, three BLAS threads and its section 2 archive after 11 updates. Apply its full block Jacobian solve with these new time multipliers and the marked spatial projection. Retain numerator degree 21 and train on the 42 noninitial times of the order 42 cosine grid. The largest scaled directional check discrepancy at step $10^{-11}$ is below $1.02\cdot10^{-7}$.

| Section | $D,M,K$ | Shoulder, disk, quadrant | $k$ | $\eta$ ppm |
|---|---|---|---|---|
| 0 | 31,29,16 | 65,44,48 | 6 | .28 |
| 1 | 35,31,19 | 72,49,52 | 5 | .14 |
| 2 | 30,27,15 | 64,45,46 | 10 | .18 |

Check on 171 shoulder and 87 disk radii at 408 angles with 673 cosine and 169 uniform times. The first and third peaks occur near time .976 and .980, on the shoulder. The third final error alone is .80002 ppm or less. All three sampled support minima exceed .1315. These are three separate corrections of one initial input. Their order in this table does not define a refinement sequence, and these measurements alone give neither a whole-domain estimate nor convergence to an exact deformation.

| Section | Operator ppm, cosine grid | Operator ppm, uniform grid | Initial diameter | First and last half-chord | Largest curvature |
|---|---|---|---|---|---|
| 0 | 0.94045 | 0.94048 | 3.3050816 | 1.37513239, 0.71013241 | 3.015146 |
| 1 | 0.91798 | 0.91798 | 3.3050816 | 1.37513239, 0.71013241 | 3.015146 |
| 2 | 0.89990 | 0.88878 | 3.3050816 | 1.37513239, 0.71013241 | 3.015146 |

Uncommitted output archives in table order. Each line gives the Actions artifact, accepted updates and ZIP SHA256.

- 16542189943  12  59b20a736f0de96657d48a18fdff675636165ea9e62c7d785abc822078a57e89
- 16542454116  12  5aaf866ead71a0f9f3806966ec07f0ff2b807f3fa71f88c93580506e08cea3ee
- 16542003303  13  4f6ac7bc5a31fc6d014e6531a6c8acd7fef2b9a5884a272f848082f2e1c9b2bd
