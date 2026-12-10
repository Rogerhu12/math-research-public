# An undersized sector in the first two-jet run

Numerical evidence. Run 48657817958 used the [original script](https://github.com/Rogerhu12/math-research-public/blob/7a674c25875ee80dc44cc88b01a04bb67093e9be/topics/visible-flex-new-mechanism/scripts/r940_put_an_open_circular_sweep_in_the_actual_tilted_two_lid_seam_with_analytic_spatial_second_derivatives.py) and [original parameters](https://github.com/Rogerhu12/math-research-public/blob/7a674c25875ee80dc44cc88b01a04bb67093e9be/topics/visible-flex-new-mechanism/computations/20261210-true-revolution-seat-and-analytic-seam-in-the-physical-negative-tilted-mouth.json). The actual weak-circle margin is about .0466579272. The spatial chart recomputes derivatives on the waist and restores the missing Fourier tail in the two-jet. The discarded angular second derivative of the radial second derivative reaches 2.94103 in the chosen units. This is not the value of the position error. The switched chart was then optimized on both sides.

The first angular switch had argument $((2-x)J-.011)/.032$, where $J=C\pi/4$ at the waist. It retained only the spare width. The [required open sector](../results/R940-a-literal-positive-width-surface-of-revolution-on-the-new-signed-ring-has-its-full-swept-metric-and-an-image-witness.md) has an additional $J$ of half-width. The correct argument is $((1-x)J-.011)/.032$. At entry to stage 2 the requested sector check on the old physical chart returns relative errors .00021781786 and .00031534230. Thus the first computation does **not** establish a literal moving mark. These data must not be used as proof of that sector.

| stage | north Gram | south Gram | north focal | south focal | sampled diameter | least sampled ball radius |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 0.10619103 | 0.10584523 | 2.41772447 | 1.70441415 | 2.92598997 | 0.29211119 |
| 1 | 0.10053934 | 0.09864245 | 1.03721157 | 1.03233653 | 2.92553499 | 0.29080525 |
| 2 | 0.06612118 | 0.06482873 | 0.99440506 | 0.99267889 | 2.92860759 | 0.29820044 |

The independent chart checks use 139929 sites per side. The last two Gram errors remain well above tolerance even before changing the angular support. No tube follows from the finite tests. The script now checks the entire marked sweep in the corrected run.

Artifact 16462224790 contains the following compressed fields, with SHA-256

- `literal-sweep-0.npz` ffd416a94d18dd3347b8a914772b34e7c7fc3d84ed615911baaad2a55e73637c
- `literal-sweep-1.npz` ae8abc75910580146f7584698c95d441703dc1ac327693f035e6087eda88e3cf
- `literal-sweep-2.npz` c3e1d8b3533d087360f865b784e6dea5248cbf13f5aaeb76a488ced5be8e14c5
