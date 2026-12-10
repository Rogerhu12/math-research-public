# An actual early loss beside the surviving circular center

Take the [70-step global map](2026-12-10-the-forced-first-two-cells-on-the-entire-carrier-leave-a-focal-defect-away-from-the-arrival-sector.md) with no changes to its turn or metric. [Reconstruct its first saddle](../scripts/r940_propagate_the_full_optimized_saddle_to_its_first_parabolic_root_and_compare_the_real_cartesian_jets.py) with [these parameters](../computations/20261210-optimized-two-cell-waist-and-the-entire-first-saddle.json). The exact same quintic pieces are evaluated by endpoint Hermite interpolation, through a predicted first positive-curvature change at .57914167677. Evolve the full second form and spatial frames, compare with all six Cartesian jets of the independent position fit, and stop at physical focal ratio 1.5.

|angular count|first sampled .295 focus above one (depth)|peak at end of cell 2|stop depth|position angular residual at stop|
|--:|--:|--:|--:|--:|
|1024|.093313|1.29764|.273865|.00014156|
|2048|.092892|1.30491|.273805|.00001184|
|4096|.092581|1.30692|.273805|.00000115|

At the first crossing in the fine sample, $(c,b,a)=(.109653,-.343513,-3.356486)$ at angle 2.323981, reflected to .817612. At this depth the center of the weak arc still has $a=-2.22015685535$ as on the rotational development. The six sup discrepancies at the end of cell two, in the order $X,X_y/L,X_\phi/J,X_{yy}/L^2,X_{y\phi}/(LJ),X_{\phi\phi}/J^2$, are .008141, .103590, .077268, 1.547246, .554625 and 2.536199 (rounded up). Even the first derivative difference is large. The sampled loss comes before the remote focal defect of the least-squares map. Replacing its far pole alone cannot repair these Cauchy data. This is a finite calculation, not a uniform statement about other waist shapes or weak limits. Fields at the stops in artifact 16425307670 are not parabolic rim data.
