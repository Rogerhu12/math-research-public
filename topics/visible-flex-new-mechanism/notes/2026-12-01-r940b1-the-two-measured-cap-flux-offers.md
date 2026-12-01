# R940B1. The annular-flux proposals on the two returned cap trajectories

Public run 46615483974, job 142531343765, completed the physical calculation at 09:48:55 UTC on 2026-12-01, on main `fd0ca4a7147d1e13faa1a72ce0aef032fd53a32f`. The solver accepted zero new spatial updates. Its new exclusive scientific time was 1,678,531,589,972 ns. Artifact 15471458775 contains 197,669 bytes, with ZIP SHA-256 `05b00b482e3d84d136576e85e22eceebc890467d60c0f036ed2f18c3348a284f`.

| Actual field | Relative Gram error | Curvature times radius | Signed ball excess | Material lower bound divided by sampled initial diameter |
| --- | ---: | ---: | ---: | ---: |
| Retained accepted trajectory | 0.044612954 | 0.988638903 | −6.18403e−12 | 0.02544625 |
| Relaxed stable proposal | 0.045893904 | 1.156874441 | 3.49932e−6 | 0.02544166 |
| Lift of the first flux pose | 28.46631143 | 1,768,890.295 | 1.05011758 | 0.43912437 |
| Retained wide proposal | 5.627192591 | 1.300731253 | 0.070445598 | 0.30000000 |
| Relaxation of the second flux pose | 407.1979855 | 75,129.712 | 1.05010683 | 0.42877739 |

Both large lifts increased the finite material witness and violated the sampled curvature and ordered-ball conditions. The small witness on the accepted trajectory leaves its upper amplitude unresolved. Each reported quotient uses the sampled initial diameter. These data leave continuous reach, uniform same-metric convergence, normalized material amplitude and positive unlabelled image separation unproved.
