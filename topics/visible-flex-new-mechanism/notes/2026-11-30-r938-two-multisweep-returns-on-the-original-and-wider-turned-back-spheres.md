# Two full continuations of the twenty-step scale-four sphere

[Run 46505863929](https://github.com/Rogerhu12/math-research-public/actions/runs/46505863929) used the real node array `047e667b518d209126a281a14244492ffbc03d2d380bbeb4c4760562700a21a7` from [the first twenty updates](2026-11-30-r938-twenty-real-updates-of-the-released-turned-back-sphere.md). Both jobs used the original scale-four initial metric and its common sufficient absolute radius 0.2682. The original turn continued its saved spatial field. The wider turn transferred the saved displacements to the new 7/32 quarter constraints and used its own changed centerline. Each job completed 28 sweeps and 252 node visits. Each retained the original entrance curvature hotspot and true neighboring points on both training grids and on the independent grid.

| Finite result | Original turn | Wider turn |
|---|---:|---:|
| Job | 142155801798 | 142155802369 |
| Natural completion, UTC | 20:40:58 | 20:42:52 |
| New working updates / physical trials | 181 / 843 | 202 / 848 |
| New exclusive scientific nanoseconds | 935657332982 | 1051012759737 |
| Terminal working Gram operator error | 0.5817745653 | 0.5864556184 |
| Terminal independent Gram operator error | 0.8171971549 | 0.9356530417 |
| Terminal working / independent normalized curvature | 1.639761913 / 14.826740678 | 1.488209447 / 2.499088823 |
| Terminal working / independent largest ordered ball ratio | 1.720650768 / 1.915572635 | 1.544345070 / 2.132974672 |
| Terminal two-label material lower bound | 0.832986327 | 0.850580471 |
| Binary two-parity material lower bound on working / independent labels | 0.853863 / 0.853855 | 0.880399 / 0.878428 |
| Terminal working / independent diameter | 3.061596598 / 3.072530683 | 2.993998623 / 2.998809810 |

For the original turn the retained initial entrance hotspot had normalized curvature 20.219945 on the augmented grids. In the terminal independent scan a different point at material coordinates (2.3513822311689014, 1.9747153822564412) attained 14.826740678 with relative metric eigenvalues 0.268629308 and 0.932208786. The largest metric error across the saved final time observations was 0.934619887 at time 0.895. The largest ball ratio was 2.528111202 at time 0.8.

For the wider turn the independent terminal curvature peak was at (0.63, 2.1542349624615724), with principal curvatures −9.318004561 and 0.933117134 (rounded) and relative metric eigenvalues 0.725261623 and 1.117522268. The highest final time-sampled normalized curvature, 2.593768140, occurred at time 0.67. The largest final time-sampled ball ratio and Gram error both occurred at time 1.

The finite binary material lower witnesses on both independent grids exceed 0.8046. These statements concern the evaluated binary positions; transferring them to the continuous represented surfaces requires the corresponding position error bounds. The analytic seed proofs have their own stated scope. The metric and rolling-ball tests still fail on both complete candidate families. The 181 and 202 working changes belong to separate histories. The 31563349686 ns of the shared earlier calculation were already recorded in its own result.

| Retained object | Original turn | Wider turn |
|---|---|---|
| Coefficient SHA-256 | `0b4b05c498feb06c2a51007f85c6a884db2ae25f7015fd510c43a651c88a1d8e` | `d0f6ea679754067e06068e02de25c6c8c85f5be04ac1393a10820bdd63719e53` |
| Official artifact, bytes | 15421567111, 115520 | 15422021344, 119652 |
| Archive SHA-256 | `afbfeae0ae425cc8b6186baeb2f8623b4d7c0adf3639e5e8c775cd67fb38d538` | `d4fc395b5cc32753f1954ccd8e207cc1182dc016c4729da0472dc9aa8a227ee6` |
