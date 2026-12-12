# Recovering the oriented tangent differential through a Gauss fold

Let \(g\) be a comparison metric on an oriented material disk, and prescribe the oriented world normal \(N\). Choose a positive isometry \(Q_0:(TM,g)\to N^\perp\) continuous on the **whole disk**. For instance, when a previous oriented immersion with this normal is available, use the oriented polar factor of its own differential relative to \(g\). Set \(L=Q_0^{-1}dN\). Use any local oriented \(g\)-orthonormal frame to write \(Lz=a z+b\bar z\), where
\[
 2a=L_{11}+L_{22}+i(L_{21}-L_{12}),\qquad
 2b=L_{11}-L_{22}+i(L_{21}+L_{12}).
\]
The complex number \(a\) and the scalar \(|b|\) do not change when this material frame rotates. Multiplication by a unit complex number denotes rotation in the oriented material plane.

### The exact differential and position

Where \(a\ne0\), the only possible differentials of an exact oriented immersion inducing \(g\) and having normal \(N\) are
\[
                        dX=\pm Q_0\,a/|a|.
\]
Indeed, write \(dX=Q_0 U\), where \(U\) is a rotation. The second form is symmetric, hence \(U^*L\) is self-adjoint. A real-linear map of a complex plane is self-adjoint exactly when its complex-linear coefficient is real. Thus \(U=\pm a/|a|\), with sign locally constant. At a rank-one differential \(dN\), \(|a|=|b|>0\). The reconstruction passes through that fold without inverting \(dN\). Degeneracy arises when \(a=0\), including an orientation-reversing conformal derivative and a vanishing derivative.

Conversely, if a selection of these tangent one-forms extends continuously over the disk, is closed in the sense of distributions, and is \(C^1\), integration gives a \(C^2\) immersion with the prescribed metric and oriented normal. On a general material region its periods must vanish as well. This constructs positions and does not guarantee injectivity or a prescribed reach. It differs from the pole-to-waist transport of a freely prescribed shape matrix in [the frame construction](R940-polar-orthogonal-frame-transport-with-exact-waist-jet-repair-and-a-global-metric-bound.md).

### Two finite necessary tests without a derivative of the metric error

Suppose the actual first form belongs to \([\ell g,u g]\), where \(0<\ell\le u\). Set
\[
 k=\frac{\sqrt u-\sqrt\ell}{\sqrt u+\sqrt\ell},\qquad
 m=\frac{\sqrt u+\sqrt\ell}{2}.
\]
Write \(dX=Q_0 U H\), where \(U\) is a rotation and \(H\) is positive self-adjoint with eigenvalues in \([\sqrt\ell,\sqrt u]\). Symmetry of the second form gives that \(U^*L H^{-1}\) is self-adjoint. The complex-linear coefficient of \(L H^{-1}\) is \(a c+b\bar d\), where \(H^{-1}z=c z+d\bar z\), \(c>0\) and \(|d|/c\le k\). At a point where \(|a|>k|b|\), the direction of this coefficient differs from that of \(a\) by at most
\[
 \delta=\arcsin(k|b|/|a|).
\]
The possible \(U\)'s lie in the two disjoint arcs of this radius centered at \(\pm a/|a|\). The choice of arc is constant along any connected path satisfying the strict inequality.

* **Degree.** If \(|a|>k|b|\) on a closed path bounding a disk to which \(Q_0\) extends, then \(a\) has winding number zero on that path. Indeed \(U\) extends, while on its boundary it is homotopic to one continuous choice of \(\pm a/|a|\). In particular a nonzero winding forces \(k\ge\min_\gamma |a|/|b|\), with ratio \(+\infty\) if \(b=0\ne a\). This does not assume either sign of Gaussian curvature inside or on the curve. Changing the reference by a rotation that extends on the same disk leaves the boundary winding unchanged.
* **Position.** Put \(\alpha=Q_0(a/|a|)\), a world-valued one-form evaluated on material tangent vectors. Along any such closed path and for each fixed world unit vector \(e\),
\[
 \left|e\cdot\oint_\gamma\alpha\right|
 \le \int_\gamma |e-(e\cdot N)N|\,[k+2\sin(\delta/2)]\,ds_g .
\]
Indeed \(\|H/m-I\|\le k\). The norm of the difference of two planar rotations at angle at most \(\delta\) is at most \(2\sin(\delta/2)\). Hence \(dX/m\) is within this summed operator error of one signed choice of \(\alpha\). Both forms take values in \(N^\perp\), and the period of \(dX/m\) is zero. In particular the error multiplier stays finite at an ordinary parabolic fold where \(|a|=|b|\).

For a given initial metric \(g=G_0\) and any unknown common metric at relative tolerance \(\varepsilon<1\), take \(u=(1+\varepsilon)/(1-\varepsilon)\), \(\ell=1/u\). Then \(k=\varepsilon\) exactly. In the tests the terminal **material** normal field is prescribed. Allowing the terminal material registration or its normal field to change also changes the measured data.

### An actual terminal field and a physical integration on its sphere

On the two further joint degree-six physical updates, evaluate the preceding phase relative to the oriented polar factor of the actual terminal immersion at each material point. The comparison tensor is the unchanged true initial form. At times 1/4, 1/2 and 1 the triangular mesh and local zero solver found respectively 2, 10 and 10 phase zeros. At time one a material circle of angular radius .18 had winding −1, minimum `|a|/|b|` .17038853 and maximum adjacent phase increment .245 radians on an independent 263-angle grid. These diagnostics require interval control along the circle for a finite-error exclusion.

To use the same differential constructively, take its signed branch closest to the supplied physical tangent rotation and downweight small or ambiguous complex-linear parts. Project the difference from the actual position differential onto the gradients of all three Cartesian coordinates through degree six on the material sphere. Each trial changes an actual whole position, with a newly evaluated sphere normal, rather than only changing an angle or choosing independent tangent vectors. Its global area and total mean curvature determine its scale and parallel. The mathematical construction uses the true integral values; the numbers below use spherical quadrature and directional second differences rechecked with another step.

On all seven interior time knots the complete sampled initial-tensor log strain decreased, for example .30485255 to .28033916 at one eighth and .50509580 to .49305810 at one half. No tested terminal step met the joint gates. The terminal state thus remains that of the two joint updates. The complete C² interpolated path on 21 independent clocks has maximum absolute log strain .51634340 before and after, with sampled radius times curvature .99321612 and .99844094, respectively. The independent signed end witnesses are 2.13283089 and 2.61430452. The procedure changed the interior positions without removing the terminal maximum. Run 48916207338, artifact 16591646632, ZIP SHA-256 `7820535aecd4490ffd0f1efac24e9cc431f425bbc6351b7636441cfe2fd87bc3`.

### An odd boundary winding survives an arbitrary replacement of the disk's interior normal field

Keep the same disk comparison metric \(g\), reference \(Q_0\) and prescribed reference normal \(N\). Allow a new immersion with any outward normal \(\widetilde N\) on the disk. Assume only that \(\widetilde N\ne-N\) along its boundary \(\gamma\). There the unique shortest rotation \(R\) carrying \(\widetilde N\) to \(N\) identifies the two normal tangent planes. Define
\[
 \eta=\sup_{\gamma}\|\,Q_0^{-1}(R\,d\widetilde N-dN)\,\|_{g\to g}.
\]
This uses the two material derivatives restricted to the boundary points, including the derivative transverse to the boundary; it involves no derivative of \(R\). If the reference \(a\) winds an odd number of times, then every actual candidate in the metric window above satisfies
\[
                  \eta\ \ge\ \min_\gamma(|a|-k|b|).
\]
In particular, holding just those boundary normal jets fixed already forces \(k\ge\min_\gamma |a|/|b|\), with no condition on the interior normal field. For a prescribed initial form and an unknown common metric at relative error \(\varepsilon\), again put \(k=\varepsilon\).

To prove this, choose an oriented material orthonormal frame on the disk. The old isometry \(Q_0\), supplied with its normal, and the oriented polar factor of the new immersion, supplied with its new normal, define two maps of the disk to \(SO(3)\). Both boundary loops are null-homotopic there. The loop \(R\) is likewise null-homotopic in \(SO(3)\) since its rotation angle is strictly below \(\pi\), so that its principal rotation vector can be continuously scaled to zero. Their relative rotation on \(\gamma\) now belongs to \(SO(2)\) and is null-homotopic as an \(SO(3)\) loop. Its planar winding is therefore even: a rotation through \(2\pi j\) lifts under the unit-quaternion double cover from \(1\) to \((-1)^j\).

Write the coefficients of \(Q_0^{-1}R\,d\widetilde N\) as \(a+\delta a,b+\delta b\). The operator norm of the real-linear difference \(z\mapsto\delta a z+\delta b\bar z\) equals \(|\delta a|+|\delta b|\). If the displayed lower bound for \(\eta\) were violated, \(a+\delta a\) would be homotopic to \(a\) through nonzero coefficients on the boundary, and \(|a+\delta a|>k|b+\delta b|\) since \(k<1\). The symmetry and polar-factor argument applies pointwise after applying \(R\) to both the new normal derivative and the new position differential. Its two disjoint arcs force the planar relative rotation to have the same winding as \(a+\delta a\), up to multiplication by the constant \(-1\), which does not change winding. This contradicts evenness. If the normals are antipodal at a boundary point, the short-rotation identification in the statement is unavailable.
