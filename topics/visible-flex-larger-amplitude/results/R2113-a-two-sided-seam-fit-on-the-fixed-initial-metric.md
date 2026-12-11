# R2113. A two-sided seam fit on the fixed initial metric

The largest independent errors in R2101 moved to the radial join. Retain the same sphere, initial metric, time interval and angular basis. Change both radial knot functions from uniform to
$$
 x(u)=x_{\rm end}\bigl(u-.55\sin(2\pi u)/(2\pi)\bigr).
$$
Use this parameter also for the sample positions. Include the seam from both sides, both poles by reflection, the waist and all vertical mirrors, on the training and test grids. Use three midpoints per cell in each direction for fitting, five points at offset .217 for testing. The waist, polar and seam equations of R2101 are imposed exactly in the spline space.

At each of two fixed phases solve six times, using $p=2,2,4,6,8,12$. Let $B$ be the physical tangent matrix whitened by the initial metric, $Z=BB^T-I$, and $J$ its derivative with respect to the position coefficients. Use the pointwise Frobenius norm of $Z$, divided by its maximum, raised to $p/2-1$ with a floor .02 as the residual multiplier $w$. With column scaling as in R2101, apply regularizers $10^{-9},10^{-10},10^{-10},3\cdot10^{-11},10^{-11},10^{-11}$. If $v$ is the damped solution for $-Z$, solve again with the same factor for right side $-(dV)(dV)^T$, where $V$ is the position correction represented by $v$. The second update $u$ therefore targets the omitted quadratic term. Select the zero update or the best of
$$
 \alpha v+\beta\alpha^2u,\quad
 \alpha=2^{-k},\quad 0\le k\le8,\quad \beta\in\{0,1\}
$$
by the actual $L^p$ mean of the Frobenius errors. Report final relative spectral errors in ppm. No angular or temporal restrictions on the reference metric are changed between solves.

## Results

Run 48834995160, job 150159243081. Restore [seam_sweep.py](../notes/r2113-154.json) and [angular_panels.py](../notes/r2101-151.json) with the R1839 loader. Run seam_sweep.py with R2101 input and software. All 36 steps returned.

| $t$ | Band, cap, quadrant cells | Original peak | Final peak | Final RMS | Largest displacement |
|---:|---|---:|---:|---:|---:|
| 1 | 36, 23, 18 | .76851 | .31608 | .13044 | .00024274 |
| 1 | 60, 38, 27 | .77643 | .12154 | .03229 | .00007543 |
| 1 | 84, 54, 37 | .77811 | .05503 | .01326 | .00001254 |
| .40625 | 36, 23, 18 | .71119 | .31709 | .09726 | .00015764 |
| .40625 | 60, 38, 27 | .72097 | .15023 | .03916 | .00001826 |
| .40625 | 84, 54, 37 | .72186 | .11666 | .02471 | .00002113 |

These are independent-grid measurements. Displacements are in physical units. In the final 15759-dimensional space both first steps use the full quadratic correction. The endpoint training peak then drops from .76855 to .06866 ppm, and the intermediate peak from .71642 to .21055 ppm. The last independent peaks are on the cap near $(y,q)=(1.17050,.05279)$ and $(.98145,.79149)$ respectively.

This improves on R2101 at the terminal phase. The deeper independent test at the intermediate phase still has roughly twice the endpoint error. The table does not establish an all-time rate, convergence to zero, or a new normal-tube bound.

Artifact 16549858167 contains sweep.json with SHA-256 `8c25f957f3e4e480240c9f064928e4ba6148ce5ca7b0993ef109b2239ff0b14d` and sweep.npz with SHA-256 `7f97a5c7c5bad89d0fd06203fe61cc4f12069d532a6df6e1a0854e8bd5d28e9f`.
