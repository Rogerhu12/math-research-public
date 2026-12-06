# A displaced receiving circle pays the whole future chord budget on an actual hemisphere

**Proved for the larger stationary hemisphere and all upper materials.** Take the \(S=1.55\), \(H=6.08\) body of the [directed hard-pair construction](R940-two-stationary-displaced-hemispheres-and-a-moving-positive-exit-disk-have-directed-full-phase-rolling-diameter-and-rigid-invariant-marked-budgets.md), upper scale \(2.72\), lower center \(o=(0,.62,0)\). The lower material point is \(Q=o+S v\), \(|v|=1\), \(v_z\le0\). For the upper initial point \(P_0(s,u)\) the future \(P_\tau(s,u)\) uses static bearing \(u+\tau\), followed by world yaw \(-\tau\), for \(0\le\tau\le\pi/2\).

Let \(e\) have azimuth \(110^\circ\), elevation \(25^\circ\), \(f=(-\sin110^\circ,\cos110^\circ,0)\), and \(g=e\times f\). Set \(h=6.317\), \(C=h e-1.761 f+2.155 g\), \(a=1.2985\), \(\gamma=-.5406\). The receiving circle and normal are
\[
 X=C+a\,w,\quad n=\cos\gamma\,w+\sin\gamma\,e,\qquad
 w=\cos\theta f+\sin\theta g.
\]
It lies strictly above both initial hard patches in the \(e\) direction. For the upper patch the certified margin is \(>1.3001\); for the lower, \(e\cdot Q\le |o|+S<h\). Write \(P^*=P_0+2(h-e\cdot P_0)e\). Over **every** material \(s,u,v\) and **every** \(\tau\),
\[
 |P^*-Q|^2-|P_\tau-Q|^2>0.0000702 .
\]
To see how this constrains a possible completion, assume the actual material circle separates the two hard patches. Each initial material path between \(P_0\) and \(Q\) crosses its plane at some \(X\). Then its length is at least \(|P_0-X|+|X-Q|\ge|P^*-Q|\). The future Euclidean chord therefore passes this necessary intrinsic distance comparison. This gives no upper bound on the future intrinsic path and imposes no joining surface yet.

For the interval test set \(Z=P^*-o\), \(Y=P_\tau-o\). The minimum of the squared-distance difference over the whole lower hemisphere equals
\[
 (Z-Y)\cdot(Z+Y)-2S\sqrt{(Z_x-Y_x)^2+(Z_y-Y_y)^2+(\min(0,Z_z-Y_z))^2}.
\]
The code restores all eight frozen, directed, original radial/angle normal files from run 47657411198, augments the stored error by the true angular motion, and represents both endpoints at the **same** physical material bearing \(u\). A second angle index covers \(u+\tau\). All allowed index pairs intersecting \(0\le\tau\le\pi/2\) are retained, with an extra neighbor along the boundary. Quadrant reflection has the sign of the tangential component. Four initial grids have 175200 boxes apiece. Three go through at their original resolution. The other subdivides 1375 coarse boxes, then 1101 intermediate boxes. Its successive additional grids contain 11000 and 7916 boxes, ending with zero unresolved boxes. Endpoint inclusion uses closed intervals.

Independently, all six ordered radius-one hard rolling or opposite-center inequalities between the receiving circle and each of the two **initial** patches are strictly satisfied. The least directed signed margin is \(>.37764\) against the upper patch and \(>2.19884\) against the lower. The diameter of all the associated unit inner balls is below 10. In the two new cross groups, the remaining diameter margins are \(>.22366\) and \(>.33354\). The circle's own inner-ball union has diameter \(2(a-\cos\gamma)+2<3\); its ordinary reach as a curve and a filled closed surface reach are different questions. The other pair groups were already covered by the hard-pair construction.

Source `scripts/r940_certify_the_genuine_displaced_hemisphere_receiving_circle_and_every_upper_material_displacement_above_its_reflecting_plane.py`, commit `dc2ca9aa278a6250ba911da0eb2d4c9ba2084f16`, blob `6f0d7185b3e8c9c116e53374e930ad6ba1c79d28`. Trigger `45924653f4677fe442ca684679ee0f025d88176a`, run `47669105857`. All scientific inputs and Jacobian-free scalar interval operations are retained with pinned source. Four receipts below, in material quadrant order.

| Quadrant | Job | Artifact | Bytes | SHA256 |
|---|---|---|---:|---|
|0|146143813808|15995772555|484|acc2638acc5df6989de689ca904a7f1a539940e49f65590ec4f04f93f92760da|
|1|146143813791|15994894488|566|7549b0efaf556ec428af69cdbc036f11772e2f2d92604ac9e3601897978fc351|
|2|146143813533|15996146615|488|f83b670caf01313e83e652579458645f7176182d625cf2397af266a6477728df|
|3|146143813742|15996375723|485|bbd8658ead4ec4f82c07d4f8731e327c59ce796204e2ec10669bb91582c4a85d|

### A global obstruction to a single horizontally extended exterior obstacle over the smaller hemisphere

Here \(\mathcal H\) is any genuine lower hemisphere of radius \(S>r\), center \((o_h,0)\), with outward normals pointing radially outward. Suppose a compact connected closed \(C^2\) completion has reach at least \(r\), and some inward offset point above the levels considered below. Prescribe as an additional **exterior** obstacle the open radius-\(R\) neighborhood of \(\{(x,z):z=z_*,\ e\cdot x\le c\}\), \(e\) a horizontal unit vector. For \(0<z_*<3r+R\) the following is necessary:
\[
 c\le e\cdot o_h+S+r-\sqrt{(3r+R)^2-z_*^2}.
\]
More precisely the inner offset at every \(d<r\) must reach above \(z_*(r+d)/(r+R+2d)\) for all \(d\) close enough to \(r\). The upper polar point of either actual positive-exit body does so.

Indeed, take a path in the connected inward parallel at distance \(d\), starting at the lower pole. Its open \(d\)-balls are interior. All lower hard open exterior \(r\)-balls are forbidden. At the first arrival at any height \(0\le z<r+d\) the horizontal radius from \(o_h\) satisfies
\[
 \rho\le S+r-\sqrt{(r+d)^2-z^2}.
\]
For a direct separation proof, use the cylinder of radius \(S+r\) for \(0\le z<r+d\), and the lower hemisphere of radius \(S+r\) for \(z\le0\). Both walls are entirely excluded by the hard exterior centers. Before reaching the specified level a path from the pole remains in that bounded radial component. The equatorial exterior centers then give the displayed inequality. Simultaneously the virtual exterior obstacle forces \(e\cdot x\ge c+\sqrt{(R+d)^2-(z-z_*)^2}\) inside its vertical range. Take \(z=z_*(r+d)/(r+R+2d)\) to add the two square roots, then \(d\uparrow r\). This uses both true inside and true outside balls and the connected parallel surface. A test on only the hard boundary point positions misses the obstruction.

In the smaller sphere experiment \(S=1.22,\ |o_h|=.62,\ R=1.03,\ z_*\le2.39\), and the actual hard diameter implies necessary \(r=.98\). Therefore \(c<-.34\) at every bearing, by squaring positive rational bounds. The two carved trials in the [actual skin computation](R940-prescribed-interior-and-exterior-ball-centers-give-an-explicit-skin-with-exact-hard-contact-and-a-variance-price-for-every-free-normal.md) used \(c=2.1202397\) and \(2.7702397\). No connected completion at the required reach can obey those exterior obstacles. Enlarging their finite Cartesian search box cannot restore such a connection. This statement concerns the two imposed exterior half-planes. The displaced receiving circle above, the hard hemisphere itself, and spatially bounded exterior obstacles impose different constraints.
