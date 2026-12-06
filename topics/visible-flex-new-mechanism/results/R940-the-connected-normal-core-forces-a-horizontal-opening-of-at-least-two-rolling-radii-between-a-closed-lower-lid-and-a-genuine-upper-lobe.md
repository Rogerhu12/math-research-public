# A horizontal opening between two thick sides must have radius at least twice the rolling radius

Let a proposed closed embedded \(C^2\) surface have reach at least \(r\). A prescribed stationary lower shell is a closed convex body with a planar top from which an open horizontal circular disk of radius \(a\) at \(z=0\) has been removed. The material surface still has its entire horizontal collar outside that opening. Write \(N=e_z\) there, extending either consistent orientation to the closed surface. The retained lower surface bounds a full convex body before the hole is removed. Assume its signed parallel surfaces exist through \(r\), with a flat top at their corresponding signed height, and that it contains a bottom patch for which moving into the body by \(r'+\varepsilon\) reaches a point below the top and inside the lower inward parallel solid, for every \(r'<r\) and sufficiently small \(\varepsilon>0\). The positive top-to-bottom thickness greater than \(2r\) and the two horizontal flats give this explicitly for the bodies below. Suppose the attached upper surface contains an actual point whose height exceeds \(2r\). Then
\[
 a\ge 2r .
\]
This is a closed-body requirement on any free bridge, including bridges that fold below the plane.

To prove it, fix \(a/2<r'<r\) and use signed distance for the chosen orientation. The open set on its negative side at distance greater than \(r'\) is connected. In fact the whole side is path connected, and a connecting path can be pushed, wherever necessary, along the unique tubular normals to a fixed slightly deeper level \(-r''\), with \(r'<r''<r\). The short end paths needed to return to the original endpoints also stay at distance greater than \(r'\). This argument works if this side is the unbounded one as well.

The retained inward parallel lower shell with its disk removed ends on the radius-\(a\) circle at \(z=-r'\). Attach the vertical radius-\(a\) cylinder up to \(z=r'\) and its closing horizontal disk at that height. These three pieces form an embedded sphere. The lower parallel bound is entirely in \(z\le-r'\), meets the vertical cylinder only on its boundary, and has disk topology after the original top disk is taken out. Every point of the resulting barrier is disjoint from the open negative core. This holds on the lower parallel surface by its native signed distance \(-r'\), on the cylinder because its points lie within \(r'\) of the original rim, and on the closing disk because every disk point lies within \(a<2r'\) of the positive signed circle. Points in the open negative core have distance strictly greater than \(2r'\) from this positive signed circle, by the 1-Lipschitz property of signed distance. A negative-core point near the true lower bottom lies inside the barrier. The high upper point moved into the same negative side by \(r'+\varepsilon\) is above the barrier's highest height \(r'\), whatever its normal direction. This contradicts connectedness. Taking all \(r'<r\) proves the claim.

The barrier also gives necessary positions for interior balls. Its vertical cylinder can be continued from \(-r'\) to any level \(z_0\in(-r',3r')\), provided a negative-core point lies above that level. Every point on the open part of the cylinder has distance below \(2r'\) from the positive rim centers. Any core path from the lower test point to the high one must therefore hit the closing disk. At its intersection the cylindrical radius satisfies
\[
 \rho\le a-\sqrt{(2r')^2-(z_0-r')^2}.
\]
For a fixed interior height that continues to satisfy the upper-point condition, passing to \(r'\uparrow r\) yields a center of a closed ball of radius \(r\) on the chosen side, inside the indicated disk. Compactness holds in the finite horizontal disk and signed distance is continuous. In particular at \(z_0=r\) the center lies within horizontal distance \(a-2r\) of the hole axis. Paths and centers can vary with time; the quantifier is for each true surface individually.

A simpler projection argument gives the weaker threshold \(a>r\) even if only suitable points outside the small ball are known on both sides. For \(a\le r\), a point of the planar filling disk has distance at most \(a-|p|\) from the surface. In the equality case \(a=r\) the center cannot have the prescribed rim as a nearest point, since the radial displacement is tangent to the surface there. Its distance is therefore strictly less than \(r\) as well. Projecting the disk by the unique nearest point fills the material rim inside the ball of radius \(a\). Deleting a material point outside this ball from each side makes this impossible on a sphere.

## Actual windows separated by this requirement

The official first horizontal-lid calculation was **47616460114**, job **145977594280**. The [source](../scripts/r940_fit_the_true_enneper_polar_disk_to_a_horizontal_hole_in_a_broad_eccentric_rolled_plate_using_both_compulsory_ball_hulls.py) is commit **db52ebeb279809e87a71ac397c0dde24172a8b6b**. It used a true radius-\(q\) Enneper disk at height \(H\), a complete eccentric circular top plate with a cylindrical side and a convex quarter-roll of radius strictly greater than \(r\), and a true flat bottom. Its upper-cap metric, each constituent's own open normal strip, all six inter-piece signed-ball comparisons, and initial marked displacement were examined before any free bridge was fitted. The geometric bounds for the hard curves alone can genuinely pass. At \(q=.87,H=2.275,r=.49,a=.45\) and eccentricity .08, the directed 81,920-cell cover gives hard hull diameter below 4.89786, inter-piece clearance above .005628, and marked displacement above 1.47373. This opening has radius below one rolling radius. Another directed case at \(q=.86,H=2.225,r=a=.48\) gives hard diameter below 4.79255, clearance above .004658, and marked displacement above 1.44019. Both violate the stronger necessary threshold above. The new condition explains why pairing the already separated hard patches and their convex hulls was insufficient. Artifact **15973098613**, 3,547,292 bytes, SHA-256 **34260a6712cfd1eb7a5f07bb9df74e16b97711f34b06e0923f43aea202c1f4b6**, saves the original parameter table and all selected directed outputs. The new search enlarges the actual aperture and changes the lower planar support while retaining the characteristic end.

## A broad true static support which costs very little horizontal diameter

Let \(\ell>a\) and \(c>0\). Use the planar \(C^4\) support function
\[
 h(\theta)=\ell+\eta_\delta(c\sin\theta)
\]
with the smooth maximum from [the original hard shape](R940-a-single-complete-Enneper-disk-and-a-broad-obliquely-truncated-lower-sphere-have-a-common-thick-waist-window-and-a-large-marked-phase-motion.md). Its radius of curvature is \(\ell+\eta(t)-t\eta'(t)+\eta''(t)c^2\cos^2\theta\ge\ell\). Its region \(\Omega\) contains the two radius-\(\ell\) disks centered at zero and \(ce_y\), and is contained in their convex hull plus \(\delta B^2\). On open angular arcs it has genuine circular boundary centered at each of those two centers. The stationary top occupies \(\Omega\) except for the concentric hole \(B^2(0,a)\).

Connect the whole outer edge of this top to a flat bottom using a round roll. Its meridian is \(w'=\cos\gamma,\ z'=-\sin\gamma\), with starting values zero. During the first quarter the curvature ramps from zero to \(1/r_s\) over length \(\tau\), stays constant for length \(\pi r_s/2-\tau\), and decreases symmetrically back to zero over a final length \(\tau\). Each ramp uses \(3x^2-2x^3\) for normalized arclength \(x\). The turn is exactly \(\pi/2\) and endpoint radius increment and depth agree, say \(g\). The integrals of the residual speed \(1-r_s\gamma'\) over the quarter give \(r_s\le g\le r_s+\tau\). Continue along a genuine vertical cylinder of length \(e\), then take a reversed quarter to the bottom plane at depth \(2g+e\). With \(h_{\Omega}+h_{\Omega}''\ge\ell\), the signed meridian at distance \(d\) has radius increment \(w+d\sin\gamma\) and height \(z+d\cos\gamma\), where \(|d|\le r<r_s\). Its height decreases strictly along each curved quarter, and \(w-r_s\sin\gamma\ge0\), by differentiating on the first quarter and reflecting on the second. Each horizontal circle is a convex parallel of \(\partial\Omega\). At fixed height the support derivative with respect to signed distance is \(1/\sin\gamma>0\), and the planar top and bottom have their usual disjoint parallel planes. The whole closed lower body therefore has reach at least \(r_s\) (strict signed offsets for \(|d|<r_s\)). Its true side contains an open circular cylindrical patch with axis \(c e_y+\mathbb R e_z\). Such a cylinder axis has only finitely many possible congruent copies in an initial compact completion, since distinct cylinders of its radius intersect in sets of area zero and each copy has fixed positive area. Hence its horizontal offset relative to the true upper saddle center and its principal axes detects a noncongruent phase in every open interval for a coaxial moving upper disk.

The entire stationary convex body lies in
\[
 \big[\big(\operatorname{conv}(B^2_\ell(0)\cup B^2_\ell(ce_y))+(\delta+\tau)B^2\big)
       \times[-r_s-e-2\tau,-r_s]\big] + r_s B^3 .
\]
Indeed subtracting \(r_s\) times the meridional normal leaves horizontal residual at most \(\tau\) on either quarter, and the residual vertical interval follows by reflecting about the middle vertical level. The support bound applies to the filled flats as well. Its diameter is at most \(\sqrt{[2(\ell+\tau+\delta)+c]^2+(e+2\tau)^2}+2r_s\). Against an upper pole offset point \(p\) with \(p_z>0\), the farthest relative norm is at most
\[
 r_s+\sqrt{[\ell+\tau+\delta+\max(|p_h|,|p_h-c e_y|)]^2+(p_z+r_s+e+2\tau)^2}.
\]
Add \(r\) when \(p\) is a mandatory upper interior-ball center. Every signed lower point whose material label is outside the bottom flat has \(\rho\ge a,\ z\le j r\); bottom points are at \(z=-2g-e-jr\). These give six simultaneous hard-piece clearance tests against the Enneper disk through every phase without replacing the convex-body diameter by a sum of unrelated radii.

## Exact attained displacement of the coaxial hard labels

Let \(A=q^2,\ x=q-q^3/3>0\), and let the true static section at height \(-g-e\) have convex hull containing the disk of radius \(L=\ell+r_s\) about the phase axis. At the quarter turn the upper hard labels \(\pm q,\pm iq\) retain their horizontal coordinates \(\pm xe_x,\pm xe_y\), while relative heights \(+A,-A\) are exchanged. For any \(Q\in O(3)\) and any translation, set \(d=Q_{zz}\) and let \(E\) be its maximum material error. Looking only at the range of vertical error over both opposite pairs gives
\[
 2E\ge2A(1+d)+x(|Q_{zx}|+|Q_{zy}|)\ge2A(1+d)+x\sqrt{1-d^2}.
\]
For \(d\ge(4A^2-x^2)/(4A^2+x^2)\) this yields \(E\ge 2A\). In the remaining interval compare a member of the upper pair with new height \(H+A\) and a stationary lower-circle support point to obtain
\[
 2E\ge (H+g+e)(1-d)+A(1+d)+L\sqrt{1-d^2}.
\]
This last expression is concave in \(d\), so checking its two endpoints suffices. In particular, if \(T=H+r_s+e\ge2A\) and
\[
 (T-2A)x^2+2AxL\ge4A^3,
\]
every rigid motion has error at least \(2A\). The identity attains \(2A\) on the whole prescribed hard pair, since the upper horizontal coordinates are unchanged everywhere at the quarter turn and \(|\Re z^2|\le q^2\), while the lower body is fixed. The unknown bridge can increase this displacement. A strict excess above the material threshold persists over an open phase interval, where the saddle and cylindrical-axis comparison gives a simultaneously different unmarked image.
