# Registered meshes of the moving horizontal sphere

Use the [full-time geometrically verified family](../results/R940-a-closed-moving-sphere-with-the-required-reach-and-both-displacements-at-all-times-before-metric-matching.md) before matching the metric. The [script](../scripts/r940_generate_registered_material_meshes_of_the_actual_certified_horizontal_sphere.py) and [parameters](../computations/20261211-five-material-meshes-of-the-physical-oval-sphere.json) for run 48711020484 produce five binary little-endian PLY meshes with the same vertex indices. Input `annulus/sections-2.npz` has SHA-256 39fa3db64e6923a699c7c89189abdddec3c77e899de8decce456f501a196bc0f. Generate it with the [script](../scripts/r940_horizontally_convex_sections_with_the_exact_same_moving_oval_waist_and_one_intrinsic_chart.py) and [parameters](../computations/20261211-horizontal-support-and-the-entire-intrinsic-angular-map-on_the_analytic_oval.json) for run 48707818342 by running the script on its JSON with output directory `annulus`. Then run

```sh
python topics/visible-flex-new-mechanism/scripts/r940_generate_registered_material_meshes_of_the_actual_certified_horizontal_sphere.py topics/visible-flex-new-mechanism/computations/20261211-five-material-meshes-of-the-physical-oval-sphere.json meshes
```

Use Python 3.12.14, numpy 2.3.5 and scipy 1.16.3, setting OPENBLAS_NUM_THREADS and OMP_NUM_THREADS to 1 as in the two workflows. The fitting step is a numerical nonlinear solve. A different numerical environment can change the coefficient vector, in which case the all-time enclosure applies only after running it on the actual new vector. The mesh script checks the original digest by default.

Between the two single pole vertices the rings run through signed $v$ from $75/76$ to $-75/76$ in steps of $-1/76$. Within a ring take $\theta=2\pi j/216$ for $0\le j<216$. The script solves the two full label equations for $u,a$, with a damped step, then evaluates $h,h_a,z$. Over all five outputs the largest inverse-label residual before float32 conversion was below $3.59\cdot10^{-15}$. Each file has 32,618 vertices and 65,232 faces in 1,239,609 bytes. Each directed edge occurs once with its reverse, Euler characteristic is two, and the cross-product norm of each rounded triangle exceeds $.00002562$. The continuous reach proof concerns the smooth surface, not these polyhedral samples. This is still a family with excessive metric error.

| file | $t$ | SHA-256 |
|---|---:|---|
| horizontal-0.ply | 0 | 1a3e1f95a46b91b2e4088c2bd957700602417855b97ce0a7d0e7b9a066327d8d |
| horizontal-1.ply | 0.25 | 9fdfdb71d545ec92aa21325c866debe4f96fdabd821d74c0df0cbf79d7946774 |
| horizontal-2.ply | 0.5 | d38eccab184322dddb403431ccd181f6fdc1cb85e1b843ed0598170cbd54002b |
| horizontal-3.ply | 0.75 | 5185e4e3bda44dd38b4f5e8112e1fe8ab83ab272e8a927bc30691b32e52d4b4b |
| horizontal-4.ply | 1 | dd2682cf0ee5cba25e8a5b24998f6132f7235f8801c941012dee143b8d24a5de |
