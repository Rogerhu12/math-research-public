# A signed curvature-gradient balance from the marked waist to a smooth round pole

Let \(g=dt^2+p(t)^2du^2\) on an interior annulus, \(p>0,\ v=p'\), with \(u\) of period \(2\pi\) and half-turn symmetry. Use the order (unit angular direction, meridian direction) for the components \(\ell,m,n\) of a real symmetric tensor satisfying both Codazzi equations. Set \(L=p\ell,\ M=p^2m,\ g_1=v/p,\ A=pp''-v^2,\ K=-p''/p\), and \(E=\ell n-m^2+p''/p\). Define the one-sided physical coefficients for the *positive* even frequencies \(k\) by
\[
 L=L_0+\operatorname{Re}\sum L_k e^{iku},\qquad
 M=M_0+\operatorname{Re}\sum i B_k e^{iku}.
\]
The coefficients \(L_k,B_k\) are complex, and \(L_0,M_0\) are real means. No meridian mirror is required. Use \(p\in C^2\) piecewise \(C^3\) on a finite radial partition, with one-sided bounded third derivatives on compact interior pieces and Codazzi fields sufficiently smooth for the stated Fourier identities. Finite Fourier fields qualify. Smooth angular fields with locally bounded derivatives and termwise summable series and derivatives qualify as well. Write \(H_k=g_1 B_k-kL_k\).

On any closed interior interval where \(k^2+A\ne0\) for each contributing frequency, define
\[
 \mathcal W=L_0^2+v^2+\frac{M_0^2}{p^2}
       +\frac12\sum_{k>0}\left(|L_k|^2-\frac{|H_k|^2}{k^2+A}\right).
\]
Then throughout each smooth piece,
\[
 \boxed{\displaystyle
 \mathcal W'=2vp\langle E\rangle -
       \frac{p^2K'}2\sum_{k>0}\frac{|H_k|^2}{(k^2+A)^2}.}
\]
At any interface \(p,p',p''\) and the tensor are continuous, so \(A,H_k,\mathcal W\) are continuous when the denominators remain nonzero. The derivative assertion holds almost everywhere, and its integral over the partition requires no additional interface term. In particular it concerns the full nonzero inlet and cap traces of the [fixed-meridian mean-Gauss construction](a-fixed-meridian-hard-trace-annulus-solves-every-angular-mean-gauss-equation-with-one-quadratic-scalar.md).

## Proof and resonant frequencies

Codazzi gives \(M'_0=0,\ L'_0=v n_0,\ n_k=B'_k/(kp)\) and \(L'_k=-kB_k/p^2+g_1B'_k/k\). Therefore
\[
 H'_k=(k^2+A)B_k/p^2,\qquad A'=-p^2K'.
\]
The one-sided Parseval factor for two nonconstant real fields is \(1/2\). From the definition of the actual mean Gauss error,
\[
 L_0n_0=p\langle E\rangle-p''+M_0^2/p^3
          +\frac12\sum_{k>0}\left(|B_k|^2/p^3-
                         \operatorname{Re}(L_k\overline{B'_k})/(kp)\right).
\]
Differentiate \(\mathcal I=L_0^2+v^2+M_0^2/p^2+\sum|L_k|^2/2\). The terms in \(v p''\), \(v M_0^2/p^3\), and the terms containing \(B'_k\) cancel. What remains is
\[
 \mathcal I'=2vp\langle E\rangle+
                  p^{-2}\sum\operatorname{Re}(\overline{H_k} B_k).
\]
Subtracting the derivative of \(|H_k|^2/[2(k^2+A)]\) gives the boxed formula. If a low frequency has \(k^2+A=0\), leave that frequency in the undivided formula for \(\mathcal I'\). More precisely, subtract the square term only for a fixed subset of frequencies whose denominators stay nonzero; each omitted frequency contributes \(\operatorname{Re}(\overline{H_k}B_k)/p^2\) to the derivative instead of the divided curvature-gradient term. Bounded \(A\) leaves at most finitely many exceptional frequencies on a compact interior interval. No division or principal value at resonance is involved.

## Consequences for a whole half-sphere

Consider the registered unit-arclength planar waist of length \(2\pi\), turning number one, \(p=1,\ v=p''=0,\ m=0\). Its angular normal curvature has mean of magnitude one. Thus \(L_0^2=1,\ M_0=0\), and \(H_k=-kL_k\), giving \(\mathcal W_{\mathrm{waist}}=1\). This includes the genuine J12 waist. At the smooth pole of a round material disk, \(p\to0,\ v\to-1,\ A=-1\). A bounded physical second form forces \(M_0=0\). The angular \(L^2\) norms of \(L\) and \(g_1M\) are \(O(p)\); half-turn symmetry ensures \(k\ge2\), so \(|H_k|^2/(k^2-1)\) is summably bounded in total by a constant times those two squared norms. Hence \(\mathcal W_{\mathrm{pole}}=1\). Only these regular pole limits are used here.

If all denominators remain nonzero on the complete half-sphere and the curved parts are joined with the stated regularity, integration gives
\[
 \int p^2 K'\sum_{k>0}\frac{|H_k|^2}{(k^2+A)^2}\,dt
              =4\int vp\langle E\rangle\,dt .
\]
For a mean-exact Codazzi solution the right side vanishes even before the nonconstant Gauss equations have been solved. A true regular round disk with mean Gauss exact has \(\mathcal W=1\) on its entire cap. If \(K'\) is of one sign over the whole meridian, each \(H_k\) vanishes on every open region where \(K'\) is strictly of that sign. The equation for \(H'_k\) then makes each corresponding \(B_k,L_k\) vanish there. A sign-changing meridian instead needs equal positive and negative weighted integrals. Applying this test to a finite cap requires its own actual \(\langle E\rangle\); a small nodal cap error does not justify setting that term to zero.

For the positive-mean branch of the fixed-meridian construction \(w=L_0^2\). A directed enclosure of the nonconstant physical fields and \(p\), and one initial \(\mathcal W\), allow integration of the boxed formula without a bound on \(B'_k\). On a mean-exact piece with one sign of \(K'\), \(\mathcal W\) lies between its endpoint values. Recover the continuous \(w\) by subtraction. In a narrow enclosure the expression
\[
 |L_k|^2-\frac{|H_k|^2}{k^2+A}
 =\frac{A|L_k|^2+2kg_1\operatorname{Re}(\overline L_kB_k)-g_1^2|B_k|^2}{k^2+A}
\]
can retain the exact cancellation at the waist. A sufficient positive lower bound must hold between all quadrature nodes. This identity supplies a way to prove it for a *specified* bridge; it does not assign a positive bound to a bridge that has not been enclosed.
