# Complete positive polar disks through their adjacent reflection

[R1630](../results/R1630-a-full-adjacent-reflection-bending-of-the-true-polar-caps-across-their-silhouette.md) uses the true fixed R1600 metric. The [restorer](../scripts/r1630/sources.py) and [literal edit map](../scripts/r1630/physical_sources.json) reconstruct each of its eight original sources and check its UTF-8 size and Git object identity. Use `python scripts/r1630/sources.py --verify` in the topic, or select one source with `--emit path.py`. The interval programs use python-flint 0.8.0. The numerical programs use NumPy 2.2.6 and SciPy 1.15.3 with one BLAS thread. Each workflow records the full native command, parameter coordinate and artifact name. The numbers below are terminal diagnostics at their indicated resolutions.

## Positive curvature past the horizontal silhouette

Source `actual_silhouette` uses `SCIENCE_INPUT=angular` and scans 48 closed physical slabs from 1 to 4 with 768 boxes per slab. Starting at 2 every slab certifies strict positive curvature, height and support. The pole and the opposing boundary normals exclude a positive graph over any one plane. [Run 48612002192](https://github.com/Rogerhu12/math-research-public/actions/runs/48612002192), job 149386561111. JSON SHA-256 `d785cc2a5f556d425534d43a5ff445e6df7917556474484dbe5998766b5c315d`.

## Finite auxiliary cone interpolation

Source `auxiliary_cone` sets `SCIENCE_INPUT=8X`. Each of six cuts tests ten axial vertices $-3,-2,-1.5,-1,-.75,-.5,-.25,0,.25,.4$ with $256\times12$ interval cells, followed by a full $1024\times48$ directed test on the selected actual vertex. The angle column is an upper bound on total apex angle divided by $2\pi$, taking the stronger of its two independent uniform upper bounds. Arclength reparametrization and full continuous time are included. [Run 48617711986](https://github.com/Rogerhu12/math-research-public/actions/runs/48617711986).

| Cut | Vertex | Job | Coarse vertices passing | Fine lower seam curvature | Fine upper normalized angle | JSON SHA-256 |
|---:|---:|---:|---|---:|---:|---|
| 2.75 | 0 | 149407118653 | -3, -2, -1.5, -1, -.75, -.5, -.25, 0, .25, .4 | 0.498867 | 0.848850 | `ced86c8178cff85beb5d4eac4b44b55313e0263526404b0281e4f76cff013c68` |
| 3 | 0 | 149407118728 | -3, -2, -1.5, -1, -.75, -.5, -.25, 0, .25, .4 | 0.689463 | 0.814949 | `a049054f2ff265ae0e256ef624dc0369ad5c99b35ea4aebe0b874d9d26874d0f` |
| 2.5 | .25 | 149407118822 | -1, -.75, -.5, -.25, 0, .25, .4 | 0.410153 | 0.951642 | `dc0953cc353f0dfb27c3d2e1053e9c88de29533b307e01a634b290b0b7d6c919` |
| 2 | 0 | 149407118901 | -.25, 0 | 0.107849 | 0.934235 | `d4aba394debab23101ef2c21025a67d5246635264407fd0c372744a44596b69f` |
| 2.875 | 0 | 149407118912 | -3, -2, -1.5, -1, -.75, -.5, -.25, 0, .25, .4 | 0.593550 | 0.832398 | `aa5cb814a4d23b19918fa3c0446832f3c0d71fe6ec989162db500038794aec6d` |
| 2.25 | .25 | 149407118993 | -.5, -.25, 0, .25 | 0.273243 | 0.976275 | `ffb3f648791b9608a05313a4e3056c5d0480c22b940d96a8dc771d3962f8a0ec` |

## Radial boundary values through the full disk

Source `radial_dirichlet` uses `SCIENCE_INPUT=X`. At each actual cut it continues $\alpha=.332,.32,.28,.20,.12,.04,0$, using the physical linear interpolation of the squared-radius traces and three complete orders $7/4,11/7,16/10$. Every job completed all 21 finite physical solves. [Run 48613982864](https://github.com/Rogerhu12/math-research-public/actions/runs/48613982864).

| Cut | Job | Seven fine sampled relative equation residuals in phase order | JSON SHA-256 | NPZ SHA-256 |
|---:|---:|---|---|---|
| 2 | 149393668041 | 9.858e-16, 0.1181, 0.4307, 0.8962, 1.182, 1.304, 0.000001984 | `6ec4a340f443ff290780a005a80f40f93d7a999690a1582239d0e72b6d6c29e1` | `6a26c16831ec3c443ef6c64bf0c4c96331a431dbd4eb471c6ca817845d7fab18` |
| 2.875 | 149393668529 | 4.693e-16, 1.398e-8, 5.653e-8, 1.234e-7, 1.667e-7, 1.874e-7, 1.902e-7 | `b3d2311ec237726acd7138d6be59a4d181d048a66a31e11efdc2cdcf4462bbeb` | `ae8f195c7f5a9469c27bf2ad47d0cfe7c35275842af44a6f44f3940999cc737e` |
| 2.5 | 149393668639 | 6.769e-16, 3.326e-8, 1.341e-7, 2.911e-7, 3.918e-7, 4.389e-7, 4.447e-7 | `28bd07c4235d7baba9d080c187fcf024c29df2de5c1dfde66a095a94591cc8f1` | `8684b68d386c59036fa55723964819116fc18b598eb50f9533000bf8a27477ee` |

At $X=2$ some intermediate solves stopped after two evaluations. A nearly zero nonzero initial vector gave the trust-region fit a tiny initial step. The original outputs are retained. The independent complete Cartesian development below sets the true initial coefficient vector to exact zero, initializes every phase from the prior coefficients and fixes this numerical defect.

## Complete independently developed Cartesian caps

Source `cap_world` reads the matching prior run's `positive_cap_coefficients.npz` in `prior/` and verifies its SHA-256. All three cuts use order $20/13$, the same seven phases, directly integrated logarithmic reference profiles and a complete normalized tangent frame from the north pole. A separately differentiated Cartesian angular derivative tests the three Gram entries as an operator in a true material orthonormal frame. The two world grids use $120\times96$ and $300\times192$. [Run 48618968849](https://github.com/Rogerhu12/math-research-public/actions/runs/48618968849).

| Cut | Job | Seven fine sampled Cartesian Gram defects in phase order | JSON SHA-256 | NPZ SHA-256 |
|---:|---:|---|---|---|
| 2.5 | 149411672844 | 8.043e-12, 5.633e-11, 2.236e-10, 4.860e-10, 6.550e-10, 7.336e-10, 7.409e-10 | `66b610d079965896f025c9eb5005e79fbcce461029bd5bbce7caeca07cb6c2ab` | `f905239a2460bc07035aa22576b1f686850e0c33e2f96a79a09dea4fa6a79438` |
| 2 | 149411673316 | 2.505e-11, 3.627e-10, 1.442e-9, 3.106e-9, 4.150e-9, 4.613e-9, 4.644e-9 | `69c1c1bfffebf3898b7dedf0f5280b37d89ccb12808d1042863476f0a26adf66` | `5a76b949ac271943ce51af4c3ef58e1b59befc83539216830a58f272361bcb94` |
| 2.875 | 149411673625 | 3.495e-12, 1.585e-11, 6.117e-11, 1.333e-10, 1.804e-10, 2.028e-10, 2.051e-10 | `d440a797f34b2e573f8c4bf20cacd35da7067727eefca8561c652739b8b02c04` | `fa4930bbd7e276a6611532cbfb565c929b51fe07ac1f34b77b65f6fb6d70cfd2` |

The fine $X=2$ terminal cap gives approximately $4.65\times10^{-9}$ sampled Cartesian strain. The corresponding file `positive_world.npz` gives `port_<alpha>_300` with rows $F,F_x,F_q,N$ over the 192 equally spaced angles and `scalar_<alpha>` with the full fitted coefficients. These solved numerical radial traces supply interfaces for the remaining belt; the proof of the convex auxiliary paths does not identify their boundary normals with this particular run.

## Physical positive Weyl completions

The first source `weyl_initial` stopped in its basis constructor before fitting because a vanishing second derivative was returned as a scalar among arrays. The three jobs were 149407489981, 149407490515 and 149407490863. There was no scalar report. [Original run 48617812981](https://github.com/Rogerhu12/math-research-public/actions/runs/48617812981). Source `weyl_corrected` promotes that zero to an array and preserves all three cuts, the three separate initial radial scales and both original basis sizes. Every word in the corrected run completed its original finite optimization. [Corrected run 48618513509](https://github.com/Rogerhu12/math-research-public/actions/runs/48618513509).

| Cut | Job | Minimum sampled curvature, three original seeds at each of two basis sizes | JSON SHA-256 |
|---:|---:|---|---|
| 2 | 149410043368 | 0.17677, 0.19935, 0.20309, 0.20842, 0.21565, 0.21953 | `40600c8bd214169be6e0353e3af70f70db7f52f624fac6919644b56cf4333280` |
| 2.875 | 149410043693 | 0.21782, 0.21980, 0.21908, 0.21997, 0.21942, 0.21952 | `4d2e33a92c0b6864aea5c680375921b54088054e15ac0b983b4cea727209ed66` |
| 2.5 | 149410043916 | 0.21934, 0.21890, 0.19503, 0.21975, 0.21740, 0.20869 | `129409debdb43b8ae74845b9273d8025fea0ae3b058cc903e38c9b3d915b19e8` |

Source `positive_weyl_certificate` independently reconstructs the actual polar rim and propagates convexity over the whole auxiliary disk and continuous time. The words use the first basis size with seed index one at $X=2$ and two at $X=2.5,2.875$. Exact chosen control decimals are present in the source. [Run 48619527613](https://github.com/Rogerhu12/math-research-public/actions/runs/48619527613).

| Physical cut | Job | Certified positive cells at each original refinement | JSON SHA-256 |
|---:|---:|---|---|
| 2.875 | 149413663157 | 131072/131072 | `9131f88044e6e6f25a489085ce05c254604f7bc262c05ca27ca87c24bef8806e` |
| 2.5 | 149413663812 | 131072/131072 | `9107e1b105172512f0aa02b1737a9464b242d13d73853f1401d056d004be8397` |
| 2 | 149413664009 | 112212/131072, 2025682/2097152, 16613180/16777216 | `b58d5af3d20cd512acfb91c57374d2dc38e701cdcde39f2ace1eedc56022b8b0` |

The two larger cuts passed on their first full grids. The literal $X=2$ word remained unresolved in 164,036 cells on the finest first-pass grid. Source `second_order_weyl_certificate` preserves the identical physical coefficients and uses the cosine polynomial's first derivatives and a rigorously bounded second-order remainder. Its original three grids certify 97732/110592, 863926/884736 and 4194304/4194304 cells respectively. The final lower bound for $K(\det g)^2$ exceeds $.00428599$ before smoothing. [Run 48620179497](https://github.com/Rogerhu12/math-research-public/actions/runs/48620179497), job 149415980002. JSON SHA-256 `32c4cf232fad937aefe86dc44feb68638b3d0e83ba968e6df9667efd6c8c532e`.
