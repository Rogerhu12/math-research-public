# Two inclined planes change the physical initial metric across both full round-latitude belts

There is a continuous movie of spatially smooth embedded spheres with
\[
 D_0<2.002,\qquad \inf_t\operatorname{reach}\Sigma_t>.201,\qquad
 \delta_{\rm mat}>.63782,\quad\delta_E>.004
\]
at the same terminal pose. Throughout the movie the material area form equals its initial value, total area is \(12.157\), the intrinsic distance of the two hard marks is \(2.228\), and the negative and positive Gaussian masses are \(20\) and \(20+4\pi\). The connected hard disk and its complete saddle collar have the previous exact common metric. This time there is a **physical planar patch in each of the two previously round latitude belts** in the initial complementary disk. The patches and their material coordinates can be preserved exactly during the initial smoothing. In the material ray chart specified below they satisfy
\[
 G_{ss}<.95\cos^2v,\qquad
 \int_{\rm patches}(1-G_{ss}/\cos^2v)\cos v\,ds\,dv>.00013.
\]
These statements concern the initial metric. They change the hypothesis of the [round-latitude obstruction](R940-a-round-material-latitude-on-the-full-parabolic-cap-has-a-strict-integral-metric-cost-at-positive-thickness.md). The ratio of the two stretches on the complementary disk at later poses is still open.

## Two cuts in the true initial body

Put \(b=.796,\rho=.204,\beta=1.2,\ u=\cos\beta,\ w=\sin\beta\), and \(N_\pm=(-u,0,\pm w)\). Take the unique \(q=b\cos\phi\) with
\(b(\phi+\sin\phi)+\rho\pi=2.814,\ 1.735<\phi<1.8\).
For \(0\le\gamma\le.38,\ 1.05\le c\le1.15,\ h=b\cos\gamma\), use
\[
 K=B_b\cap\{x\ge q-cz^2\}\cap\{N_+\cdot p\le h,\ N_-\cdot p\le h\},
 \qquad \Sigma=\partial(K+\overline B_\rho).
\]
The requested initial end is at \(\gamma=.38\). At \(\gamma=0\) the planes are redundant. All the bodies lie in the unit ball after parallel addition. They contain a ball of radius \((b-q)/2+\rho>.67\) centered at \(((b+q)/2,0,0)\). The tilted supports contain the corresponding core ball, since each has a negative \(x\) component. The infinite continuations of both planes are absent on the protected spherical spindle disk and its neighborhood: on its defining bound \(|s|\le1.706, |v|\le1.009\) one has \(-u\cos v\cos s+w|\sin v|<.84<\cos .38\). Use the original hard-disk surgery in the same smaller collar there.

For the outside reach of \(K\), write an outward proximal normal as a nonnegative combination \(V\) of its active unit normals. A strict common feasible direction is supplied by \(P-p\) for \(P=(.60,0,0)\); at a graph foot its unnormalized inward margin is \(.60-q-cz^2>0\), using \(cz^2=q-x\le q+b\). The same inequality along each segment to \(P\) gives a star-shaped core (use the strictly inward derivative at a hypothetical first exit along the segment toward the center). Its boundary, and its sufficiently short exterior offsets, are spheres. In fact the same strict active-normal margin persists on these offsets measured from \(P\), since the offset adds a positive radial component to the scalar product with its own normal. If the coefficient of the graph normal is \(\mu>0\), its foot has \(x=q-cz^2<0\). The sphere's active normal and both tilted normals then have nonnegative \(-x\) component. Thus \(|V|\ge\mu/W\), \(W=(1+4c^2z^2)^{1/2}\), and
\[
 V\cdot(p'-p)\le(\mu c/W)|p'-p|^2\le c|V|\,|p'-p|^2\qquad(p'\in K).
\]
For \(\mu=0\) all terms are convex supports. This gives \(\operatorname{reach}K\ge1/(2c)>.434\). The normal-ray characterization gives \(\operatorname{reach}\Sigma\ge\min(\rho,1/(2c)-\rho)=.204\), including at triple-active core points. At the one-parameter tangencies an active tilted plane either is redundant or the same estimates hold.

The [rear equatorial distance](R940-the-entire-marked-rear-geodesic-and-the-area-select-a-physical-initial-spindle-cap.md) remains exact on the raw clipped phase, for both material angles \(s_i\in[1.697,1.703]\). Indeed consider the **convex reference** obtained by replacing \(x\ge q-cz^2\) by \(x\ge q\), retaining both tilted planes, then adding the same ball. It lies inside the new true body; the latter lies inside the previous uncut parabolic body. All altered portions of the convex reference have \(|z|\ge b\sin(\beta-.38)>.58\). At an affected core site the spherical and tilted normals have the sign of its height in their \(z\) component, and the \(x=q\) normal has zero height component. Hence rolling the cores preserves the height bound, including the lost parts of the previous convex boundary. Any path via such a site has length at least \(2\sqrt{\sin^2(1.703)+.58^2}>2.29\); minimize the sum of the two endpoint distances in the horizontal \(y\) coordinate, using the smaller endpoint ordinate. A path avoiding the changes obeys the previous convex comparison. Metric projection onto the new convex reference gives the same lower bound on the actual boundary. Its equatorial route attains \(5.628-s_1-s_2\). In particular \(s_1=s_2=1.70\) gives \(2.228\).

## Directed area of the complete raw shell

Use the outer parallel-area polynomial of the piecewise smooth core up to its proved reach. Its constant term is the core area; its linear term is the surface integral of the trace of the shape operator plus the edge lengths integrated with the exterior angles. Its quadratic term is \(4\pi\rho^2\). One can obtain this last term directly by mapping each surface patch, edge-normal arc and vertex-normal polygon to the normal sphere. Their signed total is the degree-one Gauss area. The edge term follows from the Jacobian in length and normal angle; the concave graph has a negative meridional curvature.

On a northern quadrant write
\[
 f=\max(q-cz^2,(wz-h)/u),\quad Y=(b^2-f^2-z^2)^{1/2},
 \quad W=(1+f'^2)^{1/2}.
\]
In the transverse two-cut case the switch is
\(z_*={2(h+qu)}/{(w+\sqrt{w^2+4cu(h+qu)})}\).
The four quadrant contributions to the zeroth and linear coefficients combine into
\[
 4\int\left[(b+2\rho)\arg(f+iY)+Y(W+\rho f''/W^2)
    +\rho\sqrt{W^2+Y'^2}\arccos\frac{-f+zf'}{bW}\right]\,dz
  +4\rho Y_*[\beta+\arctan(2cz_*)].
\]
The integral is over the two partial parallels only. If \(\beta+\gamma<\pi/2\), the full polar parallels above \(z_{\rm max}=h w+u b\sin\gamma\) add \(4\pi(b+2\rho)(b-z_{\rm max})\). Add \(4\pi\rho^2\) in both cases. In the planar part use
\((z,f,Y)=(hw+uD\sin t,-hu+wD\sin t,D\cos t)\), \(D=b\sin\gamma\). Before first contact of an inclined plane with the parabolic edge, each cap subtracts
\(\pi b^2(1-\cos\gamma)^2+2\pi\rho b[2(1-\cos\gamma)-\gamma\sin\gamma]\).
These formulas agree when the two edge contacts merge.

The [directed whole-area calculation](../scripts/r940_enclose_the_complete_rounded_parabolic_cap_while_two_oblique_supports_move_to_its_poles.py) covers the isolated interval and every overlapping angle continuously. On the two coefficient faces it found the respective uniform bounds
\[
 A(1.05,\gamma)<12.154872,\qquad A(1.15,\gamma)>12.159290.
\]
The overlapping cases used 667 and 1081 visited boxes, 334 and 541 terminal boxes, and zero unresolved boxes. At the fully inclined end the \(c=1.095\) interval is contained in \([12.134172,12.137522]\), the \(c=1.14\) interval in \([12.167682,12.171264]\). [Raw native run](https://github.com/Rogerhu12/math-research-public/actions/runs/49236758050/job/151473374576).

A smooth polynomial arbitrarily uniformly close to \(A(c,\gamma)\) has a regular near-\(12.157\) level separating the two coefficient faces, chosen regular also on the end faces. Its compact level arcs must include one connecting \(\gamma=0\) and \(.38\): the intersection count at either end is odd by the opposite side signs. Its parametrization may backtrack in \(\gamma\). At \(\gamma=0\) the exact root is unique. On \(0\le c\le1.075\) the directed upper bound is \(12.154887\), on \([1.075,1.095]\) the previous area derivative exceeds .66345, and on \([1.095,1.15]\) the raw-end slope exceeds .63630 (32 directed leaf intervals). At the fully inclined face the area derivative exceeds .10424 for all \(c\in[1.05,1.15]\) (123 visited intervals, 62 leaves). These are enclosures of the derivative of the integral including all moving endpoints, with the quadrature cells tied to their physical endpoints. [Derivative source](../scripts/r940_bound_both_endpoint_area_derivatives_with_the_two_real_polar_cuts.py), [run 49238174709](https://github.com/Rogerhu12/math-research-public/actions/runs/49238174709/job/151477983207). Both end roots are unique, and the approximate arc can be attached to each exact root within arbitrarily small parameter and area errors. Thus the \(\gamma=0\) endpoint can be joined to the unique raw root through arbitrarily small area error. Continue from that root with \(c\) decreasing to zero, and then along the earlier marked-distance level through the original spindle parameter. Near the first phase change the earlier raw parameters can be joined inside an arbitrarily small neighborhood of the compatible initial cross-section before exact smooth corrections. Equivalently perform the regular approximation in the entire previously used marked-distance rectangle with its extended \(\gamma=0\) side and apply the local mirror correction there.

## Preserving the geometric calibrations

On the tilted phase no long polar cylinder is needed: the raw area differs arbitrarily little from its target. A genuine spherical patch centered in direction \((\sin .19,0,\cos .19)\) is at angular distance \(\pi/2-\beta+.19>.56\) from \(N_+\). It lies away from the hard disk, both tilted caps and the height range accessible to a minimizing marked path. A small normal bump there has nonzero two-sided area derivative, uniformly in the compact parameter family. Once \(\gamma=0\) is reached the full polar cone used for arbitrarily large area correction in the [complete area-form movie](R940-a-large-thick-moving-sphere-keeps-its-complete-area-form-both-gaussian-masses-and-one-global-distance.md) becomes available. Grow its polar length only as the raw area drops below the target. At the join a signed small area bump absorbs arbitrarily small errors on both sides. The old continuous marked-distance selector for the spindle parameter can be started at \(q\) here: on the initial side the distance has the simple root \(q\) by the equatorial formula; the regular level arc meets that side in its arbitrarily small neighborhood.

The parabolic/spherical edge portions retained after cutting have the old negative Gaussian-mass upper bound \(4\sqrt3\,\operatorname{asinh}(2cb)<9.46\). Tilted-plane/sphere edges contribute nonnegative mass. The graph/plane ridges are parallel to the \(y\) axis with constant endpoint normals, hence give cylindrical fillets of zero Gaussian curvature. Triple-active vertices yield only outward spherical polygons. Smooth the closed radial graphs with the previous strictly positive reach margin and preserve the designated open subpatches; the finitely stratified elementary faces have uniform second derivative bounds in local graph coordinates after rolling. One can take spatial smoothing uniformly in the parameters. For convergence of Gaussian integrals, away from the finitely many junction loci the active-chart Hessians converge pointwise under parameter convergence; if a patch collapses at a tangency its area tends to zero, and the normal-arc charts coincide on the remaining face. The second derivatives are uniformly bounded by the fixed reach and graph slope. Dominated convergence, compactness of the parameters and local convolution therefore give uniform \(L^1\) control on the Hessians. The smoothing may fix true spherical and planar subsets with slightly larger strict neighborhoods. The mirror actuator, near its equatorial minimizing feet, continues to have positive response on the tilted phase: these feet are separated by a strict length margin from the new high patches, and near the equator the raw bodies coincide.

Use the smooth mirror correction and two-direction curvature waves from the area-form movie to obtain the exact single marked distance and Gaussian masses. Reserve the two finite planar patches from all waves on this initial phase. The total area they and their small neighborhoods require is below .02, by the explicit initial ray estimates. They can be reserved as fixed small neighboring material rectangles during this phase; equivalently keep the waves off slightly enlarged rectangles only near the initial pose, with a continuous amplitude cutoff. The endpoint capacity estimate remains \(>(4.96^2(6.35-.02)-4\pi-o(1))/2>70\) in the initial phase (flat patches have zero signed curvature). Even allowing fixed rectangles throughout that phase, their signed curvature costs at most their reserved area times the squared curvature upper bound and leaves the capacity strictly above 20. The small spherical area bump and mirror correction act on disjoint sets away from the curvature waves. As before, the wave-amplitude derivatives of their required magnitudes are \(O(1/n)\) at a sufficiently high **fixed** spatial frequency. Their total perturbation preserves the increasing crossing for the negative mass, the strict tube margin, and the initial diameter. Pull back the area form on the complementary disk by the relative volume-form theorem, starting with the identity. This fixes the hard marks and preserves the initial material ray chart. The initial inball and the final width in \(y\) leave the same unmarked displacement margin. See the area-form movie for the explicit cylinder corrections, normal sign and focal estimates.

## Stamped initial chart and Cartesian checks

Draw material rays from \(P=(.60,0,0)\) through the unit-sphere point \(U=(\cos v\cos s,\cos v\sin s,\sin v)\). In the two rectangles \(|s-\pi|\le.12,\ .985\le|v|\le.995\), periodic at the seam, the true initial point is
\[
 X=P+k(U-P),\qquad k=(h+\rho-N\cdot P)/(N\cdot(U-P)).
\]
Its core foot \(X-\rho N\) has squared norm below .588 and satisfies \(x-q+cz^2>.094\); the opposite tilted plane is strictly inactive. These are open planar pieces. With \(d=N\cdot(U-P)\) the cross term in \(|X_s|^2\) is nonpositive, hence
\[
 |X_s|^2/\cos^2v\le k^2[1+|U-P|^2(u\sin s/d)^2]<.949558 .
\]
The [directed rectangle and untilted-cap check](../scripts/r940_bound_the_equatorial_receiver_and_the_two_finite_new_material_latitude_patches.py) covers all \(c\in[1.05,1.15]\) and gives an integrated loss \(>.00013285\) on these two rectangles. [Run 49237099646](https://github.com/Rogerhu12/math-research-public/actions/runs/49237099646). The [Cartesian sheet implementation](../scripts/r940_evaluate_the_complete_new_initial_cap_with_two_oblique_physical_planes.py) evaluates every real exposed face, rolled edge and vertex. Its floating point scalar solve gives \(c\simeq1.1230231194\) for area \(12.157\), and its independent ray triangulation gives area \(12.157108\). These two numbers describe the raw initial body before smoothing and calibration.

A [whole-disk first-variation fit](../scripts/r940_solve_the_full_linearized_material_metric_on_the_actual_two_plane_initial_cap.py) imposed the actual spindle velocity on the hard disk and tested the complete whitened tensor on 11,900 separate sites. With two levels and 135+556 centers the best of the three penalties had marked-region maximum \(2.9\,10^{-10}\), whole-surface RMS \(1.4742\), and maximum eigenvalue magnitude \(15.87\), per unit change in \(a\). [Run 49237771062](https://github.com/Rogerhu12/math-research-public/actions/runs/49237771062). This fit supplies physical positions and a baseline for solving the complementary disk. It leaves a substantial first-order residual.