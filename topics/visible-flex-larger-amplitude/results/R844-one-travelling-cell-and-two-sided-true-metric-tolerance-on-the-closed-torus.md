# R844. One static moving cell controls the full macro orbit of the closed torus

Use the translated R843 torus, the broad R834 latitude packet, and the fixed material coordinate \(\psi\). The physical displacement parameter is \(0\le\alpha\le1\). This result reduces the remaining two metric entries over the whole space-time family to a single ordinary angular cell on each of two finite lips. It includes actual Euclidean translations in the assembled world field, both independent spatial rims, and a two-sided tolerance comparison with the true initial metric. It does not assert the existence of a zero of the resulting static conditions.

## 1. The real motion of one cell

The physical center longitude is \(c_\alpha=1.10+1.20\alpha\). Enlarge each broad packet by .020 radians of pure background on either side. Its resulting halfwidth is .820. Even at the extremal placements its two copies remain disjoint from all copies of the fixed markers. Write \(z_0=\sin(.10),p_0=\cos(.10)\), \(\lambda=(2\pi)^{-1}\int |u_\tau|d\tau\) as before. Before the cell one traverses the same fixed packets and a background interval whose physical longitude increases by \(1.20\alpha\). The moving cell's internal accumulated spherical arclength is independent of its center. Consequently its center material angle is \(\psi_c(\alpha)=\psi_c(0)+A\alpha\), \(A=1.20p_0/\lambda\). At fixed local coordinate \(\xi=\psi-\psi_c(\alpha)\) one has
\[
 \tau_\alpha(\psi)=\tau_0(\psi-A\alpha)+1.20\alpha,\quad
 u_\alpha(\psi)=Q_\alpha u_0(\psi-A\alpha),\quad Q_\alpha=R_z(1.20\alpha).
 \tag{1}
\]
The tangent, spherical normal, height profile and all packet derivatives have the corresponding transformations.

The full primitive is \(P_\alpha(0)=0,\ P_\alpha'=hu_\alpha+dN_\alpha\) with the same \(h,d\). Take a point \(\psi_L(\alpha)\) on the left boundary of the first cell. Define the actual world constant
\[
 b_\alpha=P_\alpha(\psi_L(\alpha))-Q_\alpha P_0(\psi_L(0)).
\]
Integrating the derivative equality on the entire connected cell gives \(P_\alpha(\psi)=Q_\alpha P_0(\psi-A\alpha)+b_\alpha\) there. On the second copy the constant is \(P_\alpha(\pi)+R_\pi b_\alpha-Q_\alpha P_0(\pi)\), since \(P_\alpha(\psi+\pi)=P_\alpha(\pi)+R_\pi P_\alpha(\psi)\). Each is a spatial translation. The two true moving cores and both translated commuting end poses therefore have precisely this same rigid relation. On a given fixed marker or background arc outside the changing placement, the director at a fixed material coordinate equals its original director whenever both phases have passed the same set of complete packets. If they have passed different complete moving packets, the directors can instead differ by a *constant* longitude rotation: the excess arclength of a complete packet is independent of its position. On every such background comparison, angular derivatives have the same rotated cylindrical components, and integrating \(P'\) contributes only a constant spatial translation. On the fixed-marker arcs the set of preceding complete packets is the same at every phase, so only a translation can vary, while on the open grip before all moving packets the translation is identically zero. These constants must be retained for differences of world points, even though they drop out of their local Gram matrices.

The R843 lips are written \(P_\alpha+R(x,\beta)e_r(\tau_\alpha)+Z(x,\beta)e_z\), with the physical arclength clock independent of \(\psi,\alpha\). Thus (1) and the displayed translations apply also to the full world curves on the lips. More generally choose one static spatial tangent-word template on each broad cell, vanishing in both end neighborhoods of the lip and in a neighborhood of both angular cell ends. Transport its vector components by the same \(Q_\alpha\) and the half-turn for the second copy. A background template, if used, is the same at every angle in the local cylindrical frame. The unit tangent normalization and the three-vector lower-end displacement equation of R843 are equivariant under all these rotations, since the displacement is \(-.40 e_z\). The unique local endpoint root consequently transforms by the same rotation. The integrated correction equals the original in the lip end neighborhoods and matches the ordinary surrounding background on each angular overlap. There is no discrete re-selection of upper or lower lips as phase varies. This gives a single strongly continuous closed material; sufficiently small smooth corrections preserve the geometric margins, and finite larger ones require their actual estimates.

## 2. Static exact condition and the sharp two-row expression

In physical lip arclength \(l\), let \(G_B(l)\) be the metric of the actual pure-background part of that lip, including any common axial-covariant background template. Its entries depend only on \(l\). This follows by covariance of the full world angular derivatives on a background latitude, including \(P'\). Write
\[
 G_B=\begin{pmatrix}1&f\\f&g\end{pmatrix},\qquad w^2=g-f^2>0 .
\]
Let \(D(l,\xi)\) be the metric of the actual static broad cell minus this background, extended by zero past both cell ends. The top-left entry is identically zero by the physical arclength constraint. Fixed-marker metric defects are supported on the same two identified material marker intervals at all phases. Along the full angular cover the only changing terms are the two translated copies of \(D(l,\psi-\psi_c(0)-A\alpha)\); the fixed-marker contributions cancel in a same-label initial comparison and are absent wherever a moving cell can pass. This description still holds if either lip uses different static words or a different background profile.

All phases have exactly the true initial Gram tensor **if and only if** \(D\) vanishes identically on both ordinary static cells. Sufficiency follows from the preceding decomposition. Necessity can already be seen by comparing arbitrarily small shifts, which makes any invariant continuous defect constant in angular position and hence zero near the cell ends. The finite endpoint argument below proves necessity even without time differentiation. The ordinary target has only two unknown residuals, say \(a=D_{l\psi}\), \(b=D_{\psi\psi}\). In a background-orthonormal frame its matrix is
\[
 \begin{pmatrix}0&a/w\\a/w&(b-2fa)/w^2\end{pmatrix}.
\]
For \(\varepsilon\ge0\) the condition \(\|D\|_{G_B,\mathrm{op}}\le\varepsilon\) is equivalent to
\[
 a^2+\varepsilon |b-2fa|\le \varepsilon^2 w^2\quad(\varepsilon>0).
 \tag{2}
\]
At \(\varepsilon=0\), require both \(a=b=0\). Formula (2) follows from positive semidefiniteness of \(\varepsilon I\pm G_B^{-1/2}D G_B^{-1/2}\), including both determinant bounds. This is the same actual background tensor at every material point, rather than two unrelated scalar tolerances.

If both cells satisfy (2) with \(0<\varepsilon<1\), all phases obey
\[
 \|G_\alpha-G_0\|_{G_0,\mathrm{op}}\le {2\varepsilon\over1-\varepsilon}.
 \tag{3}
\]
Indeed on the entire swept set the initial and final tensors are each within \(\varepsilon G_B\) of the same \(G_B\) in quadratic-form order. Outside the swept set \(G_\alpha=G_0\). In particular \(\varepsilon\le10^{-6}/(2+10^{-6})\) is sufficient for the required true-initial tolerance.

Conversely, suppose the true phasewise errors are bounded by \(0\le\tau<1\). The half-cell spherical arclength is less than \(.980+.020<1.000\), using the full broad half-packet estimate of R834 and the extra flat extension. The displacement \(A\lambda=1.20p_0>1.19\) exceeds that half-length. At a material point in the left half of the initial broad cell, the final cell has moved past it into the background. At a point of the right half of the terminal broad cell, the original cell was already to its left. These comparison points encounter no other moving copy or fixed marker: the entire longitude sweep of the enlarged packet stays between .28 and 3.12 in each half turn, strictly away from the neighboring fixed packets. Equivalently, use the common cumulative arclength of the marker-containing gaps and the disjoint endpoint placements. Thus every left-half template value is \(G_0=G_B+D\) compared to \(G_1=G_B\), and every right-half value is \(G_1=G_B+D\) compared to \(G_0=G_B\). The first case gives \(G_B/(1+\tau)\le G_B+D\le G_B/(1-\tau)\), the second gives \(-\tau G_B\le D\le\tau G_B\). In particular
\[
 \sup_{l,\xi}\|D\|_{G_B,\mathrm{op}}\le {\tau\over1-\tau}.               \tag{4}
\]
The inequalities concern real full positive metrics and apply also to corrections of the static initial surface. They require a single frozen cell and a material-periodic transport, not separately refitted phases.

## 3. A static unit-tangent realization with a well-conditioned three-vector exit

A convenient alternative initial trial uses the same five pieces and the same conserved nominal length of R843. Let \(s\) denote the nominal unit-speed parameter before smoothing. In the meridian \((e u,-w)\) frame write \(\chi(s)\) for the unwrapped tangent angle of the piecewise circular-straight-circular path. It is piecewise affine, taking values between 0 and \(\pi\), with slopes zero or \(1/r\). Smooth *this scalar angle* with R843's even kernel \(J_\eta\), and use the exact unit tangent with angle \(\bar\chi=J_\eta*\chi\). In the two end neighborhoods the scalar angle is respectively 0 and \(\pi\). One may add a small compact angular marker vanishing to second order at each rim and to at least fourth order at its inner support end; this produces a nonzero normal third-position derivative precisely at the rims. For example take amplitudes at most .001 radian and supports of length .003. No marker is needed at any numerical collocation node.

This unit tangent differs from smoothing the *position* through its velocity by a controlled absolute amount. Taylor expansion of \((\cos x,\sin x)\) about its mean and the unit bound on its second derivative give \(|T(\bar\chi)-J_\eta*T(\chi)|\le \tfrac12(\eta/r)^2\). The integral residual of the required constant world chord is consequently bounded by \(L_{\rm nom}(\eta/r)^2/2+2(.003)(.001)<.0005\). The vector formula in R843 repairs this small residual together with a finite static correction. In particular let the endpoint actuator \(a(s)\) equal one throughout every nonstraight turn, with smooth cutoff inside the end straight reserves. For the unsmoothed tangent the two arc contributions to \(\int a(I-TT^\top)\) have smallest eigenvalue \(\pi r/2\): integrate the planar half-turn projections with arclength \(r\,d\theta\), while the out-of-plane direction has eigenvalue \(\pi r\). On the interiors of straight and circular regions convolution of the affine angle is exact. In the four transition windows of total length \(8\eta\), the tangent projector changes in norm by at most \(2\eta/r\). The two tiny marker corrections add at most \(2(2)(.003)(.001)\). Hence the smallest eigenvalue is larger than .224 for \(r=.145,\eta=.005\). The actuator is supported in the actual interior and imposes all three displacement components; the same proof works at every phase by the covariance above.

For example with \(\|a\|_\infty=1,\ L_{\rm nom}<.72\), a static transverse input of sup norm at most .003 and a root ball of radius .025 obey \(4L_{\rm nom}(.003+.025)<.112\) and \(.0005+L_{\rm nom}(.003)<.224(.025)/2\). The contraction argument of R843 supplies a unique exact three-vector repair on this finite domain, restoring both actual rims while retaining physical unit speed. Wider corrections require measurement of their actual root and derivative. Every template is to be frozen, including any common choice of initial background. The only pointwise Gram debts remaining in this representation are the two static quantities in (2); whole-body embedding, curvature and normal contacts remain attached to the same actual corrected world field.
