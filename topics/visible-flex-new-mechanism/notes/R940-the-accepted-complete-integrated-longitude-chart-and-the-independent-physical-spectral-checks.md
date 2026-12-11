# Complete registered metric after integrating the physical longitude

**Numerical evidence.** The [full integrated computation](https://github.com/Rogerhu12/math-research-public/blob/e1105a27f7c0306054cd346dc904c3408f44000b/topics/visible-flex-new-mechanism/scripts/r940_fit_all_three_registered_gram_components_with_the_integrated_actual_angle_jacobian.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e1105a27f7c0306054cd346dc904c3408f44000b/topics/visible-flex-new-mechanism/computations/20261211-full-registered-gram-on-the-actual-implicit-horizontal-cap.json) in run 48739809508 started with the earlier physical curl solution. It used the two global area and mean-curvature corrections with complete differentiation of both the forward and backward angular integrals, a regularized pole transition at a fixed physical radius, and all three registered components. At a centered step $10^{-8}$ the relative discrepancy of the entire derivative was $2.03\,10^{-9}$ and the registered block discrepancy $2.00\,10^{-9}$ or less.

The independent nine-clock checks on the two actual returned fields gave the following. The radius is for the initial clock only and all other bounds are measured extrema over these checks.

| stage | max registered error | min Jacobian | max focal ratio | max nesting ratio | initial radius | max absolute polar angle |
|---|---:|---:|---:|---:|---:|---:|
| after 19 steps | .16506622 | .93687824 | 1.04987221 | 1.04727979 | 1.47361893 | .00228130 |
| after 46 steps | .08471032 | .95768461 | 1.02188787 | 1.02181291 | 1.49243331 | .00137331 |

At stage one the largest registered peak is at the initial clock on the long mirror at $u=.126602$ and the reported area and mean-curvature parameters there are 1.87018986 and 2.84776472. Even the positive lower sample .95768 leaves a large directional discrepancy, and all three geometry tests miss the target. The meridian-length conditions and the two-dimensional spectrum still require simultaneous control.

Archive 16513729586 SHA-256 067a6fa9173468ba816632a27a5bd1e09695bf36f2e5be334df2d012195a059f, `registered-cap-0.npz` and `registered-cap-1.npz` SHA-256 699659c831409bdcc97a465c66f9ca26aabb29decd7aeb3f9e20ffc0482d4517 and 955fcd5b99ba3ba104d24a7d832687e4ce988a8a5d8b62cb9fc51e94b0be91c5.