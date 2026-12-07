# Two complete Enneper shoulders with freely varying Cartesian positions and a steered shortest-path test

The full material annuli between the $q=1.15$ donor and the two deeper radius-$.12$ receiving disks have been reconstructed with all three Cartesian components free in the interior. The independent meshes have no intersections between triangles with disjoint vertex sets. They have excess principal curvature, and their shortest physical routes conflict with the prescribed stationary receiving disks at the last phase. Both complete fields are available as initial conditions for a moving receiver or a change to the initial metric.

## Physical inputs and fields

The round disks have centers $(0,0,-2.70)$ and $(.12,0,-2.70)$, with axes $(0,0,1)$ and $(-20/101,0,99/101)$. The upper Enneper position, both first traces and all three second traces are fixed at its entire circular rim. The six actual traces are fixed at the lower disk as well. The outer boundary has outward normal opposite to the disk axis. The [.90-wide trial collar](R940-three-deeper-planar-receivers-pass-the-full-hard-ball-and-two-end-steering-tests-of-the-scale-one-Enneper-disk.md) previously failed an intrinsic distance test at both of these placements. Every positive-width part of the new shoulder is free.

Each base field moves an earlier complete Cartesian surface toward the new lower position and radius with a quintic cut-off. Five candidates also vary the curvature of both outgoing weak meridians. Their proportions of the alternative upper annulus are $0,.22,.40,.52,.72$. The finite geometry selects the base of proportion zero for both disks. On top of each base, independent three-dimensional controls use 23 open quintic radial spans and real angular Fourier modes through eight. The first and last three control layers vanish. The material coordinate $v$ runs from zero to one, with physical derivative convention $s=6.2v$. The coefficients vary across the entire interval, including the former strong and weak outgoing arcs.

## Conditional intrinsic distances and their real derivatives

The initial mesh joins the upper disk, full shoulder and lower disk. For any true chord $d<2r$ on a completion of reach at least $r$, its two endpoints have intrinsic distance at most $2r\arcsin(d/(2r))$. The algorithm adds a nonnegative term to this upper bound near $2r$ to remove cheap edges when they approach the reach threshold. Native parameter neighbors and nearby points of a fixed coarser world sample supply the ordinary edges. Five Dijkstra searches start at the four lower boundary marks and the center.

A second family of edges uses real geodesics whose endpoint positions are unknown. Let $Q$ be a lower source, $M$ its normal, and $Y$ a mesh point with normal $N$. Put $d=Y-Q$, let $V$ be the unit projection of $d$ to the tangent plane at $Q$, and write $D=d-\ell V$ and $z=N\cdot D$. At $Y$ take the tangent opposite to the projection of $D$ to its tangent plane. Curvature bounded by $1/r$ gives a chord upper bound between the two geodesic endpoints,
$$
 b=\sqrt{\big(\sqrt{|D|^2-z^2}-a\big)^2+z^2}+\frac{a^2+\ell^2}{2r}.
$$
When $b<2r$, the original two material points have distance at most $a+\ell+2r\arcsin(b/(2r))$. The calculation retains the best of the tested $a,\ell$, and differentiates the active bound with respect to $Y$ and its actual normal. A unit projection is used only where its length is positive. Source edges are directed out of auxiliary graph vertices. Reverse accumulation along each true shortest-path tree gives the physical loads on all moving points and normals.

For each upper label $P_i$ let $B_{ji}$ be the largest Euclidean chord from that label to fixed lower source $Q_j$ over the sampled phases through $\pi/4$. The required inequality for an accepted geometry and metric is $\xi B_{ji}\le U_{ji}$, where $U_{ji}$ is the graph upper bound and $\xi=\sqrt{(1-10^{-6})/(1+10^{-6})}$. A term based on its squared and fourth-power excess supplements both focal signs, rolling-ball pairs, diameter, and immersion quality. The graph inference assumes the proposed reach for the actual initial embedding. The inverse calculation records the successful directional derivative checks, with largest absolute discrepancy $2.13\cdot10^{-8}$. [Steered graph and transpose](../scripts/r940_differentiate_two_steered_geodesic_shortcuts_on_the_whole_physical_donor_receiver_graph.py) at `23a6bebf907165d92c9c2298b1e76919c55cfbcf`, blob `b392a18409dcdec43d0ef3245ba8cf57d707b9d7`.

## Complete independent fields

The work mesh has $43\times64$ shoulder samples. The independent mesh has $87\times128$. The table reports the latter, including both hard disks in the diameter and the ball tests. The target values are $|\kappa|\le1/.49$, $D_0\le4.90$, and nonpositive excesses. The opposite-center column is the worst sampled $(4r^2-d^2)/(4r)$. The angular Gram column gives the maximal spectral deviation from the angular mean at the same radius. A common metric with independent time-dependent free surfaces can have angular dependence.

| Disk | New optimization steps | $\max\lvert\kappa\rvert$ | Inward-ball diameter | Opposite-center excess | Route excess | Angular Gram | Total area |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Coaxial | 145 | 3.697151 | 4.973413 | .081319 | 1.026318 | 3.478878 | 63.07744 |
| Coaxial | 310 | 3.942298 | 4.975621 | .093951 | .984515 | 3.467531 | 63.23765 |
| Slight tilt | 145 | 3.912349 | 4.966832 | .096878 | 1.022469 | 3.520401 | 62.70859 |
| Slight tilt | 310 | 3.944528 | 4.968269 | .097598 | 1.010819 | 3.525312 | 62.76676 |

All four independent triangulations had zero detected disjoint-face intersections. The hard-boundary six-trace discrepancy stayed below $4.45\cdot10^{-16}$. The earlier fixed-band full-tail trials had 844 and 946 intersections. The current two full reference bodies still need a successful thickness and common-metric construction.

The [full field factory](../scripts/r940_release_every_cartesian_shoulder_point_between_the_large_donor_and_two_deeper_disks_with_steered_intrinsic_path_constraints.py) is `1119628afd404da53636d4cbe477a3d7eedaa505`, blob `334033faf6044dc008895a2901a6befe84e4dde3`. The [exact dependency manifest](../computations/r940-new-full-domain-three-coordinate-shoulders-with-steered-hard-receiver-chord-trees.json) is `1d2f0e7d2fac40858f5c968fd622ef28cc862808`. Load the earlier reference coefficients from `independent-physical-2.npz` into `newtail.STORED` and use `physical_base(v,u,pose,alpha,switch)+TensorBasis(v,u,6.2,23,8).eval(coeff)`. The stored world field has columns $F,F_s,F_u,F_{ss},F_{su},F_{uu}$.

Run `47752586188` produced the two complete archives. The coaxial job is `146408603822`, artifact `16031370479`, 5,529,681 bytes, SHA-256 `bddcb72943803372fb702311404c89b1414ce1d2ffa41dba245da1f9bf5b05d2`. The slightly tilted job is `146408603587`, artifact `16030442480`, 5,542,845 bytes, SHA-256 `e86704b548d0520b8be943f53c1764de7203ea603e217ad46705733bcb20638e`. The physical controls and all six independent traces are in `held-free-stage-0.npz` and `held-free-stage-1.npz`.

## Moving the complete lower disk in eight phases

For each of the two stage-zero reference surfaces, run `47753536098` evaluated eight phases $t=k\pi/32$ with 1,216 upper material sites and five marked lower sites. It kept two path tables. One integrates actual coordinate and diagonal curves on the reference surface, splitting at every spline knot. The largest change between the independent three- and six-point quadratures on an edge was below $9.87\,10^{-6}$ and $4.77\,10^{-6}$ for the two surfaces. These are numerical path lengths. The second table also allows paths certified by the short-chord theorem conditional on the reference having reach at least $.49$. This extra condition is a design constraint for these reference fields. Their measured focal errors are reported above.

Four quantities were priced in every trial pose. They are the terminal chord excess over the initial path bound, the terminal chord deficit forced by the initial chord, the worst of six directed hard-ball inequalities, and the deficit after allowing a geodesic continuation from each end. A nonpositive value passes that finite test. For both surfaces the optimizer found poses that passed all four tests through $3\pi/32$ with both tables. Using actual material paths alone gave such poses through $5\pi/32$. The center relaxation with an independent squared-distance variable had zero slack in all sixteen cases.

| Reference | Path table | Path excess at $\pi/4$ | Short-chord deficit | Hard-ball deficit | Two-end deficit |
|---|---|---:|---:|---:|---:|
| Coaxial | Both | .424633 | .079985 | −.036038 | .315455 |
| Slightly tilted | Both | .3785 | .0910 | −.0261 | .3166 |
| Coaxial | Actual paths | .193344 | −.031590 | −.047849 | .187904 |
| Slightly tilted | Actual paths | .1868 | −.0403 | −.0611 | .1821 |

In the upper-disk frame an endpoint vector $v$ of the reference lower disk maps to $c+d+A Dv$, where $c$ is its initial center, $D$ is the rotation by $t$ around its initial axis, $d$ is the fitted translation and $A$ is the fitted rotation. The saved world center and rotation are $c+D^Td$ and $D^TAD$. Thus the hard upper disk in the same world frame is $c+D^T(F(p,u+t)-c)$. Each output is an actual proper placement. The positive residuals at $\pi/4$ apply to the reported fitted poses. Other rigid placements and intermediate times require separate checks.

The [moving-disk source](../scripts/r940_fit_the_lower_rigid_disk_in_eight_actual_phases_using_two_complete_route_tables_and_both_directed_hard_ball_orders.py) is `ff98f5ff17e202ec0392605254a125547a8e2461`, blob `5a84179261ee79ed429022af74c2ef0c226349b3`. The [manifest](../computations/r940-eight-freely-moving-receiver-poses-for-two-complete-free-Enneper-shoulders.json) is `04e3c41a1fc2e78bc2d3097659db50152a65d87a`. The coaxial job `146411624200` produced artifact `16031143122`, 356,376 bytes, SHA-256 `6d7741f0cccf23109c2a967d48bf4586d845df08c8786e613d7df75ddf0a648f`. The tilted job `146411624476` produced artifact `16031760208`, 359,242 bytes, SHA-256 `f0270fe27f92b6be4be8a1518d6c31fcb8a95cb9ff674a980bf007c3e38f0764`. Each contains the route tables, all lifted center programs, eight complete poses and the separate actual-path-only results.
