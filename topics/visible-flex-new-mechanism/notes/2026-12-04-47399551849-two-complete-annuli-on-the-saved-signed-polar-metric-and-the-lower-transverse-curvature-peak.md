# Two complete annuli on the recovered signed polar metric

The signed common radius and the two spatial mirror curves from the [radius and sign result](2026-12-04-47399163237-the-full-sign-schedule-clears-the-independent-quarter-gates-and-saves-the-joint-metric-before-the-spatial-entry-stops.md) extend to two explicitly evaluated positive-radius annuli. Both have excessive material strain, bending and normal-ball penetration. The graph with the broader transition had the smaller working strain and bending. Its greatest bending on the finer independent grid is $11.1691241$ at relative physical height $0.02$ and world azimuth $0.0291573$, close to the lower end of the long horizontal axis. The budget from the chosen normal-ball radius $0.344$ is $1/0.344=2.90697675$.

## Fixed input and complete functions

The donor parameters are $b=1.0726640446073425$, $q=0.5147716563010207$, $h=0.7896890059432246$, pole height $H=1.7108818595077444$ and material length $L=1.8223554265090365$. The signed metric and the endpoint data are exactly those of the referenced checkpoint. The graph uses physical height $z=z_L(\phi)+y(z_R(\phi)-z_L(\phi))$ and a positive horizontal radius $\exp q_*(y,\phi)$. The two actual material coordinates determine $y,\phi$ as functions of $x=s/L,u$. Both positions and all first and second derivatives follow from those same functions. The two trials used radial transition widths $(0.28,0.24)$ or $(0.48,0.40)$, angular widths $0.41$ or $0.55$, and difference scales $0.18$ or $0.25$, respectively.

| Actual grid | Relative Gram spectrum | Maximum absolute principal curvature | Inward penetration | Outward penetration |
| --- | --- | ---: | ---: | ---: |
| Narrower trial, working grid | $[0.439199,2.635258]$ | 7.41809 | 0.0309804 | 0.0079282 |
| Broader trial, working grid | $[0.498862,2.403182]$ | 6.62828 | 0.0298560 | 0.0021346 |
| Broader trial, independent $93\times115$ | $[0.496084,2.408294]$ | 9.29048 | 0.0376934 | 0.0022496 |
| Broader trial, independent $125\times157$ | $[0.495225,2.413341]$ | 11.16912 | 0.0378374 | 0.0028585 |

The curvature and ball checks use the physical graph. The Gram spectrum uses its pullback in the original material coordinates and the saved common radius. On the finer grid the largest metric error was $1.41334107$ at $(x,u)=(0.28,2.78061750)$. The minimum coordinate Jacobian was $0.42538319$, the minimum azimuthal derivative was $0.39019678$, and the material height covered $[0,1]$. The largest sampled distance to the origin was $1.71984941$. Using one fifth of this sampled radius as the comparison ball radius gave penetrations $0.0378151$ and $0.0028565$. The signed origin support reached $-0.24626968$. The penetrations at radius $0.344$ use measured chords $0.39712096$ and $0.12551401$. These finite reads neither bound the full diameter from above nor certify a uniform tube.

## Rims and transverse bending

In the order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$ the broader graph had maximum absolute differences from the defining lower stations of $3.2\,10^{-15},1.5\,10^{-14},2.7\,10^{-12},9.4\,10^{-12},6.4\,10^{-10},1.22\,10^{-7}$ (rounded upward). On independent lower-rim labels the corresponding upper rounding was $2.6\,10^{-13},5.1\,10^{-10},1.1\,10^{-9},4.3\,10^{-7},4.71\,10^{-6},0.00800$. The upper defining-rim differences were below $2.65\,10^{-10}$ over all six entries. The two mirror positions agreed within $1.9\,10^{-15}$, and their relative angular speed errors were below $1.32\,10^{-9}$. Their actual transverse normal curvatures differed from the prescribed values by $0.03218533$ and $0.00768942$. The corresponding $X_{uu}$ differences were $0.04423158$ and $0.01137649$. The lower hard-rim independent angular second derivative and these two actual shape discrepancies remain part of the joint problem.

## Reproducibility

[Actions run 47399551849](https://github.com/Rogerhu12/math-research-public/actions/runs/47399551849), job 145273971685, attempt 1, trigger `94dd9207330e94d264eda4624c112579aa3e2511`. The input signed radius was recovered from 43,645 bytes with SHA-256 `fd531fe44a8bef87fc7e11b9d6cf0fce1b5f2c1427f04eb7334437fc5cd09714`. The run consumed no additional sign schedules, radius fits or quarter-frame searches. [Recovery source](../scripts/r938_restore_the_signed_common_radius_and_measure_only_the_uncomputed_complete_transverse_polar_worlds.py), blob `170f4738ccd531c0da8287e0fd5e903acd69c84d`. [Configuration](../computations/20261204-restored-new-polar-metric-and-two-complete-transverse-worlds-after-the-native-parameter-vector-read.json), blob `08fe801723d2f253c40fe92edd0e7d67b196c3b3`. Workflow blob `b8ad90977d0a5de0307fc1a298af604c0f53e387`.

[Artifact 15873868944](https://github.com/Rogerhu12/math-research-public/actions/runs/47399551849/artifacts/15873868944) has 8,374,548 bytes and SHA-256 `29fa846744a4a3228a4ee7395b2f90a671cad31f3d776ec9f8da98bd7692982c`. Both files contain the selected graph parameters, the original metric and mirror definitions, the physical and material grids, the six coordinate arrays in each chart, and the physical normals.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `first-complete-transverse-polar-world-0.npz` | 2,914,294 | `b6714fd9f26defe162eeb7aaefdf7dba0d8bd12cb6c6f0a3b802805b79c7e2c1` |
| `first-complete-transverse-polar-world-1.npz` | 5,461,531 | `df21336ca80bee0c727816713fbd0c7b3180a684b75282eb06e88689a0a85bdb` |
| `summary.json` | 6,593 | `82c6e0647914a09b8d3df952c2efdbeac708682da6afb254f4f7840fe5878a4c` |

The recorded computation took 11,345,297,679 ns. The outer timer including imports was 11,873,784,565 ns.
