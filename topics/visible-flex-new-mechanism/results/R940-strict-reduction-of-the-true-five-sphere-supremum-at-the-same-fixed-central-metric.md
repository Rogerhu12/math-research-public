# Strict reduction of the true five-sphere supremum at the same fixed central metric

**Proved.** Let $e_j$ be the supremum over the five entire surfaces at the prescribed times and over every nonzero tangent vector of the absolute relative first-form error, in ppm, using the first $j$ of the [four fields](./R940-five-whole-spheres-at-7-48-ppm-retaining-the-entire-previous-central-metric.md). Use the same complete two-level middle metric in every case. Then
$$
  6.66786294246<e_4<7.48<8.47424549027<e_2<9.6 .
$$
In particular $e_4<.883\,e_2$. This is a strict actual decrease under refinement with all five times and $g$ fixed. It does not use a decrease between two upper estimates or between sampled maxima. The lower bound on $e_4$ also shows why the saved maps still require physical changes for one ppm.

Use [the directed point evaluation](https://github.com/Rogerhu12/math-research-public/blob/6e19866f9a2b88c8fd1a2feb5e2d7d60c19ba657/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/6e19866f9a2b88c8fd1a2feb5e2d7d60c19ba657/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48963428528, archive 16612911137 SHA-256 cd08eca05b7efa959e1ab636ebeeb4ba0e9b16e436d184f6a7c49dc79c12ae78, labels.json SHA-256 ebc907f97c62fa78b5cdde19a640bf18ab1a1b83bb4a3713d8c81d800c05cad7. The inputs, signed extensions and real coefficients are as in the four-field result. Only the first $j$ levels are added. The radial interpolation on the same full partition, the angular order-16 Taylor enclosures at 2520 panels per quadrant, and the normalization of the derivatives use the same proof. At a chosen interior label the actual decimal angle is converted to its local interval coordinate and verified to be inside the panel. Apply the Bernstein evaluation formula at the decimal radial label in its own verified span. None of the cited points is at the pole.

For the three registered numbers $(a,b,c)$ of the middle Gram and $(X,Y,Z)$ of the moving Gram put
$$
 d=ac-b^2,\qquad m=\frac{Xc+Za-2Yb}{2d},\qquad
 q=\sqrt{m^2-(XZ-Y^2)/d}.
$$
The generalized eigenvalues are $m\pm q$ from the determinant quadratic with $d>0$. The upper eigenvalue minus one, multiplied by $10^6$, has these enclosures on the initial sphere.

| levels | $v$ | $\phi$ in radians | lower endpoint | upper endpoint |
|---:|---:|---:|---:|---:|
| 2 | .4135818 | .7568728063733279 | 8.47424549027 | 8.47424549028 |
| 4 | .01727507692307692 | 1.541767236566654 | 6.66786294246 | 6.66786294248 |

Both inclusions are strict. This proves the lower bounds by actual labels. The upper bounds follow from [the four-field enclosure](./R940-five-whole-spheres-at-7-48-ppm-retaining-the-entire-previous-central-metric.md) and [the two-field enclosure](./R940-five-entire-thick-spheres-at-9-6-ppm-by-two-levels-of-physical-position-cubics.md). The change of the maximizing region is material here. At the old witness the fourth-level upper eigenvalue error falls below .418 ppm while the lower-side error is below .732 ppm. Controlling that one label would badly underestimate the true new error. No convergence claim in the number of levels or additional times follows.