# Seven further physical steps on the same closed fixed-b11c return

**Status: numerical evidence.** No whole-domain metric, curvature or tube conclusion is inferred from these observations.

Start from `cb3dc7ae13164b65547a0bcb4d7d18551f152503dac728e654a6e8b39dc05629` with the identical 7905 controls, 13 original collar spans per side and complete fixed metric `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. Continue the blocked physical contact solver on the original three grids. The seven accepted control prefixes in order were `baa8113b`, `cb1a4104`, `b2675583`, `ae1bef12`, `42b20708`, `e43011f1`, `a5b6201b`. The last immediately follows `e43011f158c8a349ce89441d03be49db2b6042c5e7284f0b6b73f32047c1d24e`. The actual run requesting 16 steps was killed after seven accepted checkpoints. The final intact field has SHA-256 `a5b6201bbfc98688a4abe3c489b6e75fa96f4dfc6794a58d06164885a5b38c19`. Its three sampled Gram peaks are .230734925497, .231582393987 and .231736921850. Absolute principal curvature peaks were 2.714088419826, 2.710391458694 and 2.712556726390. These are finite observations.

A new 33/73/17 grid visited 287980 points. Its six-chart relative Gram peak was .23435758888217983; curvature peaked at 2.739017079542232 at time node 11, chart 5, radius .8632424242424241 and azimuth 5.120107457098522. The retained collar Gram peak was less than $3.952\times10^{-11}$ and the least metric determinant was .012398962495943393. This new curvature row remains a constraint on successor work. No other field's diameter, point chord, curvature, normal tube or image-separation conclusion applies to this field.

```sh
OPENBLAS_NUM_THREADS=1 python scripts/2f975-closure-bearing-blocked.py /tmp/rims/parents.json /tmp/repaired32/latest.npz /tmp/a5b6 --steps 7
OPENBLAS_NUM_THREADS=1 python scripts/2f975-closure-bearing-observer.py /tmp/rims/parents.json /tmp/a5b6/latest.npz --grid 33 73 17
```

The leaf tests on this field use two additional finite grids per $(t,s)$, totaling 21156 rows. Using an independent toroidal center with $C(\theta)=\sum_{j=0}^5 c_j\cos(4j\theta)$ and $Z(\theta)=\sum_{j=0}^5 z_j\sin((4j+2)\theta)$, the least normal-fiber supports at $s=-.37$ over these rows were .11699978, .09066155, .05530793, .01560212 and −.03526930 at $t=0,.25,.5,.75,1$. At terminal time changing the offset to $s=-.185$ gave .14969157. A second terminal experiment used the deformation of the meridian half-plane $z\mapsto z-B(\rho,\theta)$ before taking its polar angle about $(C,0)$. Its pulled-back radial vector is $(\rho-C)e_\rho+[z-B+(\rho-C)B_\rho]e_z$. Pricing 16 Fourier/radial coefficients for $s=-.37$ with $C$ chosen among .83, .89, .95, 1.01 yielded a best fitting support −.01752369 and independent observed support −.01807337 on 22428 additional points at $C=.83$. These two chosen direction charts do not yet certify the desired normal radius. The computations do not establish a geometric impossibility. Run `2f975-closure-bearing-leaf-centers.py` and `2f975-closure-bearing-curved-leaves.py` with the parent manifest, actual a5b6 archive and an output JSON path. The signed projections concern these actual coefficient bytes. The original output JSON for the curved test ran out of disk after printing its complete row to the log.

The two leaf-test commands used their default scientific parameters, equivalent to the explicit flags below. The curved test printed its result before the final scratch-file write failed because the disk was full. Its reported values come from the actual process output.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/2f975-closure-bearing-leaf-centers.py /tmp/rims/parents.json /tmp/a5b6/latest.npz /tmp/a5b6-centers.json --order 5 --times 0 .25 .5 .75 1 --offsets -.37 -.185 0 .185 .37
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python scripts/2f975-closure-bearing-curved-leaves.py /tmp/rims/parents.json /tmp/a5b6/latest.npz /tmp/a5b6-curved.json --times 1 --offsets -.37 --cores .83 .89 .95 1.01 --order 3 --powers 0 2 3 4 --limit 6
```

Leaf-center source SHA-256 `de7c2a505b50ca76b63b4c0a4353993cb975585dede783c3aa0330ef9f3beea8`; curved-fiber source `abc6704b9378544985c1e5da545cd5584837d158be105a4326b6182342ea8eb9`.
