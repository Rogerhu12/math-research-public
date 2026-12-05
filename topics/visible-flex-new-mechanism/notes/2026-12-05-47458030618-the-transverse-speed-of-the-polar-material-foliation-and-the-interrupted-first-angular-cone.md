# The transverse speed of the polar material foliation and the interrupted first angular cone

Run [47458030618](https://github.com/Rogerhu12/math-research-public/actions/runs/47458030618), job [145476331601](https://github.com/Rogerhu12/math-research-public/actions/runs/47458030618/job/145476331601), used trigger `1106b3285da6b3784fb610e3d72bce33ddfbdec3`, entry [98214449](../scripts/r938_register_the_updated_polar_world_by_full_angular_cones_and_a_moving_material_foliation_with_both_hard_collars.py) and [configuration 27fd266d](../computations/20261205-exact-angular-material-cones-and-a-positive-registered-foliation-of-the-latest-physical-polar-surface.json). It restored the complete Cartesian surface, both material labels and the registered metric from [47454591463](2026-12-05-47454591463-the-spatial-normal-forces-of-the-lower-rim-and-the-two-capacity-fields-on-the-complete-updated-polar-surface.md). The search variables were 120 radial-label coefficients, 105 angular-label coefficients and 12 reciprocal-radius coefficients.

## The measured obstruction and completed radial work

With the inherited material latitude $w$ fixed, every positive angular registration and every new circumference at that latitude has relative metric error at least $|1/(\lambda(w)^2|dw|_I^2)-1|$. This follows by testing the dual differential in the radial direction. The following finite values concern the original two layouts and the original radial lapse.

| Quantity | First layout | Second layout |
| --- | ---: | ---: |
| Original measured relative eigenvalue interval | $[0.867993838,1.151250831]$ | $[0.868173552,1.151467630]$ |
| Maximum relative Gram error | 0.1512508314 | 0.1514676296 |
| Radial obstruction | 0.1510582631 | 0.1510728376 |
| Training material stations | 8,163 | 8,261 |

The identity evaluation recovered the archived Gram values to $2.23\times10^{-16}$. The original modulus was 1.786805782910473 and the reference annulus area by quadrature was 12.02774587945763. On the second layout the difference between the full error and the radial lower bound was under $0.000395$. Thus changing only the angular label, even with a free circumference, has little possible effect on the initial worst error.

The seven radial proposals accepted amplitudes $0.02$, $0.02$ and $0.125$ on the third, sixth and seventh proposals, respectively. The remaining four proposals were rejected on the radial training diagnostic. The largest resulting radial-label coefficient in magnitude was 0.0002199099375. These readings do not give a post-change held-layout Gram value.

## What survived the time limit

The runner printed the radial result at 00:58:05 UTC and the identity result at 00:58:06 UTC on 5 December. The job reached its 150-minute limit at 03:27:20 UTC, before the first full angular/radius block returned a candidate receipt. The working exchange had no per-LP time limit or per-exchange checkpoint, so the logs do not identify which internal LP or direction was last reached. The configuration used a very small search box for the nominally fixed radius. The logs cannot establish whether that scaling caused the delay.

The partial archive [15912253452](https://github.com/Rogerhu12/math-research-public/actions/runs/47458030618/artifacts/15912253452) is 1,007 bytes, SHA-256 `414ff53d97a92a631977838d972d66f08f9b3c5e653b06c9533fc0ccace84abc`. The last checkpoint records scalar diagnostics. Saving the complete radial/angle coefficient arrays and both six-derivative surfaces came after all angular searches in this entry, so this run supplies no new registered surface or selected metric. Its radial proposals and unresolved angular block are counted once. The distinct physical deformation [47470700809](https://github.com/Rogerhu12/math-research-public/actions/runs/47470700809) started from its own recovered world and material fields.
