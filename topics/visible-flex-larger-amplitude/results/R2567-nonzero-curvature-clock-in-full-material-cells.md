# R2567. Nonzero Gaussian curvature at a real clock in 70,831 full material-cell and time-slab pairs

For each of the 27,648 material cells on the actual R2151 sphere, independently in each original time slab, select a certified time quarter or an eligible endpoint maximizing a positive lower bound on $|K|$ over the **whole closed material cell**. The original 387,072 rows in eight signed-Gauss archives supply this test. A successful row rules out Gaussian curvature vanishing identically in that slab at any label of its cell. A positive-curvature row also rules out a real direction asymptotic throughout the slab. The magnitudes below are directed lower bounds.

| Slab | Chart | Cells | Positive witness | Negative witness | Unresolved | Smallest successful absolute curvature |
|---|---|---:|---:|---:|---:|---:|
|0–.25|Shoulder|16,896|7,666|7,691|1,539|.00002041234|
|0–.25|Disk|10,752|8,492|0|2,260|.00000680608|
|.25–.75|Shoulder|16,896|7,718|7,470|1,708|.00006324447|
|.25–.75|Disk|10,752|8,255|0|2,497|.00001706556|
|.75–1|Shoulder|16,896|7,677|7,582|1,637|.00012477745|
|.75–1|Disk|10,752|8,280|0|2,472|.00003342404|

The positive and negative witness sets in these six rows are disjoint, as checked by their counts and certified union sizes. In total 70,831 of 82,944 pairs pass. The 12,113 unresolved pairs require sharper curvature enclosures or a direct common-kernel test. At a persistent asymptotic ray $v$, independent rows from the matrices $B_{t_i}$ at different clocks would already suffice. A common null vector would have to lie in the nullspace of their stack. If the stack has rank two at least one $B_{t_i}v\ne0$, which together with $B_{t_i}(v,v)=0$ forces $K_{t_i}<0$. This is the nonparabolic hypothesis of R2571 at such a label.

The compressed output records five material indices and, for each slab, the positive and negative witness times with both signed margins. SHA-256 is `fc7b3fcb67529cd7bc63b29c5837813898962d171f26c1b39cfe8463a6abe068` for the NPZ and `090c5249673feec6f9a57c01d4e56b850fd41cfc0317e51ee2e56874273fc2a1` for the JSON. [Immutable program](https://github.com/Rogerhu12/math-research-public/blob/cabab5bc390753845cf00c3edd991e93564afb2d/.github/workflows/larger-6b811939-entire-sphere-per-slab-nonpersistent-parabolic-material-cells.yml) · [Public certification](https://github.com/Rogerhu12/math-research-public/actions/runs/48951875617) · [Original signed whole-sphere enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48916814913).
