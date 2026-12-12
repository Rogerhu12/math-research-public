# R2491. Free node positions fitted on overlapping physical Gram patches

In the R2467 actual cardinal field keep the polar first derivative and connection-matching second derivative at each material seed. Free all three symmetry-compatible Cartesian values of each seed, which enter the derivative through the spatial derivatives of the partition weights. The three exact metric rows of each field enter training, including the quadratic Gram of the summed world derivative. Fit on a sphere grid augmented by two dense neighborhoods, then recompute the original and new positions and all their Gram entries on shifted held grids. The four clocks are .015225383132953851, $5/256$, .4453125 and 1. Global results below are measured ppb peaks rounded upwards. “Original” denotes the source R2151 at that shard, “fixed” the cardinal construction with its original node values, and “free” the global objective with equally weighted rows.

| Level | Clock | Original | Fixed | Free | Free, 180-fold priority within .025 of either center |
|---|---:|---:|---:|---:|---:|
|1|early|2.617|67.204|29.815|556.143|
|1|5/256|2.469|58.841|33.163|511.302|
|1|.4453125|1.200|51.822|28.116|117.140|
|1|1|1.097|31.650|31.650|460.504|
|2|early|2.617|64.312|112.957|429.973|
|2|5/256|2.469|41.326|68.952|346.173|
|2|.4453125|1.200|108.497|100.857|762.553|
|2|1|1.097|181.487|170.827|603.871|

At the first clock, the level-one free fit lowers the global cardinal peak from 67.20345 to 29.81417 ppb, but only 66 held shoulder sites in the dense patch attain .01 ppb compared with 77 prior to the fit. In the complete sampled radius .001 the peak remains .000696 ppb. Fitting outer transition values alone does not extend these accurate cores to a sphere-wide target. The relation to R2495's rigorous neighborhood concerns a different third-order construction.

[Immutable program and recovery](https://github.com/Rogerhu12/math-research-public/blob/d9412136d1ebcc343b2041162dbba219bef62d7b/.github/workflows/larger-6b811939-physical-nodal-values-fitted-across-entire-overlapping-metric-patches.yml) · [Eight public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48945203663). Each pair gives the SHA-256 of the measurements and coefficient arrays in shard order.

0. `1609973da8f4c7bc4ed40acda085de99300b63f787f9ceee34a5cf12208169db` · `8923ff2306b35480e6c2e0707c7e14b2ce9a8a51fafbf57bbb3ee488eb9e0aaf`
1. `c5ecfeb325362eaddfdd1fb66cd5328af1c76a66e807ac500d3ea0e246464dbd` · `7c4b71cfa265db2c54a6a4c3c53ce85299ef1e47035a87cf93045731e0831b25`
2. `ac6ceef929cd1a16316dfe5dfd69cbeb4947069a3a239fa50bfe5bee43202b2a` · `d643e03333c363d93941631c796c2bfbb22601dd8ad15814def079e7db48ea27`
3. `c787d9c3d0e7cde6da1e934ac4a9329a70ffd4e3a0c320c6200dc302dd0e0ca0` · `84ee2ea1a6465e4a4f5c3318cbe449b22a04a4bd9f6fb3c55e5c272fe9be21b7`
4. `8f84e6a7c6094a7f4e20c7d5fdec8bacfdb9e9185097eca00d5ce67ce72df46d` · `361ac330afc70aa5aff917392dbadd2264c3405bbd829976e3a93d0471f305b7`
5. `9537ebe5996b19723b494562d68f5b3c271bc29c1017e664c26258311fabfa1f` · `c2271661c37378e49e2c63cd3a67b579d5a53e4c8556207aa1e23833d8157ea1`
6. `b859185a823565ac65ce9d1f1c25406ba1fb7cb61999624a9c54bba03a8b3597` · `b6a44ee8baea2e28f70ff3d53a2eed6d909fc229d8a797ff09bc1cc51885bdb7`
7. `7b4976514367d73ebb430709b8b25a08e475a89643dc3272d149989d22fbc97a` · `8c0a1f4a74dfaf86afc0b0129ce047002af2f3a20abf6489405bcef2416d3e4c`
