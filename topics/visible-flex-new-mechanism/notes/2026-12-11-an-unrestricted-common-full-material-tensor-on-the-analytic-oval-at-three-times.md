# An unrestricted full material metric on the moving oval with three independent physical fields

This uses the [moving analytic boundary](../results/R940-an-analytic-moving-oval-with-fixed-perimeter-has-a-uniform-hyperbolic-belt-and-actual-reach-including-the-edges.md) with $u$ denoting the material angle. The position lift evaluates the actual arclength labels at $u+\pi t/2$. On top of the interpolated free fields from the [three-phase radial fit](./2026-12-11-three-actual-moving-analytic-ovals-with-one-polar-tensor-and-two-independent-times.md), allow independent physical changes over the entire upper cap at the three times $0,1/2,1$. Reflect in height zero. The [saddle criterion](../results/R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) does not need the interior metric to be radial or require the two vertical mirrors.

Use the [script](../scripts/r940_independent_entire_material_polar_fields_on_a_moving_oval_with_the_unrestricted_metric_eliminated.py) and [parameters](../computations/20261211-physical-time-slices-and-an-eliminated-full-tensor-on-the-moving-oval.json) for run 48706701317 with common-oval-2.npz from run 48704292430, SHA-256 a0287ecbdafd527f058e9b8014a4cbf7064dd35e573c2285a501971dca29b91d. The extra fields are fifth-degree splines in the polar parameter with vanishing two-jets at both ends, tensored with angular fifth-degree splines on the **material** half circle. The horizontal components are antiperiodic over that half circle, the height is periodic. These enforce just the half-turn. The polar height, two diagonal curvatures and one mixed quadratic coefficient are variable. The added mixed term uses $\sin 2u$ while the diagonal difference uses $\cos(2u+\pi t)$. These two terms coincide up to sign at $t=1/2$, so the additional pole coefficient is then redundant and does not span the full quadratic data.

Use the two common radial scale functions of the old fit only as a reference frame. In that frame form $G_i$ from the actual full derivatives of the new fields. Eliminate the common tensor by the pointwise mean $\bar G$ of the **three** fields at the very same labels. Charge $\sum_i\|G_i-\bar G\|_F^2$ and a lower-weight regularizer $\|\bar G-I\|_F^2$ with the configured squared prices. The physical focal cost uses the forms of the actual field at each time. The directional derivative checks have relative discrepancies below $4.25\cdot10^{-8}$. The relative spectral checks below are against $\bar G$ itself.

|time|first spectral peak|last spectral peak|last focal|last mirror ratio|last sampled radius|
|---:|---:|---:|---:|---:|---:|
|0|0.0232550|0.0165480|1.1146204|0.9045042|1.4819180|
|0.125|0.1602911|0.1660993|2.0758614|1.0210649|1.4929866|
|0.25|0.2414257|0.2576794|1.7492539|1.1656191|1.4976518|
|0.375|0.1741051|0.1928002|1.8788219|1.0893206|1.5209914|
|0.5|0.0214413|0.0187435|1.1197476|0.9060202|1.5438040|
|0.625|0.1326234|0.1713721|2.3696548|1.1890390|1.5461563|
|0.75|0.1822932|0.2144976|2.1149668|1.1402529|1.5241879|
|0.875|0.1549902|0.1761009|2.0122917|1.0453872|1.5521868|
|1|0.0235419|0.0217394|1.2445649|0.9025437|1.5405752|

The minimum sampled determinant of $\bar G$ in the old radial frame is $.75513334$ at the second stage. The last spectral peak on just the three fitted times is $.021739$ to six decimals. However the remaining six evaluations of the interpolated physical fields are essential. Their errors exceed those of the earlier radial solution by a large margin. At time $.25$ the peak occurs at radial fraction $.127893$ and normalized material angle $3.4580078125$ in units of $\pi/4$. The largest sampled focal ratio occurs near the pole at time $.625$. Even the last initial sampled radius exceeds $1.48$ and its mirror across the origin is present. The parameterization in time, diameter, focal condition and full metric all still need work.

An additional test can hold exactly these three shapes and the eliminated tensor while translating the angular spline knots and solving six additional fields. This separates the change in the interpolation from a change of the fitted metric.

Output SHA-256 for whole-material-0.npz and whole-material-1.npz

- 8d8392892c606c2dfc194e6368695974d507e3345f7f2ddeb067efb3ebb89c44
- 3fc37f9da27f09cfd09ce909bf6e3c510ed27fd722b8cac734bcbf5de39981c8
