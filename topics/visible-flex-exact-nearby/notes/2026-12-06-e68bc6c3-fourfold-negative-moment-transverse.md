# The first mixed moment has a uniformly transverse zero on the actual finite R436 band

Use the unrestricted strictly negative R436 evolution, its scalar time \(\tau\), \(\kappa=.39\), and its material coordinate \(\theta\). Let \([\,\cdot\,]_{\sin4},[\,\cdot\,]_{\cos4}\) denote \(1/\pi\) times the integrals against the respective harmonic over a whole material period. Write \(P=wM,\ Q=wC,\ S=(P^2-\kappa^2)/Q\), \(u=w'\), \(p=[P]_{\sin4}\) and \(m=[M]_{\sin4}=p/w\). Exactly on the true fields,
\[
 p'=-4[S]_{\cos4}-up,\qquad m'=(p'-up)/w.
\]
Here primes on \(p,m\) mean \(\partial_\tau\), and \(w_\tau=uw\). The first identity is integration by parts of \(P_\tau=S_\theta-uP\). No estimate for derivatives of the numerical solution is needed.

On the whole last slab \(.0275\le\tau\le.033\), the [supplementary integer certificate](2026-12-06-e68bc6c3-fourfold-negative-moment-transverse.mjs) gives
\[
 -1.75020<[S]_{\cos4}<-1.57861,\quad
 -.01804<p<.02460,\quad
 6.32100<p'<6.99061.
\]
Indeed, at \(\phi=4\theta\), R436's interval fields \(A,B\) satisfy \(P=\kappa(A+B)/(A-B)\) and \(S=2\kappa AB/(A-B)\). On the same last 32 Chebyshev phase intervals and 8,192 full-circle angular cells used for the R436 shape certificate, the program forms these interval quotients from the same widened Riemann invariants. The widening \(10^{-5}\) is for the genuine solution with all harmonics. It bounds sine and cosine on the entire cell by the certified root-of-unity table error plus \(4/8192\) in angle. The coefficient integrals are twice the average over \(\phi\), by fourfold periodicity. On each time subinterval it first bounds the two integrals and their exact combination for \(p'\), then takes the union over all the time subintervals. All assertions are strict comparisons of integers. Decimal displays from the program are presentations of those outward rational intervals.

On this entire slab \(u<.549\) and \(w<1.58\), since \(w=1.55\exp(u_0\tau+\kappa^2\tau^2/2)\), its exponent is below \(.018\), and \(e^{.018}\le1/(1-.018)\). Therefore \(m'>(6.32100-.549(.02460))/1.58>3.99\). At a zero of \(m\) the stronger nominal inequality \(m'>6.32100/1.58>4\) holds. R436 gives strict opposite signs at the two time faces. Consequently there is exactly one zero on this slab. These statements apply first to the ideal entrance in that proof. The same scalar identities depend only on actual zeroth-order fields and \(u,w\), and the R436 solution depends continuously on its smooth entrance data while \(A-B\) stays separated. After selection of sufficiently small fixed smoothing layers, and then sufficiently small but fixed R435 grip surgery, the entire slab on the true joined disk thus retains \(m'>3.98\) and the strict face signs. The zero on that actual band is again unique.

For any family of admissible nearby smooth incoming fields and metrics on which those sign and slope bounds persist, the zero is continuous. Its time difference is bounded by the sup-norm difference of the two moment functions divided by \(3.98\), by the mean value theorem. For differentiable families the implicit derivative is \(-\partial_\eta m/\partial_\tau m\). This eliminates one actual scalar at that intermediate negative interface if its terminal time is allowed to vary. At every such presently constructed zero \(w'>0\); a future waist or complementary-cap matching row after further propagation is a different readout.

The script checks that the complete R436 kernel has SHA-256 `29f7c335ec50a300da286536a0dc2b182ed90e146d117cedc24d90d603018add`. The default uses its deterministic trial generator and interval enclosure kernel for the supplemental moment calculation. With `--with-primary` the original residual, true initial-data and continuation verifier is executed on the very same coefficient arrays before the moment calculation. No polynomial solve or Fourier cutoff is substituted for R436's physical solution.
