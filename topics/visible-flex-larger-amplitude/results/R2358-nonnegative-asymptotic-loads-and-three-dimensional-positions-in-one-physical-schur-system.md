# R2358. Fit two nonnegative characteristic loads together with the global positions

**One fixed R2246 section 3 initial surface.** Optimize true full-band moving positions *together* with ideal nonnegative loads on both asymptotic families. On the independent grid the best early-time remaining peak is $.039466$ ppb, with RMS $.004008$ ppb, while the positions by themselves cost $65.933$ ppb. The ideal loads are a separate feasibility test. None has been counted as a physical wave in the position column.

In the initial orthonormal frame write the current second form $(L,M,H)$ and $\Delta=M^2-LH$. On the strict support use unit covector squares in the directions $(M\pm\sqrt\Delta,H)$, annihilating the respective null tangents. Suppress both below $\Delta=.002$ or $|H|=.002$ with squared quintic ramps of width .03. On the shoulder interval use radial Gaussians with a squared quintic envelope and periodic angular kernels paired by reflection between the two signs. There are $7\times14$ paired generators on $(.43,1.41)$ for the coarse solve and $10\times19$ on $(.358,1.439)$ for the fine solve.

With generators $D$ frozen for a single update, minimize the squared weighted norm of $R+Jv+De$ with damped movement $v$, a diagonal energy penalty, and $e\ge0$. Eliminate the entire position block by the R2162 band factorization and solve the reduced positive quadratic by nonnegative least squares on its Cholesky factor. Use cost-decreasing trials with up to five quadratic metric defect corrections to the position and interpolate the nonnegative energies. Refresh the generators after each accepted update. The energy fee decreases from .025 to .000001 over eight systems. Use five interior radial probes and a shifted independent seven-probe grid with offset .273. The latter **recomputes** both the second form and the loads.

|Moving counts|Time|Bare peak|With ideal loads|Ideal RMS|Peak load trace|Positive entries|Bare curvature|
|---|---:|---:|---:|---:|---:|---:|---:|
|138,96,49|0.01953125|102.104562|0.084851|0.016510|110.224622|32|2.996145|
|138,96,49|0.31640625|20.509792|0.107922|0.021011|26.578258|33|2.877331|
|138,96,49|0.703125|17.883178|0.575791|0.107473|32.699845|19|2.877190|
|163,108,56|0.01953125|65.933249|0.039466|0.004008|76.149919|68|2.996168|
|163,108,56|0.31640625|134.903770|0.104556|0.011402|174.937446|85|2.877415|
|163,108,56|0.703125|61.979559|0.251737|0.022251|75.576167|49|2.877195|

All four metric and load columns are ppb. In particular the $.703125$ loaded RMS decreased sharply at the finer resolution while its peak is still above $.25$ ppb. The relatively large requested trace is important for curvature at finite wavelength. This experiment alone does not solve the physical transition problem.

[rebuild.py](../scripts/r2358/rebuild.py) prints the solver from the tracked inline program at commit `ee1c919d78fcd853b316e0a4645d128f58fb9a76` with exact line edits. Fetch that commit for a shallow checkout. Use R2162's environment with SECTION 0 to 5. [Run 48924998209](https://github.com/Rogerhu12/math-research-public/actions/runs/48924998209). ZIP identifiers and SHA-256 in table order:

~~~text
Loadfit 0 16596550836 ed2c24708b6875f968cf618fccf60413aed59c9cf6e7ed347d4e53df6861b95e
Loadfit 1 16596765677 ad5500367a6cae9732b12fb5d07db59a0583b0ec66f9dce7b9d682482dc70536
Loadfit 2 16596640286 d172459b4786372c73327154aa3d8cf8cbbcf4c086c24741496b1936e7ac256e
Loadfit 3 16596305629 51c6a19ece127109b86cd2fd3e21a298a64c102c97e374e5fd5e3f699afb6f5f
Loadfit 4 16596243834 bfe7dd6f4319c3a268e62cc26702458283515c387ca5756e10db2b0379f2a909
Loadfit 5 16596481181 e04033970b0ecd8a4ae610f1707f665f267639d7c1a4311bef7c883bf26b0c35
~~~
