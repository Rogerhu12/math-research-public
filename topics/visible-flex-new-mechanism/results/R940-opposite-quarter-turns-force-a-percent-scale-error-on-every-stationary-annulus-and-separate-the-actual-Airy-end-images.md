# Opposite quarter turns cost more than one percent on every stationary thick annulus and force the actual Airy end images apart

For the [long initial Airy return at \(\beta=.37\)](R940-a-true-initial-closed-metric-passes-all-hard-pair-distance-tests-with-over-eighty-percent-of-the-Airy-sphere.md), any terminal repair at one ppm with the required tube must move the closed image by more than .04 in the prescribed world frame. Moreover, for all sufficiently small genuine hard-disk preparations there is a **common strictly positive lower bound** on its terminal Hausdorff distance modulo **all** rigid motions from its fixed initial closed image. This implication concerns any repair that retains the actual initial embedding, terminal hard data, and the reach and metric bounds. Its existence remains open.

There is also a finite-error obstruction for *arbitrary* stationary annulus shapes. If the terminal world image equals the initial one in the given frame and the two marked ends rotate by opposite quarter turns on the same two boundary circles, we obtain \(e>.01069\) under the size hypotheses below. The two material clocks may use unrelated boundary coordinates.

## Relative twisting in a conformal cylinder

Write the annulus as a conformal cylinder \([0,I]\times(\mathbb R/2\pi\mathbb Z)\). Use the same increasing periodic direction at its two ends. Suppose a \(K\)-quasiconformal self-diffeomorphism \(f\) sends each end to itself. Here \(K\ge1\) is the maximum ratio of its singular values. For a lift \(F\) such that the boundary increments are constant, let \(\Delta\) be the upper increment minus the lower increment. Periodicity and integration first along the two coordinate directions give
\[
                 \fint DF=
                 \begin{pmatrix}1&0\\ \Delta/I&1\end{pmatrix}.
\]
The flat Jacobian averages to one, since the full cylinder is mapped bijectively onto itself. Convexity of the squared Hilbert–Schmidt norm and \(\|DF\|_{\mathrm{HS}}^2\le(K+K^{-1})\det DF\) imply
\[
                       K+K^{-1}\ge2+\Delta^2/I^2.                 \tag{1}
\]
The bound is sharp in the flat conformal coordinates, by the linear angular shear. If the two induced metrics are in \((1\pm e)g\) for any common metric, \(K\le(1+e)/(1-e)\).

For opposite quarter turns in *arbitrary* separate oriented boundary coordinates, take the fourth iterate. On each circle \(f^4\) is the identity. A lift of \(f^4\) induced by any lift of \(f\) translates each boundary line by an integer multiple of \(2\pi\). Modulo four these integers are \(+1,-1\), since they are unchanged under oriented circle conjugacy of a quarter turn. Their difference is two modulo four, so \(|\Delta|\ge4\pi\). This bypasses any distortion in the boundary parametrizations from conformal uniformization. Applying (1) with \(K(f^4)\le K(f)^4\) yields
\[
       \log K(f)\ge \tfrac12\operatorname{arsinh}(2\pi/I),\qquad
       e\ge\tanh\!\big(\tfrac14\operatorname{arsinh}(2\pi/I)\big).       \tag{2}
\]
On an unchanged embedded world image the marked map between the two poses induces exactly such a self-map whenever the same two material disks occupy the same images and the boundary clocks have these signs and order. The common annulus orientation matters; intrinsic boundary orientations of the two complementary hard disks point in opposite angular senses.

Suppose the closed sphere has two-sided reach at least \(R=D_0/10\), and each hard disk contains two points with **ambient chord** at least \(\ell\le2\pi R\). Every essential simple loop in the complement annulus has length at least \(\ell\). Otherwise a loop of length \(l<\ell\), centered at any of its own points, lies in the intrinsic open ball of radius slightly more than \(l/2\) and smaller than both \(\ell/2\) and \(\pi R\). This ball is a topological disk: the conjugate-radius estimate and Fenchel's lower bound \(2\pi R\) for a closed space geodesic give injectivity radius at least \(\pi R\), with \(C^2\) cases obtainable by smooth approximation. Each hard disk has a point outside the ball by its chord bound. The loop separates those two points on the sphere, contradicting its contraction in the ball.

If \(A_{\rm ann}\) denotes the physical annular area, Cauchy–Schwarz on each horizontal circle of its conformal cylinder now gives \(A_{\rm ann}\ge I\ell^2/(2\pi)\). The full two-sided tube and the isodiametric volume inequality give
\[
  2R A_{\rm sphere}+\tfrac{8\pi}3R^3\le\tfrac{\pi}{6}(D_0+2R)^3,
  \qquad A_{\rm ann}<144\pi R^2 .
\]
One may first use offset radii below \(R\). If \(\ell\ge4.4R\), as on the actual long return's initial hard disks, (2) gives \(e\ge\tanh(\operatorname{arsinh}(4.4^2/(144\pi))/4)>.01069\). On this actual object the lower planar diameter is 4.42, the upper north-pole to south-rim height difference exceeds five, and \(R<1\).

## The actual annulus in a fixed world frame

For the rotational reference its angular coordinate is already conformal once the meridian coordinate is replaced by \(\int ds/\rho\). At the two hard rims of the long instance the prescribed angular displacements are \(+\pi/2,-\pi/2\) in these very coordinates, hence (1) applies to \(f\) itself with \(|\Delta|\ge\pi\). With the parameters \(a_0,b,a,H,\tau,\alpha_P\) of the construction,
\[
 I=\log(a_0/a)+\int_0^\tau\frac{b\,d\alpha}{a_0+b\sin\alpha}
       +\frac H{a_0+b}+
       \int_{\alpha_P}^{\tau}\frac{b\,d\alpha}
                          {a_0+2b\sin\tau-b\sin\alpha}<2.12 .
\]
For the first integral bound \(1/(a_0+bs)\) by its secant on \(0\le s\le1\); for the last do the same for \(1/(p-bs)\), \(p=a_0+2b\sin\tau\). The resulting upper bounds are
\[
 \frac{b\tau}{a_0}-\frac{b^2(1-\cos\tau)}{a_0(a_0+b)},\qquad
 \frac{b(\tau-\alpha_P)}p+
           \frac{b^2(\cos\alpha_P-\cos\tau)}{p(p-b)} .
\]
The certified windows in the two-turn calculation bound their sum plus the straight pieces by 2.117. Choose the relative rounding small enough to retain \(I<2.12\). Thus any stationary-image relabeling with these exact end clocks would have \(K>3.93\) and \(e\ge\pi/\sqrt{4 I^2+\pi^2}>.595\).

Here is a useful extrinsic version that allows the entire terminal annulus to be different. Let \(Y\) be any terminal repair close in Hausdorff distance \(h\) to the smooth rotational reference \(\Sigma\), with both reaches at least \(r_0=.9\). The initial hard axial span is more than 9.3, so the stipulated reach suffices. If \(h\le.042\), nearest projection \(\pi:Y\to\Sigma\) is a diffeomorphism and has singular-value ratio \(<1.60\). To see this, from \(p\in Y\) travel along any unit tangent \(v\) on a geodesic of length \(l=\sqrt{2r_0 h}\); it ends at \(p+lv+E,\ |E|\le l^2/(2r_0)\). Choose a point of \(\Sigma\) within \(h\) of this endpoint and compare to \(q=\pi(p)\). The normal paraboloid bound of \(\Sigma\) gives
\[
   |N(q)\cdot v|\le \frac{l^2+(l+2h)^2}{2r_0 l}+\frac{2h}{l}
            =2\sqrt{2s}+2s+\sqrt2\,s^{3/2},\qquad s=h/r_0 .
\]
This is below .721 on the stated range. Tangent projection thus has least singular value greater than \(\sqrt{1-.721^2}\); the parallel correction has distortion at most \((1+s)/(1-s)\). The product is below 1.60. The local diffeomorphism covers the simply connected closed sphere, so it has one sheet. At \(h=0\) projection is the identity.

Identify the initial material sphere with this reference. Its actual metric differs by \(o(1)\) in relative norm as the preparations decrease. The projected terminal map of any one-ppm repair would consequently have distortion at most \(1.60(1+o(1))(1+10^{-6})/(1-10^{-6})\). On the hard boundary circles its actual parameterized traces are \(C^1\)-close to the two reference quarter turns independently of the unknown return. By a target diffeomorphism of distortion \(1+o(1)\) their small displacements can be corrected exactly: extend each periodic boundary displacement with a transverse cutoff in its own fixed coordinate collar. This makes a self-map of the reference annulus with the exact two boundary traces. Its distortion contradicts the required \(K>3.93\). Taking the true initial surface within .002 of \(\Sigma\) proves the asserted fixed-frame lower bound \(d_H(Y,X_0(M))>.04\). In particular even optimizing all material labels on a sufficiently small physical perturbation of this annulus cannot achieve one ppm.

## Unmarked separation

If the uniform positive separation modulo rigid motions were false for all small preparations, there would be preparations tending to zero, terminal repairs with the stipulated metric and reach, and rigid motions \(B_j\) carrying their images arbitrarily close to the corresponding initial images. Those initial images converge to the same fixed smoothed rotational reference \(\Sigma\). The rigid motions have a convergent subsequence, since the terminal hard center stays bounded and its moved image stays near a compact set. The limit \(B\) takes the whole horizontal lower reference disk into \(\Sigma\). The only open planar part of \(\Sigma\) is in its bottom plane; choose the junction rounding without any other open planar patch. This follows also on the circular portions from their nonzero meridian curvature, on the vertical strip from its circular curvature, and on the analytic upper donor from its curvature on open pieces. Thus \(B\) preserves the bottom plane. It cannot reverse the vertical direction because the upper terminal hard disk lies strictly above the plane and its moved limit lies in \(\Sigma\), all of which is at nonnegative height. The unique highest point of \(\Sigma\) is the upper north pole, which also belongs to the terminal hard disk in the limit. It must be fixed. Therefore \(B\) is an axial rotation or vertical-plane reflection, an actual symmetry of \(\Sigma\).

After composing with \(B^{-1}\), the moving rigid alignments tend to the identity. This implies the terminal images themselves tend to \(\Sigma\) in the prescribed world frame, contradicting the .04 exclusion. The resulting positive Hausdorff lower bound modulo \(O(3)\) is uniform for sufficiently small preparations; this compactness argument does not give its numerical value. For the **same genuine initial metric** the marked inequality exceeds \(3.01\). An eventual admissible terminal return on this baseline would therefore have both macroscopic signatures at the terminal time.