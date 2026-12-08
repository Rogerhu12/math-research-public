# The physical Bour spine has curvature radius greater than 0.53555 throughout its closed pitch interval

For the [fixed balanced Bour family](R940-the-balanced-physical-bour-return-exceeds-both-displacement-thresholds-and-passes-the-seven-phase-focal-and-ball-checks.md), let \(f=F+b\sin 2u+j\sin 4u,\ d=f'\), \(w=-\sin u-3k\sin 3u\), \(m^2=d^2+w^2\), and
\[
 S=\frac{d^2f^2}{m^2(f^2-v^2)},\qquad S_*=\max_{-\pi/2\le u\le\pi/2} S.
\]
The 36 previous parameter slabs establish a unique strictly maximal point \(u_*\) on this half-period, and its whole continuous branch is kept. On a central neighborhood containing the extrema, \(f,d>0\) and
\[
  \partial_{v^2}\,\partial_u\log S=-\frac{2fd}{(f^2-v^2)^2}<0 .
\]
Thus the registered peak moves left as \(v^2\) increases, while its value increases by pointwise monotonicity. Bracketing the two endpoint roots encloses the peak and its value for an entire pitch slab.

The real trigonometric polynomial
\[
 P=S_*(d^2+w^2)(f^2-v^2)-d^2f^2
\]
has degree at most eight in \(e^{2iu}\). It has a double zero at each translated extremum, with positive second derivative there. Consequently \(P=\sin^2(u-u_*)\,Q\) for a real trigonometric polynomial of degree at most seven in \(e^{2iu}\). The strict maximum and its second derivative give \(Q>0\) throughout the circle. In the centered variable \(z=e^{2i(u-u_*)}\), write the coefficients as \(a_j\) and \(q_j\). Using \(4\sin^2(u-u_*)=2-z-z^{-1}\) gives
\[
  q_j=-4\sum_{k=j+1}^8(k-j)a_k,\quad 0\le j\le7,\qquad q_{-j}=\overline{q_j}.
\]
Both the zero imaginary part of \(q_0\) and the constant coefficient \(4a_0=2q_0-q_1-q_{-1}\) are checked independently in the interval computation. The signed root, including at zero pitch and both formerly singular angles, is exactly
\[
 \eta=\sin(u-u_*)\sqrt{\frac{Q}{S_*(f^2-v^2)m^2}} .
\]

Put \(\omega=\sqrt{S_*}\), \(r=\sqrt{f^2-v^2}/\omega\), \(\theta' = v m\eta/(rf)+\omega g'\). The horizontal components of the centerline in the rotating frame are \(A=r-R\eta\), \(B=Rvd/(\omega^2rm)\). Its vertical derivative is \(Z'=-\omega rm\eta/f+vg'+R[-d/(\omega m)]'\). Its true first two derivatives in that frame are
\[
 \Gamma'=(A'-\theta' B,B'+\theta' A,Z'),\quad
 \Gamma''=(A''-2\theta' B'-\theta''B-\theta'^2 A,\ B''+2\theta' A'+\theta''A-\theta'^2 B,\ Z'').
\]
The directed check proves on every rectangle
\[
 |\Gamma'|>0,\qquad |\Gamma'|^6-(53555/100000)^2|\Gamma'\times\Gamma''|^2>0.
\]
The compact period is fully covered for every \(v\) from the exact stored binary number −.47650268772995147 to +.30521427782927824. The enclosure uses IEEE binary64 arithmetic inflated outward, a rigorously bracketed \(\pi\), explicit Taylor remainders for sine and cosine, and square roots on positive intervals. Multiplication contraction and algebraically unsafe fast-math were disabled.

The first run used the integral divided difference at the double root and direct square-root enclosures elsewhere. It tested 30,720,000 rectangles, certified 15,243,399 leaves, and retained 150,382 rectangles. The distribution was strongly biased by depth-first subdivision. The second run read precisely those 150,382 saved rectangles, used the positive Laurent quotient, and tested 3,537,494 additional rectangles. Every one of its eight groups returned zero open rectangles and zero negative certificates. Two preparation runs did no new rectangle tests. One stopped at a C++ member lookup during compilation; the other could not see the text lists in the prefiltered restore directory. The successful follow-up read the exact verified original archive.

The first calculation is run 48014061026, job 147298707551, artifact 16146554440, 731681 bytes, SHA256 503c0d0c3b6a33fc20e75ce68ae7275e64b263ad034b70fcd30c3232ae4bf739. The Laurent quotient and original directed arithmetic were pinned independently. The continuation is commit 55c1d8802d170fa4fc8f61c68ad5d4fe480261dc, run 48015715136, job 147304137942, artifact 16145914711, 3187 bytes, SHA256 64bdd50c75a91cd1e0a05b39d25dec90ad030069baa0a280abc4d00a250be532. The physical spine's global two-foot condition and the corrected surface's complete tube require separate checks.
