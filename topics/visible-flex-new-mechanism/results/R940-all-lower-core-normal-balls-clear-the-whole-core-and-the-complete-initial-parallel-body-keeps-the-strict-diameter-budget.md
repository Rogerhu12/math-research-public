# All lower-core normal balls clear the whole core, and the complete initial parallel body keeps the strict diameter budget

For the unchanged thin-lid/raised-core input, every ordinary outward core normal on the lower stationary pieces and the true lower inner quarter admits a radius-\(S\) exterior ball against the whole assembled core, where
\[
R=.4999,\qquad r=.4997,\qquad S=R+r=.9996.
\]
Together with the previously proved top, floor and curtain directions, this leaves the two edge normal cones as the remaining global core-ball issue.

Independently of that remaining reach issue, the complete radius-\(R\) parallel body, and hence every physical piece already constructed, has initial diameter
\[
D<4.993657.
\]
The diameter proof uses a convex enclosure, not an assumed global tube. It preserves strict room for both \(r>.1D\) and the original marked-distance lower bound.

## Exact lower core and the reference convex body

Write \(a=1.04,\ell=1.041,r_s=.5002,\tau=.0005,e=.002\), with eccentricity .05 and support-smoothing width .0002. Let the actual quarter satisfy
\[
w'=\cos\gamma,\qquad d'=\sin\gamma,\qquad
0\le\gamma'\le1/r_s,\qquad
w(L)=d(L)=g,\qquad r_s\le g\le r_s+\tau.
\]
Set \(p_0=a-g-R>0\). The original filled stationary lower body is convex; denote its inward parallel body at distance \(R\) by \(K_b\). This is a reference solid for the proof. It does not insert a physical cap across the actual aperture.

The top of \(K_b\) is at \(z=-R\). Its flat top contains the disk of radius \(a\), since the original planar support is at least \(\ell>a\). All its ordinary outward normal directions support this convex body.

The actual added lower inner core quarter is
\[
C_l(l)=((a-w-R\sin\gamma)e_\rho,\ d-R\cos\gamma),
\qquad N_l=(\sin\gamma\,e_\rho,\cos\gamma).
\]
It forms the upper boundary of a bulge above \(z=-R\), inside radius \(a\). Over \(\rho\le p_0\), close this lower bulge at the joining disk \(z=g\); that disk is internal when the upper core is joined. Its other upper boundary is the graph
\[
z=f_l(\rho)=2g-f_0(\rho),\qquad p_0\le\rho\le a.
\]
The full lower core is \(K_b\) together with this bulge. The upper core lies at or above the raised floor \(f\ge f_0\) for \(\rho\ge p_0\), and above the joining height \(g\) over the central disk.

The [convex-corridor proof](R940-the-entire-raised-core-is-vertically-ordered-and-its-floor-and-curtain-have-global-exterior-ball-certificates.md) established a global radius-\(S\) rolling ball in
\[
\Omega=\{(\rho,z):\rho\ge p_0,\ f_l(\rho)\le z\le f_0(\rho)\}.
\]
The corridor is closed under increasing radius. All the balls used there have positive coordinate along their radial ray, so the three-dimensional rotation and radial-translation arguments apply to their entire interiors.

## Inner-quarter sources already have their full global ball

For a source on \(C_l\), its proposed exterior center is
\[
C_l+S N_l=((a-w+r\sin\gamma)e_\rho,\ d+r\cos\gamma).
\]
This is precisely the lower inward-shifted boundary of \(\Omega\). Its entire open radius-\(S\) ball lies in the corridor: it is above \(f_l\), below \(f_0\), and has no point over \(\rho<p_0\). Thus it misses both the full lower core and the full upper core.

At the vertical neck endpoint the same statement follows by the continuous closed-ball limit. No finite graph slope at \(p_0\) is assumed.

## A global two-quarter inequality for the outer upper roll

The only lower stationary directions for which convex support of \(K_b\) alone does not immediately exclude the added bulge are the flat top and the outer upper quarter.

At an outer-upper-quarter source of turning angle \(\gamma\), the proposed exterior center has height
\[
z_B=-d_\gamma+r\cos\gamma
\]
and radial coordinate at least
\[
\rho_B\ge\ell+w_\gamma+r\sin\gamma.
\]
The latter uses the true planar support bound \(\ell\); a support derivative or eccentric displacement can only increase the norm relative to this scalar lower bound.

Take an arbitrary target point of the inner lower quarter, at turning angle \(\beta\). Minimizing over the complete target azimuth reduces exactly to aligned radial distance, because \(\rho_B>\ell>a\). The resulting squared distance is bounded below by \(|\Delta|^2\), where
\[
\begin{aligned}
\Delta_\rho&=\ell-a+w_\gamma+w_\beta+r\sin\gamma+R\sin\beta,\\
\Delta_z&=-d_\gamma-d_\beta+r\cos\gamma+R\cos\beta.
\end{aligned}
\]
The actual curvature ramps are retained. Differentiating with respect to the source quarter arclength gives
\[
\frac{d}{dl_\gamma}|\Delta|^2
=2(1+r\kappa_\gamma)
  [\Delta_\rho\cos\gamma-\Delta_z\sin\gamma].
\]
For any two angles in \([0,\pi/2]\), the integrand \(\cos(\alpha-\gamma)\) is nonnegative. Since \(dl\ge r_s\,d\alpha\),
\[
\begin{aligned}
w_\gamma\cos\gamma+d_\gamma\sin\gamma&\ge r_s\sin\gamma,\\
w_\beta\cos\gamma+d_\beta\sin\gamma
&\ge r_s[\sin(\beta-\gamma)+\sin\gamma].
\end{aligned}
\]
It follows that
\[
\begin{aligned}
\Delta_\rho\cos\gamma-\Delta_z\sin\gamma
&\ge(\ell-a)\cos\gamma
 +2r_s\sin\gamma+(r_s+R)\sin(\beta-\gamma)\\
&\ge(\ell-a)\cos\gamma+(r_s-R)\sin\gamma\ge0.
\end{aligned}
\]
The target-arclength derivative is likewise nonnegative, with final lower bound
\((\ell-a)\cos\beta+(r_s-r)\sin\beta\).
Thus the minimum occurs at the two initial flat endpoints:
\[
|\Delta|^2\ge(\ell-a)^2+(R+r)^2>S^2.                 \tag{1}
\]
This is a whole-domain two-quarter proof, without a meridian grid.

For a flat-top source of arbitrary radius \(\rho_B\ge a\), set \(\gamma=0\) and replace \(\ell\) by \(\rho_B\). The same calculation gives distance at least \(S\), allowing the physical seam tangency.

The joining disk \(z=g,\rho\le p_0\) is also safe: its closest radial target is its boundary circle, already represented by \(\beta=\pi/2\). The bottom disk of the bulge is part of \(K_b\), which the proposed ball misses by convex support. Its entire boundary is therefore absent from the open ball. The ball center is outside the bulge, so a segment from it to a purported interior intersection would have to cross that boundary inside the ball. This excludes the full bulge, not just its upper curve.

## The remaining lower stationary normals

The vertical side and lower outer quarter have nonpositive vertical normal component. Their inward-core support coordinate in the planar normal direction is at least
\[
\ell+w-R\sin\gamma\ge\ell+(r_s-R)\sin\gamma>\!a.
\]
For the lower outer quarter,
\[
C_z=-2g-e+d_\gamma+R\cos\gamma\le-g-e<-R.
\]
The inequality follows because \(2g-d-R\cos\gamma\) decreases to \(g\). Every bulge point has height at least \(-R\) and planar normal coordinate at most \(a\). Hence it lies strictly on the inner side of the source support plane. The same argument covers the vertical side. The bottom flat direction supports both the convex reference body and the entire bulge. Therefore all these proposed radius-\(S\) balls clear the full lower core.

To clear the upper core, first take any flat-top, outer-roll or side source. Its center has radius at least \(a\) and height at most \(r\). Start from the corridor ball centered at \((a,r)\), the lower flat endpoint. Every point of this old ball has positive radial-ray coordinate at least
\[
a-S>p_0
\]
because \(g>r\). Rotate its center ray to the new center, translate outward, and translate downward. Every point's actual radius increases and its height decreases. Since \(f_0\) is nondecreasing, the translated ball remains below \(f_0\le f\), and never reaches \(\rho<p_0\). It misses the entire upper core.

For a bottom-flat source, the top of the proposed ball is
\[
-2g-e-r+S=-2g-e+R<-R<g.
\]
It therefore clears the upper core directly. All ordinary lower-boundary sources are now accounted for.

## A full diameter enclosure that does not assume reach

Let \(H\) be the convex hull of all prescribed hard pieces and all their required inward radius-\(r\) balls from the [certified thin window](R940-a-complete-thin-eccentric-hard-window-widens-the-actual-core-with-all-finite-directed-bounds.md). Its completed directed proof gives
\[
\operatorname{diam}H\le4.992856227711459<4.992857.
\]
The [neck cone proof](R940-the-raised-core-has-a-complete-directed-curvature-cover-and-its-true-rotational-neck-adds-no-new-finite-ball-defect.md) puts every new lower-quarter inward \(r\)-ball in this same \(H\).

Write \(\delta=R-r=.0002\), and define \(A=H+\overline B_{2\delta}\). At any hard or neck physical point, replacing its inward \(r\)-ball by its inward \(R\)-ball moves its center by \(\delta\) and increases its radius by \(\delta\). Thus every such \(R\)-ball lies in \(A\), and
\[
\operatorname{diam}A<4.992857+4\delta=4.993657.        \tag{2}
\]

Let \(Q\) be the union of radius-\(R\) balls centered on the actual raised radial floor core. Every curtain center is a vertical convex combination of its upper-rim and floor-rim centers. Every other core boundary point is on the hard core, lower inner quarter, floor, or these two rims. A compact solid lies in the convex hull of its boundary. Consequently
\[
K+\overline B_R\ \subseteq\ \operatorname{conv}(A\cup Q). \tag{3}
\]
This only uses the explicit boundary pieces and convexity of the enclosure. It does not use an already established tube, nor does it introduce a virtual floor at the central axis.

The remaining diameters in (3) have substantial room. The exact input gives the following deliberately coarse bounds:

| Center set | Radial coordinate | Height |
|---|---:|---:|
| Raised-floor core | \(<1.58\) | \(.5<z<1.8\) |
| Upper hard inward \(r\)-centers | \(<1.58\) | \(.9<z<2.83\) |
| Lower hard inward \(r\)-centers | \(<1.093\) | \(-.504<z<0\) |

For the first radial bound use
\(p+2Rp/(1+p^2)+p^3/3<1.58\) at \(p=q\), together with the explicit planar annulus and its boundary/domain. More directly, the entire planar domain lies in its boundary's convex hull and the boundary norm is at most \(q+A_q+B<1.58\). The floor height is bounded by
\[
f\le2g+R+\tfrac52(.16)(.6)
 \left(\frac{1.58-.55}{.6}-\tfrac12\right)
\le1.7933<1.8.
\]
Its lower bound is \(f\ge g\ge r_s>.5\). The two upper-hard height bounds follow from its exact inward-center formula, and the lower-hard bounds follow from \(g\le.5007\), the support bound \(\ell+c+.0002\), and the original quarter formulas.

The hard physical points are already contained in their own inward \(r\)-balls. Therefore, for distances from \(Q\) to \(A\), it is enough to consider the listed hard inward centers with radius \(r+2\delta\). The radius sum is exactly
\[
R+r+2\delta=1.
\]
It follows that
\[
\begin{aligned}
\operatorname{diam}Q
&<\sqrt{3.16^2+1.3^2}+1<4.42,\\
\sup\operatorname{dist}(Q,A_{\rm upper})
&<\sqrt{3.16^2+2.33^2}+1<4.93,\\
\sup\operatorname{dist}(Q,A_{\rm lower})
&<\sqrt{2.673^2+2.304^2}+1<4.53.
\end{aligned}
\]
Convex combinations do not enlarge these pairwise upper bounds. Combining them with (2) proves
\[
\operatorname{diam}(K+\overline B_R)<4.993657.         \tag{4}
\]
Every actual offset patch and fan lies in that parallel body, so (4) bounds the complete physical initial image as well.

The unchanged original material witnesses satisfy
\[
\delta_{\rm mat}\ge2(.865766)^2=1.499101533512,
\]
while
\[
.3D<1.4980971,\qquad .1D<.4993657<r=.4997.
\]
These are genuine strict size and marked-motion budgets for the full initial geometry, not just for the prescribed hard pieces. They do not establish the common metric, full nonlocal reach, or a large unmarked shape change.

## What remains in the core geometry

No old physical field, numerical fit or completed interval cover was repeated for these conclusions. The proof uses the exact quarter formulas, the completed hard-hull certificate, the completed floor/corridor certificate and the exact new inequalities above.

All ordinary smooth core-boundary directions now have their full exterior radius-\(S\) balls. The two actual edge normal cones still require the remaining global edge-pair argument. Only after that step may the complete parallel-body construction be used to infer its reach. A subsequent \(C^2\) modification must pay its explicit diameter, reach and witness changes, and the fixed-metric motion remains an independent requirement.
