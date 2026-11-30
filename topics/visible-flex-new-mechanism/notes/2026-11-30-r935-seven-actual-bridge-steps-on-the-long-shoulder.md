# Seven actual whole-bridge spatial steps and the next fixed-target constraints

Public [run 46400369820](https://github.com/Rogerhu12/math-research-public/actions/runs/46400369820) completed on 2026-11-30 at 10:30:27 UTC at commit `af87d151339dd38080ae4a4bee62b78b3b0683a9`. Job `141784967638` made 72 finite spatial trials and accepted seven across the original internal shoulder join. The new book has 2,037 calls and 72,880,152,988 exclusive scientific nanoseconds. Official artifact `15369403786` has 883,939 bytes and SHA-256 `84eedf559e6a8fddadcb9954e9e04dc72b01ae5a9eb8c4a6692aff550c52c882`.

| Terminal observation | Training 1 | Training 2 | Independent |
|---|---:|---:|---:|
| Relative Gram error | .93692745 | .93689115 | .93698306 |
| Peak curvature times $0.1d_0$ | 2.744277 | 3.258030 | 2.706790 |
| Signed squared normal-ball clearance | −.0455361 | −.0518139 | −.0566745 |
| Sampled half-turn displacement lower bound | .742957 | .750146 | .748747 |
| Sampled initial diameter $d_0$ | 3.182020 | 3.183334 | 3.184123 |

The seven updates reduced curvature and metric defects, while every grid still violates the target tolerances. The half-turn lower bounds are below $0.30d_0$. The largest seam difference was approximately $2.27\times10^{-13}$, and the retained meshes had zero unidentified coincident vertices. These are finite observations.

A prepared continuation, which has **not** been launched, would restore the actual 37 spatial controls from the official result and check their recorded scene hash, target, independent replay and accounting. The same target retains SHA-256 `65f8d5855a2c9e46e74911412c1c4fc540ebf95dcc1837c794c5b57a099ae75d`. In that prepared continuation the old independent grid would become one of two selection grids, and a new unused grid provides a separate measurement. Every finite trial still recomputes the full body diameter, three Gram components, two-sided rolling balls and half-turn triangle separation. The added rows measure the fixed vector Laplacian, its two actual tangential projections and nonconstant weak curvature-measure tests at target relative error $10^{-6}$. Two signed independent material perturbations check the component derivatives. The theorem concerns the whole fields. The computed integral and supremum values retain their finite-grid status.


The [weak Codazzi bound](../results/R935-a-weak-Codazzi-reach-bound-out-of-a-cylindrical-waist.md) now tests a complete obstruction for this exact fixed target with the prescribed open waist. Its rational application is being run publicly. No fourth-run acceptance or derivative check is claimed; subsequent optimization changes the radial target if the obstruction is certified. The same generic vector-Laplacian and finite-tolerance measure formulas remain available for a new complete material.
