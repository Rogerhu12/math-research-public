# The sharp quartic trace and the interior of the actual closed sphere

This is a sampled reconstruction with a failed interior fit. Its nineteen-position input is the [degree-eighteen sphere](https://github.com/Rogerhu12/math-research-public/blob/015c9ed9b357d90d37de47a650f76bea16e89893/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py). It differs from both the [six moving intervals](../results/R940-six-true-moving-intervals-at-all-five-spheres-share-one-ppm-and-the-entire-tube.md) and the seventeen-position corrected trajectory.

Keep the identical material coordinates and comparison metric $.69G_9+.31\sum_{j=0}^{18}w_jG_j/18$, with half endpoint weights. The input is arrow-1.npz of run 48947193270, archive 16614777247, SHA-256 f9c3331cb5892810df7c8d9144b4904f874ade4984d375e2532122bedc94eb9c, inner SHA-256 9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8.

For a single global quartic use the five nodes $\cos(j\pi/4)$. The two endpoint positions are exact. At each of the other nodes use the [sharp waist polynomial](../results/R940-the-sharp-angle-of-a-polynomial-material-tangent-and-a-single-quartic-on-the-actual-waist.md) with the stored normal angles and constant angular speed. The old weights for the remaining spatial positions are fitted by least squares against the waist tangent, preserving their sum. The provisional interior is this combination of the nineteen surfaces plus a correction $1-10v^3+15v^4-6v^5$ times the waist position discrepancy. The vertical equatorial speed remains fixed. The program uses 80-point Gaussian quadrature for the horizontal primitive.

Two free tensor splines on the interior alter the next-to-endpoint node and the middle node, with reflection for the other side. There are 36 angular spans per quadrant and twelve additional radial knots. The linear restrictions on the coefficients make both the value and first transverse derivative of every change zero on the entire equator. The pressure uses a regularized Gram least-squares system and relinearized principal curvature costs at active sites, with independent grid inspection. It is a penalty, with no enforced hard curvature bound.

[Source](https://github.com/Rogerhu12/math-research-public/blob/3ca47f0c754b862e41f453e3d9f4207255d6d688/topics/visible-flex-new-mechanism/scripts/r940_the_sharp_quartic_trace_in_a_single_polynomial_of_closed_sphere_positions.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/3ca47f0c754b862e41f453e3d9f4207255d6d688/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49262908588](https://github.com/Rogerhu12/math-research-public/actions/runs/49262908588). The program imports the position code at 7d10aa45a61f4cafab77267db5e03f5d0b8532a3 and the prescribed parameters at 69148cc02bfbdcb6bc6d35a0183bcb8dc946a8d8. Archive 16738898559, SHA-256 cfe14055130255d5fb107c0281f52d7ba9fe11ef831af8d1972980fc6539595d, quartic-waist.npz SHA-256 c3b87e0b397a57127411e1909746003d92004bf8fa3a61825f291d363be9ca0e.

On the last check, using 257 angular input, six radial fractions per span and 37 equally spaced times on the independent half, the sampled values were

| Stage | Whole-sphere peak ppm | RMS ppm | Waist peak ppm | Peak $.298832\lvert\kappa\rvert$ |
|---|---:|---:|---:|---:|
| Initial interior | 400364.92 | 115389.58 | .233669 | 1.03836 |
| After 13 pressure steps | 52920.09 | 12239.19 | .233669 | 4.79995 |

The fit is unusable both for the error and for the tube. No negative conclusion for arbitrary single-quartic interior coefficients follows from these finite searches.
