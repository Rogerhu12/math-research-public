# A closed phase family joining the exact W040 collar to the physical R337 disk

Take the R321 two-arm central mother at height \(c=.350\), the true R328 collar on each side through \(x=.160\) and the exact plateau cap of R337 at height \(z_0=1.02\), reflected below. Fix this cap in its terminal bent shape \(a=1.48\). The phase is the R321 rotation and angular material shift, uniformly for \(0\le\eta\le1.15\). The independent amplitude change within the standalone cap from R337 is not used here.

There exists a \(C^2\) annulus between these genuine noncircular outlets whose two germs are open subsets of the actual R333 continuation and of the actual isometric R337 disk extended in its material radius. With this annulus the whole unperforated mother is a strictly star-shaped embedded sphere. The two actual arms give a closed embedded family with the entire R321 held block. Its diameter and both shape bounds are \(D\le3.830,\ \delta_{\rm hold}/D>.21726,\ \delta_{\rm E}/D>.05432\). The annulus constructed here has a priori phase-dependent metric. The isometry and the quantitative all-phase reach of this particular closed family remain open.

## Actual overlapping germs and the angular material

Work first on the unperforated mother. Keep the exact left collar available through \(x=.162\), a subinterval of R333. On the right extend the strong cap from material radius \(R=1.040\) to \(1.041\), still strictly within \(2b=1.046\). The three active sectors remain disjoint, giving a genuine smooth Euclidean disk on this entire neighborhood. Use physical azimuth \(\varphi=\arg X_{xy}\). The bare W040 curve has support \(>.87117\), radius \(<1.277\); throughout the extended collar the horizontal displacement is \(<.040\), and the unit angular tangent differs from the bare tangent by norm \(<.210\), by R333. Consequently its horizontal angular determinant divided by \(f\) is \(>.87117-1.277(.210)-.040=.562999\ldots>0\). Each periodic horizontal angle map lifts to an increasing diffeomorphism of degree one, by continuity from the original strictly convex curve. All outer left germ slopes \(z/|X_{xy}|\) are \(<.616001\). The radial projection of the exact left collar is oriented increasingly in spherical elevation in these azimuth coordinates, since its radial support is positive.

On the exact disk let \(s\) denote its material radius. In an active sector the horizontal projection of a circle is \((b+C(q),s\sin w)\) relative to \((v_i,v_i^\perp)\), with \(q=s\cos w-b>0\). The azimuthal determinant is \(s(b+C(q))\cos w+s^2\sin^2 w\cos\alpha(q)>0\). Outside the sectors its value is \(s^2\). Its upward unit normal is \(\sin\alpha(q)v_i+\cos\alpha(q)e_z\), so support \((b+C(q))\sin\alpha(q)+(z_0-h(q))\cos\alpha(q)>0\). Thus in the incoming direction of decreasing \(s\) the right germ has increasing elevation at fixed \(\varphi\). On \(1.040\le s\le1.041\) the full projected slope \(z/|X_{xy}|>.83574490\). The material-angle reparametrization has the same degree-one property as on the left.

For the last bound cover \(0\le q\le1.041-b\) by 1036 adjacent depth intervals of width \(1/2000\). If \([q_0,q_1]\) is one cell, use the R337 monotone sine/cosine enclosures for the height loss \(h(q_1)\) and compressed displacement \(C(q_1)\). A lower slope is
\[
 \frac{z_0-h(q_1)}{\sqrt{(b+C(q_1))^2+1.041^2-(b+q_0)^2}} .
\]
The unbent region satisfies \(z/|X_{xy}|\ge1.02/1.041\). The absolute height of the outer right germ exceeds \(.59872772\). The full depth checker and the diameter enclosure are in `scripts/3f95_short_plateau_closure_bounds.py`.

## A regular annulus with its true two-jets

Write the two germ meridians at fixed \(\varphi\) as \(P_i=(r_i,z_i)\) with positive radius. Give them inward-to-outward shell parameters \(\sigma_L=x-.160\) and \(\sigma_R=R-s\). Hence \(\sigma_L\in[0,.002]\), \(\sigma_R\in[-.001,0]\), and \(\det(P_i,\partial_{\sigma_i}P_i)>0\) on these compact sets. For any pair of points in the two germs at common azimuth,
\[
 \det(P_L,P_R)=r_Lr_R(z_R/r_R-z_L/r_L)>0.
\]
For \(0\le w\le1\) put \(P=(1-w)P_L+wP_R\). By compactness of both full germ rectangles, there exists \(0<\epsilon<1/3\) such that \(\det(P,\partial_{\sigma_L}P_L)>0\) for \(w\le\epsilon\) and \(\det(P,\partial_{\sigma_R}P_R)>0\) for \(w\ge1-\epsilon\). These statements hold uniformly over both germ radii and azimuth.

On \(0\le t\le1\) choose a smooth \(w\) that is zero on \([0,1/8]\), one on \([7/8,1]\), and strictly increasing in between. Increase \(\sigma_L\) from zero, affinely on the first eighth, and smoothly stop its derivative before \(w=\epsilon\). Increase \(\sigma_R\) from a negative constant near \(w=1-\epsilon\), then affinely up to zero on the last eighth. The two positive affine slopes may be arbitrarily small so the displayed germ ranges suffice; choose the affine slopes in their respective collar coordinates at the seams. Standard integrated nonnegative smooth cutoffs realize the transitions without negative derivative. For \(P(t,\varphi)=(1-w(t))P_L(\sigma_L(t),\varphi)+w(t)P_R(\sigma_R(t),\varphi)\), evaluate
\[
 \det(P,P_t)=w'\det(P_L,P_R)
 +(1-w)\sigma_L'\det(P,\partial_{\sigma_L}P_L)
 +w\sigma_R'\det(P,\partial_{\sigma_R}P_R)>0 .
\]
Every term with nonzero coefficient has the proved sign; at least one term is strictly positive. Thus the actual interpolating surface \((r(t,\varphi)e_\varphi,z(t,\varphi))\) has increasing spherical elevation and positive radial support.

To supply the original material angle \(u\), write the increasing degree-one lifts of the two genuine maps \(\varphi_L(\sigma_L,u),\varphi_R(\sigma_R,u)\), with the common symmetry axis fixing their additive \(2\pi\) ambiguity. Use \(\varphi(t,u)=(1-w)\varphi_L+w\varphi_R\). Then \(\varphi_u>0\), and evaluation in \((t,\varphi(t,u))\) gives exactly the original material-parametrized germs on both end eighths. This construction supplies untruncated noncircular two-jets at both physical ports. At any phase apply the same R321 ambient rotation and angular material shift as on the W040 collar. On the flat disk use that action in Cartesian material coordinates at the pole, where polar coordinates themselves are singular. Positive support on the unperforated closed mother makes its radial projection a local diffeomorphism, hence a covering of the simply connected sphere, so it is embedded. The original genuine arms have \(|z|<.348\) at their nonmother patches; all added annulus/cap points lie above \(.350\) or below \(-.350\). The original central seams and their phase-material rule still apply.

Each upper connecting meridian is a convex combination, so \(0<r\le1.317\), \(z\le1.02\). Its absolute height is \(>.350\); the cap has \(r\le1.04\) and \(.5997<z\le1.02\). The patch positions satisfy \(|X|<1.66580<1.915\) and \(\sqrt{(2.194+r)^2+(.233+|z|)^2}<3.72789<3.830\). These are precisely the non-arm bounds required in R321; both genuine arm point sets and all their witnesses remain the same. This proves the asserted strong closed shape. Compactness of this \(C^2\) family gives some positive uniform tubular radius, but no value comparable to the required \(.115\) is identified by the interpolation argument.

