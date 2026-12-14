# A smaller initial closed receiver with the full hard disk, a prescribed area and a protected shortest path

Let \(b=.796,\ \rho=.204\), \(p_\pm=(\cos1.70,\pm\sin1.70,0)\). For **each** \(A\in[10.90,10.95]\) there is a smooth closed embedded initial sphere of area exactly \(A\), with intrinsic distance \(d(p_+,p_-)=2.228\), diameter below \(2.002\) and reach above \(.201\). It agrees on the [entire prescribed material disk](R940-every-latitude-of-the-full-inclined-spindle-patch-survives-on-one-calibrated-nonconvex-movie.md) with the unit sphere at its prescribed Cartesian positions. A slightly larger disk can be used before smoothing. The construction changes the actual initial complementary surface.

The corresponding explicit \(C^{1,1}\) raw receivers have diameter \(2\) and reach at least \(.204\). Their additional open patches on the centered unit sphere obey the longitude and latitude bounds below, which clear a two-wing rolling-ball test at the proposed terminal spindle. The moving poses with the original long polar cylinders have different complementary shapes. A metric on a whole complementary disk common to all poses is still required.

## The convex comparison and the mirror cutoff

Take \(q\in[-.13816,-.13811]\), \(K=B_b\cap\{x\ge q\}\), \(V=K+B_\rho\), and \(\phi=\arccos(q/b)\). The rear equatorial arc between the marks on \(\partial V\) has half-length
\[
 L(q)=b(\phi+\sin\phi)+\rho\pi-1.70 .
\]
It minimizes. In arclength \(t\) from the rear pole on this surface of revolution, write \(T\) for the full pole-to-pole length and \(F(t)\) for its radius about the \(x\)-axis. Set \(k=2L/\pi\). The map to the round sphere of radius \(k\) with unchanged azimuth and colatitude \(\min(t/k,\pi/2,(T-t)/k)\) is 1-Lipschitz. On the rear planar disk \(F(t)=t\). The rolled edge starts at radius \(b\sin\phi>k\) and never drops below this value. On the sphere the radius is \(\sin(T-t)\); near the front use \(\sin u\ge k\sin(u/k)\) for \(0\le u\le L\), and until the edge use \(F\ge k\). The marks go to opposite equatorial points. Reflection in \(y=0\) consequently puts each mark at intrinsic distance \(L\) from that plane.

Let \(\ell=1.115>L(q)\) throughout the interval. Intersect \(V\) with the two fixed sets
\[
 C_+=\{y\ge0,\ |X-p_+|+y\le\ell\},\qquad C_-=\operatorname{refl} C_+ .
\]
For each point \(X\) in these intersections take the minimum-norm center \(h(X)\in K\cap B_\rho(X)\). Form the convex hull \(K_*\) of those centers, all inward centers \(bU\) of the hard unit-sphere disk, and the entire old equatorial section \(K\cap\{z=0\}\). They all lie in \(K\). This is a compact, continuously varying hull. When the ordinary minimum-norm point of \(B_\rho(X)\) satisfies \(x\ge q\), it is the answer. Otherwise the minimizer has \(x=q\) and its last two coordinates are the nearest-to-zero point in the disk of radius \(\sqrt{\rho^2-(X_x-q)^2}\) centered at \(X_{yz}\). Feasibility in \(K\) guarantees the norm bound \(b\). These formulas agree at the switch. The convex intersections used here vary continuously, since each half has a common strict interior point, for example \((.1,\pm.5,0)\).

The body \(V_*=K_*+B_\rho\) contains \(V\cap(C_+\cup C_-)\) and is contained in \(V\). Any boundary path of length less than \(L\) from \(p_+\) to its **first** mirror crossing lies strictly inside the inequality defining \(C_+\) up to that crossing. Each point of its open pre-crossing arc must also be on \(\partial V\), by local containment of \(V\) in \(V_*\) there. This contradicts the old distance. The reflected argument and the retained equatorial arc give distance exactly \(2L\) on \(\partial V_*\).

## Which additional spherical patches survive

If \(bU\) on the core sphere is in this hull, strict convexity makes it an actual generator. Apart from the hard disk, the equatorial section and the circle \(bU_x=q\), the generator must be \(h(X)\) with \(h_x>q\); the radial minimum-norm formula now forces \(X=U\). In the positive half the shortcut inequality for a unit vector gives
\[
 U_y\ge \ell-\sin1.70+
 \sqrt{(\ell-\sin1.70)^2+2-\ell^2-2U_x\cos1.70},\qquad U_x\ge q/b.
\]
The other root is negative. With the least allowed \(q\) the lower bound exceeds \(.975\). Moreover
\[
 (U_x-\cos1.70)^2+U_z^2
 \le(\ell-\sin1.70)(\ell+\sin1.70-2U_y).
\]
Hence \(|U_z|<.14\) and \(|s|<1.7472\) in spherical material longitude. The equatorial generators satisfy this longitude bound as well. A single circle of exceptional generators cannot supply an extra open patch; continuity handles boundary points of genuine patches.

On the terminal spindle \(a=.66\), let \(r=.201\). Every additional spherical direction in the rear half (\(\pi/2\le |s|/a\le\pi\)) has its outward rolling center at absolute \(y\)-coordinate at least
\[
 \left(a\sqrt{1-.14^2}+r\sqrt{1-a^2(.14)^2}\right)\sin(1.7472/a)>.404.
\]
The opposite rear wings' exterior-center balls of radius \(2r\) are disjoint there. For \(a\in[.66,1]\) in this angular range both the sine and the coefficient are nondecreasing with \(a\). This test concerns the additional round part. The bound on the prescribed disk itself follows from the prior [full-disk computation](R940-every-latitude-of-the-full-inclined-spindle-patch-survives-on-one-calibrated-nonconvex-movie.md) and its explicit longitude function.

The cutoff matters even at low latitudes. Without it, the capped parabolic core below contains a connected original spherical strip from \(s=0\) to \(s=\pm1.753\) at \(v=.34\), uniformly in the parameters. The two terminal horizontal tangents meet at length \(l=.66\cos(.34)\tan(\pi-1.753/.66)\) from each foot. For a closed realization of reach \(r=.20\), projection of that broken tangent path costs at most \(2\int_0^l r/(2r-\sqrt{r^2+t^2})\,dt<1.50\). The initial chord exceeds \(1.85\). The [rolling-ball projection argument](R940-a-short-projected-tangent-path-excludes-every-isometric-complement-of-the-majority-disk.md) applies after continuation of the prescribed spherical germ across the whole original strip. This excludes that uncut raw metric with the stated data. Its favorable area alone would have missed the conflict.

## A nonconvex area interval at fixed positive cutoff

Set \(\eta=.001,\ H=\operatorname{conv}(K_*\cup B_{(1-\eta)b})\), \(V_0=1.04,\ t_0=b\sin V_0,\ h=.475b\cos V_0\). For \(0\le c\le1.15\) put
\[
 f(z)=\max(q-cz^2,-h),\quad
 P=B_b\cap\{|z|\le t_0,\ x\ge f(z)\},\qquad \widetilde P=P\cap H .
\]
All centers of \(K_*\) stay in \(P\). Indeed they have \(x\ge q\); the shortcut centers have \(|z|\le\sqrt{\ell^2-\sin^21.70}<t_0\), since the minimizing center contracts the last two coordinates. The hard disk has \(|z|\le b\sin1.025<t_0\). Thus \(\widetilde P+B_\rho\) contains \(V_*\). Its whole equatorial boundary is still the old one: moving a core point at height \(z\) to height zero in the old section costs at most \(cz^2\) in horizontal distance (clipping \(x\) to \(q\) decreases norm), and \(cz^2+\sqrt{\rho^2-z^2}\le\rho\). Nonexpansive projection of its boundary to the convex \(V_*\), together with this true equatorial arc, gives the same exact distance \(2L(q)\).

At a point of the active parabolic face its outward unit normal is \((-1,0,-2cz)/W,\ W=\sqrt{1+4c^2z^2}\). Every active convex normal has nonpositive \(x\)-component: for \(H\) this follows from \(|n-p/b|\le\sqrt{2\eta}\), since \(H\) lies between concentric balls of radii \((1-\eta)b,b\) and \(p_x\le q\). The other normals are explicit. The radial direction towards zero is strictly feasible for all active constraints; on the parabola \(cz^2\le h+q<-q\). Every proximal normal therefore has the usual positive-multiplier representation. If the parabolic coefficient is \(m\), the length of that sum is at least \(m/W\). Its support violation on any chord \(d\) is at most \(mc|d|^2/W\), directly from the parabolic inequality; convex constraints pay zero. This proves \(\operatorname{reach}(\widetilde P)\ge1/(2c)\) by the nearest-point inequality, including edges and vertices. The same proof works for \(P\). Both are radial solids homeomorphic to a ball. In particular their offset boundaries have two-sided reach at least \(\min(\rho,1/2.3-\rho)=.204\), and all lie in the unit ball. The cutoff sphere generators from the preceding section still bound every open spherical part. Antipodal hard points \(\pm e_y\) give the raw diameter 2.

For the full untrimmed area write \(R(z)=\sqrt{b^2-z^2},\ Y=\sqrt{R^2-f^2},\ S=\arccos(f/R),\ W=\sqrt{1+f'^2}\). All integrals below are over \([0,t_0]\), split at the floor contact. The core area is
\[
 A_P=4b\int S+4\int YW+2(R_t^2S_t-f_tY_t).
\]
The integrated mean-curvature trace including edges is
\[
 B_P=8\int S+4\int Y f''/W^2
 +4\int\arccos\frac{-f+zf'}{bW}\sqrt{W^2+(z+ff')^2/Y^2}
 +4R_tS_t\arccos(t_0/b)+4Y_t\arccos(f_t'/W_t).
\]
An interior floor contact \(z_c=\sqrt{(h+q)/c}\) adds \(4Y(z_c)\arctan(2cz_c)\) to \(B_P\). These are respectively the spherical, graph, plate, spherical-graph, spherical-plate, graph-plate and graph-floor contributions; each edge contributes length times exterior angle. The graph's smooth signed term uses \(f''/W^3\). The area of the \(\rho\)-offset is \(A_P+\rho B_P+4\pi\rho^2\) by the local parallel-volume formula (the core is a ball of reach \(>2\rho\)).

The explicit trim has a controlled effect on this whole area. Radial monotonicity gives \((1-\eta)P\subset\widetilde P\subset P\). The difference \(D(s)=\operatorname{vol}(P+B_s)-\operatorname{vol}(\widetilde P+B_s)\) is a quadratic polynomial on \([0,2\rho]\), as the two cubic Euler terms agree. It is nonnegative, so
\[
 A(\partial(P+B_\rho))-A(\partial(\widetilde P+B_\rho))
 =\frac{D(2\rho)-D(0)}{2\rho}
 \le\frac{[1-(1-\eta)^3]4\pi(b+2\rho)^3}{6\rho}.
\]
At \(c=0\) both bodies are convex and trimming cannot increase surface area. The interval calculation gives upper area \(<10.90\) there and lower area \(>10.96\) at \(c=1.15\) after the indicated trim, for the entire \(q\)-interval. At the two \(q\) endpoints the marked distances lie respectively above \(2.22803\) and below \(2.22797\).

The offset boundaries are star-shaped and depend continuously in \(C^1\) radial charts. Uniform reach and compactness give the common normal modulus and an outward radial derivative bounded away from zero. Smooth them continuously in fixed local graphs or via the signed distance, retaining a slightly enlarged hard spherical disk. On that enlarged disk one uses its own exact sphere as a chart; the cutoff gluing errors in the other charts tend to zero in \(C^1\), and the second fundamental forms are convex averages up to \(o(1)\). Near pairs use the resulting uniform curvature bound, distant pairs the uniform original two-sign ball inequality. Thus the smoothed bounds are \(D_0<2.002,\ r>.201\). Area and the common marked intrinsic distance vary continuously and uniformly little. The opposite strict signs on the two pairs of parameter edges now give the prescribed area and distance simultaneously by the two-dimensional intermediate value theorem. A saddle collar may also be included by the earlier relative construction on a fixed, slightly enlarged hard disk, before this last parameter selection.

The interval job gives a height bound .4053789, an uncut tangent cost 1.489450 and a global trim cost .05370254. The complete raw middle and terminal receivers at their previously sampled distance parameters have triangulated areas \(10.90703\) and \(10.94271\). Both lie in the initial interval just obtained; those two numbers are numerical quadratures. The result supplies an actual alternative initial surface for whole-complement fitting at this scale. A common complementary metric, a full time path with these same new calibrations and a refinement certificate remain open.

[Arb verification source](../scripts/r940_certify_the_entire_area_of_a_short_spindle_receiver_with_a_truncated_rear_face.py) and [native interval run](https://github.com/Rogerhu12/math-research-public/actions/runs/49248965212/job/151513898395). The first complete-area and distance calculation is independently reproducible in [run 49248005221](https://github.com/Rogerhu12/math-research-public/actions/runs/49248005221/job/151510703204).
