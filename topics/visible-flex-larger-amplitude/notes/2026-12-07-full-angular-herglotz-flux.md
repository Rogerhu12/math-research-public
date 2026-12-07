# The full angular Herglotz flux on the two positive overlap circles

The finite common-metric identity is proved in [the sister Herglotz result](../../visible-flex-new-mechanism/results/R940-a-whole-exact-translation-saddle-can-supply-the-opposite-sign-in-the-closed-common-metric-herglotz-identity.md). A boundary form gives a single spectrum on each cut. Computing that spectrum on both geometric pieces eliminates the shared axial registration and locates the remaining shape error on the current fixed radial metric.

## Proved boundary identities

The full proof, Fourier normalization, equal-origin condition and one-pose necessary test are registered as [R1389](../results/R1389-whole-angle-herglotz-spectra-and-shared-pose-conditions.md). The results below are numerical evidence on the two stated frozen inputs, not a continuous enclosure or a proof that another radial design is impossible.

## Actual fixed input

The [frozen-waist source](../computations/larger_fixed_metric_waist.py) expands the stated 18 physical scalars to 20 by inserting two zeros in the polar density. Their little-endian binary64 SHA256 is `2bab98f031e1305f5cd25c0bf0df55d70d14d99951a3e33c04723f09cd06757f`. The twelve additional angular coefficients in the accompanying reader change only the actual waist curvature; the same fixed radial metric and both circular windows are retained. The cuts are $s_o=0.2401606037174288$ and $s_i=0.2412642414869715$, strictly after the sampled root $0.23740150929357204$.

With zero angular perturbation the 1536-angle, 2400-step-scale shoulder calculation gives weighted lower bounds $2.02543051$ and $1.98361608$ for the corresponding finite spectra. The computed minimum normalized fluxes are $2.32504532$ and $2.26906498$. Independent trapezoidal integration of the two-dimensional left side of (1), at six angular shifts, differs from the right side by at most $6.51\,10^{-7}$ and $1.31\,10^{-8}$. The independently sampled shoulder Gram errors on these cuts are $1.59\,10^{-8}$ and $1.61\,10^{-8}$. At 512 angular samples the weighted lower bounds were $2.02537426$ and $1.98356115$. These are floating computations. A continuous error enclosure for the true Cauchy solution has not been established.

The polar disk was solved by its actual inner mixed-curvature inverse, with a single pose for both circles. At 1024 angles, shoulder step scale 1550, polar angular order 11, polar radial order 14 and 110 development steps per unit local radius, the following values were obtained. The finite spectral norm is unweighted in $j$ and stacked over the two cuts.

| Waist | Pose from outer positions | Flux least-squares pose | Residual at position pose | Residual at flux pose | Outer $z$ from $j=1$ / $j=2$ | Inner $z$ from $j=1$ / $j=2$ |
|---|---:|---:|---:|---:|---:|---:|
| Original | 1.05068 | 10.75456 | 2.84508 | 1.14902 | 14.64114 / 5.90538 | 14.31115 / 5.97456 |
| Twelve angular coefficients | 1.05176 | 6.83259 | 2.22422 | 1.44380 | 19.91233 / 5.11993 | 19.13086 / 5.16725 |

For the twelve-coefficient input the signed $j=1,2$ residuals after this unconstrained translation fit are $(.94975,.32432)$ and $(.92895,.31185)$. At the position pose the same pairs are $(1.36952,-.77038)$ and $(1.36560,-.77067)$. The axial origin-slope differences are $(-.66658,.28471)$ and $(-.66435,.28444)$, so an additional change of registration cannot remove the frame and curvature discrepancy. The 512-angle, order-seven check yielded $z_*=6.84088$ and residual $1.44764$. The remaining discrepancy already involves the first two angular orders. Its size on these two numerical states gives no lower bound for another full shoulder design or another exact positive-disk solution.

The two readers use only the existing public shoulder, fixed-waist and positive-disk source files and the literal physical inputs. With their directory on `PYTHONPATH`, the high-resolution invocations are `python check_herglotz_waist.py 1536 2400`, `python check_herglotz_paired.py 1024 1550 11 14` and the latter command with `--warp`.

## Complete reproduction sources

The two original UTF-8 sources are retained in computations/check_herglotz_waist.py and computations/check_herglotz_paired.py. Their original Git blobs are 3a4139a028b66d24aeca03018a34625f8ab67ce8 and 2405de4e8d6b07c764202a1ee6ab054f031e7bfa. Their complete independent inputs are the literal WORD and WARP arrays in those sources, together with the CLI arguments above. No generated state or observation is an input. The shoulder, polar-disk, fixed-metric and complete-five-density dependency sources and identities are all listed in the [whole-cap record](2026-12-07-true-hard-shoulder-and-whole-cap-matching.md). The observations above came from actual native executions of these commands. They are not attributed to an Actions run.

The reader imports larger_fixed_metric_waist, which installs its fixed-metric Front in the parent module. Run each reader as the separate command above. A design optimizer that needs the original variable-metric Front must use the pure Fourier coefficient function without importing that global patch.

| Complete source | Bytes | SHA-256 |
|---|---:|---|
| check_herglotz_waist.py | 2802 | 3cd949b3a1cb11813e46f81d1b508626a25baaf76d8fee290d0d4d28cca2f821 |
| check_herglotz_paired.py | 3124 | e3bb9157c7cfe929c033481981b45cb30d081e9d5721a4261a06800da9658a91 |
