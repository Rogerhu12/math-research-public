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
