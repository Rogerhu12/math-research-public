# R3316. An axial 393 motion with the refined terminal graph in the original material labels

Use the single 393 clock and the original $P$ of R3116. On the first 386 intervals use the R3272 height, label and axial matrix. At knot 386 all three fields vanish, so on the remaining six intervals one can use R3288 with the last knot replaced by R3300 and no axial matrix. The regularization from R3208 is simultaneous, exact on a zero field. All fields thus join on the common time face. The initial surface $X$ and its material metric $g_*$ stay fixed. R3272 and R3288 give reach $>.330655>D_0/10$ throughout and
$$
 \delta_{\rm mat}>.6636541>.2D_0,\qquad \delta_{\rm E}>.0653541 .
$$

## Reconstruction

For an interior knot use R3292 with the R3272 height and label fields, followed by multiplication of the output positions by
$$
 \operatorname{diag}\left(\sqrt{1+S_{ii}/10^9}\right).
$$
The square root does not enter the inverse label problem. The positional error estimate of R3292 increases by a factor at most $\sqrt{1+4/10^9}$. The binary arrays in the combined R3272 archive are a numerical representation of the selected exact combinations. R3272 uses the integer lists and the exact fractions for its geometric assertions.

At the last knot denote the R3288 field by $a$ and the proposed full R3300 field by $b$. Evaluate the four components and their derivatives as
$$
                 (W,h)=\tfrac18(W_a,h_a)+\tfrac78(W_b,h_b).
$$
Use each spline's own partition at the same unknown point of the inverse equation. Sum before projecting the label field, taking its inverse, and evaluating the graph. At a pole sum the two constant terms of the scalar polar supplements with those same weights. On the incident interval interpolate from knot 391, retaining the two partitions. In particular no numerical insertion of the R3288 field into the finer partition is required to define the motion.

The [source](https://github.com/Rogerhu12/math-research-public/commit/13c571daa6c1f9eacade5216c35701d45e06d0d0) ran in [job 151132454395](https://github.com/Rogerhu12/math-research-public/actions/runs/49130576665/job/151132454395). Restore the inputs as there and run `python mesh.py` from the restored data directory. The default knots are $0,19,174,176,178,185,190,206,386,390,392$. The options of R3292 apply to any subset of the 393 knots. All eleven output meshes have 30,562 vertices and 61,120 faces with the same ordering and orientation. The largest final measured tangential residual is below $8.1\cdot10^{-16}$, and the smallest triangle area exceeds $5.70\cdot10^{-6}$. At the terminal knot the maximum measured change from $P$ is below $3.49\cdot10^{-9}$. These are numerical checks of the samples and connectivity.

## A strict gain and a strict loss at specified contacts

There is a separate computation of the R3292 relative forms at the last knot using 320-bit arithmetic. On the shoulder the heights and raw label functions are evaluated as exact linear combinations with the two different clamped bases. Put $p$ equal to the raw price in ppb at each contact. The price after the geometric construction at the corresponding marked label lies between
$$
 \frac{p(1-10^{-4})^2-.00056}{1.00021}
 \quad\hbox{and}\quad
 \frac{p(1+10^{-4})^2+.00056}{.99979}.
$$
The raw column gives outward roundings in ppb. The right column rounds down after all charges.

$(s,q)$ | Original $P$ | Raw corrected | Corrected lower
---|---:|---:|---:
$(.014378905152811506,.8884035735707169)$ | .47994156–.47994157 | .51990776–.51990777 | .51913476
$(.023134275446070218,.8884035735707169)$ | .62900184–.62900185 | .51937044–.51937045 | .51859766
$(.023134275446070218,.8899652022075586)$ | .62919322–.62919323 | .51820399–.51820400 | .51743169
$(.023188143078557245,.2630912411596668)$ | .30284149–.30284150 | .30191133–.30191134 | .30122769
$(1.7578591820328242,.7337013809772567)$ | .19997430–.19997431 | .20247832–.20247833 | .20183544

In the third row the corrected upper bound is below $.5191$. This improves strictly on the R3292 lower bound $.60360244$ for the previous terminal choice at the corresponding contact. In the first row the corrected lower bound exceeds the original price and gives a strict whole-time obstruction **above $.51913476$** for any choice retaining this particular terminal map. The preimage points are fixed here, and each corrected price is evaluated relative to the material metric at the image of that preimage under its own label map.

## Remaining maxima in the interior

On the two R3204 grids the new last interval and its five predecessors have both prices below $.697$. Thus R3272 gives unchanged full-clock control bounds $.838072$ and $.857169$ and direct bounds $.818922$ and $.857169$ for the two finite tests. There are three different limitations.

* Intervals 175 and 176 share the same partition-grid direct value above $.8571685$, at the common knot. The shifted-grid direct tests stay below $.794$ on both intervals. The discrepancy persists when retaining physical time values instead of the controls.
* Intervals 205 and 206 have a shared value above $.8521408$ on the partition grid but their shifted-grid maxima stay below $.697337$. These two intervals have no axial correction in R3272. The full proposed joint replacement on knots 200–212 was already below $.788280$ across both grids for the entire block. It was excluded by the smaller shifted price of that block alone.
* On interval 185 the shifted control price exceeds $.838071$ while its direct samples stay below $.818922$. The partition control price exceeds $.846492$ and the direct samples stay below $.827389$. Here the time enclosure and the spacing of the direct samples can both affect the comparison.

The first two effects occur even at the same physical time on the same motion and cannot be removed just by subdivision in time. The shifted mesh includes a cosine-spaced central grid and a uniform polar supplement, whereas the partition mesh includes each spline breakpoint and three shifted points per span. Their spatial contacts can differ. These numerical comparisons locate further tests and give no upper bound between spatial nodes.

[Artifact 16683281405](https://github.com/Rogerhu12/math-research-public/actions/runs/49130576665/artifacts/16683281405) contains the generator, eleven matching PLYs, and the contact test. Selected SHA-256 digests are

* `adaptive-mesh-393-000.ply` — `8f47c5e6953a1c941f775be29fa24629e59f09a6af5a8c287131b9a9612ad2f8`
* `adaptive-mesh-393-392.ply` — `fcfdd9572393114caf3c5c39cf331fe8999f1c7b19413986bca69b20d2ffc796`
* `adaptive-mesh-393-list.json` — `d06e115b3409f75b8b91e848aa88ee00895158fba3849a8cf5584369c3f34058`
* `adaptive-mesh-393-true-graph.json` — `c614c1aa7ca962e71b3ff4dae5f707998508c88d16c23679499cf22752e84669`
