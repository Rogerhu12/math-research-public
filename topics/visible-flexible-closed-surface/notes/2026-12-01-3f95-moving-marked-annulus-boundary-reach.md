# Normal tube of radius .43, including both boundary curves of each moving marked collar

On each whole closed annulus with boundary in the [finite marked motion](2026-12-01-3f95-finite-isometric-embedded-marked-collar.md), the reach is at least \(43/100\) for all \(0\le t\le1/200\). This bound includes medial points competing with a boundary point. It applies separately to each annulus. Distinct pieces of a future closed waist still require their own separation and complete normal-tube estimates.

## True tangent and acceleration bounds

Run the same directed consumer at commit `336cde7875be33f58dfb11093147d1cf11f4adca` with arguments `640 32`. Over the full material domain it returns \(|\kappa_{\rm bare}|<1.851482\), \(|\ell|<.015684\), \(|\ell'|<.046876\), \(.9998770<w<1.0010981\), ruling discriminant \(>.2259951\) and ruling Jacobian \(>.3144086\). The mean speed \(1.0004880<k<1.0004883\) yields \(|w/k-1|<.00062\) and \(\lambda<.0313\). As \(u(0)=0,\ u(2\pi)=2\pi\), integration along the shorter arc gives \(|u-\xi|<.00195\).

Let \(Y\) denote the bare isometric immersion of the planar annulus, \(X=Y+bn\) its marked position, and \(\Pi\) horizontal projection. Rigidly reflect or translate the lower chart into the upper-chart convention as needed. In its foot basis the isometry \(DY\) maps the material unit vectors \(e_r(u),e_\theta(u)\) to \(e,T\). For \(c=\cos\ell,\ h=\sin\ell,\ d=\ell'\) the horizontal parts in the spherical angle frame are
\[
 \Pi T=c e_\theta(\xi),\qquad
 \Pi e=\frac{c+\lambda d}{kw}e_r(\xi)
       +\frac{h(d-\lambda c)}{kw}e_\theta(\xi).
\]
The two horizontal discrepancies from the material basis are bounded respectively by
\[
 .00195+.016^2/2,\qquad
 .00195+.000489+
 \frac{.047^2}{2(1-.016^2/2)^2}+
 \frac{.0313\cdot.047+.016(.047+.0313)}{.99987}.
\]
For the radial term use \(c/w=(1+d^2/c^2)^{-1/2}\ge1-d^2/(2c^2)\). Summing the displayed bounds and the R427 normal-mark first derivative \(.000116+5.666\,10^{-9}(1.852)<.000117\) gives the uniform operator bound \(\|D(\Pi X-\mathrm{id})\|<.009\).

For a unit vector \(v\) in Cartesian material coordinates, \(D^2Y[v,v]\) is a pure normal vector of norm below 1.852. The R427 bounds \(\|D^2b\|<.135208,\ \|D^2n\|<7913.383\) apply on every mark because its neighborhood moves by translation. Thus the extra acceleration for a material straight segment is bounded by
\[
 .135208+2(.000116)(1.852)+(5.666\,10^{-9})(7913.383)<.136.
\]
A path at unit material speed along the inner unit circle never enters the mark supports. Its space acceleration has orthogonal tangent and normal components of magnitudes 1 and at most 1.852, so its total norm is below 2.106. Consequently 2.106 bounds the space acceleration on every straight segment and every inner-circle subarc used below.

## A short material path and the one-sided nearest-point test

Given two material points, take their straight chord. If it crosses the open inner unit disk, replace the intersecting segment by the shorter inner circular arc **or by a tangent geodesic around the disk** as follows. The arc replacement gives an upper bound on path length. The length-minimizing exterior-disk path consists of two tangent segments with an intervening inner-circle arc, with matching tangents. These tangent segments and the intervening arc lie inside the outer disk by convexity and the inner-circle radius bound. Equivalently, minimize the lengths of the two joining line segments and arc over their two circle contact points; first variation makes the segments tangent whenever they have positive length. Endpoints on the inner circle are included. This provides a unit-speed, piecewise \(C^2\), globally \(C^1\) material path. Write \(L\) for its length, \(d_0\) for the planar endpoint separation and \(d\) for the space endpoint separation.

By the first arc-replacement comparison \(L\le(\pi/2)d_0\) globally. Integrating the horizontal differential estimate along the minimizing path yields \(d\ge d_0-.009L\); in particular this proves injectivity. For \(d<.86\) it also gives \(d_0<.873\). Each penetrated inner chord consequently has half-length \(x<.437\). The elementary estimate \(\sin(1.038x)\ge1.038x-(1.038x)^3/6\ge x\) on this interval bounds its arc length by 1.038 times its chord length. The same comparison for the minimizing path gives
\[
 L\le1.038d_0,\qquad
 \frac{L}{d}\le\frac{1.038}{1-.009(1.038)}.
\]

Suppose two distinct nearest points \(X(p),X(q)\) existed at distance \(s<.43\) from \(z\). Then \(0<d<.86\). Write \(\nu=(z-X(p))/s\), and start the minimizing material path at \(p\). Its initial forward velocity is admissible even if \(p\) is a boundary point, so nearestness gives \(\nu\cdot(X\circ\gamma)'(0)\le0\). The acceleration bound and the continuous tangent at each join imply
\[
 \nu\cdot(X(q)-X(p))\le 2.106 L^2/2
 \le \frac{2.106}{2}\left(\frac{1.038}{1-.009(1.038)}\right)^2d^2
 <\frac{d^2}{2(.43)}.
\]
Equidistance gives instead \(\nu\cdot(X(q)-X(p))=d^2/(2s)\). This contradiction proves the stated reach uniformly throughout the finite deformation. Compactness supplies nearest points for all \(z\).
