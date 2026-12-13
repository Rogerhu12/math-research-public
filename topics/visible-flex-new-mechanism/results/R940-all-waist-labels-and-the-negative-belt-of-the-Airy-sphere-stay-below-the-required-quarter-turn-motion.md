# All waist labels and the negative belt of the Airy sphere under arbitrary angular shifts

The waist of the [exact nonrotational Airy sphere](R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md) supplies a strict small-amplitude lower bound on marked motion. There is also a sharp upper bound for the **entire waist** using one rigid alignment, uniformly in the angular shift. Together with the certified polar positions and intrinsic meridian length it excludes the entire negative-curvature band as a source of the requested \(0.30D_0\) displacement in that alignment.

### A plane curve estimate with its material clock

Let a convex regular plane oval of perimeter \(2\pi C\) be invariant under reflection in two perpendicular axes through its center. Parametrize it by Euclidean arclength \(s\), with \(s=0\) at the positive first axis. Assume its curvature lies between zero and \(1/r\), and put
\[
              b=\frac{\pi}{2}(C-r).
\]
In an orthonormal frame of the two axes,
\[
 \sup_s \left|c(s)-(r+b/2)\big(\cos(s/C),\sin(s/C)\big)\right|\le b/2 .
                                                               \tag{1}
\]
In particular for **all** pairs of material angles the alignment by the corresponding planar rotation gives a supremum of at most \(b\) over all waist labels. The limit is sharp already at a quarter turn. A horizontal stadium of two radius-\(r\) semicircles and two straight sides of length \(2b\) has major and minor half-widths \(r+b,r\); the one pair of opposite labels at the end axes forces a discrepancy of at least \(b\) under every rigid alignment. This example is \(C^{1,1}\), and can be approximated by smooth strictly convex ovals of the same perimeter and curvature at most \(1/r\) by smoothing its curvature-radius measure in normal angle; for \(b>0\) the positive excess measure can be smoothed with a strictly positive kernel. The case \(r=C\) is the circle.

For the proof scale \(C\) to one, put \(l=\pi/2\), and use the first quadrant, of exact arclength \(l\). Write \(c' =(-\sin\theta,\cos\theta)\) with \(\theta(0)=0,\theta(l)=l\). Integration of \(0\le\theta'\le1/r\) from the two ends gives
\[
 \max(0,(s-b)/r)\le\theta(s)\le\min(l,s/r).
\]
Integrating \(y'=\cos\theta\), with \(y(0)=0\), gives \(y(s)\ge r\sin(\min(l,s/r))\ge r\sin s\). Its upper envelope is \(Y=s\) up to \(b\), followed by \(Y=b+r\sin((s-b)/r)\). We claim \(Y(s)/\sin s\le r+b\). The derivative has the sign of \(W=Y'\sin s-Y\cos s\), vanishing at both ends. Its derivative equals \((Y''+Y)\sin s\). The factor in parentheses is \(s\) on the first part and \(b-(1/r-r)\sin((s-b)/r)\) on the second. For \(0<r<1\) it changes sign exactly once from positive to negative because \(1+1/r>\pi/2\). Thus \(W\ge0\), proving the upper estimate from the endpoint value. Reflect and exchange the coordinates, or run the quadrant in the reverse arclength, to obtain \(r\cos s\le x(s)\le(r+b)\cos s\). The squared errors about the circle in (1) sum to at most \((b/2)^2(\sin^2s+\cos^2s)\). Reflection covers the whole oval.

### One alignment on the actual closed sphere

On the exact sphere \(C=1\), the two material mirrors act as the perpendicular plane mirrors of the waist, and the curvature of this planar geodesic is bounded by the reciprocal of the surface reach. It is strictly convex for the actual small fixed waist amplitude. The certified reference polar parameters are \(z_c>1.034,M>.995\), so the opposed polar labels have distance \(2(z_c+M)>4.058\). Their distance remains \(>4.05\) for the sufficiently small profile preparations and the embeddings sufficiently close to that reference. In particular \(D_0>4.05\) under these choices. [Directed reference and polar coordinates](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md)

Use just \(r=.53\) for a common conservative budget. Equation (1) gives \(b=.47\pi/2\), so any two angular shifts under the same horizontal rigid rotation differ at every waist label by less than \(.18230D_0\). Using the original \(.54\) gives less than \(.17842D_0\). For a family with the given waist perimeter alone this estimate implies that a waist witness to marked motion \(>.30D_0\) requires
\[
          D_0<\frac{(\pi/2)C}{.30+\pi/20}
\]
if \(r\ge D_0/10\). In particular at \(C=1\) the allowed initial diameter would have to be below \(3.437\). This applies to angular relabelings of a fixed world shape; it does not restrict possible changes of the physical waist shape between poses.

Write \(v\) for intrinsic meridian arclength from the waist. Material meridians are geodesics and leave the reflecting plane with the same unit vertical velocity. After the waist alignment just used, the angular separation between the two meridian velocities at distance \(u\) is at most \(\min(2u/r,\pi)\), by the bound on both Euclidean curvatures. Integration adds to the waist error at most
\[
 B_r(v)=
 \begin{cases}
 2r(1-\cos(|v|/r)),& |v|\le \pi r/2,\\
 2r+2(|v|-\pi r/2),& |v|\ge \pi r/2 .
 \end{cases}
\]
In the actual reference the negative interval has \(t\)-length \(a_0<.640\), with \(F>.913\), \(|F'|<.205\). Indeed \(F\) decreases to its certified endpoint and \(|F'(t)|\le a_0^2/2\) by \(F''=tF\), \(F\le1\). The metric formula for \(dv\) gives the upper bound
\[
       \frac{.640\sqrt{1+(1.6\, .205)^2}}{1.6\cdot .913^2}<.506 .
\]
The true sufficiently small metric preparations thus leave both negative halves and their parabolic edges within \(|v|<.51\). Since \(b+B_{.53}(.52)<.30\cdot4.05\), the same rigid alignment fits **every** negative-curvature label, both zero circles, and an adjacent positive collar to the required threshold.

Both poles lie on the axis of the same rigid rotation by the mirror symmetries. The tangential isometry at a pole conjugates material angle rotations to the corresponding physical rotations in its tangent plane, with the sign fixed by continuity from the rotational embedding. At the opposite pole the horizontal reflection gives the same choice. Hence the pole positions and the initial polar meridian velocities agree in the same alignment used on the waist. At an intrinsic distance \(d\) from either pole the discrepancy is at most \(B_{.53}(d)\); \(B_{.53}(.90)<.30\cdot4.05\). Any remaining marked witness for a larger deformation with all of these budgets must involve the material region between the stated collars. For the all-orders perturbations of the small slide, the strict collar inequalities persist by uniform \(C^0\) closeness as their second parameter tends to zero.