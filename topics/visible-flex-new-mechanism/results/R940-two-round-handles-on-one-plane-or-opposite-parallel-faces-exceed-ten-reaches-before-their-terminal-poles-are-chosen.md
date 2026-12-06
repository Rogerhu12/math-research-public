# Two restrictions on using paired round handles to enlarge the marked motion

Consider an embedded \(C^2\) sphere of diameter \(D\) and reach at least \(r>0\). A round flared inlet starts on a planar material face at a circle of radius \(b\) and ends at a vertical cylinder of radius \(a\), where vertical means the outward normal direction of the inlet face. In meridian arclength write
\[
 -R'=\cos\phi,\quad Z'=\sin\phi,\quad 0\le\phi\le\pi/2,\qquad
 \phi(0)=0,\quad\phi(S)=\pi/2 .
\]
Flat portions, nonmonotone changes of \(\phi\), and an inward collar preceding the main flare are allowed under these hypotheses. The continuation has an actual round cylindrical pipe of radius \(a\). Two disjoint flared openings of this kind on the same plane with the same outward normal force \(D>10r\). Two such openings facing in opposite directions on overlapping projections of parallel planar faces also force \(D>10r\) when both pipes make at least a right-angle outward bend. This prevents using two reflected copies of the [eccentric closed handle](R940-an-eccentric-stationary-shell-and-a-rotating-closed-handle-have-a-whole-unit-normal-tube-and-a-large-unmarked-diameter-change.md) to meet \(r=0.1D\). The argument uses the actual initial shape; subsequent cap motions and the material metric play no role.

## Two openings on one face

The curvature radii of a surface of reach at least \(r\) imply \(a\ge r\) on a straight cylinder and \(|\phi'|\le1/r\) on its meridional flare. Therefore
\[
 b-a=\int_0^S\cos\phi\,ds\ge r\int_0^S\cos\phi\,\phi'\,ds=r .
\]
The inequality is strict when the meridian meets a genuine planar open collar in \(C^2\). Its initial curvature vanishes and \(\cos\phi\) is positive there. In particular \(b>2r\).

For each point \(p\) of either circular lip with outward normal \(n\), the bounded solid enclosed by the surface contains the closed ball centered at \(p-rn\) with radius \(r\). This follows by taking a limit of interior tangent balls of radii \(r'<r\). The diameter of the solid equals that of its boundary. Let \(d\) be the center distance of the two disjoint inlet disks. The two far lip points along their center line are separated horizontally by \(d+b_1+b_2\). Their interior balls have the same displacement of the centers. Hence
\[
 D\ge d+b_1+b_2+2r\ge2(b_1+b_2)+2r>10r .
\]
The outer shell may be arbitrarily shaped. Only the two real flat rims and their inward rolling balls are needed.

## Opposite parallel faces

If the projections of two oppositely facing planar open patches share a point, their separation \(d\) is at least \(2r\). Otherwise the interior normal segments from the corresponding two boundary points meet at their midpoint at distance \(d/2<r\), where both would have to be unique feet. The condition applies to the overlapping plate portions in the reflected double-handle proposal.

The same meridional comparison gives \(Z(S)-Z(0)\ge r\int\sin\phi\,\phi'\,ds=r\). Let a vertical straight length \(L\ge0\) precede the curved pipe. Write \(\theta\) for the angle of its planar centerline tangent from the outward vertical, and assume that before reaching its first horizontal tangent \(0\le\theta\le\pi/2\). On the inner meridian of a regular radius-\(a\) tube, a nonnegative centerline curvature \(\theta'\) gives principal curvature magnitude \(\theta'/(1-a\theta')\). Thus \(\theta'\le1/(a+r)\); negative values satisfy the same upper bound directly. The centerline rises by at least
\[
 \int\cos\theta\,ds\ge(a+r)\int\cos\theta\,\theta'\,ds=a+r .
\]
At the horizontal tangent the transverse ring has a point \(a\) further outward. One side of the object consequently projects at least \(2(a+r)+L\) beyond its planar face. A genuine \(C^2\) bend from a straight pipe gives a strict centerline inequality, since \(\theta'=0\) initially where \(\cos\theta>0\). A positive straight length also suffices for strictness. If the straight segment is reduced to zero, a \(C^2\) junction from the circular flare forces the initial centerline curvature to vanish: the flare's meridional curvature is independent of the angular label, while the two opposite tube meridians have opposite signed curvature for nonzero initial bend.

Adding the projections on both sides and the separating distance gives \(D> d+2(a_1+r)+2(a_2+r)\ge10r\) under these smooth joins. This is already strict on the first two horizontal cross sections. Bending the ends back down, shortening the noses, or changing the terminal axial phases leaves these two material circles present.

For oblique planar openings one still has the necessary size bound
\[
 D\ge 2r+\operatorname{diam}\big(\,(C_1-rn_1)\cup(C_2-rn_2)\,\big),
\]
where \(C_i\) are the actual lip circles. This follows from the same interior balls and does not assert exclusion of every oblique arrangement.
