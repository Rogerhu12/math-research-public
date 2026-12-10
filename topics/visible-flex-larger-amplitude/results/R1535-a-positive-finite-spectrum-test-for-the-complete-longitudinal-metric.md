# A finite test of longitudinal speed on the actual four-mark trigonometric fields

Fix a material station and time. Use the angular variable \(v\) of period \(2\pi\) and normalized measure \(dv/(2\pi)\). Let \(V(v)=F_s(v)\) be the physical longitudinal derivative with respect to the original longitudinal arclength coordinate, let \(h(v)=|V(v)|\), and let \(p(v)\) be the prescribed nonnegative speed. In the R1285 homotopy \(p=(1-\eta)H+\eta H_0\). All estimates below are in these original material coordinates.

## A continuous or discrete positive test

Suppose each Cartesian component of \(V\) is a real trigonometric polynomial of degree at most \(d\), and \(p\) is a real trigonometric polynomial of degree at most \(b\). Put \(N=2\max(d,b)\), \(P=\|p\|_\infty\), \(k=\sqrt{2N+1}\), and \(Q=h^2-p^2\). The polynomial \(Q\) has degree at most \(N\), even when the speed \(h\) has infinitely many nonzero Fourier coefficients. Write \(\Pi_N\) for the orthogonal projector to frequencies \(-N,\ldots,N\). If \(E=\|\Pi_N(h-p)\|_2\), then
\[
 \|Q\|_\infty\ \le\ 2PkE+k^2E^2.                                      \tag{1}
\]
The same inequality holds with \(E\) defined by a *finite* test. Take any \(m\ge2N+1\) equally spaced angular nodes with any common offset. Use sample mean as the inner product and its induced norm, and project the sampled \(h-p\) to the sampled trigonometric space of degrees at most \(N\). Take \(E\) to be the norm of this discrete projection. Its norm is the Euclidean norm of its complex Fourier coefficients, or equivalently the norm of its coefficients in the real basis \(1,\sqrt2\cos jv,\sqrt2\sin jv\). Individual coefficient maxima give a different quantity.

To prove both versions, denote by brackets the selected inner product and by \(\mu\) its probability measure. In the discrete version the Fourier modes through degree \(N\) are orthonormal as complex exponentials. Also the sample mean of \(Q^2\) equals its integral because its degree is at most \(2N<m\). Hence in either case \(\sup|Q|\le k\|Q\|_{L^2(\mu)}\), including the angles between samples. Orthogonality gives
\[
 \langle Q,\Pi_N(h-p)\rangle
 = \langle Q,h-p\rangle
 = \int \frac{Q^2}{h+p}\,d\mu .
\]
Set the integrand to zero wherever \(h=p=0\), since the identity there is \(0=0\). If \(h+p\) vanishes identically the result is immediate. Cauchy-Schwarz yields \(\|Q\|_{L^2(\mu)}\le E\|h+p\|_\infty\). For \(M=\sup|Q|\) we have \(h\le\sqrt{P^2+M}\), giving \(M\le kE(\sqrt{P^2+M}+P)\). When \(P=M=0\) there is nothing to prove. In all other cases division and rationalization give \(\sqrt{P^2+M}-P\le kE\), proving (1). In particular a zero test is equivalent to \(h=p\) on the entire circle. This conclusion does not require a positive lower bound on \(h\); the hypothesis \(p\ge0\) identifies the prescribed square root. Finite quadrature of the speed itself can have aliasing. The finite proof used exactness only on \(Q^2\) and the polynomial test space.

For a field with a rigorously controlled nonpolynomial remainder there is a variant. If \(V_d\) has degree \(d\) and \(\|V-V_d\|_\infty\le\delta\), then either projected norm of \(|V_d|-p\) is at most \(E+\delta\) for the corresponding test of \(|V|-p\). By (1), \(\|V_d\|_\infty\le P+k(E+\delta)\). The additional error in the squared speed is at most \(\delta(2\|V_d\|_\infty+\delta)\). Thus
\[
 \big\||V|^2-p^2\big\|_\infty
 \le [P+k(E+\delta)+\delta]^2-P^2 .                                      \tag{2}
\]
A numerical truncation without a bound for \(\delta\) provides no such conclusion for the original derivative.

## The R1285 constants and actual fields

Here \(b=1\), \(H_0>.5999\), \(\|H_0-1\|_\infty<.4001\) and \(\|H-H_0\|_\infty<.957\). For \(1-10^{-8}\le\eta\le1\) we have \(P<1.401\) and
\[
 |p^2-H_0^2| \le 2(1.401)(.957)10^{-8}.
\]
For \(d\le6\) take \(N=12,\ k=5\). If the projection norm at this station and time is at most \(23/10^9\), either continuous or on at least 25 equispaced true angular evaluations, (1) gives
\[
 \frac{\big||F_s|^2-H_0^2\big|}{H_0^2}
 \le
 \frac{2(1.401)(115/10^9)+(115/10^9)^2+
       2(1.401)(.957)10^{-8}}{(.5999)^2}
 <.970\,10^{-6}.                                                        \tag{3}
\]
All finite decimals in this comparison are rationals. The final comparison follows by clearing the positive denominator. The smaller degree \(d=4\) allows \(N=8\) with 17 nodes. In a chart with \(s=s(q)\) use \(F_s=F_q/s'(q)\) in the test; the change of coordinate is independent of \(v\). The mixed entry \(F_s\cdot F_v/(\rho H_0)\) and the transverse entry \(|F_v|^2/\rho^2-1\) must also be controlled. If both vanish the operator norm of the relative Gram error equals the left side of (3).

The three completed world-field calculations with producer blobs 7ad3dec94e2e026c6d5bea8c0d84b9dc6a7067e2, 0e0cd97962ead2e2d3b5f55d71e9190ad75ade10 and 94a227e87e01e42fb2fc9c018dd18be578021b5c have transverse cardinal counts 8, 12 and 12. Their original circular-tube base and its longitudinal derivative have transverse degree one. The cardinal corrections have degrees 4, 6 and 6 and longitudinal differentiation does not raise these degrees. The physical vector \(F_s\) itself therefore has the required finite spectrum in all three models. Division by the angle-dependent \(H_0\) in a whitened Gram row would change that spectrum, so the finite test is applied before such division. The last two calculations originally trained only the constant and first speed harmonics. Their finite words and failed readouts supply no uniform projected estimate in (3).

In the separate ten-wave Run165 construction the world derivatives have proven angular degree \(8m+21\) at each finite design, including the periodic repair. Its original whole-angle audits already use the finite spectrum of the *raw Gram*. The speed test above concerns a different function and does not transfer those words or their metric to the R1285 torus. The R1285 general tame local section has no established finite physical degree or uniform remainder \(\delta\). Its original infinite-field sufficient target and the R1528 refinement keep their own hypotheses. A uniform conclusion from (3) still requires controlling each time and longitude on the same candidate and verifying the other geometric conditions on that movie.

[Original R1285 torus](R1285-a-closed-inner-loop-thickness-obstruction-and-a-revised-thick-torus-with-four-controlled-material-marks.md)  
[Separate Run165 finite fields](../computations/laurent-spatial-sections-joint-frozen-metric.md)
