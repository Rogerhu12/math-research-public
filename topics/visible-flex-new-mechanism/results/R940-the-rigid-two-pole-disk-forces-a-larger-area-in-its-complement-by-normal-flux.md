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
