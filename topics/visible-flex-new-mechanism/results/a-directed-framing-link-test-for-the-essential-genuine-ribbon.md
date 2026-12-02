# Certifying the genuine closed ribbon framing and its consequence for a carrier torus

Let \(P(s,u)=\gamma(s)+uB(s)\) be the addressed embedded Frenet ribbon, \(|u|\le w\), with \(|\kappa|\le K\), unit torsion and arclength period \(L\). Its two oriented edges \(\beta_\pm(s)=P(s,\pm w)\) are disjoint. If their spatial linking number is nonzero, the core is nonseparating on **every** embedded torus containing this ribbon with its specified physical positions. Indeed a null-homotopic simple core would have two parallel null-homotopic simple edge loops. Their disks in the torus are either disjoint or nested, and in either case one bounds a disk disjoint from the other loop. Their spatial linking would be zero. A simple essential circle on a torus is nonseparating and its cut is a connected annulus. A zero value of this linking invariant leaves open the topology of the marked core on any particular carrier.

## Disjoint homotopy from the true edges to the integer polygons

Use the genuine addressed node cloud \(C_\pm,\nu_\pm\) of inner skin centers and unit normals, so \(P_\pm=C_\pm+r\nu_\pm\). Denote their Euclidean errors by \(e_C,e_\nu\), their positive integer denominator by \(U\), and let \(r_b\) be the exact nearest \(2^{-24}\) multiple to \(r\). Form the stored polygon vertices by rounding \(r_b\) times each integer normal to the nearest integer and adding the integer center on that side. In world units the node error is at most
\[
 e_0=e_C+r e_\nu+|r-r_b|(1+e_\nu)+1/U .
\]
The last expression allows more than the actual \(\sqrt3/(2U)\) Euclidean component-rounding error. With uniform circular grid spacing \(h=L/m\), the entire matched piecewise linear loop has error at most
\[
      e=e_0+(K\sqrt{1+w^2}+w)h^2/8
\]
from the true edge with the same arclength label. The linear interpolation bound follows from \(\|P_{ss}\|\le K\sqrt{1+w^2}+w\) on both closed edge curves, including the final-to-first segment.

Here is a direct component-to-component separation bound for all label pairs, independent of any sampled curve intersections. Write \(d\) for their shorter core arclength. If \(d\le w/2\), first compare the two edges at the same label (distance \(2w\)) and use edge speed \(\sqrt{1+w^2}\) to get \(2w-\sqrt{1+w^2}\,w/2\). If \(w/2\le d\le a\), choose the earlier label as origin in the shorter arclength direction. In the projection onto its oriented tangent, the center chord has absolute component at least \(d(1-K^2a^2/6)\), obtained by integrating \(T(s+t)\cdot T(s)\ge1-K^2t^2/2\). The starting binormal contributes zero and the terminal binormal at most \(wd\) because \(\|B'\|=1\). This gives \((w/2)(1-K^2a^2/6-w)\). For \(d\ge a\) let \(D_f\) be a directed lower bound on the corresponding true center chords. The edge distance is then at least \(D_f-2w\). To compute \(D_f\), the midpoint of opposite true edges at the same label is the true center. Midpoint integer rounding gives its node error \(e_0+1/U\). Two nearest nodes to the long chord have circular separation at least \(a-h\); the exact minimum squared integer chord over all such offsets, after taking a downward square root and subtracting \(2(e_0+1/U)+h\), is therefore a valid \(D_f\). The implementation fixes \(a=1/4\).

Let \(d_*\) be the minimum of the three lower bounds. When \(d_*>2e\), the straight, synchronized homotopy from each true edge to its own polygon never makes the two components meet. Self-intersections during such a comparison would not change the degree of the two-component Gauss map: only a collision between the components could make that map undefined. Thus the integer polygon linking number equals the genuine smooth one.

## Signed count in an exactly regular rational projection

For each proposed triple of integers \((p,q,D)\), \(D>0\), use \((Dx-pz,Dy-qz,z)\). This orientation-preserving linear coordinate change does not change the absolute linking number. Project to the first two coordinates and retain the third as depth. All endpoints and directions are now integral. Exhaustively test every projected pair whose two coordinate intervals overlap, including self pairs. Reject the projected diagram if an edge has zero projected length, adjacent directions are collinear, disjoint-index projected segments have a collinear overlap or an endpoint intersection, any two projected crossing points have the same exact rational coordinates (a triple or higher intersection), or a crossing has equal physical depths. A conservative rejection of a candidate projection is harmless.

For two tested segments \(a+tu,b+sv\) write \(d=\det(u,v)\). A transverse intersection in both open segments requires
\[
 t=\det(b-a,v)/d,\qquad s=\det(b-a,u)/d,\qquad 0<t,s<1.
\]
Compute the sign of the depth difference with the same integer denominator. At a crossing between the two different loops the term used is \(\operatorname{sgn}(d)\operatorname{sgn}(z_a-z_b)\). Reordering the two loops changes both signs, leaving the contribution fixed. The absolute total divided by two is the absolute linking number. For a direct justification, the normalized difference map from the oriented two-parameter torus to \(S^2\) has the north and south poles as regular values in this diagram. Its derivative on either pole's tangent plane has the factor \(\det(u,-v)\), and the two polar charts induce opposite orientations. Thus, up to one global choice of sign, the north contributions and the south contributions are exactly the terms just counted. Each pole computes the same degree, and their combined sum is twice that degree. Only crossings in open edge interiors enter; the projection checks exclude singular-value ambiguities at the polygonal corners and multiple points.

The program reports all rejected rational directions before its first valid diagram, the intercomponent signed count, self and intercomponent crossing totals, and the exact homotopy separation. It makes its essential-core assertion only when the resulting absolute linking number is positive.
