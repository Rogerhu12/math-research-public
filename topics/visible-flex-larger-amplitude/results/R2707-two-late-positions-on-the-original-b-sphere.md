# R2707. Two late positions on the original B sphere

Keep the B material labels, initial position and its Gram. From R2675's 54-mode positions at .972 and 1, project the two signed whitened Gram eigenvalues onto [-τ,τ]. A banded, unanchored position solve in the true (1229,768,54) world spline space carries the tensor update back to both charts. Accumulate the multiplier and include the exact quadratic change of the Gram at every step. Retain the best step for each radius. Select by the larger of the two independently reconstructed whole-grid peaks. The two columns in each cell are the radial/angle offsets .317 and .863, with nine radial probes and both angular axes. Units are ppb.

|Position|.972|1|
|---|---:|---:|
|R2675 starting point|.01657897 / .01669636|.01326067 / .01333487|
|R2715 ambient gradient|.01526771 / .01531962|.01278365 / .01286739|
|R2707 slow radii|**.01454500 / .01465983**|**.01191811 / .01196304**|

The selected radii are .014 and .0116. Their maximal measured absolute curvatures are 2.976261 and 3.019922. Each first grid peaks on the disk near r=.75253. Each second grid peaks on the shoulder, x=1.57265 or 1.52641. At 1 the Frobenius RMS is below .009874, while the spectral peak still exceeds .01. These are fixed-clock samples. They do not supply an interval upper bound or the refinement required by the README.

R2715 uses Y+∇Φ(Y), with a tensor Bernstein potential of degree two in each squared Cartesian coordinate. The degree is at most four **in each coordinate**. Every value uses the actual deformed tangents.

Rebuild from public workflow commits/run IDs below. For the two positive results, each line gives the SHA-256 of the original NPZ and JSON in the order .972,1.

```
R2707 b394bca4497332b6245053c674a79474179e2f57 48976726019 B_SLOW_RADIUS_DONE
6cdaad4aab813bd97c51fdf28d8dfd2159e337e3c49b30ad6f597f061e107509 ab0c1e84fcff84e5ab8d84f492b1b0c95341f5b99d7996ad836f8a202df446a3
fdb33584b8fdb8cd61d36e84158ed4d0ce1a6a7f5b0003b84200df56764c4f39 4050e6486bb07d017fbff2c3336b788ac045af90c34f9b10a893d3a8d426ae86
R2715 3e86e7759220b4f23f57f3993fe38491e1110601 48976760130 B_HESS_CONTACT_DONE
0c0bdb9b6aa2cbb44fb768088601d7925cc2837f503eea33508382de205d1a9e 5aa340bab3726d1d843535229d1fc6314d09973931503ba9a2238a12a940836c
c944fa68c2d04d2185e5d877f0ae7cf835dd6ec3ed754467d29e57e35f8b3a6a ffb9fc7351ebfa4994888d864e19e83bebe8f82be7e3fa01174cd4740d850251
```
