# Six physically different cap profiles close the computed cubic and retain positive fifth periods

Each of eight designs changes an entire intermediate cap meridian while keeping the original smooth ellipsoidal pole and the three true splice traces. The bulge changes the actual initial surface and its metric. The closure search varies the waist radius and seam; the two higher-order layouts on each selected surface subsequently use its single frozen reference. The incoming waist solution and the regular polar solution are joined across both the original quintic and the newly changed positive-height segment.

| Aspect | Bulge | Skew | Standing waist radius | Sampled initial radius excess | Finer cubic | Finer fifth |
|---:|---:|---:|---:|---:|---:|---:|
| 0.68 | 0.18 | 0 | 2.063785918 | -0.07815932 | -4.467e-13 | 0.001502068 |
| 0.68 | -0.18 | 0 | 1.725954548 | 0.08155601 | 3.016e-13 | 0.002841789 |
| 0.68 | -0.45 | 0 | 1.622776625 | 0.10358655 | 8.635e-13 | 0.003554069 |
| 0.72 | 0.33 | 1 | 2.630213750 | -0.33089304 | -3.700e-13 | 0.000436723 |
| 0.72 | -0.33 | -1 | 1.572723688 | 0.11437714 | -1.982e-12 | 0.002983669 |
| 0.62 | -0.52 | 1 | 1.730771469 | 0.02049105 | 1.435e-14 | 0.004360438 |

The other two outward bulges lacked a cubic sign change in the prescribed waist-radius ranges. The smallest fifth projection, .000436723, occurred on an initial surface that already exceeded its curvature budget. The most generous sampled initial geometry occurs at aspect .72 and bulge −.33. An independent directed verifier gives this exact center diameter below 4.823785856 and whole initial reach above .5957977038. [Full initial-surface proof](../results/R940-three-closed-spheres-with-different-intermediate-cap-curvatures-have-whole-initial-tube-margins-above-eight-hundredths.md). A nonzero finite-amplitude deformation must pay its own metric, tube, and endpoint costs.

The calculation retained 81 new complete two-ended second-order meridian fields, plus twelve third/fourth-order coefficient sets for the six cubic roots. The source uses four separate integration regions across the actual joins and genuine cap. The finest field of the largest-margin design is `fixed-new-reference-fields-61.npz`. Run **47586282881**, job **145881955985**, trigger **9202f875f9ff6401a9aa23c3f40cb18ec2d0e437**, artifact **15960416839**, 3532256 bytes, SHA-256 **432ac441f60cb0633660834ba8be41ff5a5f2b40629000092be960a5935aef44**. [Implementation](../scripts/r940_change_the_entire_intermediate_cap_profile_while_preserving_the_poles_and_test_three_orders_on_each_closed_reference.py). [Design parameters](../computations/intermediate-cap-design-for-closed-standing-cubic-and-fifth-metric-periods-20261206.json).
