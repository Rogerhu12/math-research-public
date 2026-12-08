# Compact type-fixing multiplier at the Cauchy rotation lock

At the common R596 state put \(J=W^{-3/2}\). In the material measure \(d\tau\,d\theta/(2\pi)\),
\[
 \|\chi FJ/C\|_\infty<2.603632\,10^{-5},\qquad
 \|\chi FJ/C\|_2<1.268102\,10^{-6}.
\]
For any correction \(h\) these imply an \(H^1\)-dual error from the compact angular form of at most the lesser of \(2.603632\,10^{-5}\|h_\theta\|_2\) and \(1.268102\,10^{-6}\|h_\theta\|_\infty\). The test gradient has unit material \(L^2\) norm. The positive endpoint extensions are outside the support of \(\chi\).

Use the [compact physical coefficient checker](2026-12-08-e68bc6c3-R596-compact-signed-bank-radius.mjs). Its Q160 variables \(\mathtt{fj,ct}\) enclose \(|F|J\) from above and \(-C\) from below on each of its complete split cells. Taking \(\max \mathtt{fj/ct}\) gives \(0.000026036310098843\) after rounding up. The same input rows give \(0.0984<a=-JC<3.211,\ J<1.965,\ -C>.388,\ w_0^{-1}<1.11,\ |u_0|<.815\) on the compact interval of length 2.82. Subscript zero denotes the explicit field \(v_0=v_b+\xi d_1A_3\), \(w_0=w_b\exp(\xi d_1)\). The shell changes its original two normalized slopes to within \(1.52,.52\). The absolute curvature of either metric is below 5.01. In the two Hessian ratio slots the original cell maxima are \(9.620569,1.358570\); adding the held pulse and the change in the denominator gives \(|X_0/C|<9.64,\ 2|M_0/C|<1.37\). Here the lower bound on the unperturbed denominator is .38821, its change is below \(10^{-5}\), and the pulse changes \(X,M\) by less than \(10^{-6}\).

Write \(v=v_0+z,\ w=w_0e^\gamma,\ \gamma=g\delta\eta\). On each interior circle let \(P\) be the cosine projection through 46. Then \(s=F/C\) satisfies \(P(a s)=\pm\kappa P(b/w^2)\), using all radial tests and continuity. In addition
\[
 s=\ell+r,\quad
 \ell=e^{-2\gamma}w_0^{-2}\big[z_{\tau\tau}-(u_0+\gamma_\tau)z_\tau\big]\in P,
\quad
 r={F_0\over C}+\delta X_{\rm metric}
 +{X_0\delta C-2M_0\delta M-(\delta M)^2-W_0\delta K-K\delta W\over C}.
\]
The weighted orthogonal projection onto \(P\) has norm one in \(L^2(a\,d\theta)\). Its complement eliminates \(\ell\). The projected part of \(s\) has weighted norm at most \(|\kappa|\|b/w^2\|_2/\sqrt{a_{\min}}\), by its weak equation. Thus
\[
 \|s\|_2\le\sqrt{a_{\max}/a_{\min}}\|r\|_2+
 |\kappa|\|b/w^2\|_2/a_{\min}.
\]
This argument avoids estimating \(z_{\tau\tau}\) in a transverse norm.

For the [Q160 evaluation](2026-12-08-e68bc6c3-R596-compact-type-multiplier.mjs) the two R581 signed trials have the three energy norms given in the [directional source estimate](2026-12-08-e68bc6c3-R596-directional-meridian-sources.md). Multiply the three bands respectively by \(72,117,138\) before summing in quadrature to bound the angular derivative. Add \(138(8.093\,10^{-12})\) from the unrepresented input. This gives \(\|z\|_{H^1}<2.222100\,10^{-11}\), \(\|\partial_\theta z\|_{H^1}<2.134059\,10^{-9}\). The complete normalized connection and scale changes use \(|\gamma|,|\gamma_\tau|/w_0,|\gamma_{\tau\tau}|/w_0^2\le(1.235,14,2499.092)|\delta\eta|\), with \(|\delta\eta|<1.350335\,10^{-12}\). For the two derivative slots the checker also multiplies by \(1+10^{-11}\) to convert from the unshelled to the held radius. Direct substitution gives
\[
 (\|\delta M\|_2,\|\delta C\|_2,\|\delta X_{\rm metric}\|_2,
 \|\delta W\|_2,\|\delta K\|_2)
 <(2.674598\,10^{-9},2.747724\,10^{-9},9.952575\,10^{-11},
    1.381463\,10^{-10},5.694942\,10^{-9}).
\]
For the explicit field use the existing \(1.885\,10^{-9}\) determinant bound off its shell. On the shell of length \(<.0142\) the R588 additional \(J_0|F_0|\) costs \(0.00494|\xi|\), and \(J_0|C|>.098\). This gives \(\|F_0/C\|_2<1.396587\,10^{-8}\). Use \(\|\delta M\|_\infty<.0001\) for its product. Finally \(\|r\|_2<1.109950\,10^{-7}\). The frozen exterior column satisfies \(|b|<66\) and \(|\kappa|<8.136326\,10^{-12}\). Multiplication by \(J_{\max}\) gives the claimed bound over the entire support.
