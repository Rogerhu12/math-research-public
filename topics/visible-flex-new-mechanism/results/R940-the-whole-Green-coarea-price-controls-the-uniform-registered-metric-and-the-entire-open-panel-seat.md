# The complete Green price controls uniform metric distortion and an exactly registered open seat

Use the true pole-normalized conformal disk coordinate \(z=e^{-u+i\theta}\) from the [hemispherical Green criterion](R940-a-single-hemisphere-Green-function-prices-the-entire-circle-action-and-yields-a-physical-negative-stress-direction.md), with orientation chosen consistently. Write \(g=h(z)^2|dz|^2\) and let \(\bar h(r)\) be the angular mean of \(h\). The arclength density of level \(u=t\) in angular coordinates is \(e^{-t}h(e^{-t+i\theta})\). Since \(r\,dr=-r^2dt\), its coarea defect has the exact identity
\[
 J=2\pi\int_{\mathbb D}|h(z)-\bar h(|z|)|^2\,d^2z.
\]
This is the variance of the square root of the area density, including all frequencies, on the actual conformal chart. A finite level quadrature must be enclosed before it supplies an upper bound for the true left side.

Suppose \(h\ge m>0\) and \([h]_{C^\alpha(\overline{\mathbb D})}\le M\), \(0<\alpha\le1\). The rotational average has the same seminorm bound. Put \(\delta=\|h-\bar h\|_\infty\). If \(M=0\) then \(\delta=0\); otherwise let \(r=\min(1,(\delta/(4M))^{1/\alpha})\). At a maximum of the absolute discrepancy the half-height of \(\delta\) persists on a disk intersection of area at least \(\pi r^2/4\) (use the disk of radius \(r/2\) centered at \((1-r/2)z\)). Thus
\[
 J\ge\pi^2\delta^2r^2/8,\qquad
 \delta\le\max\!\left\{\frac{\sqrt{8J}}\pi,\
 (4M)^{1/(1+\alpha)}(8J/\pi^2)^{\alpha/(2+2\alpha)}\right\}.
\]
On the true chart \(h/\bar h\in[1-\delta/m,1+\delta/m]\). The boundary mean has the **known exact value** \(\bar h(1)=P/(2\pi)=1/\sigma\), since the physical equator has length \(P\).

## Preserve the specified physical seat

Assume the actual half-surface contains the full flat material cylinder \(s\bmod P,\ 0\le y\le h_0\), and the seat to preserve lies at \(0\le y\le h_s<h_0\). This open-strip margin is essential. Choose the phase of \(z\) so that its boundary argument satisfies \(\phi(0)=0\). Then \(h(e^{i\phi(s)})\phi'(s)=1\), hence
\[
 \|\phi'-\sigma\|_\infty\le \sigma\delta/m,\qquad
 \|\phi-\sigma s\|_\infty\le 2\pi\delta/m.
\]
Both \(Z(w)=z(s,y)\) and \(Z_0(w)=e^{i\sigma w}\), \(w=s+iy\), are periodic holomorphic functions on the flat strip. On the bottom their difference is bounded by \(b=\min(2,2\pi\delta/m)\), and on the top by 2. The maximum principle with the linear harmonic weight in \(y\) gives
\[
 |Z-Z_0|(s,y)\le b^{1-y/h_0}2^{y/h_0}.
\]
Take \(h_s<h_1<h_2<h_3<h_0\). On the strip of height \(h_3\) write \(E=b^{1-h_3/h_0}2^{h_3/h_0}\). When \(E< e^{-\sigma h_3}/2\), \(|Z|\ge e^{-\sigma h_3}/2\). Schwarz reflection \(Z(s-iy)=1/\overline{Z(s+iy)}\) extends across \(|Z|=1\); on the reflected strip the difference is at most \(2e^{2\sigma h_3}E\). Interior Cauchy estimates therefore bound the first two derivatives by \(C E\) on \(|y|\le h_2\), with a constant depending only on \(h_0,h_i,\sigma\).

Take a smooth cutoff \(\chi(y)\) zero on a neighborhood of \(0\le y\le h_s\), one for \(y\ge h_1\). On that strip replace \(Z\) by \(V=(1-\chi)Z_0+\chi Z\), and leave \(V=Z\) elsewhere. The entire genuine seat has exactly its original arclength and vertical clock coordinates. The repair differs from \(Z\) in \(C^1\) by \(O(E)\); the Jacobian is positive there when \(E\) is small, since \(|Z_0'|\ge\sigma e^{-\sigma h_2}\). Elsewhere \(V=Z\) is a conformal diffeomorphism. The disk interior maps to the disk interior by convexity, and its boundary map has degree one. Properness and local invertibility give a global disk diffeomorphism. Reflect the lower half with the conjugate angular convention.

On the flat strip \(\,h(Z)=1/|Z'|\) and \(\,1/|Z_0'|=1/(\sigma |Z_0|)\). Hence, uniformly along the strip through height \(h_2\),
\[
 |\bar h(|Z_0|)-1/(\sigma |Z_0|)|\le \delta+M E^\alpha+C E .
\]
Make a radial cutoff between \(\bar h\) and the flat-cylinder density \(1/(\sigma r)\) on radii between \(e^{-\sigma h_2}\) and \(e^{-\sigma h_1}\), taking the latter all the way to the equator. The compare-and-cut formulas give uniform relative error \(O(\delta/m+E+M E^\alpha/m)\) for the full metric under \(V\), with constants allowed to depend on the fixed collar, lower density and coordinate bounds. The exact replacement density and exact seat agree across the doubled equator. At the pole the rotation average inherits the regular radial chart; for a smooth individual \(h\), it is a smooth function of \(r^2\) near the pole. Only uniform Hölder control is used in the inequality.

For a sequence with fixed collar, uniform positive lower and uniform upper/Hölder bounds, \(J\to0\) now supplies a uniformly convergent subsequence of radial densities and full registered metric errors tending to zero for one limiting density. A smooth, exact \(C^2\) carrier for that limiting metric still requires compactness upgrading the physical immersions, or a separate existence and regularity argument. Neither the admissible tube nor the finite-level records alone provides the assumed Hölder bounds, \(J\to0\), or that physical regularity. The rate can be very weak when the required hard seat nearly reaches the end of the known flat collar.
