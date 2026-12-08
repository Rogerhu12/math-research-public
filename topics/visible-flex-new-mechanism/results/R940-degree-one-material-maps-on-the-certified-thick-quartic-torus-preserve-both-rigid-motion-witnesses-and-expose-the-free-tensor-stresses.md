# Free material maps on the certified thick torus preserve both endpoint witnesses

Let $X_t$ be the [original entire seventy-five-segment torus](R940-the-actual-entire-isoperiodic-quartic-torus-is-embedded-at-every-time-and-its-initial-target-has-a-strict-curvature-reserve.md). Take the union $P$ of all positive-weight labels in its two independent signed Procrustes certificates. Each label in $P$ is an exact point of the flat material coordinate torus. Choose a positive dyadic $a\le1/16$ at most a third of the minimum pairwise $L^\infty$ torus separation of distinct labels. The functions
$$
 \chi_p(z)=(1-|z-p|^2/a^2)_+^3
$$
use the unique local lift on their supports. They are globally $C^2$, have disjoint supports and satisfy $\|D\chi_p\|\le6/a$. They take value one at their own center and zero at the other centers.

For a two-component real trigonometric field $V$, use
$$
 V^{P}(z)=V(z)-\sum_{p\in P}\chi_p(z)V(p).
$$
At a layer's first and last time node replace $V$ by $V^P$. Use its unmodified trigonometric fields at the interior time nodes, and interpolate these actual vector fields linearly in time. A layer maps $z$ to $z+sV_t(z)$ modulo the integer lattice. Its Lipschitz constant for the displacement follows from the sum of the absolute trigonometric coefficients times their frequency norms. At an anchored node add $(6/a)\max_p|V(p)|$. Convexity of the norm extends the bound from the time nodes through the whole interval. Each accepted layer uses its own exact dyadic $s$ with $|s|\|DV_t\|_\infty<1$. Its lift to the plane is one-to-one, has positive Jacobian and commutes with both unit translations. It is a degree-one diffeomorphism of the torus. Any finite composition $\phi_t$ of the accepted layers is continuous in time into $C^2$.

At times zero and one, $\phi_t$ fixes all material points in $P$ exactly. Consequently $X_t\circ\phi_t$ has the same two strict material-motion lower bounds at the same endpoint as $X_t$. Its actual images, Hausdorff motion over rigid placements, initial diameter, tube, area and marked conformal class agree with those of the physical parent. All of those claims follow from the change of material coordinates on an existing moving physical image. Its registered first fundamental form is genuinely changed, with the exact pullback $D\phi_t^T G_t(\phi_t)D\phi_t$.

The free common positive tensor at a material point admits the existing [two- or four-direction dual](R940-two-crossing-chords-of-material-projectors-or-one-shared-ray-attain-the-exact-two-dimensional-common-metric-dual.md). For any of its fixed direction and time supports, consider one ray $v$, write $u=\phi_t(z)$, $e=D\phi_t v$ and $T_e=dX_t(e)$. The variation of its measured Gram under postcomposition of the material map with $\mathrm{id}+sV$ is
$$
 \frac{d}{ds}|d(X_t\circ(\mathrm{id}+sV)\circ\phi_t)v|^2\bigg|_{s=0}
 =2\,T_e\cdot\bigl( d^2X_t(V,e)+dX_t((DV)e)\bigr).
$$
Weighted addition and the quotient rule give the stresses of the crossing chords directly on the material coefficients. The two supports may have different endpoint times and different principal directions. The exact pullback, including the derivatives of its new chart, is recomputed after every proposed change. These material changes can supply a better initial registration for a subsequent physical shape calculation.


## Seven accepted layers on the actual family

There were 21 distinct positive-weight anchor labels, giving exact support radius $1/256$. The working optimization used 39 times and 2,127 sites, including offset rings around all anchors. All seven accepted layers passed the rational global Lipschitz test. Their steps in order were $1/8,1/8,1/16,1/16,1/4,1/8,1/16$. The independent Cartesian evaluation of the differentiated dual directions agreed to $1.89\,10^{-9}$. Endpoint labels were reproduced to zero displayed error. On 85 times and 4,923 sites the smallest sampled chart determinant was $.9379550$.

Across this held grid the two-ray or four-ray dual lower witness for the relative common-metric error decreased from $.48671335$ to $.47832529$. Direction refinement on the sixty tightest sites gave ratios up to $2.8964582791$ before and $2.8338066709$ after. At the highest witness in each angular bank one material direction sufficed. The upper tests in that direction-refinement stage cover those sixty sites only. The complete surface and the other times are covered by the **geometric and chart proofs**, while a full registered metric upper bound needs its own calculation.

[Actual free-tensor stresses](../scripts/r940_price_and_differentiate_the_two_and_four_ray_free_common_tensor_duals_on_the_actual_registered_quartic_torus.py), [anchored positive layers](../scripts/r940_fix_the_actual_signed_motion_witnesses_exactly_in_a_positive_composition_of_periodic_material_maps_on_the_thick_quartic_torus.py), and [full registered computation](../scripts/r940_minimize_the_free_common_tensor_by_crossing_direction_world_material_steps_on_the_certified_thick_harmonic_class.py). Run 48119764750, job 147666846538, artifact 16194802620, 14,815 bytes, SHA-256 `1d23184befe472423e15a87b25fa01ea2aaba0e2b84b4deba0aafd3eeabf0f85`. The accepted coefficients, exact anchor labels, dyadic steps and time nodes are in `strictly-positive-whole-quartic-material-charts-fixing-both-witnesses.npz`.

## Joint world and material step on the seven-map family

The seven maps were composed on the original thick family before releasing one physical normal component and two further material components. Each component has 49 real spatial Fourier coefficients at each of 13 time nodes. The 1,911-variable direction used 46 work times. Its largest world coefficient is 0.0017. The predicted matrix ratio changed from 2.79523 to 2.68362. Run 48121461891 saved the entire direction in artifact 16194894338 (SHA256 `a82e9ff2a318ae92e6616a90b04060379c8227bfc5c6b1e2ac7ee113ca5340af`) before an omitted fraction import stopped its first held evaluation. Run 48122244342 loaded this coefficient array and recomputed the physical images, registered tangents and signed witnesses. It did not resolve the direction.

For each of 91 times, 4,053 material labels contributed the full induced matrix. At every label a common SPD matrix was produced and all 91 generalized spectra were evaluated against it. Crossing rays give an independent dual lower bound. The geometry columns give sampled normalized focal and point-pair rolling-ball quotients. The last column lists the two orientation components of actual marked motion divided by the diameter cap 2.66501.

| Step | Common relative error, dual to primal | Focal | Ball | Initial chord | Signed motion lower bounds |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.47753888372 to 0.47753888378 | 0.997170 | 0.995075 | 2.663512 | 0.335342, 0.405300 |
| 0.125 | 0.47311718664 to 0.47312424071 | 0.996810 | 0.994907 | 2.663694 | 0.335305, 0.405339 |
| 0.375 | 0.47177501881 to 0.47178178236 | 0.997147 | 0.995836 | 2.664064 | 0.335231, 0.405414 |
| 0.70 | 0.47005748971 to 0.47005750620 | 0.998599 | 0.997239 | 2.664554 | 0.335133, 0.405510 |
| 1 | 0.46846079363 to 0.46846081459 | 1.000353 | 0.999212 | 2.665016 | 0.335040, 0.405594 |

At step 0.70 the entire table for the explicit tensor spans [0.52994249493,1.47005750620]. A separate 117 by 127 grid gives period and log-area change at most $2.26\,10^{-8}$ after the nonlinear invariant return. The unchanged seven-layer field at step zero inherits the complete tube certificate. The nonzero world steps need their own continuous-time geometry proof. For the full step the focal quotient already exceeds one when recalibrated with its measured initial chord as the necessary lower bound on the problem radius.

Physical and material direction source 1b583df0, held recovery efc78d6d, job 147675664986, artifact 16195913791 (540913 bytes), SHA256 `77eaf070705a921e123fe8ff2b6991eab112c4672c58c59e52859c25a48bbcdd`. The tensor at every held material label and step is included in the artifact.
