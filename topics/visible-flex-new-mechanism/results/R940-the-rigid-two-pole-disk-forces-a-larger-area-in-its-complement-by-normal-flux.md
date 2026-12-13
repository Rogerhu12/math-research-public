# The two-pole disk forces more area in its complement through its vector normal integrals

Let \(D\) be the [actual rigid polar disk](R940-one-rigid-disk-on-the-moving-two-pole-handle-and-the-curvature-and-area-still-required-outside-it.md) in the prescribed punctured torus. Let \(C\) be its material complement in any closed genus-one completion at the same pose. If the completed surface has two-sided reach at least .87, then \(A(C)>26.23\). At reach .83 the bound is \(A(C)>25.16\). The disk itself has area greater than 23.84. The estimates allow the arbitrarily narrow seam preparations of the physical construction. Areas use squared world units.

## Normal integrals on the four rigid sectors

Choose the physical normal \(N\) of the polar frame. Write \(K_D=\int_D K\,dA\), \(U_r=\int_D(1+r^2K)N\,dA\), and \(V=\int_D 2H N\,dA\), where \(H\) is half the trace of \(dN\). The calculation uses the negative neck, its sphere, the positive elbow and its hemisphere, with both full polar caps. In the chosen frame the sums before the arbitrarily small physical junctions satisfy

| Quantity | Value to the displayed precision |
| --- | --- |
| \(K_D\) | 5.23211578714 |
| \(U_{.87}\) | \((-3.24535327559,-15.36087332677,5.20616386227)\) |
| \(U_{.83}\) | \((-3.18301798357,-15.17904602997,5.14456313264)\) |
| \(V\) | \((-3.46800171299,-15.62009135067,5.27636681588)\) |

These integrals do not require a material registration of the unknown disk. On a spherical piece of radius \(a\) the two integrands differ by the constant factor \(U_r=(a^2+r^2)V/(2a)\) on that piece. On the negative neck put \(H_0=\cosh(s/\sqrt{10})\) and \(G=H_0'\). The area element is \(H_0\,ds\,dx\), \(K=-1/10\) and the normal is \((G,\sqrt{1-G^2}\cos x,\sqrt{1-G^2}\sin x)\). On the elbow \(K\,dA=-\sin x\,dt\,dx\), while \(dA=(2-\sin x)\,dt\,dx\). The positive part of the elbow has \(x>\pi\). The [fixed-point interval program](../scripts/r940_compute_the_signed_normal_area_and_curvature_capacity_outside_the_two_pole_rigid_disk.js) integrates these expressions and the two polar caps. Uniform two-sided focal bounds and arbitrarily small affected areas preserve the strict conclusions on the prepared physical disk.

## A directional area bound on the complement

On a closed oriented surface \(\int N\,dA=0\) by constant translations of volume. The signed Gauss area formula gives \(\int K N\,dA=\deg(N)\int_{S^2} n\,d\omega=0\). For a torus \(\int K\,dA=0\). Consequently the positive measure \((1+r^2K)dA\) on \(C\) has mass \(A(C)-r^2K_D\) and normal first moment \(-U_r\). These identities also hold with the opposite choice of normal, which reverses the vector moment.

Let \(E\) be the set of directions with no positive-curvature foot on \(D\), disregarding critical values and the boundary Gauss image of area zero. The certified overlap of its two positive normal images and the upper bound on its total positive mass give \(|E|>6.90\), with slack. In every regular direction a closed embedded surface has an outer supporting foot with positive Gauss curvature. If the chosen normal is inward, use the supporting plane at the minimum of height. Such a foot lies on \(C\) for every direction in \(E\). Because \(|K|\le r^{-2}\), the pushforward of \((1+r^2K)dA|_C\) by \(N\) therefore dominates \(2r^2 {\bf1}_E\,d\omega\).

For \(u=-U_r/|U_r|\), test this measure with \(1-u\cdot n\). At a fixed spherical area \(m\), the cap centered at \(u\) minimizes the integral of this test function, with value \(m^2/(4\pi)\). Thus
\[
 A(C)\ \ge\ r^2K_D+|U_r|+\frac{r^2(6.90)^2}{2\pi}.
\]
The right sides before seam preparation exceed 26.236140961735 and 25.164635313465 at the two respective radii. Using the actual forced subset of directions in place of its area gives the stronger general formula
\[
 A(C)\ge r^2K_D+2r^2|E|+
 \left|U_r+2r^2\int_E n\,d\omega\right|.
\]

The first area variation under a translation gives \(\int_C2HN\,dA=-V\). The pointwise inequality \(|2H|\le 1/r+rK\) follows by expanding \((1\pm r\kappa_1)(1\pm r\kappa_2)\ge0\). In particular \(|V|\le2\int_C |H|\,dA\le A(C)/r-rK_D\). This identifies the curvature budget available on the unknown material in the [integrated metric-defect estimate](R940-a-fixed-metric-on-the-entire-closed-torus-admits-relative-refinement-with-its-full-polar-ball-crossing-and-a-local-curvature-price.md). A physical filling attaining the reach and common metric together remains open.

## The crossing ball forces the missing disk to be larger than the prescribed handle at radius .87

At the terminal pitch the physical half-unit ball with center \(y=(.277,4.017,2.780)\) is contained strictly in a prescribed inward .83 ball. This is the [actual signed ball of the widened material](R940-a-closed-embedded-torus-realizes-the-entire-crossing-of-a-fixed-polar-ball-on-its-exactly-isometric-handle.md). Use the sign for which the positive spherical patches of \(D\) are outward convex. For a closed completion with that sign, the support in direction \(n=(q,b,z)\) is bounded below by
\[
 h(n)\ \ge\ \max\{y\cdot n+.50,\ (c-a)q,\ 2q+3z\},
\]
where \((c-a,0,0)\) and \((2,0,3)\) are the actual two polar tips in the same frame. Here \(c=-\int_0^{1.98}\sqrt{1-G^2}\,ds-aG(1.98)\) is the axial coordinate of the negative sphere center. If the global outward normal is reversed relative to this frame, all positive-curvature pieces of the limiting disk have two inward principal curvatures relative to the new outward normal. No interior point of such a piece is an outer support, so every regular direction requires a foot on \(C\). Small seam regions in either case cost arbitrarily little Gauss image.

The listed positive pieces admit only the following support heights in their actual direction ranges. The negative sphere gives \(cq+a\). The positive unit sphere gives \(2(q+z)+1\). On the elbow a positive regular foot has \(q\ge0,\ z\le0,\ b\le\cos230^\circ\). Its section center is \((2\sin t,0,2(1-\cos t))\) and its support height equals \(1+2(z+\sqrt{q^2+z^2})\). Discard a direction cell only after comparing all three pieces and their angular ranges. This test needs the full enclosed ball and the two tips, with no sampled support directions supplied by the unknown material.

For a direction cell wholly missed in this way, an outer supporting foot necessarily lies on \(C\) for almost every direction in the cell. Set \(u=(164,915,-368)/1000\), with \(|u|<1\), and let \(E'\) be the union of certified cells. The general moment inequality gives
\[
 A(C)\ \ge\ r^2K_D-u\cdot U_r+
                2r^2\int_{E'}(1-u\cdot n)\,d\omega .
\]
In the reversed-orientation case use the actual reversed vector \(U\) and all directions. This gives \(A(C)\ge r^2K_D+8\pi r^2+|U_r|\), up to the vanishing seam allowance, directly from the vector inequality.

The [directed support calculation](../scripts/r940_compute_the_signed_normal_area_and_curvature_capacity_outside_the_two_pole_rigid_disk.js) uses 1,024 latitude and 2,048 longitude subdivisions. Trigonometric tables use the same directed fixed-point arithmetic as the polar integrals. The Cartesian center of each cell is then rounded to a dyadic integer triple of denominator \(2^{20}\). Its Euclidean distance from any true direction in that cell is at most the sum of the two angular half widths and seven units of rounding. All scaled comparisons and row sums are exact integers below \(2^{53}\); all observation heights are reduced and candidate heights enlarged by their Lipschitz constants times that error. The remaining \(1,284,260\) entire cells give \(|E'|>7.532073873356\) and weighted integral \(>4.629590642894\). The resulting limiting lower areas are 27.471768087006 at .87 and 26.287095853080 at .83. The finite set of accepted closed cells has strict exclusion slack; small changes of the retained sector edges and tips preserve a strict bound after allowing the thin additional junctions. An independent replay gave the same cell count and both integrals.

The definite widened material outside \(D\) can be kept below area 1.76. Its region from screw coordinate .002 to the polygon boundary has area less than 1.73563876. The extra width .002 over latitudes 312 to 347 costs at most \(.002\,(35\cdot4\pi/384)\,8\). Indeed the original coefficients give \(j\le3.727,\ |j'|\le1.109,\ |Z'|\le1.483(1+.117+.030)\), so the area density \(j\sqrt{j'^2+Z'^2}\) is below 8. The true old positive-width ring, external tapers, remaining connecting collars and smooth roundings can all have arbitrarily small additional area. The marked feet stay on the original middle line. This choice concerns the widened two-pole handle itself. Combining its bound with \(A(D)<23.842\), the prescribed handle has area below 25.602. Its **single missing disk must have area greater than 25.71** at the terminal pose of a closed completion with reach .87. At reach .83 its area must exceed 24.52. A fixed common material metric with relative error \(\epsilon<1\) must allocate at least the corresponding bound divided by \(1+\epsilon\) to that same disk.
