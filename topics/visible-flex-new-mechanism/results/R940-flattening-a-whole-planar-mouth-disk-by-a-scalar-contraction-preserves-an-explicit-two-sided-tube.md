# A whole planar mouth disk can be flattened or reflected with an explicit two-sided tube

Let the closed-surface rim and true scalar disk be as in the [two-radius mouth theorem](R940-a-planar-mouth-of-inradius-below-two-tube-radii-has-a-canonical-scalar-disk-and-a-sharp-height.md), with reach at least \(r\), inradius \(a<2r\), normal \(N=e\) along the rim, and scalar \(f\). Every open normal layer of the **entire disk** at \(|\lambda|<r\) projects horizontally inside the same plane aperture \(B\). Extend it by its exterior plane, with the same coorientation. The resulting sheet has reach at least \(r\). Its scalar contraction \(f_s=sf,\ 1\ge s\ge0\), is a real continuous bending to the planar disk; continuing to \(s=-1\) gives the reflected endpoint with the same marked Gram. The two-sided reach of the complete sheet stays at least
\[
 \underline r=\begin{cases}r,&a\le r,\\
                    \sqrt{a(2r-a)},&r<a<2r.\end{cases}                  \tag{1}
\]
The material labels here are the unique plane coordinates of the true disk theorem. With a flat open rim collar the exterior join is \(C^2\); tangency alone gives a \(C^{1,1}\) join. Smooth input can be used when a \(C^2\) material parametrization in these particular labels is needed.

## The original normal tube stays in its own aperture

Write \(p=x+f(e+N)\), \(t=N\cdot e\), \(d=\operatorname{dist}(x,\Gamma)\). The two-center inequality in the disk theorem gives \(d^2\ge2r^2(1-t)+2f^2(1+t)\). Subtract \((r+|f|)^2(1-t^2)\) from this lower bound. The remainder is \([r(1-t)-|f|(1+t)]^2\). Consequently
\[
                     (r+|f|)|N_h|\le d.                                 \tag{2}
\]
The horizontal projection of \(p+\lambda N\) is \(x+(f+\lambda)N_h\). It belongs to \(B\) for all interior \(x\) and \(|\lambda|<r\), strictly by (2) when \(N_h\ne0\), and directly otherwise. Rim normal lines are vertical. Every original cap normal is unique within the disk tube, because it was taken from a single true closed surface. The normal layers of the exterior flat sheet stay over the exterior plane, so none interfere with this tube. The entire extension is proper and embedded. At a nearest foot its distance vector is normal, hence the normal injectivity gives its stated reach. Its globally oriented signed distance is 1-Lipschitz.

## A change of world height and signed distance

In \(\mathbb R^3\times\mathbb R\) use the signed-distance graph \((Y,\ell)\), with \(\ell\) the signed distance at the real spatial point \(Y\). Let \(Z=Y\cdot e\) and \(b\ge0\). Keep the two horizontal coordinates and set
\[
 Z'=\cosh b\,Z+\sinh b\,\ell,\qquad
 \ell'=\sinh b\,Z+\cosh b\,\ell .
\]
Differences of graph points satisfy \(|\Delta Y|^2-(\Delta\ell)^2\ge0\), and this quadratic expression is invariant. For each old cap foot the line \((p+\lambda N,\lambda)\) is on the graph when \(|\lambda|<r\). Its image is again a line of the form \((p'+\lambda'N',\lambda')\) with a unit direction \(N'\), where
\[
   \lambda'=(\cosh b+\sinh b\,t)\lambda+\sinh b\,p_z,\qquad
   N'_h=N_h/(\cosh b+\sinh b\,t),\quad
   N'\cdot e=(\sinh b+\cosh b\,t)/(\cosh b+\sinh b\,t).
\]
The intermediate sphere-center point on this line with \((Z,\ell)=(f,-f)\) becomes \((e^{-b}f,-e^{-b}f)\) at the same horizontal \(x\). Thus the new zero foot \(p'\) is exactly the surface reconstructed from \(f_s=e^{-b}f\) and \(N'\) is its true normal. This also follows by inserting \(s\nabla f\) in the disk formulas. The zero layer is regular: its planar positive square-root factor is \(I-\alpha A_f\), where \(\alpha=s^2(1+|\nabla f|^2)/(1+s^2|\nabla f|^2)\in[0,1]\), and both \(I\) and \(I-A_f\) are positive definite.

The earlier weighted-center inequality also gives
\[
 rt-|p_z|
   =(r-|f|)(1+t)-r
   \ \ge\ \frac{4r^2-d^2}{2(r+|f|)}-r
   \ \ge\ r-d .
\]
The last step uses \(|f|\le d/2\). The entire interval
\[
      |\lambda'|<r\cosh b+(r-a)\sinh b
\]
therefore pulls back to \(|\lambda|<r\) at every foot, including on the exterior plane. If two transformed centers coincided in space with unequal signed parameters, their difference would have strictly negative invariant square, impossible on the original signed-distance graph. If their signed parameters too were equal, injectivity of the linear transformation and of the old tube identifies the two old feet. This proves full normal injectivity. Minimizing over \(b\ge0\) yields (1). The limit \(s=0\) is the plane itself; the scalar formula gives convergence in \(C^1\) and the normal converges in \(C^1\) on compact \(C^2\) graph charts. The half \(s\le0\) follows by reflection and reversal of coorientation. At every permitted \(\lambda'\) the horizontal position is inherited from a true old tube center, so containment in the original aperture holds throughout. Also \(\max|p_{s,z}|=2|s|\max|f|\), attained at a maximum of \(|f|\) where its gradient is zero.

For a closed receiver this is a sufficient replacement rule when the other material has a flat rim collar and its normal layers have been checked against the swept cylinder. For example it suffices that every other non-collar normal center at \(|\lambda|<\underline r\) over \(B\) lie outside \([-2\max|f|-\underline r,\,2\max|f|+\underline r]\) in height. The reach of an arbitrary unchanged part of a closed receiver must still be combined with this clearance. The [two physical graph disks on the same closed sphere](R940-paired-moving-disks-on-one-thick-closed-sphere-match-the-full-endpoint-curvature-distribution-above-thirty-percent-amplitude.md) instead use a joint normal-layer bound for overlapping projected apertures.

## A finite metric obstruction for the scalar contraction itself

Let \(0\le s<1\) and suppose the two true disks at \(f\) and \(sf\), with these common plane labels, have relative Gram error at most \(\epsilon\) from one target. Set \(\Lambda=\sqrt{(1+\epsilon)/(1-\epsilon)}\) and \(\eta=\Lambda-1\). Their positive square-root matrices commute since they are \(I-A_f\) and \(I-\alpha A_f\). For each eigenvalue \(A\) of \(A_f\) this gives
\[
             (1-\alpha)|A|\le\eta(1-A)\le\eta(1+|A|).
\]
If \(1-s^2>8\eta\), then wherever \(|\nabla f|\le1\) one obtains \(|A|\le4\eta/(1-s^2)\). Put \(F=\max|f|\). Start at a maximizing point and take a plane segment to a nearest rim foot, of length \(\le a\), contained in \(\overline B\). Until the gradient norm first reaches 1 or \(|f|\) first falls to \(F/2\), the Hessian has norm at most \(K/F\), where \(K=8\eta/(1-s^2)<1\). It starts with zero gradient. In the first case \(F\le Ka\), and in the second integrating twice gives \(F\le a\sqrt K\). For \(F=0\) the disk is already flat. Direct differentiation of the real position formula in the scalar parameter gives \(|\partial_s p_s|=2|f|/(1+s^2|\nabla f|^2)\). Therefore
\[
       \sup_x|p_1(x)-p_s(x)|
            \le 2a\sqrt{8\eta}\sqrt{(1-s)/(1+s)} .
\]
If \(1-s^2\le8\eta\), the simpler bound is \(2(1-s)F\le8a\eta\). At one ppm these imply displacement below \(0.002829D_0\), using \(2a\le D_0\) for a rim on the initial closed surface. A movie going all the way to the reflected cap must also pass its flat midpoint. At \(s=0\), the stronger direct bound \(\|A_f\|\le\eta\) in the same argument gives \(F\le a\sqrt{2\eta}\) for \(2\eta<1\). Its reflected endpoint then differs by at most \(4F\le2D_0\sqrt{2\eta}\), also below \(0.002829D_0\) at one ppm. These numerical obstructions apply to the displayed material clock, whereas (1) and the construction concern the actual world tube.
