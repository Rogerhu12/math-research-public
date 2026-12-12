# R2507. Material radii for the finite-pose joint characteristic geometry

Center the material square at the actual R2483 label $(.25,1.3435397086813399)$. On each square in the table, all real projective root pairs outside the one classical triple cluster stay separated, all retained hyperbolic rows stay hyperbolic, and every pair in that cluster has nonzero Poisson bracket upon meeting. A definite row stays definite. These are sufficient geometric neighborhoods for applying the finite-family local estimate R2503 at any point of the indicated square. They are lower bounds on the geometric coverage, independent of any subsequent choice of cutoff in the PDE inverse.

| R2499 mesh | Poses | Minimum sine outside cluster at center, lower | Certified square half-width, lower |
|---:|---:|---:|---:|
|8|18|8.84524e-6|3.28696e-9|
|16|26|3.33609e-6|1.23971e-9|
|32|42|3.52005e-7|1.40151e-10|
|64|73|3.52005e-7|1.40145e-10|
|128|137|3.29556e-7|1.31191e-10|
|256|263|1.10777e-8|4.40887e-12|

For $Q=B(v_\theta,v_\theta)=0$ the absolute angular derivative equals $2\sqrt{-\det B}$ in Euclidean coordinate normalization. Over a candidate square with determinant sign resolved by 480-bit arithmetic bound each root's angular motion by $Lh$, with $L=(\|\partial_xB\|_F+\|\partial_qB\|_F)/(2\sqrt{-\det B})$ and $h$ its half-width. Choose $h\le\min(\delta,\sigma/(8\max L))$, where $\sigma$ is the directed minimum sine between different root vectors apart from the three special pairs. Distinct root clusters cannot meet. On the propagated angular box around the original triple independently evaluate all three brackets with the actual first spatial derivatives of the unit-normal second form. For the 263-pose best box the least bracket exceeds $3.36638\,10^{-5}$. Center root boxes use the exact isolated R2483 times. Angular interval arithmetic, complete translated Taylor series of the native radial Chebyshev factors, and the native quintic give uniform third-jet enclosures. The comparisons use candidate half-widths $2^{-21},2^{-30},2^{-39}$. R2511 and R2519 instead describe the continuous time ray without requiring separation of every finite clock pair.

[Immutable verifier and source recovery](https://github.com/Rogerhu12/math-research-public/blob/ce0b69b63ac99e26eb12ff99ecdf72ad73c783c4/.github/workflows/larger-6b811939-directed-material-neighborhood-of-the-finite-common-characteristic-inverse.yml) · [Three public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48946869065). The SHA-256 digests follow the indicated candidate-width order.

0. `20058016f256172f4971e822f71810d122eb9046b3ad28bd285c8c4c5c18d520`
1. `3629d1011f1eb29a7726c6a12a563c69d3caa3901647e5dda06daf53adb831d2`
2. `9de9ed33d9f7a1d9930d98e97fc48a77f99a1a478ce772870e648079fe86176c`
