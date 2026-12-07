# R1330 scalar world, two genuine material coordinates and a radial target

This is an actual free design of one world and one radial target. It is distinct from the former pure-material corrections of the fixed da28 world and fixed target. The complete small source changes the Cartesian position to $(1+f)X$, recomputes all six Cartesian jets and both fundamental forms, and compares the full tensor with the pullback under $(v,q)\mapsto(v+\eta,q+\zeta)$ of the new radial target. The scalar factors of that target are evaluated at the changed latitude.

The numerical method uses central differences of fourteen local physical/target slots, with current whitening held fixed. They are not asserted to be exact analytic derivatives. Every finite proposal is checked by the actual nonlinear tensor eigenvalues and curvature on both full grids. The four spectral support directions and exchange rows define a minimax linear subproblem. The accepted state below was produced from zero coefficients with the following complete command:

~~~sh
python computations/larger_r1330_verified_inputs.py work/parents
python computations/larger_r1330_grid_from_verified_parents.py work/parents work/base.npz --N 95 --Q 56
python computations/larger_r1330_grid_from_verified_parents.py work/parents work/test.npz --N 157 --Q 79 --offset .42
python computations/r1330_profile_audit.py work/parents work/profile.npz --build
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MALLOC_ARENA_MAX=1 \
python computations/r1330_chart_small.py work/test.npz work/base.npz work/profile.npz \
  --nr 11 --ng 15 --shape 3 --chart 4 --waves 4 --steps 4 \
  --trust .00005 --ridge .07 --out work/chart-small.npz
python computations/larger_r1330_grid_from_verified_parents.py work/parents work/third.npz --N 193 --Q 101 --offset .731
python computations/r1330_profile_audit.py work/parents work/profile.npz \
  --state work/chart-small.npz --grid work/third.npz --grid work/base.npz --grid work/test.npz
python computations/r1330_whole_chart_bound.py work/chart-small.npz
~~~

The frozen native accepted state has SHA-256 a072ec18d773031b7256904cae7b24683710f6b75d8b73a32fda868b323a96eb. Its profile-interpolation file has SHA-256 450c9b8b16f818d801edfc6d62f43130b351bc3f50606577508e31e6e15f0b2f. That interpolation only accelerates the optimization. The independent audit reloads the original continuous parent functions at every changed material latitude and reports:

| Grid | Original relative Gram | Corrected relative Gram | Corrected sampled $CD$ |
|---|---:|---:|---:|
| $215\times56$ | .0038101479458603205 | .003806235162074012 | 9.999092280153336 |
| $345\times79$ | .003813209778814941 | .003801178119123505 | 9.998522876307401 |
| Independent $420\times101$ | .003810782329544349 | .0038071020624884655 | 9.997870888625418 |

The root independently reran the complete direct-profile comparison on the first two grids to exit0 and obtained the same values. The third grid was not used in the solve. The maximum over these three actual grids decreases from .003813209778814941 to .0038071020624884655. This is small sampled metric progress. Its full geometric certificate is proved separately in R1377. A continuous Gram bound, one-part-per-million accuracy and fixed-$g$ refinement remain unfinished.

The complete nonlinear world, derivative construction, target and zero-state solve are in r1330_chart_small.py. Only an inaccurate derivative comment was corrected for publication; its computation is unchanged from native source d38208bbde668a438f2fcf9299dd3336209bbcb838e6d1f3c1d3d462a910f465. The published source SHA-256 is d74635f16d94b95085452947bec99b9f8e32b3a8b0280649f60d4c89444c0035. The profile audit imports the published complete donor under its repository filename; that source SHA-256 is 0d2fc824e35e0230729a45003caa7c49476cd1b2b8e5c73232300f66bc406d4b.

The exact coefficient-bound source r1330_whole_chart_bound.py has SHA-256 9d7cab2fe157bfafb5e0121d132a6da03d1365203d21e6422821b37a7e422a59. It also applies to the later nonuniform radial-target knots because its positivity proof uses only the full control convex hull. The exact all-domain bounds and the complete corrected-movie embedding and visible motion are proved in [R1377](../results/R1377-a-macroscopic-radial-correction-with-a-global-material-chart.md).

A larger 230-variable design gave much smaller errors on its two optimization grids, but a new independent third grid gave .00380703417652. The larger two-grid improvement therefore does not justify a whole-domain claim. Its different state and nonuniform metric knots are not substituted into the small-model replay above. Subsequent work is expanding spatial support, angular freedom and the actual geometric controls while retaining independent extrema searches.

The public chart workflow starts from the authenticated 17 parent files and the zero correction. It also regenerates the original whole Cartesian and material interval packets, proves their origin support on every piece, and checks the exact chart inequalities on its own resulting state. No unreturned public outcome is assumed.
