# A finite two-dimensional saddle graft on the complete moving rolling sphere

This construction uses the full \(\beta=.005\) of the [two-dimensional port](R940-an-open-rolling-port-carries-a-two-dimensional-common-saddle-metric-below-one-ppm-and-must-export-two-ruling-moments.md). The base is the [whole closed sphere with a moving first nonflat front](R940-a-real-moving-strictly-convex-material-front-replaces-the-incompatible-first-flat-rays-on-a-complete-equal-area-rolling-sphere.md), including its two strong concave graphs, convex area compensator and small shear. The new physical movie has constant total area, the prescribed hard labels, and the local common metric on the connected rolling port to below one ppm. Its remaining requirement is a common metric on the closed complement and a frozen-input continuation there.

## A congruent graft and an actual change of material chart

Keep the preceding port's \(c=(-.28,2.47), w=.0225,\kappa=.9995\). In the spatial cylinder chart centered on the rolled \(c\), write \(x=e_\phi\cdot(m-c), z=z_\phi\cdot(m-c)\). Define
\[
 h(x,z)=\int_{-\infty}^z(z-v)(1-(x^2+v^2)/w^2)_+^4\,dv,\qquad
 f(x,z)={\beta\over 2\kappa}h(x,z)\chi(z).
\]
Here \(\chi=1\) until .093, \(\chi=0\) beyond .15, and on the intervening interval \(\chi=1-S((z-.093)/.057)\) with \(S(t)=t^3(10-15t+6t^2)\). Replace the cylinder by its actual normal graph \(F+fN\). Every phase uses exactly the same height in the recentered *spatial* chart. The cylinder radius is constant; a rotation about its axis followed by an axial translation carries each local replacement to the others. The total area added by that replacement is therefore independent of phase; the area of the replaced piece is independent of phase as well. This proves exact equality of the total areas of the completed movie.

For exposure, the support satisfies \(|x|\le w,\ -w\le z\le .15\) and lies within .16 of the rotating center. The true core-radius and gate bounds on the .16-disk of the preceding source apply. The present enclosure also puts all occupied transverse coordinates in the nine constant-curvature cells. Relative to facet 10 of the expanded fourteen-vertex hull, the source disk has positive clearance and its outgoing ruling strictly increases signed distance. It misses the original moving annulus on \(\eta\le.0014\), the two graft shadows, the shear, and the convex normal-support compensator. The latter vanishes on the cylinder's axial-zero Gauss normals. Actual positions away from the graph retain their original two jets; the longitudinal taper and the transverse profile glue \(C^2\). The explicit ambient evaluation of the local graph uses the cylinder azimuth and radial offset. Any old surface point at an offset of magnitude below .04 from one of these exposed cylinder points must itself be that point, by the old tube.

Use the tangential primitive \(U_\phi\) in the preceding port proof. In the material plane first compose the local parametrization by \(m\mapsto m+\beta U_\phi(m)\). This equality is literal on the test rectangle. Outside use the product of the two one-dimensional quintic windows equal to one on the rectangle and zero beyond its .006 enlargement on each side. The displacement derivative norm is below .02, hence this is a genuine positive material diffeomorphism with a smooth inverse. The enlarged material neighborhood is exposed by the preceding center estimates with the additional spatial margin; the chart itself does not require constant curvature outside the graph. Joined to the protected disk, the chart extends over the abstract sphere by extension of an isotopy of a compact disk. The sphere before and after this relabeling has the same physical image. In particular all signed hard marks have their original positions.

Let \(M=2w(.16+w),d=M+\pi w^2/10,\ u=.32d,\ j=1+\beta d,\ t=\beta u\). The previous proof gives \(\|DU\|\le d,\ |U|\le u\). The largest outgoing coordinate on the material rectangle, including its displacement \(t\), is below .093. In this formula put \(f_1=h/(2\kappa)\), \(f_* =2w(.16+t+w)/(2\kappa)\), \(b_*=\sup|\nabla f_1|\) on the enlarged disk of radius \(.16+t\). At \(m'=m+\beta U(m)\), in rotated coordinates, the exact metric is the pullback by \(I+\beta DU\) of
\[
 I+(2\kappa\beta f_1(m')+\kappa^2\beta^2 f_1(m')^2)e_\phi e_\phi^T+
       \beta^2 df_1(m')df_1(m')^T .
\]
The terms of first order give \(h_0 e_0 e_0^T\) as before. The error relative to the very same \(g=(1+\beta h_0/2)^2dm_1^2+dm_2^2\) is bounded by
\[
 \beta^2\{d^2+2\kappa b_*u+2\kappa f_*(2d+\beta d^2)
              +j^2[(\kappa f_*)^2+b_*^2]+M^2/4\}.
\]
Within the old moving annulus the added fields and the target perturbation vanish on a neighborhood, and the old annular ambient derivative bound \(1.339\,10^{-9}\) gives an error below \(2.679\,10^{-9}\) there. The old protected grafts have their original exact fixed metric.

## The complete tube

Let \(D_f=\sup|f|,\ b_f=\sup|\nabla f|,\ H_f=\sup\|\operatorname{Hess}f\|\). For \(-w\le z\le w\) bound the first two derivatives by differentiating the defining integral. In particular \(\int|H_{xx}|\,dv\le [8(32/35)+48(16/15)(2/7)(5/7)^{5/2}]/w\). For \(z\ge w\) the complete slice has zero first moment and \(f=\beta w a(x/w) z\chi(z)/(2\kappa)\), \(a(u)=(256/315)(1-u^2)_+^{9/2}\). Use \(\sup|a''|\le9(256/315)\) and \(\sup|a'|=9(256/315)(7/8)^{7/2}/\sqrt8\); the remaining polynomial in \(z\) is enclosed on 1536 intervals. The outward graph normal is proportional to \(N-f_x T/(1+\kappa f)-f_z E\), so its change in unit normal is at most \(b_f\). Its absolute shape eigenvalues are bounded by \(\kappa(1+\kappa D_f)+H_f+2\kappa b_f^2\), since the graph metric dominates \(I\). Its outward transverse curvature stays positive. The new patch creates no strongly concave umbilic, and the two identifiable old ones retain their endpoint separation change above .0298.

Write \(r_0=.8848482082\). The new position embeds throughout, being a normal graph of size below \(r_0\) over the old surface. The old curvature bound \(1/r_0\) continues throughout the new surface by the local estimate above. If two old feet have chord \(c<1.23\), the reach bound on the old surface gives them intrinsic distance at most \(2r_0\arcsin(c/(2r_0))\). The new intrinsic distance is at most this quantity times \(\sqrt{(1+\kappa D_f)^2+b_f^2}\), strictly below \(\pi r_0/2\). A new minimizing unit geodesic of length \(L\) between them has ambient curvature at most \(1/r_0\). Integrating the endpoint tangent angle bounds the normal component of its chord by \(r_0(1-\cos(L/r_0))\); integrating all tangent dot products gives chord length at least \(2r_0\sin(L/(2r_0))\). These estimates give the full two-sided Federer inequality with radius \(r_0\) for this pair.

If \(c\ge s=1.23\), the new normal chord component is at most \(c^2/(2r_0)+b_fc+2D_f\), the new chord length at least \(c-2D_f\). Thus the complete closed reach is bounded below by
\[
 r_*={ (1-2D_f/s)^2\over 1/r_0+2b_f/s+4D_f/s^2 } .
\]
The initial diameter increases by at most \(2D_f\). This prices both feet on the whole sphere without assigning the old global tube directly to the changed patch. Both signed material bounds \(2.8409948,\ 2.9173711\) hold at the same terminal phase, and the two concave umbilics give \(\delta_E>0\).

The directed bounds give \(D_f<5.065033\,10^{-6},\ b_f<.000400943,\ H_f<.099012,\ |\kappa_i|<1.098517\) on the replacement, with transverse outward curvature numerator above .900488. The near-foot length is below 1.359962 against the allowed 1.389916. For the complete actual movie,
\[
 \operatorname{reach}>.88431302354,\quad D_0<8.84001255107,\quad
 \operatorname{reach}-D_0/10>.00031176843.
\]
The full registered local spectral error is below \(5.860709\,10^{-7}\), with target curvature below \(-.00249994867\) at its center. The extra positive material chart has displacement derivative below .012766. Independent evaluation at 45,917 real positions of the new graph, including the old-front contribution on the material rectangle, returned a sampled relative peak of \(1.374\,10^{-7}\).

[Directed geometry and actual positions](../scripts/r940_install_the_same_finite_rolling_saddle_on_the_whole_thick_equal_area_sphere_with_its_true_material_gram.py), [fixed taper and chord split](../computations/20261211-closed-cylinder-screw-installation-of-the-fixed-two-dimensional-saddle.json) and [preserved data](https://github.com/Rogerhu12/math-research-public/actions/runs/48713441095/artifacts/16485639529), ZIP SHA-256 0ba9e78129221b26354ab6bf363aacbd84061e2fd2da73164ed1ebb3ff066c2c.

The compact taper is an explicit closure of a physical initializer. It necessarily exports compensating strain elsewhere on the cylinder; the earlier two-moment result limits first-order exact corrections which return compactly there for every rolling direction. A completion must correct the joint exterior metric or change the physical return on the curved shell. Equal total area separately permits a pointwise area registration relative to the protected set; composing such a registration would require repricing the full metric on the port.
