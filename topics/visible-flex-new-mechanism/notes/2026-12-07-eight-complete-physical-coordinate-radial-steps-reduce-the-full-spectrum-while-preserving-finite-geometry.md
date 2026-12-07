# Eight complete physical-coordinate-radial updates retain finite geometry and reduce the full two-sided metric error

**Status: numerical construction, not completion and not a continuous geometric certificate.** The new run restores the actual tenth complete physical iterate and the independently constructed actual $C^2$ harmonic sphere map. It accepts eight new updates of the whole physical field, the actual sphere map and the nineteen internal radial controls. The full maximum absolute log eigenvalue decreases from $.6322436735599384$ to $.5111991316098728$. The final relative Gram error is still $.667289296011037$, far above one ppm.

No previous physical step, harmonic PDE or piecewise coordinate fitting was repeated. All true hard physical and coordinate two-jets remain fixed. Both exact hard metrics agree to $7.55\cdot10^{-15}$ at every retained hard station. Every accepted state passes the full finite geometric and coordinate inequalities and has positive oriented physical and spherical triangles.

## Actual sources and retained data

The primary source is [the full joint driver](../scripts/r940_jointly_solve_the_retained_complete_physical_sphere_and_its_true_C2_harmonic_coordinates_with_both_hard_radial_cores.py), commit `9a698523b46291ba3c610b87e6af664444dfd169`, blob `d7088b250728519f3ce98e88796717f31865d453`. Its [configuration](../computations/20261207-full-physical-and-true-C2-harmonic-sphere-map-with-hard-radial-cores-and-all-station-exchange.json) pins all dependencies and the two exact parent artifacts.

The actual native run is [47879359037](https://github.com/Rogerhu12/math-research-public/actions/runs/47879359037), job 146839599751, triggered by `4b6b761390b581d416d03917c45c2387b919419e`. The scientific source reports 4313.735411753 seconds. Its finite 3600-second construction budget is checked between outer steps; the last complete same-base exchange group explains the additional time. The finite budget terminates this particular computation, not the research task.

Artifact 16094375033 has 190102803 bytes and SHA-256 `2e835ba6cf46fa9735661a309bf78acce16a435fcc63bdca9a761afca4623737`. It retains the complete final field, all forty raw conic directions with their actual bases and working sites, every full-field linear check and every accepted parameter state. The final member is `complete-actual-joint-physical-C2-sphere-map-and-both-hard-locked-radial-metrics.npz`; the coefficient checkpoint is `latest-actual-smooth-coordinate-joint-coefficients.npz`. These are actual output fields, not a prescription to rerun the previous eight steps.

## Full-field acceptance and the observed limitation

There are 540930 actual material stations and 1081856 physical triangles, including both regular Cartesian poles. The unknowns are 243 physical, 243 coordinate, nineteen internal radial parameters and one initial-diameter epigraph.

At each base, both log-matrix spectral sides enter the cone together with the geometric matrix pencils, scalar conditions and physical/coordinate trust norms. Each returned direction is then applied to the linearized constraints at **all** original material stations. Missing actual sites enter a new cone at the same base. The run uses five such exchanges per accepted outer step.

After the exchange limit, the actual full-field geometry and trust inequalities determine a safe linear factor. The candidate field is then reconstructed nonlinearly at every station. All eight updates pass the complete nonlinear tests on their first trial at that guarded factor; this run's small factors did not arise from repeatedly rejecting those nonlinear trials.

| New accepted step | Full-field guarded factor | Maximum absolute log error | Relative Gram error | Last cone metric / geometry sites |
|---:|---:|---:|---:|---:|
| 1 | 0.00434357509 | 0.630204230 | 0.877994083 | 3476 / 4389 |
| 2 | 0.0109497637 | 0.627407780 | 0.866435903 | 4756 / 5669 |
| 3 | 0.00743464122 | 0.624197457 | 0.858747765 | 6100 / 6949 |
| 4 | 0.0403713015 | 0.613260785 | 0.837990160 | 7380 / 8229 |
| 5 | 0.108071140 | 0.590217386 | 0.774449449 | 8708 / 9509 |
| 6 | 0.00514097632 | 0.588536000 | 0.772891774 | 10052 / 10789 |
| 7 | 0.0000897564139 | 0.588507146 | 0.772862725 | 11332 / 12069 |
| 8 | 0.320799964 | 0.511199132 | 0.667289296 | 12612 / 13349 |

The final saved working sets contain 12932 metric and 13605 geometric stations. The first unguarded full-field direction exceeds the sampled log bound by 26.7159 and the full linear geometric conditions by 11.1979. Even after its fifth same-base exchange, the remaining full linear log excess is 5.10009; the true full-field feasible factor is only .004343575. By the eighth update, those last-exchange values are .125426729 and .018864229, with feasible factor .320799964. Thus a small sampled cone objective was never accepted as a statement about the whole field.

The next continuation diversifies finite cut candidates across the existing material reflection labels. That is a working-set selection rule, not a theorem that omitted rows are exactly redundant. All original stations remain in both the full linear guard and nonlinear acceptance.

## Actual final field

The final relative metric eigenvalues range from $.6037715235315332$ to $1.667289296011037$. The unweighted log-spectrum RMS decreases from $.2821782233078508$ to $.2219985981038039$.

The final initial-diameter epigraph is $9.40070953901496$ and the working static normal radius is $.941070953901496$. The largest sampled absolute principal curvature is $1.062533124981359$. The minimum sampled geometric-pencil eigenvalue is $8.07712386886418\cdot10^{-5}$, the minimum capsule support is $.08136725619358687$, and the largest sampled centred point and inward-ball diameter bounds are $9.393095498731578$ and $9.393126686217185$. No finite geometric inequality is violated.

The sphere map has minimum relative oriented area $.8748545719204744$ and minimum raw normalizer $.974713031428725$. All its triangles remain positively oriented and its computed degree is one. The physical mesh is also positive everywhere on the retained layout. These finite checks are not substituted for a uniform continuous chart or tube proof.

The combined parameter-chain adjoint check gives relative error $7.249756350802272\cdot10^{-14}$. Its best reported centered derivative error is $7.877921619349992\cdot10^{-6}$ at step $2\cdot10^{-5}$. The exact metric inverse-root and log derivatives, the hard endpoint density derivatives and the actual geometric derivatives are all included.

All forty conic statuses are `AlmostSolved`; the maximum original unscaled cone violation is $5.2510371051\cdot10^{-11}$, and the maximum independent column/JVP discrepancy is $2.6184922286\cdot10^{-12}$. These are finite numerical checks, not an exact optimizer or stationarity claim.

## Continued construction

The saved complete $F,Q,\lambda$ is the new parent. The [free annulus modulus](../results/R940-a-free-annulus-modulus-preserves-both-hard-metrics-and-the-exact-moving-panel-seat.md) and four actual nonlinear cap parameters release additional initial metric and physical freedom. They are varied together with the full soft fields. The unchanged hard circular seat still supplies the rigid traveling-panel interface.

The full common metric is not yet obtained. The changed physical carrier still needs continuous geometric bounds, the moving-panel transfer must be proved for that same carrier, and the selected complete metric and parameters must be frozen before the required refinement to solver or machine tolerance.
