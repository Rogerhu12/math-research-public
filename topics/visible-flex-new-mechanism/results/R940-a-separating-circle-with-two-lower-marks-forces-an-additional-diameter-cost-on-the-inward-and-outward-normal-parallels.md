# A separating circle with two lower marks forces an additional diameter cost on a closed surface of positive reach

Let \(M=\partial\Omega\) be a closed embedded \(C^2\) sphere with reach at least \(r>0\), with bounded solid \(\Omega\) and outward unit normal \(N\). Let it contain the circle
\[
 P=C+aU,\qquad e\cdot C=h,\qquad |e|=|U|=1,\quad U\perp e.
\]
Assume \(N(P)=cU+s e\), where \(c=\cos\gamma>0,\ s=\sin\gamma\). Choose marks \(P_1,P_2\) in different components of \(M\) cut along the circle. For \(0<d<r\), write
\[
 P_i^d=P_i-d N(P_i),\quad O=C-ds e,\quad h_d=h-ds,\quad b=[a-(2r-d)c]_+ .
\]
If both marks satisfy \(e\cdot P_i^d<h_d\), and \(a<(2r-d)c\), then the support of the complete initial solid satisfies
\[
 \boxed{\quad \max_{X\in\overline\Omega} e\cdot X\ \ge\
          h+r(1+s)+2d.\quad}                                      \tag{1}
\]
The same conclusion holds when a central planar hole survives, provided that \(b<r-d\) and \(|P_i^d-O|>b\) for both marks. The hard circle alone also supplies the inner-ball bound \(h+r(1-s)\). To convert either support bound to a diameter lower bound, subtract the projection of any actual point of the solid. This applies to an initial surface without prescribing a metric on its two filling pieces.

## Circle sections of the rolling balls

The true inward parallel \(M_d=\{P-dN(P):P\in M\}\) is an embedded sphere. Its reach is at least \(r-d\), since its two open normal strips of that radius are contained in the original normal tube. It is \(C^2\) as a regular level of the signed distance in the open tube. The transported circle has radius \(a_d=a-dc>0\) and height \(h_d\). The original normal curvature of the circle in its tangent direction has magnitude \(c/a\), giving \(a\ge rc\). The transverse height derivative on the circle has magnitude \(c\) for a unit transverse tangent.

Write \(A_\pm=a\pm rc\). The inward tangent balls of radius \(r\) at the original circle give balls of radius \(r-d\) inside the eroded solid, with centers \(C+A_-U-rs e\). The open balls are disjoint from \(M_d\). On the plane \(e\cdot X=h_d\) their sections have radius \((r-d)c\). Every point at radial distance \(\rho\) from the circle axis with \(A_--(r-d)c<\rho<a_d\) is covered. If \(a<(2r-d)c\), this includes the center of the plane.

The centers \(C+A_+U+rs e\) of the original exterior tangent balls lie at distance at least \(r+d\) from every \(X\in M_d\). Indeed the open \(d\)-ball about \(X\) is inside \(\Omega\). The sections of these larger forbidden balls in the same plane have radius \((r+d)c\); they exclude \(a_d<\rho<a+(2r+d)c\). In particular a point of \(M_d\) in this plane with \(\rho<A_+\) is either on the transported circle or in the central disk of radius \(b\). The origin case at equality of the first threshold is covered by the latter alternative.

If some point \(X\in M_d\) with \(e\cdot X\ge h_d\) reaches the cylinder \(\rho=A_+\), the exterior ball center at its own azimuth gives
\[
 |e\cdot X-(h+rs)|\ge r+d .
\]
Its lower alternative lies below \(h_d\), since \(s<1\). The upper alternative and the inner \(d\)-ball at \(X\) give (1).

When the inner plane disk is completely covered, take the component of \(M_d\) leaving the circle on the high side. Its specified mark is below \(h_d\). A path inside this component from a sufficiently near high point to that mark meets the plane again. It cannot meet the transported circle. Its first return has \(\rho\ge a+(2r+d)c>A_+\). It therefore crosses \(\rho=A_+\) while still above the plane.

## A small central hole also cannot carry the separation

Assume instead that \(b<r-d\) and both transported marks lie outside the closed ball of radius \(b\) about \(O\). If the high side never reaches \(\rho=A_+\), choose regular heights \(h_d+\epsilon\) decreasing to \(h_d\). The high part of \(M_d\) at radial distance less than \(A_+\) has no boundary on that cylinder above the chosen height. Its boundary at the regular height has one circle close and isotopic to the transported separating circle. Every other boundary component lies in the planar disk about \(O+\epsilon e\) of radius \(b+o(1)\). To see this, the regular transverse height derivative gives a product neighborhood of the original circle. Outside it, compactness and the plane exclusions just proved force all limiting points at or inside \(A_+\) into the central disk. The boundary has finitely many circles at each regular height by compactness and regularity.

Choose \(\epsilon\) so that the central disk has radius \(b'<r-d\) and its closed spatial \(b'\)-ball misses both marks. For any such central level circle, contract it linearly in the plane to its disk center, then apply nearest-point projection to \(M_d\). At parameter \(t\), the distance to \(M_d\) is at most \(tb'\), measured from its starting point on the circle. The projected point remains within \((1-t)b'+tb'=b'\) of the disk center. Thus this contraction is continuous and avoids both marks. The entire high part also misses them. Its boundary would consequently make the original separating circle zero in the first homology of the twice-punctured sphere, contrary to the two marks being on opposite sides. This proves (1). The usable offset range from the small-hole test includes
\[
 0<d<\min\{r,\,[r(1+2c)-a]/(1+c)\}
\]
whenever the stated mark conditions hold.

## Six actual receiving circles

For the [two positive exits](R940-two-different-positive-rims-on-one-nonminimal-radial-metric-disk-fit-a-true-static-lid-with-large-all-rigid-marked-motion-and-a-full-thickness-hard-window.md), choose \(r=.99\), strictly below both necessary radii inferred from the initial hard diameter. For the [four smaller Enneper collars](R940-four-off-axis-conical-receiving-collars-satisfy-the-whole-hard-ball-and-diameter-budgets-and-lengthen-all-cross-material-chords.md) use \(r=.463\), below the initial two-hard-point diameter divided by ten, as in the [shortening proof](R940-a-shortening-separating-collar-cannot-be-closed-between-two-distant-hard-pieces-under-the-required-normal-radius.md). Each pair of low marks may be chosen as the upper pole and the lower bottom center. Their transported heights along \(e\) are \((H-d)\sin\alpha\) and \((-2g_L-e_L+d)\sin\alpha\), where \(\alpha\) is the elevation of \(e\). Both are strictly below \(h-ds\) in every row. The true bottom disk contains the point at horizontal distance \(\ell\) opposite \(e_h\), and \(g_L\ge r_s\). Thus
\[
 D_0\ \ge\ h+r(1+\sin\gamma)+2d+\ell\cos\alpha+(2r_s+e_L)\sin\alpha.
\]
All rows use the fully covered inner-disk case \(a<(2r-d)\cos\gamma\). The larger positive-exit lids have \(\ell>2.010,\ r_s=1.002,\ e_L=.001\). The smaller Enneper lid has \(\ell=.9426,\ r_s=.47005,\ e_L=.0004\).

| Circle radius \(a\) | \(\gamma\) (radians) | \(h\) | \(\alpha\) | \(r,d\) | Complete \(D_0\) lower bound |
|---:|---:|---:|---:|---:|---:|
| 1.090 | .060 | 5.590 | \(22^\circ\) | .99, .875 | \(>11.0040\) |
| 1.096 | .0042 | 5.486 | \(32^\circ\) | .99, .875 | \(>10.9972\) |
| .60 | .65 | 2.678 | \(22^\circ\) | .463, .09 | \(>4.8274\) |
| .63 | .55 | 2.678 | \(22^\circ\) | .463, .09 | \(>4.7892\) |
| .59 | .45 | 2.678 | \(22^\circ\) | .463, .09 | \(>4.7486\) |
| .62 | .72 | 2.678 | \(22^\circ\) | .463, .09 | \(>4.8525\) |

One can reproduce the strict decimals by taking \(3.14159265358979<\pi<3.14159265358980\) and alternating sine and cosine Taylor bounds through degree 15 and 16 on \([0,.73]\). The left endpoint is used for the sine lower bound on its increasing range and the right for the cosine lower bound on its decreasing range. The two larger circles are incompatible with the proposed \(D_0\le10\), and the four smaller circles with \(D_0\le4.6503936\). The same two larger center planes with a nearly cylindrical \(a=1.004,\gamma=0\) maintain the strict inner cover and still force \(D_0>10\). These are obstructions to completing the indicated separating circles and hard components in the proposed diameter budgets. The previously certified hard disks, lids, open collars and their relative ball inequalities retain their original scope.

### The hard lid rules out enlarging the diameter budget

In both hard lid designs a nonempty open meridian interval of the rounded outer rim has arclength turning speed exactly \(1/r_s\). Its planar meridian normal equals the surface normal there: the other tangent is the horizontal tangent of a parallel support curve. The normal curvature in the meridian direction therefore has magnitude \(1/r_s\). Any closed \(C^2\) completion has reach at most \(r_s\). The required reach-to-diameter ratio then imposes \(D_0\le10r_s\) even when no separate diameter budget is imposed. For the two positive-exit lids this upper bound is \(10.02\), and for the four Enneper lids it is \(4.7005\). Each is strictly less than every corresponding lower bound in the table. Consequently all six specified hard-piece-plus-separator inputs fail the required ratio for every closed completion with the stated topology and orientation. A later independent argument also closes the original coaxial hard-disk/lid placements, with no circular separator assumption. [Forced initial neck point and 24 directed lower bounds](R940-the-complete-static-lid-forces-a-free-surface-point-in-a-narrow-radial-window-and-two-short-intrinsic-chords-regardless-of-the-joining-annulus.md)
