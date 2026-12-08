# The seven acoustic jets of the actual unresolved meridian on the whole negative band

Use the same full-Cauchy R596 rotation root, with \(y=z-t(\xi_*)\) and \(y_0=z-h_0-\xi_*h_1\). The [actual signed posterior](2026-12-08-e68bc6c3-R596-raw-signed-meridian-radii.md) gives
\[
 \|y\|_{\mathrm{joint}}<1.267373\,10^{-12},\qquad
 \|y_0\|_{\mathrm{joint}}<1.268105\,10^{-12}.
\]
These are at the selected root, not at arbitrary controls. The [independent actual strong tube](2026-12-08-e68bc6c3-R596-unresolved-meridian-weak-taylor.md) gives \(|H_{ss}y_0|<.000030\) over the entire material annulus, including the negative band. This extra hypothesis is essential; no pointwise radial derivative is deduced from \(H^1\) alone.

On the negative band \(1/w<1.112,\ w<1.726\), and use the conservative \(|u|<4.42\). Its length exceeds 1.55. Put \(q_0=y_{0,\tau}/w\). At every real angle, finite cosine evaluation and the complete meridional energy give
\[
 \|q_0(\cdot,\theta)\|_{L^2_\tau}
 \le1.112\sqrt{93}(1.268105\,10^{-12}),\qquad
 |q_0'|\le1.726(.000030).
\]
For each material time, at least one direction contains an interval of length \(\ell=2^{-15}\). Averaging in that direction yields
\[
 |q_0(\tau)|\le
 \frac{1.112\sqrt{93}(1.268105\,10^{-12})}{\sqrt\ell}
 +\frac{1.726(.000030)\ell}{2}.
\]
Both bounds on \(w\) hold throughout the whole averaging interval, so no additional local-bin comparison factor is needed. Subtract the three known center corrections using their already paid radial derivative \(1.901\,10^{-12}/w\). Thus
\[
 \|y_\tau/w\|_{\mathrm{real}}<3.253865\,10^{-9}.
\]
Physical degree 138 then gives \(\|y_\tau/w\|_\sigma\le e^{138\sigma}(3.253865\,10^{-9})\). Apply the real Bernstein derivative estimate first, then the same complex growth, when bounding the mixed derivative.

For the value and angular derivatives use the complete one-dimensional \(H^1\) trace kernel on the negative interval. The \(j\)-th mode has radial energy \(\int(|f'|^2+(1+9j^2)|f|^2)\), hence endpoint evaluation squared at most
\[
 K_j\le
 \frac{\coth(1.55\sqrt{1+9j^2})}{\sqrt{1+9j^2}}.
\]
Interior evaluation is no larger. Use \(K_0<1.095\), and \(K_j<1.0002/\sqrt{1+9j^2}\) for \(j\ge1\). Cosines have the original normalized mass \(1/2\). Therefore
\[
 C_d^2(\sigma)=
 {\bf1}_{d=0}(1.095)+
 2.0004\sum_{j=1}^{46}
 \frac{(3j)^{2d}\cosh^2(3j\sigma)}{\sqrt{1+9j^2}},
 \quad d=0,1,2,
\]
bounds the respective evaluation norms. This uses the actual finite material angle, with no projection of radial tests.

| physical \(\theta\) strip | \(|y|\) | \(|y_\theta|\) | \(|y_{\theta\theta}|\) | \(|y_\tau/w|\) |
|---|---:|---:|---:|---:|
| .0009 | \(2.535929\,10^{-12}\) | \(1.024705\,10^{-10}\) | \(1.012133\,10^{-8}\) | \(3.684164\,10^{-9}\) |
| .0035 | \(2.560326\,10^{-12}\) | \(1.082912\,10^{-10}\) | \(1.088400\,10^{-8}\) | \(5.274287\,10^{-9}\) |

In the seven-slot order
\[
 y,\quad y_\tau/w,\quad y_\theta/w,\quad
 (y_{\tau\theta}-uy_\theta)/w^2,\quad
 (y_{\theta\theta}+uy_\tau)/w^2,\quad
 y_\tau/w^2,\quad y_\theta/w^2
\]
take absolute bounds with the sums of the indicated terms. The complete maxima are below **\(5.659171\,10^{-7}\)** and **\(8.099629\,10^{-7}\)** on the two strips. Adding the separately proved narrow-trial seven-slot bound \(1.416462\,10^{-7}\) on .005 still gives less than \(10^{-6}\) throughout the second strip. This last triangle estimate is for the scalar increments; actual metric pullback and later source corrections remain additional inputs.

[Q160 source](2026-12-08-e68bc6c3-R606-low-meridian-seven-jets.mjs) · [complete short prices](2026-12-08-e68bc6c3-R606-low-meridian-seven-jets-receipt.json). The computation only applies exact trace inequalities to registered norms and strong bounds. It neither reobserves the old field nor recomputes its inverse. The Gauss equation still retains \(H_{ss}\); the seven-slot acoustic bound does not replace that eighth requirement.
