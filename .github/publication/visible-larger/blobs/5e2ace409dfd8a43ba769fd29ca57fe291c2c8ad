# R1062. Eliminating the full time interval from the normal-ball comparison of the registered two-piece spheres

The Run125 and Run131 registrations admit an exact test over every physical phase, for each fixed pair of spatial points and each sign of the source normal. The test uses two scalar products of planar vectors. The remaining variables are the actual spatial coordinates on the two original compact pieces. The same-piece terms, the largest absolute principal curvature and the coincidence test have equally direct descriptions. These statements concern the image as a set. The material Gram tensor still depends on the material angular labels.

## 1. Two static pieces and the actual half turn

Write \(Q(\alpha)=R_z(\alpha)\), \(0\leq\alpha\leq\pi\), and let \(S\) be the fixed rotation carrying the horizontal disk into the physical tilted grip disk. In Run125 this is the specified rotation about the \(y\) axis. In Run131 it is the stored Bishop endpoint frame constructed from the normalized quaternion and the final fixed yaw. In the exact-real interpretation of the rotation formulas \(S\) is orthogonal with determinant one. No solution of the unknown metric equations is required for this fact.

Call \(A\) the union of the closed grip disk and the static fitted annulus at zero phase, and \(B\) the rest of the closed surface. Thus \(B\) includes the exterior upper plate, the entire rounded side and the entire lower plate, including its marked subpatches. The common outer rim of \(A\) is a horizontal circle about \(e_z\) inside the original exterior plate. The actual registration matrices are
\[
 T_\alpha=S(Q S Q^\top)^\top
          =S Q S^\top Q^\top,\qquad
 H_\alpha=T_\alpha Q=S Q S^\top .
\]
Here and below \(Q=Q(\alpha)\). The active annulus at a fixed material \((r,\psi)\) is \(H_\alpha F_{\rm ann}(r,\psi-\alpha)\). After allowing all material labels on the annulus this is the set \(H_\alpha F_{\rm ann}\). The grip disk as a marked set of points is fixed by the original world prescription. As an unmarked disk it is invariant under \(H_\alpha\), a rotation about its normal through its center. The outer piece is \(T_\alpha B\). Consequently
\[
 H_\alpha^\top F_\alpha(M)= A\ \cup\ Q(-\alpha)B.                 \tag{1}
\]
In Run131 the top-disk parameter is \(u=r/R(\psi)\). The circular annulus is the entire set between two fixed physical radii for every angle, so changing the angular coordinate in the annular image still yields the entire original annulus. The actual elliptic roof outside that annulus belongs to \(B\).

At the common circle a point with original angle \(\gamma\) on \(A\) meets the point of \(B\) with original angle \(\gamma+\alpha\bmod 2\pi\). They represent the same point of the glued surface at this phase. Their physical normals agree by the two-jet match to the planar rim. In applying (1), all incidences and orientations are taken from this actual gluing. Each inner disk point, annular point and cap point is kept in its owning piece. A point on the common boundary can be tested from either side with the same oriented unit normal.

Each piece retains its original second fundamental form up to its isometry and the indicated change of parameters. Therefore the continuous maximum of the absolute principal curvatures on the *whole* surface is constant in \(\alpha\). The same holds for the supremum of each ordered normal-chord ratio whose two points belong to \(A\), and for the corresponding supremum on \(B\). A fixed finite angular grid in material labels can report different curvatures at different phases. It samples different points on the same spatial annulus.

## 2. An elementary half-circle minimum

For a fixed center \(c\), a fixed target \(y\), and an orientation \(h\in\{-1,+1\}\), put \(R_h(\alpha)=Q(h\alpha)\). Use subscripts \(p\) and \(z\) for the horizontal vector and the vertical scalar. Set \(J(y_x,y_y)=(-y_y,y_x)\) and define
\[
 U=c_p\cdot y_p,\quad V=h\,c_p\cdot J y_p,\quad
 M(U,V)=
 \begin{cases}
   \sqrt{U^2+V^2},& V\geq0,\\
   |U|,&V<0 .
 \end{cases}
\]
Then
\[
 \min_{0\leq\alpha\leq\pi}|R_h(\alpha)y-c|^2
 =|y_p|^2+|c_p|^2+(y_z-c_z)^2-2M(U,V).                       \tag{2}
\]
Indeed the only angular term in the scalar product is \(U\cos\alpha+V\sin\alpha\). If \(V>0\), its maximum is at the allowed critical angle \(\operatorname{atan2}(V,U)\in(0,\pi)\). If \(V<0\), that maximum lies outside the allowed arc and the two endpoint values are \(U,-U\). If \(V=0\), the same endpoint rule gives the displayed norm. If \(U=V=0\), every angle gives the same result. This includes a point or center on the axis. Formula (2) retains the direction of the actual half-turn. Completing the circle can change the answer when \(V<0\).

## 3. Both material orders, both normal signs

Let \(a\in A\), \(b\in B\) with the actual unit normals \(n_a,n_b\) to the static pieces. For a proposed radius \(R>0\) and sign \(s=\pm1\), let
\[
 {\cal B}(x,y,n,h,s,R)=
 |y_p|^2+|c_p|^2+(y_z-c_z)^2-R^2-2M(c_p\cdot y_p,h\,c_p\cdot Jy_p),
 \qquad c=x+sRn.                                               \tag{3}
\]
The exact minimum over time of the signed-ball margin for the center on \(A\) is
\[
 m_{A\to B,s}={\cal B}(a,b,n_a,-1,s,R).
\]
For the center on the rotating \(B\), rotate the entire comparison back to \(B\)'s static frame, including the center and its normal. The target runs in the positive direction. Its exact minimum is
\[
 m_{B\to A,s}={\cal B}(b,a,n_b,+1,s,R).
\]
These are four potentially different minima. The critical angles generally differ by material order, normal sign, source and trial radius. A single phase minimizing the separation of the two surface points need not minimize any prescribed offset-center distance. No minimization over \(\alpha\) remains in these four expressions.

For a directed pair in one piece with displacement \(d\), the corresponding margin is the static quantity \(|d|^2-2sR n\cdot d\). If \(d\ne0\), nonnegativity for both signs is equivalent to \(2|n\cdot d|/|d|^2\leq1/R\). Equations (1)–(3) are thus a complete division of *all* finite-separation ordered tests on the closed sphere, including grip-to-annulus, cap-to-cap, lip and lower-face tests. Same-piece tests include points on different charts belonging to the same piece.

For fixed labels and a unit source normal the spatial check has a simple squared implementation in exact arithmetic. Write
\[
 L=|y_p|^2+|c_p|^2+(y_z-c_z)^2-R^2,\quad
 U=U(R),\quad V=V(R).
\]
All three functions are affine in \(R\), since the term \(R^2|n|^2\) cancels. If \(V\geq0\), (3) is nonnegative precisely when \(L\geq0\) and \(L^2\geq4(U^2+V^2)\). On \(V<0\) the two necessary and sufficient inequalities are \(L-2U\geq0\) and \(L+2U\geq0\). Thus one can also describe the whole allowed radius interval for a fixed spatial pair through affine and quadratic inequalities with their branch signs. Squaring without the sign of \(L\) would include false intervals. Keeping the unsquared expression works across an axis or branch boundary.

## 4. Embeddedness, the seam and the nearest-point conclusion

The same formula with \(R=0\) tests cross-piece positions for coincidence at any phase. For continuous embeddedness one must show both static pieces are embedded and that the only actual coincidences are points identified on the common circle. At \(R=0\) this is particularly transparent. Coincident points require equal heights, equal horizontal radii and an admissible angular alignment. If both radii vanish the angles do not enter. Distinct materials mapping to the same position must be handled before interpreting the chord quotient.

For the glued seam the allowed common point gives \(|d|=0\) and margin exactly zero for all \(R\) at its phase. Requiring a strictly positive minimum over the *closed product* of the two pieces would disqualify every legitimate glued circle. Use nonnegative signed margins and handle the matched diagonal separately. In particular all limiting cross-seam pairs near the same circle point must still be estimated with the actual common \(C^2\) chart, or by an inequality valid up to and including the diagonal. Merely omitting a collar around the circle leaves genuine ordered pairs unpaid. At any smooth point the limiting ratio along a material curve tangent to \(v\) is \(|\mathrm{II}(v,v)|/\mathrm I(v,v)\). A small strict curvature reserve can help in a quantitative local estimate together with control of the continuous two-jet and of the local chart. It supplies no bound for distant pairs by itself.

Suppose the family has the stated compact embedded \(C^2\) gluing, every distinct ordered pair in each static piece satisfies its two static inequalities, and (3) is nonnegative for every cross-pair in both orders and signs. Then every phase has reach at least \(R\). To see this, if \(z\) has a nearest point \(p\) at distance \(0<t<R\), stationarity on the closed regular surface gives \(z=p+st n_p\) for one sign. For any other point \(q\ne p\), write \(d=q-p\). Then
\[
 |q-z|^2-|p-z|^2
 =(1-t/R)|d|^2+(t/R)\bigl(|d|^2-2sR n_p\cdot d\bigr)>0 .
\]
Compactness gives existence of a nearest point. Uniqueness now holds throughout the required open tube. This proof also treats the boundary-circle representatives because the surface after gluing has no boundary. One can instead retain distinct ordered chord inequalities as the explicit normal-ball goal.

## 5. What the Run125 normal-budget worker actually returned

Source `df04d8ca30c062ea1990ee8da3f406cae061da2d`, public run `46314558856`, attempt 1, normal-budget job `141508366512`, PID `2635`, scientific exit 0, official success. The complete terminal primary is `notes/run125-two-height-finite-static-spheres-normal-budget-46314558856-1.json`, 58131 bytes, SHA-256 `fa01ec26c70b8d8a7e5e2f787b4bed86a135c6d085afe5ffee368960d7e7e6e3`, Git `87a1af4292e50844adc96d17d34b43c018bdc40e`. The initial diameter, macro bound, finite extrema, phase of each extremum, returned phase count and seven mesh identities are under `/scientific_documents/terminal/record`. The family returned all its original 69 terminal phases.

Its own initial finite-mesh diameter was \(9.597336211503956\). Its coefficient-based initial whole-image diameter upper formula, evaluated by ordinary floating point, returned \(D_{\rm up}=9.676848200835243\). With this more demanding value the trial radius is
\[
 R=.03D_{\rm up}=.29030544602505729,\qquad 1/R\simeq3.444647744960618 .
\]
The greatest returned finite inverse normal chord was \(3.4397139655193034\) at phase \(1.3744467859455345\); the largest finite absolute principal curvature was \(3.4368802460051047\) at phase \(2.356194490192345\). Against \(D_{\rm up}\) these give finite normalized radii \(0.030043030724276255\) and \(0.03006780130583143\). Against the measured mesh diameter the respective radii are \(0.030291931157248986\) and \(0.030316906958062186\). Thus the finite tests exceeded the requested \(0.03\) in this family. The measured maximum original own-metric discrepancy was still \(0.06873934225904116\).

No prior measurement evaluated (3) throughout the spatial material-coordinate products or certified the seam neighborhoods. The worker's normalized quaternion and trigonometric evaluations use ordinary floating point; a transfer requiring outward enclosures of the actual stored finite inputs, normals, rotation identities, diameter and extrema must pay those errors explicitly. In Run131 the fixed frame comes from a normalized quaternion polynomial and yaw; exact normalized real evaluation gives the rotation used in (1). The finite library evaluations alone are not such enclosures. The Run125 stored coefficients are required to apply a spatial interval proof to its specific fitted normal-budget word. A different reconstructed word has its own identity and proof obligations.

The Run132 dynamical correction varies the actual annular shape with phase in world coordinates. Its full-time checks require that changing geometry. Equations (1)–(3) apply to its independently reconstructed *static-orbit baseline* only.

## Sources

- Run125 world and cap registration, `r1028_whole_registered_static_sphere.py` Git `87f2c704f7727fb6e442cdcdb04ec55267ceac3f`, and `r1028_elliptic_grip_and_registered_caps.py` Git `75721af05f52018e4219f04d4d85d1f2b58b8997`.
- Run131 held frame and closed geometry, `r1036_wide_closed_world.py` Git `a095c4ba439a6ae29a9c9b426cf1487bc6ff7213`, and `r1036_wide_sphere_geometry.py` Git `128e4119c8c1413e94215cb70fe872902b8c03e1`.
