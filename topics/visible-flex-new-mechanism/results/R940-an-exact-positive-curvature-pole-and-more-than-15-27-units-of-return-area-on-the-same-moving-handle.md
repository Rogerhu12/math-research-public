# An exact positive curvature pole and more than 15.27 units of return area on the same moving handle

**Proved.** The [seven-panel construction](./R940-more-than-7-537-units-of-exact-return-area-on-the-rolling-punctured-torus.md) with the [exact hyperbolic return](./R940-the-exact-hyperbolic-return-continues-through-a-full-width-of-3-10-with-reach-at-least-0-99.md) can be extended through another negative-curvature part, a smooth change of curvature sign and a genuine spherical sector extending all the way to the axis, including a whole neighborhood of its pole. On the same moving punctured torus the return and the added cap together have area greater than $15.27$, with integrated positive Gauss curvature greater than $4.016$ on the added spherical region alone. Both ordered center tests at $.87$, the ordinary rolling tests, initial diameter below $8.655$, both marked endpoint bounds over $.30D_0$ and the exact common metric persist. There remains a single free edge. This construction reaches one pole with an open neighborhood and does not close all the angular gaps before it.

## A common rigid part by finite propagation

Use the angular coordinate $x$ of period $2\pi$, the transverse coordinate $y$ and $H(y)=\cosh(\kappa y)$, $\kappa=1/\sqrt{10}$. Put the three pairs of closing bumps at distinct angles in $.05<x<.18$, with supports in that interval. Their moment matrix is still invertible by the three-point test of the [closed geodesic proof](./R940-an-exactly-isometric-thick-punctured-torus-with-a-closed-hyperbolic-return.md). Although its inverse may be large, it stays fixed as the crossing windows shrink. Take the optional extra controls to be zero. Then for every pitch on $.20<x<2\pi-.20$ the initial second form is *exactly* the circular one. On this entire connected arc the initial position and frame are one common rigid motion of those of the circle, by integrating the same frame ODE. This motion tends uniformly to the identity in the old anchor frame.

For the reference solution $b=0$, $c=\sqrt{1-H'^2}/H$. The two reference characteristic speeds in $x$ versus $y$ are $\pm\kappa/\sqrt{1-H'^2}$, with magnitude less than $.321$ through $|y|\le1.55$. The actual solution agrees exactly with the reference, up to the same rigid motion, on
$$
 .20+.33|y|<x<2\pi-.20-.33|y|,\qquad |y|\le1.55 .
$$
In fact, subtract the two diagonal systems for the invariants. Their initial differences vanish on that full arc, and the reference invariants have zero $x$ derivatives. As long as the actual speeds at the two moving boundaries have magnitude below $.33$, backward characteristics starting inside stay inside when followed back to the initial arc. The sup of the differences satisfies the integral inequality with zero initial value and a Lipschitz source. It vanishes there, including by continuity on the boundary. Thus the boundary speed condition cannot fail at a first exit, using compactness and allowing either sign of $y$. This proves the claim for the shape entries. The frame ODE along $y$ gives the position claim. All of $35\le 90x/\pi\le130$ is strictly inside the angular interval at the bottom. The reference is available on an open overlap there. This use of finite propagation only needs a small bound on speeds at the boundary of the agreement region.

## The extension on the negative side

Let $s=-y$ increase toward the new pole. In the reference frame let $d=N_*\cos x+J\sin x$ and write
$$
       F=O+\rho(s)d-z(s)e,\qquad
       \rho'=-\sin\beta,\quad z'=\cos\beta,\qquad
       N=\cos\beta\,d-\sin\beta\,e .
$$
On the waist $\rho=H(s)$, $G=H'$, $\sin\beta=-G$, $z=Z(s)=\int_0^s\sqrt{1-G^2}\,ds$. Continue the indicated sector to $T=1.98$. Initially consider the tangent spherical continuation, with
$$
 a=\frac{H(T)}{\sqrt{1-G(T)^2}},\quad z_c=Z(T)+aG(T),\qquad
               \rho=a\cos\beta,\quad z=z_c+a\sin\beta .
$$
Use $-\arcsin G(T)\le\beta\le\pi/2$. Keep the same angular sector until the pole and also every azimuth from $\beta=88^\circ$ to the pole. The latter neighborhood includes a regular smooth pole, without multiple material points there.

Smooth the joint as follows. Near $T$ replace the derivative $\beta'=-H''/\sqrt{1-G^2}$ by a smooth interpolation from this expression to a constant $\lambda$ over $[T-\epsilon,T+\epsilon]$, with fixed rescaled cutoff constant near the ends. Integrate the three first-order equations and at $s=T+\epsilon$ impose
$$
                             \lambda\rho=\cos\beta .
$$
At zero width the equation has derivative $H(T)>0$ in $\lambda$ and solution $1/a$. The rescaled ODE depends smoothly on the width and on $\lambda$, so for small positive width there is a unique nearby solution. The continuation is then exactly spherical of radius $1/\lambda$ to the pole. The position and normal converge uniformly to the piecewise description. Both principal magnitudes $|\beta'|,|\cos\beta/\rho|$ are below $1.01$ for small widths, including the sphere. Since the entire region is carried by a single rigid motion at each pitch, all of it has one exact metric and the join is a literal overlap.

## Self distances for the limiting extended body

For the smooth reference, cap off the opposite end at $s=-T$ by reflection as well, solely for this argument. In the resulting closed surface write $z$ increasing from one pole to the other. All parallel surfaces for signed distance $|t|\le .95$ have generating profiles
$$
               \rho_t=\rho+t\cos\beta,\qquad z_t=z+t\sin\beta .
$$
Off the poles $\rho_t>0$, $z_t'=\cos\beta(1+t\beta')>0$. Thus each is embedded. At any fixed axial height the admissible $t$ form an interval since the two axial endpoint values vary affinely. At fixed height the radius has derivative $1/\cos\beta>0$ with respect to $t$, by implicit differentiation. The profiles meet the axis only at their distinct poles. Hence all these signed offsets together are injective, including the pole lines. A closest point on a smooth closed surface gives a normal representation, so reach is at least $.95$. In particular inward and outward centers at that radius have signed distances of opposite signs and cannot be closer than $1.90$. The same inequalities hold in the limit of zero smoothing width. At $.87$ they are strict between distinct feet by nesting the balls.

The auxiliary opposite cap is discarded. On the actual return the previously proved self estimates apply up to the bottom. Pairs involving the added cap or continued neck and a foot outside the rigid agreement region have a positive separated margin by the reference test and compactness. Indeed the join at $s=1.55$ is strictly inside the open agreement region, so no diagonal sequence of these pairs occurs. For both feet inside the rigid part the reference inequalities apply directly. This yields the full self test together with the earlier one.

## Checks against the entire old meridian

The [directed sector code](../scripts/r940_a_positive_curvature_pole_on_the_exact_hyperbolic_handle_with_all_mixed_screw_feet.js) uses the seven-panel projection and angular minimum with a different transverse table. Negative entries in the latter are $100y$, nonnegative entries are $\beta$ in degrees plus 13. The first block covers the added neck $1.55\le s\le1.98$. The three sphere blocks cover the tilt intervals $[-13,0]$, $[0,78]$ and $[78,90]$ degrees. This includes the entire sector because $G(T)<\sin(13^\circ)$. The last block tests all angles on $[88,90]$ degrees without any angular endpoint reduction.

The signs use the true radii and heights for the two centers. On the sphere these are $(a\pm R)\cos\beta$ and $-z_c-(a\pm R)\sin\beta$ in the old $e$ coordinate. All the block entries enclose the endpoint values, and are monotone between endpoints. The upper coefficient in the cubic deficit estimate for $Z(s)$ is increased to $.00194$ through $s=1.98$. Indeed $G(s)\le .1067s$ and $\sqrt{1-G^2}>.977$ there, giving $.1067^2/(3(1+.977))<.00194$. The first seven even and odd series terms with the same $10^{-12}$ remainders suffice through this larger argument by the series ratios. The code uses the directed meridian midpoint plus the projected derivative interval times the half-cell interval as before. If a bound on an entire block is insufficient, it halves the integer interval in the transverse table down to unit cells if necessary.

The twelve rows use the same 1152-cell old meridian, each with 16 integration subdivisions, and the same 78 equal-within-row pitch intervals as in the seven-panel test. All 938,610 block visits resolved without further pitch splitting. The last two columns give lower bounds for squared opposite distances.

|Pitch times 1000|Pitch intervals|Block visits|Old minus, new plus|Old plus, new minus|
|---|---:|---:|---:|---:|
|-245 to 0|8|94536|3.03545|4.17017|
|0 to 300|8|94846|3.03461|4.12849|
|300 to 600|8|95366|3.03503|4.06421|
|600 to 900|8|96164|3.0354|4.00067|
|900 to 1100|8|96394|3.03475|4.03684|
|1100 to 1250|8|96648|3.03544|4.06284|
|1250 to 1350|8|96682|3.03495|4.10621|
|1350 to 1420|4|48966|3.03462|4.05817|
|1420 to 1470|8|96858|3.03478|4.16142|
|1470 to 1510|4|48830|3.03458|4.12617|
|1510 to 1540|4|48814|3.03527|4.15216|
|1540 to 1557|2|24506|3.03704|4.14246|

At the initial pitch the 1536 old latitude cells with 16 subdivisions each gave 7714 block visits, no unresolved comparison and squared old-to-new negative center distances below $47.80248<6.914^2$. Among the new and previous reference return points, inward centers are within distance 3 of $O$. Indeed on the neck their radial coordinates are below $.36$ and the axial magnitudes below $2.17$. On the sphere use $z_c+a-.87<2.61$. Thus the original $6.914943$ still controls the limiting inward diameter of all pieces together.

The comparisons use the same limiting pitch on both pieces, with strictly positive margins. Take small fixed smoothing width and sufficiently small fixed crossing and control changes. The cap placement converges with the rigid frame, while the screw positions and normals converge by the old profile estimates. All the new mixed inequalities are therefore strict for the actual objects. The tests along the two intersecting original cores are unchanged. Extending the original screw line to a thin strip and keeping a neighborhood of the sector edges is allowed by compactness and strictness, as in the seven-panel proof. In particular one may use a slightly larger angular interval near the two sides, and join the sides into the polar neighborhood before rounding the free corners. The added piece is a disk attached on one connected arc of the previous boundary. Its whole pole has the ordinary disk chart of the sphere. The orientation and free boundary count persist, as do the diameter and endpoint margins and the inward compression disk.

## Area on the same physical material

Let $w=95\pi/90$ denote the angular width. In the zero smoothing limit the new neck sector and the spherical sector have disjoint interiors and areas
$$
 w\frac{\sinh(\kappa T)-\sinh(1.55\kappa)}{\kappa}>1.6551,
 \qquad w a^2(1+G(T))>6.0790 .
$$
For the sphere integrate $a^2\cos\beta$ in $\beta,x$. Its positive curvature integral is $w(1+G(T))>4.0164$. The bounds also follow from $H(T)>1.202508$, $G(T)>.211193$ and the positive series for the neck integral. The extra all-angle polar neighborhood need not be counted. With the earlier area above $7.53747$ there is strict margin for the stated values after the small smoothing. The estimate for positive curvature uses only the exactly spherical part away from the smoothing. Thus the extension actually pays positive curvature and area in the body with the moving screw. The missing angular part of this cap and the rest of the original free boundary still require joint treatment.
