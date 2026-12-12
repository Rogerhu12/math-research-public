# R2451. The optimal nodal positions for a fixed physical Whitney gradient are determined by circulation

Prescribe scalar gradients $g_i$ at distinct spacetime sites $s_i$, but allow the scalar values $f_i$ to vary. For an oriented cycle $C$ put
$$
 A_C=\tfrac12\sum_{ij\in C}(g_i+g_j)\cdot(s_j-s_i),\quad B_C=\sum_{ij\in C}|s_j-s_i|^2,\quad D_C=\sum_{ij\in C}|g_j-g_i|^2.
$$
Include the two-edge cycles. The minimum Lipschitz constant for a gradient extension with those prescribed gradients is
$$
 L_*=\max_C \frac{2|A_C|+\sqrt{4A_C^2+B_CD_C}}{B_C}.
$$
This is a finite-site result and imposes all pairs. Indeed the exact two-point Whitney condition for $L>0$ is
$$
 \left|f_j-f_i-\tfrac12(g_i+g_j)\cdot(s_j-s_i)\right|
 \le \tfrac14\left(L|s_j-s_i|^2-|g_j-g_i|^2/L\right).
$$
It is a system of directed difference inequalities. Finite shortest-path potentials exist exactly when there is no negative directed cycle. Summing both orientations of a cycle gives $LB_C-D_C/L\ge4|A_C|$. Solving gives the formula. A common affine function handles $L_*=0$. The sharp scalar extension theorem used in R2443 realizes a feasible full jet at this price. Equivariant data can average the feasible nodal values over the reflection group without increasing $L$. In particular odd clock reflection fixes the entire initial slice of the resulting antisymmetrized field.

**Actual movie.** On R2151 we kept the true polar correction to the tangent Gram at all selected spacetime sites as in R2447. Only the three coordinate values were freed. Two-edge cycles start the lower bound. Negative cycles discovered on a sparse graph supply longer witnesses. Every trial potential is checked against all pairs capable of exceeding its threshold. If $D=\max f-\min f,\ G=\max|g_i|$, pairs at separation $r$ have Whitney price at most $4D/r^2+6G/r$, which gives a finite exact omission criterion. The numerical calculations below are binary64. Their per-axis lower witnesses, upper estimates, and reconstructed prices are in the archive.

| Material seeds | Time scale | Sites | Root sum of squares $H$, zero values | $H$, fitted values | Nominal held maximum (ppb) | Largest held power-gap upper estimate (ppb) |
|---:|---:|---:|---:|---:|---:|---:|
|10|.5|966|338.07954|149.15316|2.596556|14.675619|
|10|1.5|966|56.37519|49.31857|2.601071|2.601104|
|17|.5|2430|344.21336|151.66899|2.610869|25.453294|
|17|1.5|2430|56.83148|50.04191|2.678094|2.678110|
|24|.5|4278|344.21336|151.66899|2.610742|2.610797|
|24|1.5|4278|56.83148|50.04193|2.678137|2.678160|

At 4,278 sites and time scale 1.5 the three coordinate lower–upper estimates are respectively [40.24884,40.24917], [26.73978,26.74014], [13.00626,13.00632] in $10^{-9}$ units. The physical held Gram on the early shoulder remains above 2.67811 ppb after allowing for the power-center gap, compared with 2.61086 before the correction. Thus the values materially reduce the cost of extending the exact jets, while dense physical coverage requires further freedom. Some small-time-scale power-center upper estimates are much wider than their nominal prices. A nominal decrease in those rows does not claim a verified decrease.

[Immutable computation including the shortest-path, reconstruction and candidate-pair checks](https://github.com/Rogerhu12/math-research-public/blob/3c5b1469378ffc4db452150ea8924c566237c679/.github/workflows/larger-6b811939-physical-spacetime-cycle-optimization-of-all-nodal-values.yml) · [Six archived public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48941938865). Below are the generated JSON and NPZ SHA-256 digests.

| i | JSON | NPZ |
|---:|---|---|
|0|`e851d0607306ba66f0b4f59e7e9768f560e070525c105a9405dc34fdd5064acc`|`0b72a8e19501e1213e0158d246694ad4e2475ee01ac26c6f6cad03257cb68096`|
|1|`666cbfde713ba9563ead025785abdb56bc2c106d6bd0f9397a90cc5d64039ece`|`a373e7d97bf86733494a485aa43a3791330b0bab45ff7c187511a2eae39b20b7`|
|2|`cb464c63f9f020566a0e361ea8ae200c286436d207b427378768d1461e85dbc1`|`516ce0306a35156724b87fa88e14dffbc4f612c50038297121dd6941ae96043d`|
|3|`bb9480ce9260da23fe04b8b556b72c5a8e5ec64e6c3d8796c79cfd83356dd8f3`|`d20b44816c1e312d0350c6c0335aa2589e1b6f37e438b9b51eca91bc68ff046d`|
|4|`5187982ce6f602b4bb526f1a3f4489a031dfc14fb1b824cea6554dfcedabba2d`|`c430829559d3ea9a2b18e91546ee6999306cb3f99324cc93a52059590ab2e9c9`|
|5|`3a4b0be27562cd075fb65df163f8b934fabea924374e4ca851915d31adb20462`|`4ffe860598d75080274669d871c944c5d12f312a5ffd4dc79827b6163a1c7038`|
