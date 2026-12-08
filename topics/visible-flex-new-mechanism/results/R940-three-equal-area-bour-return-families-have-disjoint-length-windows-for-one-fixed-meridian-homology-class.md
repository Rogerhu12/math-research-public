# The changing meridian length excludes three complete equal-area Bour returns

The thirteen shapes of the [physical area continuation](R940-a-physical-radius-and-soft-wall-deformation-equalizes-the-complete-bour-torus-area-at-thirteen-pitches-with-a-measured-focal-deficit.md) contain the two physical states in the table. The seven initial-diameter changes stop before the first listed state, and the longer positive-pitch branch contains both without modification. We use only the stated ranges for their independent scalar wall controls, so the conclusion applies to their saved binary values and to every choice within those ranges.

| Screw pitch | Physical radius \(R\) | Wide wall control \(b\) |
| --- | ---: | ---: |
| \(+.18795673299539378\) | .2728941618330342 | \(0\le b\le .00070\) |
| \(-.47650268772995147\) | .2683941618330342 | \(-.00055\le b\le0\) |

At each state \(A=R+h+b\phi(w)\), where \(h\) is its own two-moment balanced hard graph with \(a=.00008\), and \(\phi=((\cos(.30)-\cos w)_+/(1+\cos(.30)))^3\). In particular \(0\le\phi\le1,\ |\phi'|<1.55\). The two states have the same registered meridian homology. Their material chart is isotopic to the identity in the physical circle coordinates. More generally a continuous relabeling starting at the identity preserves this homology class.

For a periodic normal-plane frame on the spine, let \(s\) be spine arclength, \(\tau(s)\) its normal-frame rotation rate, and \(\omega=dw+\tau(s)\,ds\). This is a closed form and integrates to \(2\pi\) on the registered meridian class. The integral of \(\tau\,ds\) is zero on that class, without any restriction on its integral on a longitude. In the coframe \(ds,\omega\) the true first form of a variable-radius graph is
\[
 G=\begin{pmatrix}E^2+z^2&zA_w\\zA_w&A^2+A_w^2\end{pmatrix},
 \qquad E=1-Ak_w,\quad z=A_s-\tau A_w .
\]
In particular \(G(V,V)\ge A^2\omega(V)^2\) for every tangent vector: the two remaining squares are \(E^2 ds(V)^2\) and \((z\,ds(V)+A_w\,\omega(V))^2\). Thus every representative has length at least \(2\pi\min A\). An actual circle with fixed \(s\) gives an upper bound \(\int\sqrt{A^2+A_w^2}\,dw\). This is the same meridian calibration principle as for a marked circular tube, applied to the full variable graph. No harmonic approximation or comparison of sample point clouds is involved.

Here are bounds on the complete two-moment graph at both states. The earlier [directed complete hard shape calculation](R940-the-hard-bour-shape-operator-and-both-balanced-shoulders-pass-through-the-full-pitch-interval-and-a-fixed-positive-collar-gives-a-thick-closed-torus.md) gives \(\|S_H\|<1/.267015<3.746\). This hard bound is independent of the chosen return radius. At the contact \(c=h_{H,ww}(0)=R+R^2\mathrm{II}_H(B,B)\), so \(|c|<.554\) since here \(R<.273\).

For clarity consider the intersection of the hard surface with the plane perpendicular to the spine tangent at its contact. The hard normal lies in this plane at the contact, and the section's unit tangent is \(B\). For section arclength \(|\ell|\le .0002\) the normal differs from its initial value by at most \(3.746|\ell|\). The section is transverse there and its plane curvature is bounded by \(3.746/\sqrt{1-(3.746\cdot.0002)^2}<3.747\). Continuation up to this arclength follows since the complete hard screw surface has no boundary and the plane intersection stays transverse. In this plane write the section relative to its polar center \(\Gamma\). Its radius differs from \(R\) by at most \(.0002\), and its tangent differs from \(B\) by at most \(3.747|\ell|\). Hence its signed angular speed in the forward direction is at least \((R-.0002-R\,3.747\cdot.0002)/(R+.0002)^2>3.63\). The two signs of \(|w|\le2a\) are covered. With \(\nu_H\) the outward hard normal, \(|\nu_H\cdot e_w|\le 3.746\cdot.0002+2a<.000911\) and \(\nu_H\cdot e> .999998\). Differentiating the graph section in \(w\) gives \(|h_{H,w}|\le(R+.0002)|\nu_H\cdot e_w|/(\nu_H\cdot e)<.000250\), so \(|h_H|\le .000250(2a)=4\,10^{-8}\) in this inner band.

The core cutoff \(\chi((|w|-a)/a)\) has dimensionless derivative bounded by 8. Indeed for \(0<t\le1/2\) the logistic derivative is at most \((t^{-2}+4)e^{2-1/t}\le8\), and the other half follows by reflection. The primitives satisfy \(|J'|\le2a,\ |J|\le 2a^2\) on \(|w|\le2a\). Differentiating \(h=\chi(h_H-cw^2/2)+cJ\) now gives \(|h_w|<.0053\) there. On the remainder the balanced loads have total absolute integral, including the core, below ten times \(3a/2\). To see this, let \(b_1=1/\sqrt2-.055/2,\ b_2=1-.055-b_1,\ a_1=(b_1+.055)/2,\ a_2=(b_1+1)/2\), and \(m=3a/2\). The first signed outer mass has magnitude \((J(2a)/(.62-2a)+a_2m)/(a_2-a_1)<1.8m\), the second mass equals minus \(m\) minus the first. The two component bump functions are nonnegative. Thus \(|J'|<.0012,\ |J|<.62(.0012)\). Outside the central band \(h=cJ\) and beyond the outer shoulder \(h=0\). Taken together these give \(|h|<.00043\) everywhere. At the terminal state \(|A_w|<.0064\) on the whole circle, including the central splice.

The positive-pitch surface therefore has meridian infimum divided by \(2\pi\) exceeding \(.27289416-.00043>.27246\). For the terminal surface \(A>.26839416-.00055-.00043>.2674\), and its actual fixed-longitude circle has normalized length at most
\[
 .2684+.00043+\frac{.0064^2}{2(.2674)}<.26891 .
\]
If both induced metrics were within relative spectral error \(\varepsilon\) of one fixed metric, their lengths in every marked homology class would differ by a factor at most \(\sqrt{(1+\varepsilon)/(1-\varepsilon)}\). The bounds give
\[
 \varepsilon\ \ge\
 \frac{.27246^2-.26891^2}{.27246^2+.26891^2}>.0131 .
\]
The obstruction is independent of any diameter estimate and of the angular material clock. It excludes these fixed equal-area shapes, including their unchanged occurrence in the initial-diameter modification and in the positive-pitch extension. Changing the physical shapes at the two listed states or changing the common hard data defines a different problem.

The positive-pitch extension separately screened ten new pitches .319 through .472, genuine physical radii and four wide angular profiles. Among the re-evaluated candidates the chosen starting pitch was .319 with initial diameter 2.680631568. On the ensuing fifteen complete shapes the maximal focal product at its own initial diameter divided by ten was 1.010279014; the signed ball gap reached \(-.0006346031\). The endpoint marker lower estimate was .33153235 of that initial diameter, the endpoint diameter half-difference .19016594, and the full registered pairwise spectral log peak 2.26344719. All these comparisons use the full continued return, including the joining interval. Source d29b4523438844176a7d989e458432333594b886, blob 81ff04e78892f250ab1ee798219facdf199699c4. Run 48021363874, job 147322980327, artifact 16148759479, 5,710,559 bytes, SHA256 f85bab674ae7ed759d891d21eb922139110089cf9696d2832889450c287d0d34.
