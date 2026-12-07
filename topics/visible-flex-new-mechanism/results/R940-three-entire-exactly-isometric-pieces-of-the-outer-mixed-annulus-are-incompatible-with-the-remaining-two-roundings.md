# Three entire isometric pieces of the mixed annulus fail one material distance by more than 1.7

Take the deep initial sphere from the [all-hard-material distance certificate](R940-a-deep-initial-saddle-and-a-positive-disk-on-one-thick-sphere-pass-every-hard-material-pair-distance-at-every-time.md). One can transport three closed annuli through explicit isometries. The two material points on their boundary circles specified below then have initial surface distance below $2.2$ and terminal bare distance above $3.9$. This rules out these three prescribed registrations even at one part per million, independently of any choice of shape or parametrization for the two remaining roundings.

## The three material domains

Write $P=32q(1-q^2)$, $p=(1-3q^2)/(1-q^2)$, $a=P/p$ on the boundary of the positive disk. At a phase let $D$ be its outward transverse unit ruling and $b,c$ its components in the positive boundary tangent and exterior conormal directions, respectively. The upper developable is parametrized by $F+\ell D$, with $c>0$. Its planar development on the universal cover is
$$
 w=(a+\ell(c+ib))e^{ipu}.
$$
Use the cone with angular period $2\pi p$. Each real material increment $u\mapsto u+2\pi$ sends the developed chart to the corresponding generator of this quotient. The radius $|w|$ increases strictly from $a$ to infinity on every ray. Each fixed-radius angular map has positive derivative, by the positive ruled-area determinant, and degree one. Thus $|w|-a$ and $u+\arg(a+\ell(c+ib))/p$ give joint single-valued coordinates on the quotient. Keeping both values equal to their initial values transports the *original variable-width* annulus exactly. No new cut at a common ruling length is required.

The lower graph is the exact translation isometry with its original fixed rectangular coordinates. Keep the whole initial domain up to its outward cutting curve, including every initial terminal radius $r_*(v)$ at angular direction $v$. Its future edge need not lie on the old scale-$1.85$ sphere.

For the third piece take the entire initial spherical band of radius $a_s=2.315$. Its unit direction $n$ has coordinates $v=\arcsin n_x$, $\phi=\arg(-n_z+in_y)$. A directed 87-box upper-edge calculation excludes the two horizontal poles from the band and gives $\cos v>.1$, $|\phi|<3\pi/4$ there. Both poles lie in the removed upper disk. For $.915\le k\le1$ set
$$
 F_k=a_s\left(E(v,k^2),\ k\cos v\sin(\phi/k),\ -k\cos v\cos(\phi/k)\right),
 \qquad E(v,m)=\int_0^v\sqrt{1-m\sin^2 z}\,dz .
$$
Its first fundamental form is exactly $a_s^2(dv^2+\cos^2v\,d\phi^2)$. The interval for $\phi$ gives one embedded sheet. The surface has a convex extension by inserting tangent spherical caps at $\cos v=.0975$, with global reach exceeding $.4998$. The [whole spindle evaluator](../scripts/r940_bend_the_whole_spherical_part_of_the_initial_mixed_annulus_on_a_regular_off_axis_spindle_and_price_both_material_edges.py) is blob dfb0e790139b8078249124204b2cb9561bfb9da3. Native run 47879565269 compared the three actual two-jets at five phases. The three in-patch Gram errors were below $3.6\,10^{-14}$.

## A specific initial path

Use upper angular label $128/256$ and lower label $116/256$ in the physical annular charts. The upper point is the edge of the original ruled annulus on the negative horizontal symmetry axis. Write $L_0$ for its true initial ruling length and $N_0$ for the rim normal. Its future position, by the development above, is $F_1+L_0D_1$: on this axis the ruling is conormal at both phases. At the lower label the native material radial direction is $(-.72,.28125)$ and the initial exit radius is in $1.73459\pm.00000244$. The future lower point is the exact translation graph at this *same* radius and angle.

On the initial surface travel along the upper $R=.465$ circular rounding, then along a spherical meridian to latitude $n_z=-.2$, follow that latitude to the lower meridian, and use that meridian and the lower circular rounding to reach the second point. The latitude is inside the entire initial spherical band and the two meridian segments are in its true angular sectors. With $B_u,B_l$ the spherical unit edge directions, $N_u,N_l$ the joined normals and $\Delta\phi$ the shorter azimuth difference, the complete path has length
$$
 R\bigl(\arccos(N_u\cdot B_u)+\arccos(N_l\cdot B_l)\bigr)
 +a_s\left(|\arccos B_{u,z}-h|+|\arccos B_{l,z}-h|+\sin h\,|\Delta\phi|\right),
 \qquad h=\arccos(-.2).
$$
Arb gives $2.18\pm .00375$ for this real path and $3.9323\pm .0000713$ for the terminal chord. Their ratio already exceeds $1.78$. The discrepancy survives arbitrarily small relative roundings with fixed limiting traces. These points extend beyond the two original analytic hard disks. The previously proved path inequalities between the two smaller hard disks still apply.

The [independent two-point calculation](../scripts/r940_close_the_saved_compensating_sleeve_into_every_part_of_the_real_mixed_sphere_and_check_the_complete_geometry.py) is source 3cd93f8d, blob 545d94a759cc1eeb87aef68b1ceb217b18086892. It is job 146850459610 of run 47882429418, artifact 16088032899, SHA256 9f43a969c9132722d46084eeedf520b158f55644a97e6140f9a65ec89737602f. Its other five jobs evaluate a genuinely different whole body with a mixed-curvature collar, constructed in the [signed collar result](R940-a-complete-thick-sphere-carries-a-true-sign-changing-metric-continuation-with-positive-full-circle-bending-compensation.md).

## Convex filling for this upper attachment

There is also an exact-isometry restriction for the literal spindle strategy. On the original upper positive disk, its convex developable continuation and its upper positive rounding, the initial shape operator is semidefinite with the same outward sign. For an exact continuation in the same sign branch on those pieces, glue the convex filling of the missing lower hole from the complete convex spindle instead of the proposed lower saddle. This uses the same actual spherical metric on both sides of the material lower cut. Initially fill by the sphere. One obtains two closed convex surfaces with the same intrinsic metric, hence congruent by convex-surface rigidity. The changing upper disk of the proposed motion cannot be obtained this way. This argument requires the stated convex branch and an isometric filling of the entire lower hole. The independent two-point certificate above applies directly to the prescribed full upper and lower registrations without those hypotheses.
