# Complete periodic material velocities, normal accelerations and actual focal costs

A physical velocity on the [closed initial tube](../results/R940-a-complete-analytic-torus-containing-the-inflected-asymptotic-circle-has-reach-at-least-1-73-and-diameter-at-most-17-15573.md) was represented by two independent periodic scalar Fourier fields, with the normal component eliminated by the [exact meridian equation](../results/R940-two-periodic-scalar-fields-describe-every-first-bending-of-the-complete-inflected-tube-and-fix-the-quadratic-meridian-forcing.md). The optimization normalized the actual world motion after removal of all six rigid motions. Its objective was the sum of squared normalized physical Gram strain and the square of the indicated weight times the physical shape-operator variation. The independent 320-by-96 grid gave a peak difference of 6.19e-9 when comparing the two analytic scalar differential equations against actual XYZ differentiation of a test field.

A second fit included the required inhomogeneous normal component. The table gives independently re-differentiated physical fields. The two final columns give actual maximum absolute principal curvatures of the trial with the acceleration included. The first true geometric trial at amplitude 0.03 passed the focal inequality only in the strongest curvature-weighted rows; that alone gives no all-pairs certificate.

|Longitudinal cutoff|Angular cutoff|Focal weight|Unit-motion RMS|Peak strain|Peak shape variation|Second RMS before|Second RMS after|Curvature at .03|Curvature at .18|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|4|3|0|0.070991|0.189221|1.348469|1.064453|0.167440|0.611028|0.920247|
|4|3|0.03|0.071106|0.175135|1.183539|0.996000|0.140938|0.605700|0.866822|
|4|3|0.18|0.083103|0.222969|0.570244|0.474157|0.058553|0.583837|0.675268|
|4|3|0.65|0.121630|0.306570|0.330161|0.219191|0.041644|0.571562|0.600828|
|7|5|0|0.034743|0.112930|2.732845|1.745129|0.165271|0.660936|1.427682|
|7|5|0.03|0.036038|0.111968|2.243442|1.419387|0.131991|0.642828|1.237027|
|7|5|0.18|0.068616|0.177123|0.702139|0.516032|0.043252|0.590058|0.725322|
|7|5|0.65|0.120116|0.228172|0.184652|0.218023|0.017471|0.570487|0.593460|
|10|6|0|0.021599|0.078863|4.562131|2.503080|0.179821|0.733875|2.318089|
|10|6|0.03|0.027613|0.100727|2.498204|1.567442|0.107270|0.651292|1.322459|
|10|6|0.18|0.066216|0.159193|0.696865|0.514753|0.031730|0.590516|0.744368|
|10|6|0.65|0.119898|0.229738|0.192686|0.219067|0.011917|0.570177|0.597897|

Across all twelve modes, the computed second-order meridian equation closed to less than 1.67e-12. The finest most strongly regulated mode reduced second RMS from .2190668 to .0119173. At amplitude .18 its curvature was .597897 and the independently arclength-retracted field had .597879; each exceeds the working bound 1/1.715573. At amplitude 1.2 the same un-retracted mode had curvature 1.587875 and relative Gram range [.685353,1.792697]. The finiteness of these normalized fields supplies no fixed-metric continuous flex. These data led to the separate [strict closed input with compact exact first fields](../results/R940-an-explicit-thick-closed-torus-supports-infinitely-many-exact-compact-first-bendings-and-a-continuum-of-isometric-images-with-distinct-volumes.md).

Source 8bdee5f67d5309c89ef49deef7b726831d693383, native trigger 574df536d6c6005bbccfd5e68ef022592e099602, run 47954933812, job 147102355265, artifact 16120093459 (4,253,315 bytes), SHA-256 8bd6e61dca3f28180a45da5812d173cb33619188594de6757e8817069a65479c. The artifact retains the full velocities, accelerations and coefficients, together with all finite area, curvature, diameter and ordered ball diagnostics.
