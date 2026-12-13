# The vertical height alone has infinite material angular spectrum on the exact angular Airy sphere

Consider the nonrotational, mirror-symmetric embedding in the [exact angular Airy sphere construction](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md), at sufficiently small fixed nonzero waist amplitude. The height perpendicular to its waist plane has nonzero material angular Fourier coefficients at arbitrarily large frequencies somewhere on the closed sphere. This already concerns a single physical coordinate of one static embedding. The small symmetry-breaking perturbation with a different material metric is a separate construction.

The algebra gives a more general assertion. Let \(du^2+j(u)^2d\theta^2\) be the smooth rotational metric of a closed sphere with regular poles. Suppose an isometric embedding has a height \(H\) invariant under a meridional reflection \(\theta\mapsto-\theta\), after a constant choice of the angular origin. If \(H\) is a finite trigonometric polynomial in \(\theta\), its degree cannot be an integer \(n\ge2\) with \(n>\sup|j'|\). In particular a rotationally embeddable metric has \(|j'|\le1\), so this height can only have modes 0 and 1. If it is also invariant under \(\theta\mapsto\theta+\pi\), it is radial. The proof works at \(C^{1,1}\) embedding regularity, with differentiability at the material poles.

### A first integral for the highest material harmonic

Write \(h(u)\) for the real Fourier coefficient of the highest frequency \(n\). The scalar Darboux equation at frequency \(2n\) gives the [single coefficient equation](R940-an-infinitely-flat-round-port-still-cannot-change-axis-at-any-fixed-material-angular-bandwidth.md)
\[
 (jj'h'-n^2h)h''+n^2(h'-(j'/j)h)^2+
                   Kj^2\bigl((h')^2-n^2h^2/j^2\bigr)=0 .
\]
The poles themselves have \(h=0\), by continuity. In the interior introduce conformal meridian length \(dt=du/j\) oriented from the first pole to the second, and put \(k=j'\), \(q=jh'/h\) wherever \(h\ne0\). The smooth pole conditions give \(t\to-\infty,+\infty\) at the two ends. Using \(k_t=jj''=-Kj^2\), the equation reduces to
\[
  (kq-n^2)q_t+(q^2-n^2)\bigl[k(q-k)-k_t\bigr]=0 .
\]
It implies the exact first integral
\[
                   c=\frac{j^2(q-k)^2}{q^2-n^2}.                         \tag{1}
\]
Indeed its derivative is the preceding left side times \(2j^2(q-k)/(q^2-n^2)^2\). Division by \(kq-n^2\) is unnecessary.

If \(h\) is nonzero, choose an interior maximum of \(|h|\). There \(q=0\) because the coefficient has constant real phase. On the entire connected interval containing this point where \(h\ne0,\ |q|<n\), (1) has a fixed value \(c\le0\). At a finite interior endpoint one cannot have \(q\to\pm n\): the numerator stays away from zero since \(|k|<n\) and \(j>0\). Nor can \(h\to0\) there since \((\log |h|)_t=q\) stays bounded. Thus the interval runs between both poles.

If \(c=-b^2<0\), then throughout this interval either the upper sign or the lower sign must be taken in
\[
 q=\frac{j^2k\ \pm b\sqrt{n^2(j^2+b^2)-j^2k^2}}{j^2+b^2}.
\]
The two roots never coincide. At both poles the chosen root has the same limit \(+n\) or \(-n\). Integrating \(q=(\log|h|)_t\) makes \(|h|\) unbounded at one end. If \(c=0\), then \(q=k\), so \(h\) is a constant multiple of \(j\). Differentiability at a pole forces every mode \(n\ge2\) to be \(o(j)\): the linear part of a differentiable function in polar coordinates has only frequency one. Both alternatives contradict the supposed highest harmonic.

### A radial height and the true waist

At any regular latitude interval with \(|H'|<1\), radial height makes the horizontal projection a planar local isometry of \((1-H'^2)du^2+j^2d\theta^2\). In its radial arclength \(\ell\) the derivative \(dj/d\ell\) is constant by flatness. This constant cannot be zero: Euclidean development of the flat cylinder would translate a nonzero distance around its closed circumference. Otherwise its planar parallels are circles, covered once because \(H\) is constant there and the physical immersion is embedded. In particular those material latitudes are actual plane circles. At any point where \(|H'|=1\), the physical meridian velocity is vertical at every angle. Differentiating this constant-in-angle velocity shows \(j'=0\) there at classical regularity; equivalently use its angular weak derivative and the \(C^1\) metric identity. For the stated Airy application the embedding is \(C^2\).

In the actual angular family the domain metric also admits a rotational embedding. The recovered first and second forms have the even/odd reflection parity and half-period of the [material coordinate equations](R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md). Uniqueness of frame integration realizes these material symmetries in space. On the geodesic waist they are the perpendicular plane mirrors, and they preserve its common vertical meridian velocity. Thus vertical height is even and half-periodic. The genuine waist has strictly negative Gaussian curvature, so \(j''>0\) in a neighborhood and \(j'\ne0\) on the adjacent noncentral latitudes. Radial height there would make each of those latitudes a circle, and by uniform convergence the nondegenerate waist a circle as well. The construction instead gives a nonconstant curvature \(1+(e/\sqrt{8/5})\cos(2\theta)+O(|e|^{3/2})\) on that waist for small fixed \(e\ne0\). This contradiction proves unbounded angular spectrum. The assertion is about nonvanishing, without any quantitative claim about the size of its high coefficients.