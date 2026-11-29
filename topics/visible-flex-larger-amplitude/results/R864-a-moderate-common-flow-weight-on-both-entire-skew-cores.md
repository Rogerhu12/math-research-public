# R864. One moderate weight pays the signed normal flow on both entire skew cores

Keep the exact R857 flow, including its original central curve \(C(\tau)=O+1.5u(\tau)\), and its actual physical offset radius \(a=.1422\). On every phase of **both complete original R834 cores with vertical separation .47**, the single constant weight
\[
                         \Lambda=16
\]
gives \(n\cdot X(F+d n)>0\) for every signed \(d\in[-a,a]\). Thus the two continuous core tests also hold for every larger constant weight. This applies to the same cores of R854, R855 and R858. The numerical motivation is that the first Run85 original coarse field admitted a finite upper weight below 17 on one lip. The proof below is uniform in material coordinate, longitude, phase and signed normal offset; it uses no measured lip or core inequality.

## The angular cancellation

Write \(h(\tau)=\tan\beta(\tau)\), \(p=\cos\beta,\ z=\sin\beta,\ m=|\beta'|\) at the source longitude, and \(w=(1+h^2+(h')^2)^{-1/2}=p^2/\sqrt{p^2+m^2}\). The actual ruled direction is \(u=p e_R+z e_z\). In the horizontal frame of the original longitude the ideal upward cone normal is
\[
              N=w(-h e_R-h'e_\phi+e_z).
\]
On the upper/lower core the true normal differs from \(\sigma N\), \(\sigma=+1,-1\) respectively, by at most \(\epsilon=1.22\,10^{-7}\), from the R834 formula with \(s\lambda>.825\) and \(d_{\rm skew}=10^{-7}\). The actual position differs from the ideal one \(O+s u+\sigma(.235)e_z\) by at most \(\pi m_P\), \(m_P<1.01\,10^{-6}\). Both perturbations, including the normal change in \(F+d n\), together move the ideal offset point by less than \(3.20\,10^{-6}\).

Let \(\tau_d\) be the **actual world longitude** of \(F+d n\). Set \(\Delta=\tau_d-\tau\) on its short branch and
\[
 E(\tau,\Delta)=h(\tau+\Delta)-h(\tau)\cos\Delta-h'(\tau)\sin\Delta .
\]
The first coordinate of the R857 vector field, apart from its coefficient \(x_d\), is \(e_R(\tau_d)+h(\tau_d)e_z\). Its pairing with \(N\) is exactly \(wE\). The two subtractions cancel both the value and derivative at zero. For either sign of \(\Delta\), the variation-of-constants formula for the scalar operator \(\partial_\tau^2+1\) gives
\[
          |E|\le \sup|h''+h|\,(1-\cos|\Delta|)
                \le \tfrac12\sup|h''+h|\,|\Delta|^2
                  \quad (|\Delta|<\pi).
\]
This cancellation acts on the actual offset longitude even when the longitude crosses a packet edge.

Here \(\sup|h''+h|<5.4\). To check this directly,
\[
 h''+h=\sec^2\beta\,[\beta''+2\tan\beta\,(\beta')^2]+\tan\beta .
\]
Use the original R854 bounds \(.10\le\beta\le.60,\ |\beta'|<1.01,\ |\beta''|<4.07\). For \(.20<\beta\le.60\) the actual broad bump is in the pure interior cosine branch, so \(\beta''=(\pi/.78)^2(a_0-\beta)\), \( .350\le a_0<.351\). For its positive part, on \(\beta\le.20\) the displayed expression is below \(4.07/.98^2+2(.203)(1.01)^2/.98^2+.203<4.88\). On \(.20<\beta\le.351\), substitute \(\beta''\le16.24(.351-.20)\) and \(\sec^2\beta<1.136,\ \tan\beta<.367\), giving less than 4.02. Above .351, discard the nonpositive \(\beta''\) to get less than 2.75. For its negative part, at \(\beta\le.40\) one has \(4.07/\cos^2(.40)<4.81\); on \((.40,.55]\) the cosine formula gives \(|\beta''|\le16.24(.55-.350)\) and \(\sec^2\beta<1.38\), giving less than 4.49. On \((.55,.60]\) use \(4.07(1.469)-.613<5.37\). This covers the small fixed markers, both convolution wings and both broad packets over their whole motion.

## Bounds at the true offset point

First take the ideal point with normal \(\sigma N\). Its in-plane displacement has radial component of magnitude at most \(a z p/\sqrt{p^2+m^2}\le a z\), and angular component of magnitude at most \(a m/\sqrt{p^2+m^2}\). Its short longitude difference \(\Delta_0\) therefore satisfies
\[
 |\Delta_0|\le|\tan\Delta_0|
       \le \frac{a m}{p(\sqrt{p^2+m^2}-a z)}
\]
using \(1\le s\le2\). The denominator is positive. At fixed \(p,z\) the last expression increases with \(m\) on the present domain: the numerator of the derivative of \(m/(\sqrt{p^2+m^2}-az)\) has the sign of \(p^2-az\sqrt{p^2+m^2}>0\). The ideal offset horizontal radius is above \(.825-a\). A planar perturbation of norm less than \(3.20\,10^{-6}\) therefore increases the angle bound by less than \( .000005\), using the tangent-ray bound \(\arcsin(3.20\,10^{-6}/(.825-a))\).

If \(R_d\) is the actual offset radius, the identity \(\sqrt{u^2+v^2}-u=v^2/(\sqrt{u^2+v^2}+u)\) gives
\[
 |R_d-s p|\le az+\frac{a^2}{2(.825-a\sin .60)}+3.20\,10^{-6}
              <az+.0137+3.20\,10^{-6}.
\]
With the actual \(x_d=R_d-1.5\cos\beta(\tau_d)\), the derivative bound on \(p\) yields
\[
 |x_d|\le .5p+az+.0137+3.20\,10^{-6}+1.5(.565)(1.01)|\Delta|.
\]
The bounds apply to either normal sign and either sign of \(d\).

The following outward bounds include the indicated real-source perturbation. The entries in the last column use \(2.7|x_d|\,|\Delta|^2\). The scale in this table is the original \(S=1\).

| Source latitude | Lower \(p\) | Upper \(z\) | Upper \(m\) | Upper \(|\Delta|\) | Upper \(|x_d|\) | Upper \(|x_d E|\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \([.10,.40]\) | .921 | .390 | 1.010 | .120 | .673 | .0262 |
| \([.40,.45]\) | .900 | .435 | .994 | .124 | .644 | .0268 |
| \([.45,.50]\) | .8775 | .480 | .935 | .126 | .642 | .0276 |
| \([.50,.55]\) | .8525 | .523 | .816 | .125 | .636 | .0269 |
| \([.55,.60]\) | .825 | .565 | .620 | .114 | .620 | .0218 |

For the last four derivative entries use the R854 exact interior expression \(m=(\pi/.78)\sqrt{B^2-(\beta-a_0)^2}\), \(B<.251\), at the lower endpoint for \(\beta-a_0\) with \(a_0<.351\). To obtain the longitude column insert the indicated lower \(p\), upper \(z\), and upper \(m\) in the bound for \(\Delta_0\), then add .000005. The upper \(p\) in the radius inequality is \(\cos(\beta_{\min})\), or 1 on the first row. For example on the third row the angle is below
\(.1422(.935)/[.8775(\sqrt{.8775^2+.935^2}-.1422(.480))]+.000005<.126\),
and the radial bound is below
\(.5\cos(.45)+.1422(.480)+.013704+.856(.126)<.642\).
All entries concern the source ranges of the actual cores, without assuming that the ending longitude stays in the same row.

## Signed projection on both full cores

The global R854 graph Lipschitz bound \(1.30\) implies \(\sigma y_d\ge .235-\sqrt{2.69}(.1422+\pi m_P)>.00175\) at the actual signed offset. The true vertical normal has \(\sigma n_z\ge w-\epsilon\), with \(w>1/\sqrt{2.69}>.60\). The radial factor paired with \(n\) has absolute value no larger than \(w|E|+1.22\epsilon\) since \(|e_R+h e_z|=\sec\beta<1.22\). The table therefore gives
\[
 \begin{aligned}
 n\cdot X(F+d n)
 &\ge 16(.00175)(w-\epsilon)-w(.0276)-(.673)(1.22)\epsilon\\
 &\ge .0004\,w-\bigl(.028+.673(1.22)\bigr)\epsilon
 >.000239 .
 \end{aligned}
\]
The true normal signs on the lower sheet enter in both \(\sigma y_d\) and \(\sigma n_z\); their product is positive. Increasing the weight can only increase this quantity on the cores.

The angular direction \(h(\tau_d)\), the central curve, the signed offsets and the underlying quotient map have the precise R857 definitions. Its whole-tube implication applies if the two lips of the *same* surface also obey the continuous principal-curvature and signed-flow bounds for this weight. For Run85 stage 0 only, the observed four-chart strict weight range contained 16 at 11 phases (run 46222072957, source 6675ce2ce5d5a89a07e18be6bcc838ee42d65380, original stage SHA-256 bc31e63f15c3206003ea3211fba9cafb6cf568ec3e806bff2722c6d59abe3539). That finite observation supplies neither a continuous lip bound nor an isometric closed family.

## A single smooth world field that is straight away from a thin middle region

The same estimates permit a positive spatial weight which agrees exactly with \(\Lambda=1\) on \(|y|\ge .028001\). Put \(k=.028\) and \(W_0(y)=\min(16,\max(1,k/|y|))\), with \(W_0(0)=16\). Convolve this even function with any nonnegative, unit-mass, even \(C^\infty\) kernel supported on \([-10^{-6},10^{-6}]\), and use the resulting \(\Lambda(y)\) in the **one true world** coordinate \(y=Z-Rh(\tau)\) of R857. The weight stays in \([1,16]\). The global Lipschitz constant of \(W_0\) is bounded by \(16^2/k\). For core points with \(.00175<|y|\le.028001\) we have \(W_0(y)|y|\ge k\) and hence
\[
 \Lambda(y)|y|\ge .028-.028001(16^2/.028)\,10^{-6}>.027743 .
\]
For larger \(|y|\) we have \(\Lambda=1\) and \(\Lambda |y|\ge.028001\). Substituting .027743 for .028 in the previous true-normal inequality leaves a positive margin even after the actual skew correction:
\( (.027743-.0276)w-(.027743+.673\times1.22)\epsilon>.000085\).
Thus this one smooth positive world field also pays the complete two-core tube. Its vertical change from the straight-ray field is bounded by
\(\sup_y |(\Lambda(y)-1)y|<.028257\), since \(|(W_0(y)-1)y|\le k\) and the change is supported on \(|y|\le.028001\). No fitted lip information is needed to define the field, and the two sides automatically take the same value at the same world point. R857 gives the common meridional quotient for this smooth bounded choice. As for the constant weight, only actual continuous lip sign and curvature estimates on a given closed field can turn the remaining implication into a whole-surface reach bound.
