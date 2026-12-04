# The quarter-swapped Smyth star and its polar geodesics

Run [47351656591](https://github.com/Rogerhu12/math-research-public/actions/runs/47351656591), job [145105388927](https://github.com/Rogerhu12/math-research-public/actions/runs/47351656591/job/145105388927), completed on the first attempt. This computation restored the 262,709-byte fine rim of [47348066518](https://github.com/Rogerhu12/math-research-public/actions/runs/47348066518) and its full archived polar sample. Neither polar disk, negative Cauchy sleeve, nor the previous 37-coefficient fit was recomputed.

## Physical surface and material labels

The lower donor is the image of the upper one by $Q(x,y,z)=(y,-x,-z)$. The upper rim has strictly increasing sampled world longitude and a minimum measured radial support of $0.3007880$. The world latitude gap to the other rim is $1.11851$ to $1.39047$. The reciprocal radius is a single function of world longitude and normalized spherical latitude. The physical coordinates of the free modes are independent of the earlier failed material chart. The hard position and both meridional derivatives determine three boundary functions. A 2048-angle Fourier model carries all their even modes, including the Nyquist cosine. Ordinary cubic reparameterization and whole-rim resampling introduce a measured boundary discrepancy. In the 4096-angle boundary read, the two physical position discrepancies are below $1.404\times10^{-6}$, the first meridional discrepancies below $4.177\times10^{-6}$, and the largest second derivative discrepancy is $0.002236$, in the double meridional derivative. This is not an exact weld to the analytic donor.

Three surfaces were evaluated. The first uses the initial radial extension, the second fits physical curvature, radial support and sampled inner-ball widths, and the third adds geodesic and Jacobi residuals. The two new least-squares calls used 9 and 5 function evaluations respectively under SciPy's solver counter, plus their numerical Jacobians. Their unweighted residual norms went from $19.2051$ to $13.3060$ and from $13.9151$ to $13.3829$. Each surface was given its own radial reference from a fixed training grid. Its reference coefficients were then frozen on both held grids. The minimum sampled Jacobian of the registered material coordinate change was $0.56728$ or better throughout.

| Physical graph | Held Gram error, $145\times448$ world grid | Held maximum $|\kappa|$ | Sampled diameter lower bound | Required diameter if its inward $0.29$ balls fit | Largest two ordered penetrations |
|---|---:|---:|---:|---:|---:|
| Initial | 3.41808 | 18.37583 | 2.86358 | 2.98772 | $0.18713,0.20025$ |
| Physical fit | 4.52134 | 13.14579 | 2.95881 | 3.02900 | $0.16593,0.19246$ |
| Physical and geodesic fit | 4.56926 | 12.90260 | 2.96254 | 3.03155 | $0.16478,0.19642$ |

The ball check uses 7702 labels, including both hard pieces, and examines 59,313,102 ordered distinct-label pairs. It records 392 pairs with separation at most $10^{-5}$ as unresolved. The resolved-pair radius upper bounds for the three surfaces are $0.06058$, $0.07646$, and $0.07782$. The center-diameter column includes the physical annulus centers and adds $0.58$. The design limit is $2.88$. All three surfaces have penetrating pairs well above the cutoff. The last surface has a strictly positive minimum reciprocal radius on both held grids. Its full-grid minimum radial support is $0.16472$ and its range of measured Gauss curvature is approximately $[-121.173,22.392]$.

## Polar geodesics

Individual rays start from the registered upper hard tangent and the inherited values $J(0)=P_L$ and $J'(0)=v_L$. The code uses the Christoffel symbols of the actual graph and $J''=-KJ$. It stops each ray at its first detected caustic, return to the upper rim, or crossing of the lower rim. In each integration step it linearly localizes competing endpoint events. A step can miss a pair of interior zeros. Counts and precise crossing locations are finite numerical observations. They are not verified enclosures.

* In the final graph the $64$-ray read reached the lower rim twice, returned to the upper rim 28 times and stopped at 34 caustics. The $112$-ray read reached it six times, returned 46 times and stopped at 60 caustics. No ray stopped at the numerical guard or remained unfinished.
* On the finer layout the six arriving lengths ranged from $0.81677$ to $2.19674$. The largest discrepancies in arriving longitude and unit world tangent were $2.435$ radians and $1.526$ respectively.
* At true arclength $0.53958$, all 112 rays were still observable. Their angular Jacobi factors ranged from $0.93591$ to $5.31831$. For a common radial squared scale, the corresponding sampled relative discrepancy is at least $0.93992$ on that circle. The maximum fine relative speed correction during integration was $0.00359$.
* All physical-ray results refer to the tested world. They supply no exclusion of the unchanged two hard disks with another free annulus.

The two quarter-swapped donors still admit an internal-ball diameter below $2.84$ by the [hard geometry argument](../results/R938-two-exact-positive-smyth-disks-with-negative-outer-collars-supply-the-quarter-turn-amplitude-before-the-waist-is-chosen.md). The annulus and its induced polar data violate the whole-object budgets. A next meridional construction must include actual mirror curves, their quarter images and the full inner-ball diameter from the outset.

## Reproducibility

The trigger was `3c9bf29883636272fcae0c5eaee8e8d6d49fb66e`. The entry blob was `4a1c80a982416ec784fe043dc3745821364e4020`. Configuration SHA-256 was `c7e0799e7a6f0a0f25afcbcf7f3cef7edf1f343850486a7676290b45f6aaef18`. New scientific wall time was 9.429444385 seconds, with 9.929826264 seconds including imports and the outer harness. Artifact `15850669031` has 3,413,827 bytes and SHA-256 `334719f7e6300003a4e7671f6f4a7e68bbd47e65a0378003d23d204f80331f37`. Its 16,040-byte summary SHA-256 is `df8912f7b475be57af13fd1596301a1a5e7cf12f07e5672f0e34a282c96f6aa8`. It contains the three actual radial coefficient vectors, their boundary spectra, frozen metric coefficients, both donor registrations, measured physical clouds, and complete fine-grid ray histories with event codes and live masks.
