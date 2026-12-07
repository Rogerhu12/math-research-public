# Optical Fourier tails of the finite incident heights

At the genuine nonlinear four-mode rotation lock of [R556](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md), let \(p(y)\) be an incident height of degree at most 268 in the Möbius angle. This includes the full frozen-root 10 and 13 heights and the fifteen compact heights at each turn. Use normalized material measure \(dX/(2\pi)\), \(X=3\theta\). On the exact optical-label circle its Fourier coefficients satisfy
\[
 |\widehat p(k)|\le 141 e^{-.001|k|}\|p\|_{L^2(dX/(2\pi))}.
\]

Indeed [R561](../results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md) gives the forward label in the curvature angle as \(L=h\circ a\), up to real translations. Both ends have \(|a'|<1.62\) on \(|\Im\Phi|<.073\) and \(a'>.63957/1.0258\) on the real axis. On the .002 strip Cauchy's estimate gives \(\Re a'>.63957/1.0258-.002(1.62)/.071\). There \(|\Im a|\le.00324\), and the second R561 schedule gives \(\|h'-1\|<.038851\) on width .005139. Thus \(\Re L'>.513\). The integral of the derivative along a line segment proves injectivity on this convex strip. On the two horizontal edges the imaginary image has magnitude at least \(.002(.513)>.001\) with the corresponding sign. Degree one and periodicity then place the full .001 strip in the image by the argument principle on the periodic cylinder.

Along the inverse chart R561 gives \(|dy/d\Phi|<2.49\), hence \(|\Im y|\le.00498\). The real density \(dX/dy\) exceeds \(1/2.51\). Parseval and Cauchy–Schwarz bound the analytic norm of a degree-\(N\) polynomial by \(\sqrt{(2N+1)2.51}\,e^{.00498N}\|p\|_{L^2(dX/(2\pi))}\), less than \(141\|p\|\) through degree 268. Shift the Fourier contour to obtain the claim.

For the normalized optical \(H^{1/2}\) tail square multiply \((141\|p\|)^2\) by
\[
 2e^{-.002J}\left[(J+1)/(1-e^{-.002})+e^{-.002}/(1-e^{-.002})^2\right].
\]
This bounds all \(|k|\ge J\). The tail norm is below \(10^{-107}\|p\|\) at \(J=262144\) and below \(10^{-115992}\|p\|\) at \(J=2^{28}\). These estimates concern the specified incoming height coordinate. The raw conormal and inter-band propagation require their separate operator estimates.

## First sixteen physical material tests

[The material-coordinate observer](r508_physical_material_integral/physical_low_trace_coordinates.py) pairs each of the seventeen frozen incident and opposite arrived height and canonical-momentum polynomials with \(1,\sqrt2\cos(3j\theta)\), \(1\le j\le15\), in the normalized physical measure. The canonical momentum includes the full multiplier \(1/(w^2W^{3/2})\). The four exceptional incident traces use the original R547 cubics over the whole reference root box; the others use the prescribed R558 finite polynomials. With \(x=3\theta\), \(a=.43\), use \(\cos x=((1+a^2)\cos y+2a)/(1+a^2+2a\cos y)\) and the full physical material weight. The 4096-point integrals include every quadrature alias: on \(|\Im y|\le.044\), the absolute angular multiplier including the test is below 1000, the finite numerator degree is at most 268, and the squared-norm degree is at most 536. Orthogonality then gives each certified \(L^2\) complement by subtraction of all sixteen squared coefficients. The source records the center grid \(10^{-10}\), an absolute radius for each 17-by-16 table and a separate complement for each incident index. The normalized physical \(\cos(3j\theta)\) test and the optical variable in the preceding section are distinct.

Read-only run 47816837321 (jobs 146621047133 and 146621047661) generated the two complete tables. Their uncompressed SHA-256 values are `386c26c505f44322373dbe37780bc10435cc2177550a97a59db2cf7b1e9150a5` south and `d2509cf874d80086da91e99412255e3d0ce37817c74de42c15b34da9519c56e7` north. Both jobs independently reproduced the fifteen-mode Q210 inverse bound 114.25012874144602. The tables describe the frozen finite traces. Using them as weak matching jumps additionally requires the cap response, the distributed forcing and the parameter and gauge rows.

## Separation from the complete low material trace space

Let \(h_j\) be the frozen opposite arrived height at one of the two circles, and let \(E_{15}\) be the span of all physical cosine modes from zero to fifteen. For arbitrary real coefficients and every \(f\in E_{15}\),
\[
 \left\|\sum_{j=16}^{24}a_jh_j-f\right\|_{L^2(d\theta/(2\pi))}
 \ \ge\ d\,\|a\|_2,\qquad d_S=.00167500,\quad d_N=.01191654.
\]
For the five heights \(20,\ldots,24\), the corresponding lower bounds are .00576557 and .05799335.

For \(z=e^{i3\theta}\), the exact change of angle is \(e^{iy}=(z-a)/(1-az)\). Compute its first sixteen Taylor coefficients after each of the 268 powers, using exact fractions at \(a=43/100\), followed by outward conversion. For nonzero modes the coefficient for the orthonormal cosine test is the Taylor coefficient divided by \(\sqrt2\). The possible binary encoding difference \(2^{-54}\) in \(a\) changes each test by at most \(2.46\,2^{-54}\sum k|h_k|\), since \(|\partial_a y|\le2/(1-a^2)\). The resulting absolute coefficient errors are below \(2.56\,10^{-13}\) south and \(8.03\,10^{-13}\) north. The optional output of the [directed source](r508_physical_material_integral/material_high_trace_separation.py) gives the complete improved arrived-height tables on a \(10^{-12}\) grid.

With \(C\) this low-coordinate matrix and \(G\) the authenticated full physical Gram matrix of R558, the complementary Gram is exactly \(G-CC^\mathsf T\). On each submatrix the numerical eigenvectors only choose a real congruence. The directed calculation encloses every congruence entry, subtracts all off-diagonal entries in absolute value and divides by the enclosure of the largest eigenvalue of the Gram of the chosen coordinate vectors. Its positive lower bound yields the displayed singular values after an outward square root. The estimate concerns the fixed reference traces. Transferring it to a fully evolved true height requires the corresponding propagated-height error.

## Separation of the prescribed incident heights in the material energy norm

Use the actual south launch and the north adjoint launch of R563, with increasing physical material time on the annulus. For \(j=16,\ldots,24\) their incident Dirichlet heights are the prescribed degree-64 polynomials from R547, at either moving R556 turn. The constant radial encoding keeps the same height at the true turn. The source checks both complete input hashes before extracting those columns. Applying the exact low-coordinate transform above and the full Gram formula
\(K_{mn}=[(-a)^{|m-n|}+(-a)^{m+n}]/2\)
to these data gives the following lower bounds. Here \(d\) is the least singular value after orthogonal projection off all sixteen material cosine modes. \(D\) bounds the distance of the corresponding full trial or test combination to the entire material \(H^1\) subspace of R565, per unit Euclidean coefficient norm.

| Incident modes | South \(d\) | North \(d\) | South \(D\) | North \(D\) |
|---|---:|---:|---:|---:|
| 16 through 24 | .0013132388 | .1604300850 | .0128663900 | 1.5718055201 |
| 20 through 24 | .0303573186 | .1990286922 | .2974242708 | 1.9499733916 |

Both true turns lie at least one material time unit from either cut. Take the two adjacent unit intervals around the applicable turn. For a scalar coefficient with central value \(b\), the minimum of \(\int_0^1(|z'|^2+\lambda^2 |z|^2)\) with free outer endpoint is \(\lambda\tanh(\lambda)|b|^2\), by completing the energy about \(b\cosh(\lambda(1-t))/\cosh\lambda\). In the orthogonal complement of the first sixteen even modes, \(\lambda\ge\sqrt{1+48^2}>48\). The two intervals therefore give a squared energy of at least \(95.99\) times the squared high material trace norm. Every low trial has zero such trace. The estimate applies to any material \(H^1\) continuation of the prescribed turn heights, including the two actual weak-closure launches. It also bounds distance in a larger product norm which includes the scalar border coordinates. Coupling to the low inverse still requires the distributed residuals, polar responses and border rows.

The additional `--incident` mode of the directed source uses the two `cols.npz` inputs already authenticated by R547 and performs the full congruence with interval roundoff on the nine-column and five-column subsets.

## Reusing the seventeen polar responses for low material test directions

Let \(E_{15}\) now carry the angular \(H^1(d\theta/(2\pi))\) norm, including the physical derivative. At each true turn write \(Zc=\sum_{j=8}^{24}c_j h_j\) for the prescribed incident Dirichlet height. There are subspaces \(V\subset E_{15}\) of the indicated dimensions and linear choices \(c(f)\) satisfying
\(\|f-Zc(f)\|_{H^1}\le e\|f\|_{H^1}\), \(\|c(f)\|_2\le L\|f\|_{H^1}\).
The following are outward bounds.

| Side | Dimension | \(e\) | \(L\) |
|---|---:|---:|---:|
| South | 5 | .000002558 | .720 |
| South | 6 | .000084061 | .760 |
| North | 7 | .000001031 | .320 |
| North | 8 | .000039855 | .333 |

Consequently a physical conormal jump \(J\) on that turn obeys
\[
 \left|\langle J,f\rangle-\sum_{j=8}^{24}c_j(f)\langle J,h_j\rangle\right|
 \le e\,\|J\|_{H^{-1}}\|f\|_{H^1}\qquad(f\in V).
\]
For a true polar wave the seventeen pairings are its genuine R563 weak matching row or adjoint column in the stated orientation. This gives selected low tests directly in the same coordinates as the seventeen-mode calculation. The other low directions, the norm of the true jump and their feedback through the radial inverse remain separate inputs.

For the [directed reconstruction](r508_physical_material_integral/material_low_test_recovery.py), express the sixteen normalized material cosines in the inverse Möbius angle \(y\). Form the first 193 Taylor coefficients by exact rational recurrence at parameter \(-43/100\). On \(|z|=1.4\), the inverse disk automorphism has magnitude bounded by \((1.4-.43)/(1-.43\cdot1.4)<2.44\). The physical \(H^1\) cost beyond index 192 of each column is therefore below \(\sqrt2\,2.44^{15}\sum_{k>192}(1+7.53k)1.4^{-k}<2\,10^{-17}\). The possible binary parameter discrepancy costs less than \(10^{-12}\) per column, by differentiating the inverse angle: \(|\partial_a\phi|<2.46\), \(|\partial_y\partial_a\phi|<6.16\), \(|\partial_y\phi|,|\partial_\phi y|<2.51\), where \(\phi=3\theta\). Normalized material coordinates have Euclidean norm equal to their physical \(H^1\) norm. In the \(y\) coordinate use squared Fourier weights \(1,(1+9k^2)/2\). Conversion to the material squared norm costs at most 2.51 in both the function and the derivative integrals. A least-squares matrix and singular vectors choose the coefficient map and subspaces. Interval products then bound the full residual and coefficient Frobenius norms separately and enclose the least eigenvalue of the proposed coordinate Gram by row sums. Only these enclosures enter the table.
