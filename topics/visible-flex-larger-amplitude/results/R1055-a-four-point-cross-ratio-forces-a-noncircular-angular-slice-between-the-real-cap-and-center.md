# R1055. A circular cross ratio forces a genuinely noncircular angular slice between the two actual S boundaries

On the upper S sector of R1052, a physical immersion with first-form error at most \(1.05\,10^{-6}\), measured against the fixed analytic target, cannot have images of all its angular slices contained in circles. Their radii, centers and planes may vary freely and the material parametrization may slide arbitrarily. This remains true if the six prescribed endpoint positions are each changed by up to \(10^{-6}\) in world distance. A configuration of circular slices cannot escape through a straight slice either. If a full shoulder at the README metric tolerance exists, its angular shape on this sector has to change.

The second finite-tolerance bound of R1052 used the actual cap and center and allowed arbitrary angular slip, with a four-percent radius-band hypothesis. The missing estimate follows from an almost conserved four-point quantity. It only needs the mixed and angular entries of the actual metric. It gives a radius estimate before the normal-plane comparison is invoked.

## The same six prescribed positions

Use \(g_*=du^2+r(u)^2d\theta^2\), \(r=1.18-d>0\), \(-a\le\theta\le a,\ a=.249\), on the genuine constant-curvature part of the upper middle descending S. Take \(u=0\) at the central mouth and \(u=L\) at the seam with the R1042 cap, at terminal phase. The curvature radius in the unoffset material is \(r(0)=1.18\). The physical meridian has \(\int_0^Ldu/r<11.4\). Its last turn ends at \(u_f=L-.001\), with \(r(u_f-.20)>.2434,\ r(u_f)<.051\). The proofs use the actual two short radial turns, 5.30 shallow interval, final turn of radius 1.012 and final flat lip. Exact endpoint planes from the triples \(\theta=-a,0,a\) make an unoriented angle greater than 1.249 radians. Under the stipulated six perturbations the angle exceeds 1.248, by the physical chord and sagitta bounds of R1052.

If the central apex and two tips move by \(10^{-6}\), the radius of their circumcircle differs from 1.18 by a relative amount below \(10^{-4}\). Each unperturbed triangle edge exceeds .29. Edge lengths change by at most \(2\,10^{-6}\), and their product changes by a relative amount below .000021. The area changes by a relative amount below .000060, by the mouth chord and sagitta estimate in R1052. Apply the formula for the circumradius as the product of the three edge lengths divided by four times the area. In particular \(k(0)=r(0)/R(0)\) satisfies \(|k(0)-1|<.0001\). We do not prescribe derivatives of any of the six perturbed positions.

## A near-Möbius motion of four marked points

While its image is on a genuine circle of positive finite radius, write the material slice
\[
 G=C(u)+R(u)(E(u)\cos\phi+F(u)\sin\phi),\qquad
 n=E\times F,\qquad \phi=\phi(\theta,u).
\]
A continuously differentiable choice of frame is possible locally, using noncollinear marked points, and the estimates are invariant under changing its angular origin or orientation. Let \(v=C'\), let \(\omega\) be the angular velocity of the frame and set \(e_\phi=-E\sin\phi+F\cos\phi\). Choose increasing \(\phi\) by reversing the orientation if necessary. The angular and mixed metric entries at relative operator error \(\epsilon\le1.05\,10^{-6}\) give
\[
 k\sqrt{1-\epsilon}\le\phi_\theta\le k\sqrt{1+\epsilon},
 \qquad |G_u\cdot e_\phi|\le\frac{\epsilon}{\sqrt{1-\epsilon}} .
\]
Since \(G_u\cdot e_\phi=v\cdot e_\phi+R(\omega_n+\phi_u)\), the angular motion obeys an equation with the **same three real coefficients at all marked angles**:
\[
 \phi_u=B_0(u)+B_1(u)\cos\phi+B_2(u)\sin\phi+e,\qquad
 |e|\le\frac{\epsilon}{R\sqrt{1-\epsilon}} .
\]
This includes arbitrary translations of the circle center and arbitrary angular velocity of the unknown circle plane. No angular or radial derivative of the metric error occurs.

Use four material angles \(\theta_i=-a+ih,\ i=0,1,2,3,\ h=2a/3=.166\). Write \(\phi_i=\phi(\theta_i,u)\) on one continuous lift. Until \(R\) first leaves \([.96r,1.04r]\), the adjacent spacings are positive and the total span is less than .520. Define a real logarithmic chord cross ratio
\[
 J(\phi)=\log\frac{\sin[(\phi_2-\phi_0)/2]\sin[(\phi_3-\phi_1)/2]}
                     {\sin[(\phi_3-\phi_0)/2]\sin[(\phi_2-\phi_1)/2]} .
\]
All four sines are positive. The three common velocity terms above give exactly zero contribution to \(J'\). To verify this directly, the derivative of a factor \(\log\sin[(t-s)/2]\) under angle velocity \(V\) is \((V(t)-V(s))\cot[(t-s)/2]/2\). For \(V=1\) it is zero. For \(V=\cos\) it is \(-(\sin t+\sin s)/2\), and for \(V=\sin\) it is \((\cos t+\cos s)/2\). Each label occurs once on each side in \(J\), so these contributions cancel.

The exact sum of absolute derivatives on this ordered short interval is
\[
 \|\nabla_\phi J\|_1=
 \cot[(\phi_2-\phi_1)/2]-\cot[(\phi_3-\phi_0)/2].
\]
Indeed the derivatives with respect to labels \(0,1,2,3\) have signs \(-,+,-,+\) or their simultaneous reversal according to the convention for \(J\). Summing the four absolute differences of cotangents cancels the other two half-spacings. In this band the middle spacing is at least \(.166\sqrt{1-\epsilon}/1.04>.1595\), and the total is below \(.498\sqrt{1+\epsilon}/.96<.519\). The sum is thus below 8.9. For instance \(\cot(.1595/2)<12.54\) and \(\cot(.519/2)>3.74\), by the elementary sine and cosine bounds. It follows that, up to the first exit, at every \(u\),
\[
 |J(u)-J(0)|
 \le\frac{8.9\epsilon}{\sqrt{1-\epsilon}}\int_0^u\frac{dv}{R(v)}
 \le\frac{8.9\epsilon}{.96\sqrt{1-\epsilon}}\,11.4<.000112 .
\]

## A radius cannot be the first quantity to leave the band

At each fixed \(u\), compare the four angular values with the uniform grid having first angle \(\phi_0\) and spacing \(hk\). The actual angles at all four marks differ from those grid values by at most
\[
 3hk(1-\sqrt{1-\epsilon})<.000000274.
\]
Their linear interpolation with the uniform grid retains the same spacing bounds, so the 8.9 gradient bound applies along the whole comparison. Therefore \(|J-J_{\rm unif}(k)|<.0000025\), where
\[
 J_{\rm unif}(k)=\log\frac{4\cos^2(kh/2)}{4\cos^2(kh/2)-1},\qquad
 J_{\rm unif}'(k)=\frac{h\tan(kh/2)}{4\cos^2(kh/2)-1}
 \ge \frac{k h^2}{6}>.00441 .
\]
These follow by the triple-angle sine identity and \(\tan z\ge z\) for the positive angles in question. On first leaving the radius band \(k\) would equal \(1/1.04\) or \(1/.96\). Each differs from \(k(0)\) by more than .0383. Thus the uniform-grid log cross ratio would change by more than \(.00441(.0383)>.000168\), while the mixed transport and two endpoint-grid comparison bounds permit less than \(.000112+2(.0000025)=.000117\). The two bounds contradict one another.

In particular the radius band holds throughout any motion by circular slices. A passage through a straight material arc cannot avoid this conclusion: before a first such passage the band holds, the positive middle spacing is bounded away from zero and the circle radius is bounded above and below near the passage. The three \(-a,0,a\) points on such a bounded arc have a uniformly nonzero triangular area locally. Their limiting positions still determine a genuine circle. This also justifies continuation of the frame and the angle lifts used in the radius estimate.

## The plane cannot meet the other end inside this radius band

For completeness we record the slightly enlarged error budget in the R1052 moving-plane estimate required here. Set \(q=(R',v_n)\) and
\[
 M=\begin{pmatrix}v_E&v_F\\-R\omega_F&R\omega_E\end{pmatrix}.
\]
The two velocity components orthogonal to \(e_\phi\) are \(q+M(\cos\phi,\sin\phi)^T\). Their squared norm minus one is a trigonometric polynomial uniformly bounded by \(\epsilon+\epsilon^2/(1-\epsilon)<1.050002\,10^{-6}\). The first term in this bound uses the true radial metric. The physical angle interval contains a symmetric interval of half-width \(b=.239\) after recentering the frame. Write its coefficients \(c_0,c_1,d_1,c_2,d_2\). The even quadratic second difference and odd two-angle difference in R1052 give \(|c_2|<.00521,\ |d_2|<.000314\). The even two-end difference and the odd value at \(b\) then give \(|c_1|<.02092,\ |d_1|<.000633\), and \(|c_0|<.0262\). For singular values \(\lambda_1\ge\lambda_2\ge0\) of \(M\), the exact expressions for these harmonics imply
\[
 \lambda_1^2-\lambda_2^2<.01045,\qquad
 |M^Tq|<.0105,\qquad |q|^2+\tfrac12(\lambda_1^2+\lambda_2^2)>.9738.
\]
At \(\lambda_1=.2\) one would have \(\lambda_2>.171,\ |q|<.062\), incompatible with the last inequality. By the actual decrease of \(r\) on the final .20, the radius band forces \(R\) to drop by more than .180 there. At an intermediate point \(|q|\ge |R'|>.90\), hence \(\lambda_2<.0105/.90\), and \(\lambda_1<.103<.2\). Continuity excludes \(\lambda_1\ge .2\) anywhere. Now \(|q|^2>.9738-.04\) and \(\lambda_2<.0105/\sqrt{.9338}\), so that \(\lambda_1<.103\) everywhere. The norm of the second row of \(M\) is \(R|n'|\). Consequently
\[
 \int_0^L|n'|\,du
 <\frac{.103}{.96}\int_0^L\frac{du}{r}<1.224<1.248 .
\]
The actual endpoint plane angle gives the contradiction. A finite-difference estimate for the endpoint angle or a Gaussian curvature bound for the candidate was not needed.

The slack above the README tolerance gives a direct separation in physical first derivatives. For any \(F\) with \(\|g(F)-g_*\|_{g_*,{\rm op}}\le10^{-6}\) and the prescribed positions, there is no physical family of circular slices \(G\) agreeing with the six positions to \(10^{-6}\) and satisfying \(\|dG-dF\|_{g_*\to{\mathbb R}^3,{\rm op}}\le 2.4\,10^{-8}\) everywhere. Otherwise its metric error would be at most \(10^{-6}+2\sqrt{1+10^{-6}}(2.4\,10^{-8})+(2.4\,10^{-8})^2<1.05\,10^{-6}\).

The theorem uses the actual analytic material metric and the R1042 terminal data; the finite-model transfer needs only the same normalization and the six stated position tolerances, together with the circular-slice hypothesis whose consequences are being tested. The circle comparison does not imply that a noncircular slice has nonzero torsion. A noncircular planar curve also changes this angular shape. The free Cartesian terms in the full Run129 and Run130 physical fields can realize such changes. Their remaining metric, curvature, same-input and whole normal-tube obligations are independent of this exclusion.

The full sector geometry, the actual cap foot interval, the physical triangle comparison, and the radial integral used above are given in R1052, fixed Git blob **2ee91c1b2c1a276ee4c7bf87397bef06abb45120**, 17457 bytes, SHA-256 **6601126a59783a2307f19a30859f635fbce0f7ca0c74f81607ed118edb3e1f38**.
