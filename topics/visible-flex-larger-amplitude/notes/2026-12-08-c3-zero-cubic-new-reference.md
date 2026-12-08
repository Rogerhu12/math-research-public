# A threefold reference with a vanishing numerical cubic return and zero axisymmetric correction

Both reference polar caps and both signed-curvature meridian sections are recomputed. The north parameters are $C_N=-.83$, arclength $2.15$. The south has $C_S=.94$. Its polar angle and scale are determined by first-order meridian and order-3 angular line matching. The intermediate meridian angle is $2.265$ and the two section lengths are $.59,1.08$. On each section, with its local parameter $0\le u\le1$, add $\sin^2(\pi u)[b_j+d_j\cos(\pi u)]$ to the angle of the previously published two-section reference. Its arclength derivative contributes to the meridian curvature. This changes the interior reference geometry while preserving the angle and curvature at both ends. The four parameters are $b_0=-.248$, $b_1$ defined below, $d_0=.121$, $d_1=-.39$.

Set the axisymmetric second-order Cartesian displacement identically to zero. For each $b_1$ bisect the southern angle in $[2.34,2.5]$ to match the first regular frequency-3 line. Recompute the inhomogeneous frequency-6 solution, including the entire northern and southern affine regular parts. Bisect $b_1$ in $[-.195,-.145]$ to zero the cubic frequency-3 adjoint return. The two endpoints have opposite cubic signs while the frequency-6 two-pole determinant keeps the same sign in the tested continuation. This avoids a spurious sign change from an intermediate nearly singular frequency-6 fit. The free homogeneous frequency-3 amplitude minimizes the squared third-order displacement on the area-radius-weighted sampling lattice, with the opposite endpoint coefficient forced by the return. Frequency 9 uses both polar homogeneous amplitudes.

Cold commands, next to the preceding full cubic/quartic source package:

```sh
node c3_zero_cubic_case.js 48 32
node c3_zero_cubic_case.js 128 64
node c3_zero_cubic_case.js 256 128
```

New Git blobs are `18d8337e88f3c003e1a115c9165d1f6699148a6b` (`c3_reference_family.js`) and `1a0fcf7de5633ac6a485853844b659edee712ca0` (`c3_zero_cubic_case.js`). The first module compiles isolated versions of the public parent sources with the specified north reference and meridian function, so each call to the modal and actual Cartesian auditors uses the same parameters. Its optional search CLI accepts a count and an integer seed. The cold case always starts from the analytic references and the two stated brackets.

|Radial resolution|Solved $b_1$|South angle|First regular-line determinant|Uncorrected cubic return|Frequency-6 determinant|
|---:|---:|---:|---:|---:|---:|
|48|-.16933209212031217|2.372432497337|−1.01e−7|−6.78e−9|−.162566625|
|128|-.16930017365841193|2.372450535407|−7.23e−10|−1.15e−8|−.162391350|
|256|-.16929954782128330|2.372450889100|−6.63e−11|7.91e−10|−.162387924|

At resolution 256, freezing the resolution-128 $b_1$ gives an unadjusted cubic return of $-.0008478913$. Refining $b_1$ changes it by $6.26\times10^{-7}$. At the refined reference the frequency-6 northern and southern coefficients are $-11.8117401$ and $1.07943481$, and the frequency-9 determinant is $-237.289151$. The southern cut and scale are recomputed at each resolution. Freezing only $b_1$ therefore does not freeze the entire metric. These are different discrete reference designs, not the required fixed-whole-metric refinement. This demonstrates simultaneous cancellation at the stated discretizations. An interval existence proof for the continuum parameter has not been obtained.

The independently evaluated third-order Cartesian world still develops large interior angular derivatives. The following values use radial resolution 256 and 128 angular points per threefold sector. The registered Gram defect includes the radial derivative of the actual angular arclength coordinate. $D$ is the diameter of a finite sample and $C$ the maximum actual principal curvature on the chosen grid.

|Amplitude|Gram defect|Registered defect|$C$|$D$|$CD$|Seven-mark ratio|
|---:|---:|---:|---:|---:|---:|---:|
|.002|6.82871e−7|4.98432e−7|1.56636|6.18141|9.68230|.00177888|
|.03|.0413759|.0459699|3.77978|6.18141|23.3644|.0255280|
|.23|4.72333|84.4019|179644.6|29.96323|5382732|.110314|

At strong amplitude the curvature and diameter fail the thickness condition. At weak amplitude the seven marked points give a small material bound. These parameter values do not establish a whole-surface ppm isometry, a positive image distance, or a thick moving closed example.

## Executed exploratory search budget

The actual original command was `node c3_reference_family.js 800 72053`, using the published source above and seed 72053 rather than its default seed. It returned 571 trackable first-order branches; these need not come from 571 distinct input meridians. Of 249 raw positive cubic prices, 247 had a negative coordinate orientation factor mu. After orienting prices consistently by `sign(mu)`, only ten positive entries remained. The subsequent one-parameter continuation kept mu's sign and required equal signs of the frequency-6 determinant at both endpoints and at each bisection step, excluding a pole from being accepted as a zero. The exploratory assembly used N=10, a fourteen-interval southern-angle scan and 2N assembly; continuation used N=26 before the stated 48/128/256 designs. No original 800-case sweep was repeated for publication.
