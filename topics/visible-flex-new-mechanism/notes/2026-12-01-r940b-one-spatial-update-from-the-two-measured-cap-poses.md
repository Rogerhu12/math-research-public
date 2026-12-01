# One B1 spatial update from the measured cap poses

The two-cap solver completed at 09:03:31 UTC on 2026-12-01 at commit `861b7581ad80246fb9c17d87fb4cd4c86c42333e`. It fitted both finite cap poses jointly with a Cartesian correction over the closed body. The experiment used the fixed B1 initial metric and the two separate incoming trajectories from [run 46600136897](https://github.com/Rogerhu12/math-research-public/actions/runs/46600136897).

| Actual trajectory | Worst measured relative metric error | Largest measured $0.1D_{\rm samp}|\kappa|$ | Largest signed ball defect | Two-component material lower reading divided by sampled initial diameter |
| --- | ---: | ---: | ---: | ---: |
| Incoming selected trajectory on these rules | 0.04476347757861554 | 0.9836335023308957 | −3.269551944848571e−10 | 0.025640851606037296 |
| Selected spatial field `0_0_received_fitted` | 0.04459797484981065 | 0.9834041082934948 | −3.2695501203841966e−10 | 0.02563738016237887 |
| Separate large trajectory `1_0_received_fitted` | 5.627192591351292 | 1.3007312532868216 | 0.0699893641001963 | 0.3 |

The selector retained one new spatial field on the first trajectory and zero new material maps. The last row is the large candidate selected for observation on the second trajectory. Its positive ball defect and curvature excess remain. The three rules used 47/63/88 radial divisions and 69/93/131 angular divisions with inherited material labels added. These observations leave the uniform fixed-metric, reach, material amplitude and unlabelled-image conditions unresolved. No continuous initial-diameter upper bound follows from the sampled denominator.

The job recorded 1641680329225 ns of new exclusive science. Artifact `15468926889` has 106461 bytes and SHA-256 `96aa36ce8ba197bb3c69a3e55845c97e8bf7455be5cc2d9253de78ca4b5a9878`. [Run 46608362758, job 142506852493](https://github.com/Rogerhu12/math-research-public/actions/runs/46608362758/job/142506852493)
