# One signed-distance smoothing preserves a whole-time tube and the material endpoint margins

Let \(\Sigma\subset\mathbb R^3\) be a compact, closed, embedded, oriented \(C^{1,1}\) surface with ordinary two-sided reach at least \(\rho>0\). Let \(d\) be its globally signed distance, positive on the exterior. Choose once a nonnegative smooth convolution kernel of mass one supported in \(|h|\le\epsilon<\rho/10\); for example normalize \(\exp[-1/(1-|h|^2/\epsilon^2)]\) on the open ball and set it to zero elsewhere. Put \(d_\epsilon(x)=\int d(x-h)\eta_\epsilon(h)\,dh\).

The complete zero surface \(\Sigma_\epsilon\) is smooth, is a single graph along the old normals, lies within Hausdorff distance \(\epsilon\) of \(\Sigma\), and has ordinary reach at least \(\rho-3\epsilon\). The same kernel works for a compact continuous family, with the same bounds at every time. Smoothing manifolds of positive reach is available more generally in the work of Dal Poz Kouřimská, Lieutier and Wintraecken. The bounds below concern this explicit signed-distance level and the application to marked families. [SoCG 2026 paper](https://doi.org/10.4230/LIPIcs.SoCG.2026.37)

## Every point pair on the new zero surface

Write \(a=d(x)\), \(b=d(y)\) with \(|a|,|b|\le2\epsilon\), \(D=y-x\) and \(n=\nabla d(x)\). The old two tangent-ball centers are \(x+(\rho-a)n\) and \(x-(\rho+a)n\). Their signed distances are respectively \(\rho\) and \(-\rho\), taking a limit from smaller radii if needed. The signed distance is 1-Lipschitz. Squaring the two resulting distance comparisons gives
\[
 -\frac{|D|^2-(b-a)^2}{2(\rho+a)}
 \ \le\ n\cdot D-(b-a)\ \le\
 \frac{|D|^2-(b-a)^2}{2(\rho-a)}.                    \tag{1}
\]

For any two zeros \(x,y\) of \(d_\epsilon\), \(|d(x)|,|d(y)|\le\epsilon\). Therefore the two simultaneous translates \(x-h,y-h\) lie within the collar in (1). Their difference remains \(D\). The average of \(d(y-h)-d(x-h)\) vanishes exactly. It follows for **all** zero-surface pairs that
\[
 2(\rho-2\epsilon)\,|\nabla d_\epsilon(x)\cdot(y-x)|\le |y-x|^2.   \tag{2}
\]

Here is a direct bound on the length of the new gradient. Old outward and inward radius-\(\rho\) open balls are disjoint, also when based at distinct feet \(p,q\). Squaring both opposite-center comparisons and taking the weaker of the two signs gives \(\rho|N(p)-N(q)|\le |p-q|\). Old nearest projection to \(\Sigma\) on \(|d|\le2\epsilon\) is Lipschitz with constant \(\rho/(\rho-2\epsilon)\). Indeed for \(x=p+aN(p),y=q+bN(q)\), the old two ordered surface-ball tests imply
\((x-y)\cdot(p-q)\ge[1-(|a|+|b|)/(2\rho)]|p-q|^2\).
Consequently \(|\nabla d(x)-\nabla d(y)|\le |x-y|/(\rho-2\epsilon)\) in this collar. Averaging against \(\eta_\epsilon\) gives \(|\nabla d_\epsilon(x)|\ge1-\epsilon/(\rho-2\epsilon)\) along the new zero surface. Dividing (2) by the gradient length proves both ordered ball inequalities there for radius \(\rho-3\epsilon\). These imply the ordinary reach bound: at any nearest point a normal segment of length \(s<\rho-3\epsilon\) has the strict shrunken-ball inequality for every other point.

For each \(p\in\Sigma\), \(d_\epsilon(p-\epsilon N(p))\le0\le d_\epsilon(p+\epsilon N(p))\). The derivative along this entire normal interval is positive by the same gradient estimate. Conversely every zero lies on one of these intervals and has a unique old foot. Hence the entire zero set is the claimed normal graph, with the same topology. The nonzero gradient makes it a smooth embedded level set.

## A second-moment estimate

Write \(\mu_2=\int|h|^2\eta_\epsilon(h)\,dh\). At a new zero the average of \(a_h=d(x-h)\) is zero, so \(\mathbb E a_h^2\le\mathbb E(a_h-d(x))^2\le\mu_2\). Expanding the reciprocal denominators in (1) exactly gives
\[
 \mathbb E\,\frac1{\rho\pm a_h}
 \le\frac1\rho+\frac{\mu_2}{\rho^2(\rho-2\epsilon)}.
\]
The loss in the unit gradient's projection onto \(\nabla d(x)\) is half the squared normal difference. Thus on \(|d(x)|\le\epsilon\),
\[
 \nabla d_\epsilon(x)\cdot\nabla d(x)
 \ge 1-\frac{\mu_2}{2(\rho-2\epsilon)^2}.
\]
Averaging (1) and normalizing proves the stronger reach bound
\[
 \operatorname{reach}(\Sigma_\epsilon)
 \ \ge\
 \rho\frac{1-\mu_2/[2(\rho-2\epsilon)^2]}
             {1+\mu_2/[\rho(\rho-2\epsilon)]}.                         \tag{3}
\]
For a kernel with zero first moment, applying (1) initially at \(p\in\Sigma\), \(y=p-h\), shows \(|d_\epsilon(p)|\le\mu_2/(2\rho)\). Dividing this by the preceding positive derivative lower bound gives the corresponding quadratic Hausdorff error. A round sphere shows why exact preservation of its old radius is not a property of this level-set algorithm. In three dimensions the angular average of \(|t e-s\omega|\) for \(s<t\) is \(t+s^2/(3t)\). With a radial kernel the sphere of radius \(\rho\) consequently becomes the sphere of radius \((\rho+\sqrt{\rho^2-4\mu_2/3})/2\).

## A continuous family on a single material surface

Suppose \(F_\tau:M\to\Sigma_\tau\) is a compact family of embedded \(C^1\) parametrizations, continuous in \(C^1\), on the same closed smooth oriented material surface. Take the same signed orientation for all times. The signed distances are continuous in time uniformly on compact sets. In the core construction it is enough to convolve \(\operatorname{dist}(x,K_\tau)-R\): this agrees with the signed boundary distance on the collar used at every zero and has joint continuity from Hausdorff continuity of the complete compact cores. Spatial convolution gives a smoothly regular level with all spatial derivatives continuous in time.

To preserve the actual material comparison, first smooth \(F_\tau\) in its fixed material charts with a partition of unity. The compact \(C^1\) family permits a common smoothing scale making the resulting \(G_\tau\) uniformly \(C^1\)-close to \(F_\tau\) and \(\sup|G_\tau-F_\tau|<\eta<\epsilon/2\); its spatial derivatives of every order are then continuous in time. Project \(G_\tau\) to the new smooth level by its nearest projection, obtaining \(\widetilde F_\tau\). The points of \(G_\tau\) are within \(\eta+\epsilon\) of that level. Its projection in this small tube is smooth and continuous in time with its spatial derivatives, by the normal-coordinate inverse and compactness. The tangent planes of \(G_\tau\) are uniformly close to those of \(F_\tau\), while the zero-surface normals there are close to the old ones by the above estimates. Projection restricted to \(G_\tau\) therefore gives a local diffeomorphism for sufficiently small material smoothing. To check its degree, follow it by the old-foot homeomorphism from the zero surface onto \(\Sigma_\tau\). The resulting map is uniformly within \(2\epsilon+2\eta\) of \(F_\tau\); straight interpolation followed by old nearest projection gives a homotopy to \(F_\tau\). Its degree has absolute value one, hence the local diffeomorphism is globally one-to-one. The family \(\widetilde F_\tau\) is \(C^\infty\) in material position and continuous in the \(C^2\) topology.

The image Hausdorff error is at most \(\epsilon\), and the maximum movement of any particular material point from its old trajectory is at most \(\eta+(\eta+\epsilon)<2\epsilon\). Thus initial diameter can increase by at most \(2\epsilon\), the unmarked endpoint gap can decrease by at most \(2\epsilon\), and the material quotient gap can decrease by at most \(4\epsilon\). These estimates retain the original material comparison without replacing it by arbitrary endpoint correspondences.

For the [directionally extended eccentric geometry](R940-a-larger-directional-lower-lid-keeps-the-initial-diameter-budget-and-increases-the-certified-unmarked-endpoint-distance.md), the [completed four-domain and whole-body proof](results/R940-the-complete-raised-parallel-sphere-and-its-smooth-time-family-have-a-uniform-two-sided-tube-and-strict-marked-and-unmarked-motion.md) establishes the required two-sided reach \(\rho=.4997\). Thus taking the fixed scale \(\epsilon=10^{-6}\) gives
\[
 \operatorname{reach}\ge.499697,\quad D_0<4.996302,\quad
 \delta_{\rm mat}>1.4990975335,\quad \delta_E>.034153.
\]
In particular \(\rho_{\rm new}>.1D_0\) and \(\delta_{\rm mat}>.3D_0\) for this new smooth family. The radius here uses the completed nonlocal whole-time tests on the raised core in addition to its smooth-face curvature. It makes no claim that smoothing induces the same metric at different phases.
