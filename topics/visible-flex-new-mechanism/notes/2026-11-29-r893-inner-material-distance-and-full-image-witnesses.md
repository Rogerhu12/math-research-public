# The inner material distance bounds the width of an inserted cone and locates a whole-image witness

## A necessary metric test independent of the stationary shoulder

Let \(s\) be the R877 meridional material arclength starting at the hard Enneper boundary. On the complete active annulus its metric is \(ds^2+D(s)^2d\phi^2\). Each line of fixed \(\phi\) from the hard boundary to the left cone cut has intrinsic length \(s_*=43/100\). The positive material clock only changes the computational parameter on this line. Let \(E_\beta\) be the rigidly oriented hard Enneper disk at phase \(\beta\), and let \(\eta\) bound the operator norm of \(g^{-1/2}(DF^\top DF-g)g^{-1/2}\) on the complete inner annulus at that phase. In particular every such line has physical length at most \(s_*\sqrt{1+\eta}\).

The original hard disk has \(\rho^2+4z^2/3\le(57/64)^2\). Thus its diameter is at most \(57/32\). For any two points \(P,Q\) on the inserted left cut, follow their respective fixed-angle material lines to their own hard endpoints. The three spatial chords, including the one between those hard endpoints, give
$$
 |P-Q|\le (43/50)\sqrt{1+\eta}+57/32 .
$$
The hard endpoints need not have opposite angular labels. This argument allows any placement of the inserted cone and any angular registration that uses the stated material lengths.

For either analytic R884 port at complete insertion \(b=1\), the actual pair of opposite left-cut markers gives a distance greater than \(2.9674=14837/5000\) in every phase. At the circular phase the distance is \(2D(43/100)>3.48290\). These two estimates use the unchanged R877 source intervals for \(D_+\), \(I_R\) and \(B\), and the explicit marked pair in the published R884 full-insertion note. Consequently
$$
 \eta>\frac{266940729}{295840000}>.9023
 \quad\hbox{in every phase},\qquad
 \eta>\frac{862405089}{295840000}>2.9151
 \quad\hbox{at the circular phase}.
$$
Both are lower bounds for the continuous metric error. They apply on the left shoulder and the rest of the inner material up to this cut, regardless of the stationary shoulder, the discretization chosen to search for an interpolant, or the positions of the other control columns. More precisely, the proof requires the diameter bound on the actual marked cut of that field. For a finite approximation use its own attained chord (or subtract the sum of the two verified spatial errors from the analytic chord). The R893 stationary metric leaves the hard disk, \(s_*\) and this cut unchanged. A partial insertion has its own actual point pair. This estimate assigns no width or error to an arbitrary partially inserted field.

## Displacement of the hard disk relative to the entire opposite image

The standard R851 Enneper coordinates on \(0\le r\le T=3/4\) are
$$
 X+iY=r e^{i\theta}-(r^3/3)e^{-3i\theta},\qquad z=r^2\cos(2\theta).
$$
Write \(Q\) for a horizontal quarter-turn about the marked center. To any point \(p=E(r,\theta)\) associate the actual point \(q=Q E(r/3,\theta-\pi/2)\) on the opposite disk. Its horizontal coordinates equal those of \(E(r/3,\theta)\), and its vertical coordinate is \(-z/9\). Put \(A=2r/3\), \(B=26r^3/81\). Then
$$
 |p-q|^2=A^2+B^2-2AB\cos(4\theta)
          +(100/81)r^4\,\frac{1+\cos(4\theta)}2 .
$$
The expression is affine in \(\cos(4\theta)\). At the two extremes the distances are \(A+B\) and \(\sqrt{(A-B)^2+(100/81)r^4}\). Each increases with \(r\) on the whole disk, since \(A-B\ge0\) and \((A-B)'=2/3-26r^2/27>0\). At \(r=T\) the first is \(61/96\) and the second is \(\sqrt{(35/96)^2+(5/8)^2}=5\sqrt{193}/96<.724\). Replacing \(Q\) by \(Q^{-1}\) gives the reverse direction with the same bound. The correspondence need not be onto: for each source point it exhibits an attainable point of the opposite entire image.

Consequently when \(D>(25\sqrt{193})/144\), the threshold \(.3D\) cannot be attested by any hard-disk point in either of these endpoint images. Every stationary point is common to both. The opposite-image distance for a point on the active annulus at arclength \(s\) obeys the more detailed bound
$$
 d(F_\beta(s,\phi),F_{\rm opp}(M))
 \le\min\{s\sqrt{1+\eta}+5\sqrt{193}/96,\,(\ell-s)\sqrt{1+\eta}\},
$$
using its own inner endpoint or its stationary outer endpoint. Here \(\eta\) must bound the actual radial metric stretch on both paths, and \(\ell\) is the full meridional length of the R877 material. Thus a sufficiently large endpoint witness has to come from the intervening active band. This reasoning does not bound the distance of every point of that band, does not exclude a larger distance at an intermediate phase, and does not give a positive lower bound after Euclidean alignment. A finite triangle mesh requires its own attained source points, opposite triangles and projection errors. The full numerical search keeps the previous hard-point readout as a diagnostic.

Source records are the R851 Cartesian Enneper formula, R877's complete original material, the R884 marked left-cut diameter calculation and the R893 stationary replacement. The underlying distance is the Hausdorff distance of entire images with the specified hold.
