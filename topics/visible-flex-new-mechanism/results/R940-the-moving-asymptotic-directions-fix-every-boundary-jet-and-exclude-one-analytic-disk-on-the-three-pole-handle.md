# Moving asymptotic directions fix every boundary jet of the common metric on two real arcs

Take the [three-pole handle with the two widened flat shoulders](R940-a-fixed-flat-region-of-area-over-008735-on-the-thick-moving-three-pole-handle.md). On its unaltered constant-longitude screw edge \(s=s_0\) there are **two fixed material intervals** on which even one-sided smooth, merely tangent-plane-matched fillings must share every boundary jet with the analytic screw continuation. A single connected spatially real analytic disk, analytic up to the first of these seams, cannot complete this particular handle. This conclusion allows a jump of the transverse second fundamental coefficient in the initial matching conditions and requires no differentiability in movie time. A sequence of single disks with a uniform spatial analytic radius and bounds cannot converge to the common metric either.

The second interval can always be read on the original negative bank. The first remains free on both original banks: in units \(4\pi/768\) it is \([316.8,336]\), outside the two new flat wings, the four earlier sets of outlets, the tongue between cells 622 and 696 and the crossing preparation. A multi-piece or smoothly nonanalytic disk remains possible.

## Actual edge data

Write \(K_c\) for the positive radial metric coefficient in the revised screw formula and \(K_G\) for Gaussian curvature. In \(\eta=s+L(w)\), \(d\rho=\sqrt{K_c}\,dw\) the old metric is \(j^2d\eta^2+d\rho^2\). Use the actual normal \(N\) chosen with \(X_s\times X_w\). For the unit edge tangent \(T\),
\[
 y_h(w)=\langle dN(T),T\rangle
       =\frac{N_w\cdot X_w}{|X_w|^2},
 \qquad
 -K_G=\frac{j''-j'K_c'/(2K_c)}{j K_c}.
\]
The [directed calculation](../scripts/r940_locate_the_asymptotic_crossings_and_the_boundary_curvature_fixed_at_every_material_point_of_the_three_pole_screw.js) uses the actual two signed pitch endpoints, \(-.245,1.557\), and the entire interval between them. It partitions pitch into 1024 cells to bound the endpoint values below and partitions each indicated latitude interval into 256 cells for its curvature bound.

| \(w/\pi\) interval | \(y_h\) at left end, all pitches | \(y_h\) at right end, all pitches | Lower bound for \(-K_G\) throughout |
|---|---|---|---|
| [1.60,1.79] | [.05647,.62671] | [−.77169,−.13384] | .25986923 |
| [3.24,3.50] | [−.90187,−.03453] | [.65462,.91649] | .13981813 |

For each fixed pitch there is a zero of \(y_h\) inside each interval. The true normal derivative along the edge is common to any tangent-plane-matched, \(C^2\)-to-the-edge filling. With the standard second form \(II=-dN\cdot dX\), put \(a=II(T,T)=-y_h,\ b=II(T,U)\), where \(U\) is the conormal pointing from the old side to the new one. At a zero of \(a\), the new Gaussian curvature must be \(-b^2=K_G\), whatever its transverse normal curvature. Thus the two quantitative negative bounds hold on the new side at points of the actual seam at **every** pitch.

More is true with the quantifiers exchanged. The same code encloses the entire fixed latitude intervals at the two true pitch endpoints:

| \(w/\pi\) interval | \(y_{-.245}\) throughout | \(y_{1.557}\) throughout |
|---|---|---|
| [1.65,1.75] | [−.53731,−.05468] | [.11384,.56009] |
| [3.28,3.37] | [.08291,.61135] | [−1.00514,−.58047] |

Consequently **each** material point on either of these arcs becomes asymptotic at some pitch, while at every fixed pitch its zeros in arclength have empty interior. For the latter fact \(y_h(w)\) is real analytic in \(w\), including across the removable moving double zero of the signed vertical derivative. It is nonzero at the endpoints of the corresponding larger interval by the first table.

## One-sided smooth continuations

Here is the local argument in a form which does not require analytic regularity of the new side. Assume the new sheets are smooth up to their common edge, induce a single time-independent metric there and on the adjacent new material, and match the true boundary positions and oriented tangent planes. Identify arclength \(x\) and use signed intrinsic Fermi distance \(u\) across the edge, counting \(u>0\) on the new side. The old comparison below is always the true analytic **continuation** into positive \(u\), not a reflection across \(u=0\). Fermi chart identification is material because the new metric is fixed. Use
\[
 g=du^2+J(x,u)^2 dx^2,\quad T=J^{-1}\partial_x,\quad U=\partial_u,
 \qquad II=\begin{pmatrix}a&b\\b&c\end{pmatrix}.
\]
The boundary curve and plane fix \(J=1,\ J_u=-\kappa_g,\ a,\ b\) there. Reversing the provisional orientation on the new side, if necessary, aligns its normal with the old one. Denote its common Gaussian curvature by \(\widetilde K\). The intrinsic Jacobi identity, Gauss and the two Codazzi equations are
\[
 J_{uu}=-KJ,\qquad K=ac-b^2,\qquad
 a_u=\frac{b_x+J_u(c-a)}{J},\qquad b_u=\frac{c_x-2J_u b}{J}.
\]

At any given \(x\) take a pitch at which \(a=0\). Gauss pins \(\widetilde K(x,0)=K_G(x,0)\). At each fixed pitch the same equation then identifies \(c\) first where \(a\ne0\) and, by *spatial* continuity on the arc, also at its zeros. This identifies \(J_{uu}\). Suppose that all normal derivatives of \(a,b,c\) through order \(n-1\), and the corresponding metric derivatives, have been identified as functions on the open edge. The two Codazzi equations determine \(\partial_u^n a,\partial_u^n b\) from these lower traces and their tangential derivatives. In \(\partial_u^n(ac-b^2)\) the only remaining new quantity is \(a\partial_u^n c\). At the pitch with \(a=0\) it drops out, fixing the common \(\partial_u^n\widetilde K\) for all pitches at this \(x\). Division by \(a\) followed by spatial continuity at fixed pitch determines \(\partial_u^n c\), and \(J_{uu}=-KJ\) determines \(\partial_u^{n+2}J\). This proves the induction for every integer \(n\). Tangential derivatives are taken only on the interiors of the two swept arcs. No bound or continuity of high jets with respect to pitch was used.

The Gauss–Weingarten equations, with the shared boundary position and frame, now give equality of all one-sided jets of the Fermi-coordinate world maps as well. In particular a common modification of the intrinsic curvature which differs from the screw arbitrarily close to the interior of one of these arcs must have zero difference to **every** order at the seam. A smooth cutoff supported away from the seam is compatible with this conclusion.

## Why one spatially analytic disk fails

Suppose the entire remaining disk in each pose is one connected regular real analytic surface in its interior and has a real analytic extension up to the interior of the first swept seam. Equivalently here one may impose one-sided analytic graph germs across that seam. The old edge is analytic by latitude and its arclength parameter is analytic. On an analytic graph its inward normal geodesics from that edge give analytic Fermi charts by the ordinary differential equations for geodesics. The preceding jet identities therefore give an open part of the disk exactly coinciding with the actual extended screw in each pose.

At any fixed nonzero pitch there is an ambient infinitesimal screw motion \(V(p)=\Omega\times p+v\), obtained by differentiating the longitudinal screw motion. The component of \(v\) parallel to \(\Omega\) is nonzero. On the coinciding patch \(V\) is tangent. The tangency condition \((\partial_1X\times\partial_2X)\cdot V(X)=0\) extends by the real analytic identity theorem across the connected interior of the disk and, by continuity, to its other matched boundary points.

On the original rigid negative polar sphere the retained full cap has, for example, an open free small-circle arc at \(\beta=86^\circ,\ 5^\circ<x<20^\circ\), in the [actual expanded sector table](../scripts/r940_join_the_positive_elbow_to_a_relocated_pole_by_a_normal_ribbon_on_a_half_ellipse.js). Use the interiors of these angles so the rounded junction endpoints play no role. On an outer disk boundary built with the earlier narrower \(88^\circ\) cap the identical argument applies to that cap's genuine small-circle arc. The three-pole handle has one complementary boundary, so the analytic disk would have to meet this same sphere along that arc. If \(P\) is its center, the tangency condition on the sphere is \(V(P)\cdot N=0\), since \((\Omega\times N)\cdot N=0\). Normals of an open non-great latitude arc span three-space. But \(V(P)\) has the nonzero axial component of \(v\). This contradiction excludes a single analytic disk. It also excludes an analytic face extending from the swept seam all the way to such an arc, even if other faces are allowed elsewhere.

## Fixed refinements

There is a corresponding restriction on approximating caps. For example, fix a material disk with a finite analytic atlas extending to the swept seam, a positive definite static comparison metric, and uniformly bounded holomorphic extensions of all candidate **world position maps** to fixed complex neighborhoods of these charts. Assume each refinement retains the two physical seam data, including the polar tangency, and its relative metric error tends to zero throughout all these poses. On a compact exhaustion of the finite charts, simultaneous normal-family extraction for a countable dense set of pitches gives one-sided analytic limiting immersions. Their first forms are the same metric and their seam data still match. Rank two follows from the positive static metric. The bounds imply uniform real jet bounds of each order on smaller neighborhoods; the common intrinsic Fermi coordinates preserve such bounds after narrowing the swept interval.

The jet induction works using only those dense pitches: for each \(x\) approach an asymptotic pitch by members of the dense set. At order \(n\) the remaining term \(a\partial_u^n c\) tends to zero by the uniform jet bound. Thus all jets agree with the screw at the retained pitches. One nonzero pitch already contradicts polar tangency on a connected analytic disk. Uniform spatial polynomial degree in a fixed chart is one special case when the maps have a common bound on a real open subset, by finite-dimensional norm equivalence. This does not bound the error of an individual simulation. It excludes convergence with the stated uniform analytic controls; internal nonanalytic seams, smoothly flat changes and loss of complex-neighborhood bounds remain possible.

## Two returning characteristic arcs on the true material

The asymptotic directions here can be followed over complete arcs, including where they touch and cross a bank. In the screw orthonormal frame \(e_s=j^{-1}\partial_\eta,\ e_\rho=\partial_\rho\), let \(q=II(e_s,e_s)\), \(m=II(e_s,e_\rho)=h\omega/j^2\). A branch of the asymptotic equation in the original \((s,w)\) coordinates is
\[
  \frac{ds}{dw}=V_h(w)=\frac{\sqrt{K_c}}{j}\frac{-m+\sqrt{-K_G}}q-L'(w).
\]
This uses the same sign of the normal as the physical frame checker. The [whole-interval transport calculation](../scripts/r940_bound_two_returning_asymptotic_arcs_at_the_actual_boundary_of_the_three_pole_screw.js) prices \(q,V_h,V'_h\) on 384 pitch intervals and 192 latitude cells on each bracket, without differentiating in time. For example, put \(k=-K_G,\ U=j'^2/K_c,\ m=h\omega/j^2\). It uses \(q^2=(\omega^2-U)/j^2-m^2,\ U'=2j'jk\), so
\[
  q'=\frac{-U'/j^2+2(j'/j)(m^2-q^2)}{2q}.
\]
The sign of \(q\) is checked using the deflated vertical derivative's prescribed sign; the intervals stay away from its zero. The two unrounded \(q\) lower magnitudes are greater than .08132 and .25828.

On the first bracket \(V'_h\in[-2.88238,-.89084]\), \(V_h(1.60\pi)>.08024\), and \(V_h(1.79\pi)<-.05857\). On the second bracket \(V'_h\in[.36922,2.54814]\), \(V_h(3.24\pi)<-.07265\), and \(V_h(3.50\pi)>.37186\). Hence the primitive has a unique strict maximum on the first bracket and a unique strict minimum on the second. If \(|V'|\le M\) and the end slope magnitudes are at least \(d\), the area of the end slope triangle gives vertical variation at least \(d^2/(2M)\) on *each* side of the extremum. The true longitude clearances therefore exceed .000594 and .001035, respectively.

Fix a smaller positive clearance. Translate the primitive in \(s\) so that its level at that distance from the extremum is \(s=s_0\). Between its two crossings the resulting **single asymptotic arc** lies on the positive side of the given bank on the first bracket and on its negative side on the second. Both crossings are transverse, depend continuously on the pitch, and the longitude excursion is exactly the chosen clearance. These are quantitative calculations in the complete analytic screw immersion. They give actual arcs inside the retained narrow strip whenever the chosen excursion fits its width; the narrow positive bank may in places be internal to the widened tongue. For an otherwise uncertified enlargement beyond the material edge, the excursion must also be below an available positive collar width. The transport alone does not price distant rolling-ball comparisons for the entire displayed longitude clearances.

## How many analytic pieces can meet the prescribed boundary?

There are two more swept open intervals on the original constant-width banks. At \(w/\pi\in[1.10,1.15]\) the signs at the two endpoint pitches lie in \([-.14763,-.07003]\) and \([.19830,.59133]\); on \([3.83,3.91]\) the corresponding bounds are \([.04825,.11738]\) and \([-.24529,-.10789]\). The check intersects the true first normal jet with the deflated jet where available. Both intervals avoid the widened tongue and the crossing preparation. They are therefore present on **both** original banks. The boundary-jet argument applies to each of them.

Take the true version with the [sixteen planar terminal mouths](R940-eight-exact-flat-collars-and-sixteen-planar-ends-on-the-two-original-banks-of-the-three-pole-screw.md). On a terminal planar rectangle keep a small non-straight arc as part of its free boundary, for instance round its outer corners within the planar part. It remains genuinely planar throughout the movie. For nonzero screw pitch, the tangency locus of the screw field on any plane is at most a straight line: if the plane normal is parallel to \(\Omega\), the axial component of \(V\) excludes all its points; otherwise \(p\mapsto N\cdot(\Omega\times p+v)\) has nonzero tangential gradient on the plane. Thus a connected analytic face which has acquired screw tangency at a swept arc cannot meet an open subarc of such a rounded terminal end.

Use latitude order on the intact part of each original bank, starting between the crossing and cell 555, going through 768 and 0, and ending before the crossing at cell 484. The following five free boundary witnesses occur in this order: a planar end on the 555–579 collar; the swept arc in \(3.83\pi\)–\(3.91\pi\); a planar end on the 126–170 collar; the swept arc in \(1.10\pi\)–\(1.15\pi\); and a planar end on the 446–474 collar. The tongues attach to disjoint original intervals, so shrinking their working widths preserves this boundary order. Cutting or rounding a sufficiently short unobserved end changes none of these open witnesses. The other bank has the same list up to reversal. Consequently, on the single boundary of the complementary disk there are four swept arcs with four planar forbidden arcs interleaved.

For a finite, fixed material subdivision into connected analytic disk faces with piecewise regular edges, assume each face is analytic up to any open subarc of a swept seam it meets and matches the physical boundary there as above. At any fixed nonzero pitch, a face touching a swept observation interval is screw-tangent; a face touching one of the selected nonstraight planar observations cannot be screw-tangent. Pick observation points off the finitely many vertices. More generally, \(n\) alternating observations of each of these two kinds force at least \(n+1\) faces. In every face carrying \(k\) first-kind observations join them by a noncrossing tree in that face, touching the outer boundary only at the designated observations. The trees for different faces have disjoint interiors. With \(A\) such faces these trees split the disk into \(n-A+1\) regions. Every region has an open outer boundary interval between consecutive first-kind points, hence contains a second-kind observation on its outer boundary. Second-kind faces cannot cross the trees in the first-kind faces, so there must be at least \(n-A+1\) of them. With \(n=4\) the present rounded-mouth handle requires **at least five** analytic faces under these hypotheses. This is a lower bound for a finite-piece design; it supplies no upper bound on the pieces needed to fill the disk.
