# Two Cartesian triangulations of the full released stadium cap and return at the terminal phase

At terminal phase $.95$, both three-dimensional fits change the upper cap, its pole, and the entire return up to the actual negative belt. They use the actual 128 material rim positions and supplied unit normals. One starts from a harmonic displacement of the initial mesh. The other samples the previously restored world surface. The 464-vertex and 872-vertex meshes include 798 and 1,614 triangles, respectively. Near edges are tested using a lower bound from the initial Euclidean chord and an upper bound from complete intrinsic paths. The lower bound is
$$
 2r\sin\!\left(\min\left\{\frac{\pi}{2},\frac{|X_{0i}-X_{0j}|-2\delta}{2r\lambda}\right\}_+\right),
 \qquad r=.94634,\quad \lambda=\sqrt{1000001/999999},\quad\delta=.0001.
$$
The positive part applies to the argument of the sine. The initial reach is at least $.955$. A clipped inverse-sine bound uses each sufficiently short initial chord for the upper side, with the recovered global paths supplying additional inequalities to the hard anchors.

The unknowns are actual Cartesian vertices. The normal at an interior vertex is computed from the oriented incident area vectors. Each pair test includes both ordinary tangent-ball signs and the two opposite signed centers. The objective also includes a finite-element metric penalty with a margin proportional to squared mesh spacing, a radial-support penalty, and the discrepancy between vertex rim normals and the true hard data. The initial Cauchy belt remains the externally supplied geometric piece. A polygonal boundary gives agreement only at the listed hard vertices.

The two analytic Cartesian gradients were tested by centered differences on both meshes. The largest discrepancy was below $1.1\cdot10^{-9}$. Four stages of up to 90 iterations were retained for each mesh and each initial choice. The independent test reads the actual frozen first form at each original material site through its radial stereographic chart. Among 139,699 available material sites 139,427 lie in the triangulated polygon. The other 272 lie outside its chordal rim. The following are the final results on the finer mesh.

| Quantity | Harmonic start | Retained world start |
|---|---:|---:|
| Maximum relative metric error against the initial affine triangles | .543959 | .640940 |
| Maximum against the independent smooth metric in the return | .981304 | .832871 |
| Maximum on the broad positive cap | 1.515309 | 1.212275 |
| Maximum at the added transition samples | 1.046401 | .778412 |
| Maximum in the Cartesian pole chart | .383514 | .485520 |
| Maximum signed ball excess among the upper sites and fixed hard sites | .301016 | 1.338020 |
| Maximum positive ball excess against reflected free sites | 0 | 0 |
| Minimum radial support of the affine faces | .611362 | .555233 |
| Number of inward-oriented radial faces | 0 | 0 |

The clipped initial-to-terminal chord windows also fail. The maximum upper or lower normalized violation is $.207935$ for the harmonic start and $.369529$ for the retained-world start. The recovered vertices and normals thus fail independently of the $C^2$ regularity required of a final completion.

The literal triangulation of the known initial smooth geometry itself has maximum fine-grid relative error $.732011$ against the smooth cap metric, despite matching its own triangle metric to $1.4\cdot10^{-15}$. Its sampled mesh normals have a ball excess $.693367$. These are representation errors. They cannot rule out a smooth common-metric completion. A representation of the displacement over the exact smooth initial or hard-matching reference retains the original metric and normals at zero displacement.

Run 47719350958, jobs 146303108122 and 146303108527, saved every final face, material label, actual position, normal, initial position, active path bounds and signed pair data. The harmonic artifact 16016951411 is 312498 bytes, SHA-256 `f312eab5e771a097073b538431547c3ea961854ffe0ef7d4be227a18ccfecf83`. The retained-world artifact 16016448753 is 312822 bytes, SHA-256 `69a118906c737f8ddb9f4d949c706e8ea907a9015dd458522809562e44a5af77`. The preceding run stopped during installation of an optional triangulation package. Both successful jobs used SciPy and verified all 128 true material rim edges after mapping the star-shaped boundary to the unit circle.

[Complete Cartesian mesh evaluation and all-pairs check](../scripts/r940_deform_the_complete_stadium_return_and_asymmetric_cap_as_a_rank_three_spatial_mesh_with_fixed_true_hard_receivers.py) · [The initial path graphs and the validated hard angular constraints](R940-hard-projected-directions-constrain-the-entire-terminal-radial-field-on-every-material-path-through-the-asymmetric-stadium-cap.md)
