# The convex roof controls obtuse edges of the rolling solid

The shortened physical longitude supplies a closed planar curve Γ of two-sided reach at least one. Write D for its bounded domain, r=499/500 and D_r for the closed inward r-offset. In the coordinates (x,y,z) the y axis is the extrusion direction. The proposed skeleton and skin are

\[
E=(D_r\times\mathbb R)\cap\{(P-c)^TM(P-c)\leq 1\},\qquad S=\partial(E+\overline B_r).
\]

Here M is positive definite and c lies in the xz plane. At the initial phase the ellipsoid is a sphere of radius 3.987. Its parallel body and the entire rolling skin have radius at most 4.985, hence diameter at most 9.970. The prescribed mixed ears require a separate extension and compatibility check.

## Normal support estimate

Put R=1+r. The exterior reach of D_r is at least R. Within the former r-collar the nearest inner boundary point is on the unique inward normal to the original longitude. Beyond the original longitude the same normal continues for distance one. A shortest segment to D_r from outside the original domain meets its boundary, so another inward foot would give another nearest original boundary point or a longer broken segment. Extrusion preserves this one-sided bound. Consequently, at any point P on the smooth cylindrical constraint with outward unit normal n_D and any Q in E,

\[
n_D\cdot(Q-P)\leq |Q-P|^2/(2R).
\]

At an active ellipsoid point the outward unit normal is n_B=M(P-c)/|M(P-c)|. Subtracting the two quadratic inequalities gives

\[
n_B\cdot(Q-P)\leq-\tau|Q-P|^2/2,\qquad
\tau=\lambda_{\min}(M)/|M(P-c)|.
\]

Suppose the inward parallel of Γ lies underneath the upper graph of the actual ellipsoid at a strictly positive height above the given incoming rim. At its intersection with the cylinder the ellipsoid normal has a nonzero vertical component. The constraints are transverse, including the reflected lower sheet. Thus every unit proximal normal at the edge is an outward combination n=α n_D+β n_B with α,β nonnegative. A sufficient condition for exterior reach at least R is

\[
n_D\cdot n_B\geq-R\tau.
\]

Indeed α−Rτβ≤α+β(n_D·n_B)=n_D·n≤1. The two support inequalities give n·(Q−P)≤|Q−P|²/(2R) for the entire skeleton. Where only one constraint is active its own inequality suffices. If a point at distance d<R from E had two nearest points P,Q, expanding the two equal squared distances would give n·(Q−P)=|Q−P|²/(2d), a contradiction. The radius-r outer level of distance to E consequently has two-sided reach at least min(r,R−r)=r. On the outward side normal distance extends along the same ray until R. A point inward within r has strictly positive distance to E and a unique projection. Equality in the distance triangle inequality forces its nearest radius-r level point onto that ray. The resulting closed skin has C¹,¹ regularity.

With n_D=(T_z,0,−T_x), centerline inward foot (x_r,z_r) and M=diag(i_x,i_y,i_z), both scalar conditions reduce to

\[
1-i_xx_r^2-i_z(z_r-c_z)^2-i_yw^2>0,\qquad
i_xx_rT_z-i_z(z_r-c_z)T_x+R\min(i_x,i_y,i_z)>0.
\]

The first condition on the whole boundary also puts the full planar inner region inside the ellipsoid's equatorial footprint by convexity. This gives two full roof domains.

## What the existing runs establish

The nine physical roofs in run 47724881968, job 146320720072, took 49.11864 seconds. On the initial roof the smallest measured opening above the incoming rim was 0.28116. The explicit candidate path across the crown had length 14.14735. The true marked terminal chord exceeds 12.6371. A single longer candidate path does not lower-bound intrinsic distance. The initial sampled diameter was 9.9699964. The full physical sample and definition are retained in artifact 16018933569, 5,068,852 bytes, SHA256 `38adc92199355c6ea6607c0fc81192ea9c546b718202b00457cffda2c882be9a`. Its inner polygon roof sampler used a polygonal inclusion test; reported roof-to-wall penetrations of size up to 0.00042 do not certify true contacts of the exact roof.

Run 47725674580, job 146323269337, tested the continuous piecewise-linear schedule through the rounded anchors in the registered definition. With 144-bit Arb it checked 909,168 spatial cells in 44.86587 seconds and certified both inequalities on total phase length 371077/409600 out of 49/50, exactly 92.44384765625 percent. Of the final groups, 203 passed, 144 contained a strictly negative cell, and 281 remained unresolved. A negative opening occurs on the central arc of the second turning segment at phase near 0.983. This invalidates this interpolated schedule despite the nine successful anchor measurements. The exact accepted intervals and failed cells are in artifact 16019845604, 15,121 bytes, SHA256 `1ea0372edff4afdbc916f056cc7d7b60863971aaa646a0e8571948362f0c885b`. Source blob `486c38fd99e0446046674cdde39894c7a817c7c4`, configuration `8d053cc3bf301e272ec1c21562cdde40d599ba55`.

Multiplying all three semiaxes by the same γ≥1 while keeping the center fixed adds γ²−1 to the first scalar test after multiplication by γ², and multiplies the second test by a positive factor. Thus already certified intervals transfer to the raised schedule, including their support inequality. Its separate residual calculation retains the full original partition. Completing the mixed-ear joins, smoothing the seams while preserving thickness, and obtaining one fixed metric for the entire caps remain separate requirements.
