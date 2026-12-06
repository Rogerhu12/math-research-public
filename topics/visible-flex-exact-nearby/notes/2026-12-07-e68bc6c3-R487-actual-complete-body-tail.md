# Complete physical high-angular body forcing on the verified final input

This is a new observation of the high-angular part of the actual physical density
\[
 f(\tau,\theta)=w^2W^{-3/2}F,
\]
on the final C4 scalar of state SHA256 27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203 and clock SHA256 86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8. It uses the existing temporary physical cache from run 47685692130, artifact 16005690625, raw file SHA256 089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb. The reader independently checks the entire file and both mathematical input hashes after deserialization.

The [density observer](2026-12-07-e68bc6c3-R487-actual-complete-body-tail-observer.mjs) applies only the new high-angular source observation. It does not run the already completed Green, signed low-source or correlated complex coefficient certificates. The [driver](2026-12-07-e68bc6c3-R487-actual-complete-body-tail-run.mjs), triggered by 664cc8e6e07ae5bac33a219e4e9744c805e36adc in run 47691531354, rebuilds the necessary closed-cell models from the verified input, with time order six and the existing exact balanced-field definition.

## The full analytic height used for the missing angular tail

The true-field part of R496 supplies a valid physical strip \(|\Im\phi|\le.017\), \(\phi=3\theta\), and \(\Re W>.56890833\) there. Its rational-angle pullback stays within \(|\Im y|\le.045\). For the circle Möbius parameter \(a=.43\), the extremal strip bound is
\[
 |\Im y|\le 2\operatorname{artanh}
 \left(\frac{1+a}{1-a}\tanh(.017/2)\right)<.045.
\]
The actual R497 modal receipt, weighted by \(\exp(.045j)\), gives the complete residual height \(2.7927\,10^{-8}\); the underlying retained modes and the full charged time/angular errors are included. With \(w<1.722\),
\[
 \sup_{|\Im\phi|\le.017}|f|
 <\frac{2.966(2.7927\,10^{-8})}{.5689^{3/2}}
 <1.930375\,10^{-7}<M:=2\,10^{-7}.                            \tag{1}
\]
This uses the rational-strip statement and its physical pullback. It does not substitute a circular radius \(1.017\), whose logarithm is smaller than \(0.017\), for the needed strip.

## Complete physical coefficients on each closed time cell

On every cell the existing time-ball arithmetic forms the true density with the physical 1024-node angular basis. Each time power has a certified physical DFT; its numerical coefficient radius, all discarded time terms, and the averaged sample error are charged. For \(8\le j\le511\), the analytic alias bound is
\[
 M\frac{e^{-.017(1024-j)}+e^{-.017(1024+j)}}
        {1-e^{-.017\cdot1024}} .
\]
The true density is real and even. Its complex Fourier coefficient in physical mode \(j\) is therefore real, equal to its normalized cosine moment; the positive and negative modes contribute twice its square.

Write its time polynomial on a normalized cell as \(p_j(x)=\sum_{k=0}^{6}c_{jk}x^k\), \(x\in[-1,1]\), and let \(e_j\) be its full uniform radius. Then
\[
 \frac12\int_{-1}^1 |f_j(x)|^2\,dx
 \le \sum_{\substack{k,\ell\\k+\ell\ {\rm even}}}
       \frac{c_{jk}c_{j\ell}}{k+\ell+1}
 +2e_j\sum_k\frac{|c_{jk}|}{k+1}+e_j^2 .                    \tag{2}
\]
The [whole-tail accumulator](2026-12-06-e68bc6c3-R487-low-schur-complete-signed-body-tail.mjs) prices all binary64 sums and products outward; the possibly signed polynomial square is integrated before replacing its error by an absolute bound. Coverage bookkeeping requires the union of all visited intervals to be exactly the full annulus, including when they arrive in south, north and central order.

For \(j\ge512\), (1) gives the complete geometric bound
\[
 \sum_{j\ge512}\frac{2|f_j|^2}{1+9j^2}
 \le \frac{2M^2e^{-.034\cdot512}}
 {(1+9\cdot512^2)(1-e^{-.034})}.                            \tag{3}
\]
It covers the Nyquist mode and every omitted physical angular mode. It is not inferred by extrapolating observed coefficient decay.

Multiply (2) by the actual cell width, divide by \(1+9j^2\), include both Fourier signs, and add (3) on every cell. Summing yields the entire \(L^2_\tau H^{-1}_\theta\) norm above \(j=7\) and above \(j=46\). It also bounds the dual of the full physical \(H^1\) norm since the latter controls the \(L^2_\tau H^1_\theta\) test norm.

## Scope of the resulting receipt

The output is the complete body Gauss source in those two high-angular sectors. It excludes the two polar source terms, a nonzero frozen KW term, meridional Schur feedback, and parameter-column corrections. Those must be included in the same final source norm before applying any full inverse. The present computation changes neither the exact final field nor its phase, and a small high source is not a global inverse or a nonlinear zero.
