# Three simultaneous spatial placements on the true closed initial metric

The material surface is the fixed relatively smoothed nonreal sphere with the analytic disk (P\le3.999). For 176 verified points in the open complementary cap and 256 registered rim labels, one set of positions in three-dimensional Euclidean space satisfies all 45,056 free-to-rim and 15,400 mutual free-point distance constraints at each of three positive phases. The right-hand sides are lower bounds on the genuine intrinsic distances of the entire initial surface.

| Phase | Integer upper bound on the largest ratio | Lower bound for this sufficient finite system |
| --- | ---: | ---: |
| (\pi/8) | 0.98589451 | 0.98588500 |
| (3\pi/16) | 0.98837233 | 0.98835397 |
| (\pi/4) | 0.98687458 | 0.98686103 |

The numerator on a free-to-rim edge includes the outward rounding allowance for the true moving hard point. The first column of bounds certifies simultaneous strict shortness. The last column concerns the conservative system with the selected lower bounds. The theorem covers these positions and these phases. It leaves the rest of the spatial map and time interval open.

## Paths that cross the rim

Write (C) for the closed free cap, (M) for the complete initial surface and (A) for their material rim. Put (f(p,a)\le d_C(p,a)) for a free-to-rim lower bound and (f(p,q)\le d_C(p,q)) for a free-to-free bound. The 41 previously certified potentials give these inequalities precisely on (C). For rim labels (a,b), let (h(a,b)) be the maximum of the prescribed hard chords at the 129 registered phase shifts. The previously proved complete hard-pair theorem implies (h(a,b)\le d_M(a,b)).

Any path from (p) to a rim label (b) has a first rim point (a). The prefix stays in (C), while the suffix is a path in (M). Therefore (d_M(p,b)\ge\inf_a [f(p,a)+h(a,b)]). For free endpoints (p,q), a path avoiding the rim has length at least (f(p,q)). Otherwise its first and last rim points (a,b) give a lower bound (f(p,a)+h(a,b)+f(q,b)). The smaller of the direct bound and the infimum of this last expression bounds every path, including paths with infinitely many crossings.

The evaluator takes barycentric integer numerators at the actual free and rim labels with their world-position enclosure errors. Its spatial Lipschitz bound pays the interpolation uncertainty, independently of the stronger intrinsic tangential estimate on the free cap. Every one of the 176 endpoint enclosures is disjoint from the entire true hard disk, using its directed native-coordinate bank and full cell cover. For each unknown rim hit the nearest one of 1,024 stations costs at most (3.999\pi/1024) in rim arclength. The two terms meeting that hit each pay the allowance. The single-hit bound subtracts two allowances, and the two-hit bound subtracts four. On the rim, each sampled chord bound follows by evaluating an actual phase at both labels, so its two-endpoint arc losses have the same bound.

The resulting lower bounds improve 32,733 registered rows, by up to 3.8665434265 world units. The three new spatial configurations, stored as integer coordinates, pass every row independently of the floating conic solver. The archive includes the 176-by-1,024 free-cap distance table, the whole-rim transfer, all new whole-surface bounds and the integer equilibrium loads. The six stresses from the earlier outer and inner calculations can give at most 0.980618 using the new true lower distance bounds in their denominators. Repricing their old route upper bounds cannot produce a one-ppm obstruction from any of those particular stresses.

## Reproduction

The calculation uses the [coupled point problem](R940-many-free-nonreal-material-points-can-be-placed-jointly-in-the-necessary-rim-and-mutual-distance-balls-at-three-large-phases.md). The independent archive and member checks are in [the registered configuration](../computations/registered-first-and-last-rim-transfer-of-the-actual-nonreal-sphere-calibrations-to-new-coupled-material-points-20261207.json). The [source](../scripts/r940_transfer_the_registered_complementary_cap_potentials_to_whole_sphere_distances_at_the_coupled_nonreal_material_points_by_first_and_last_rim_hits.py) ran in workflow 47795413582, job 146547824510, trigger `2cfb8891e71df41ff8c516a995278fd33977eaf0`. The computation took 2.611 seconds. Artifact 16046774686 is 3,121,923 bytes with SHA-256 `fa98b97e55e6edbc9ea33d0dea19e0ba57cbff6595688d8db25eb5c96a70cd4d`.
