# The selected hard-cap chords do not exceed nine new actual long paths on the explicit corrected sphere

Run [47498381566](https://github.com/Rogerhu12/math-research-public/actions/runs/47498381566), job 145606583341, read new long material paths on the **unchanged explicit corrected sphere** from runs 47494659686 and 47495688726. This is distinct from the independent root implicit-coordinate worlds.

No selected pair gives a positive chord-versus-path necessary-error estimate. The observed path lengths are much larger than the corresponding chords. Thus this diagnostic supplies **no exclusion** of the current physical input. It also does not prove feasibility of a common metric or a lower bound for the shortest intrinsic path.

## 1. Same material points on the preserved hard caps

There are fifty fixed marks: each pole and twelve equally spaced angular marks on each of the two material circles $\theta=0.25,0.5$ on each cap. Their actual Cartesian six-jets were read at seventeen times $j/16$. The compact normal corrections vanish on the complete hard caps; this is checked by their radial support separation. Both registered positive material-coordinate changes also vanish on $|s|\ge \mathrm{pole}-0.62S$ because their complete compact radial basis and its first two derivatives vanish there. Consequently the marks are the same material points before and after those coordinate changes.

A cap shortcut remains within $\theta\le0.55<0.62$. The exact intrinsic cap metric is the round spherical metric of radius $S$, although the cap's physical image is generally a nonround spindle. The shorter round-metric arc in this disk is a valid material path, with length $S\operatorname{atan2}(|v\times w|,v\cdot w)$.

For any fixed pair and a physical path of length $L$ at one time, let $d$ be its actual Cartesian chord at another time. If all time metrics lie between $(1-\epsilon)g$ and $(1+\epsilon)g$, then
$d\le\sqrt{(1+\epsilon)/(1-\epsilon)}\,L$.
A genuine upper bound $U$ for $L$ with $d>U$ would therefore imply
$\epsilon\ge(d^2-U^2)/(d^2+U^2)$.
The numerical quadratures in this run are not directed upper bounds; a positive observed gap would first need rigorous enclosure. Here no positive gap occurred.

## 2. Three new graphs and nine new continuous-coordinate paths

Each time $0,1/2,1$ used a 129 by 96 native grid, with 49,056 numerical core edges and 14,520 analytic cap edges. Dijkstra supplied actual material paths between all marked pairs. The two largest cross-cap chord-to-graph-length ratios and the pole pair were then selected for continuous angle optimization along the same 129 radial stations.

The two selected cross-cap pairs were marks $(23,40)$ and $(22,40)$ at all three times; the pole pair is $(0,25)$. Each finite optimized path is defined by its saved station angles, straight native-coordinate segments between successive stations, and analytic cap legs. No shortest-path theorem is asserted. All nine L-BFGS-B searches reached their registered seventy-iteration budget; their best actual saved paths remain usable.

The same selected paths were then read at new Gauss orders 8 and 16. The table reports the order-16 values and the order-8/order-16 difference.

| Path time | Fixed mark pair | Largest actual chord over the 17 witness times | Numerical path length | Absolute quadrature difference |
|---|---|---:|---:|---:|
| 0 | 23, 40 | 7.590427881 | 10.094529218 | 5.550e-6 |
| 0 | 22, 40 | 7.726098425 | 10.300902770 | 5.520e-6 |
| 0 | 0, 25 | 7.123804686 | 10.656633781 | 5.906e-6 |
| 0.5 | 23, 40 | 7.590427881 | 10.342017421 | 5.847e-6 |
| 0.5 | 22, 40 | 7.726098425 | 10.553713844 | 5.763e-6 |
| 0.5 | 0, 25 | 7.123804686 | 10.885672488 | 6.107e-6 |
| 1 | 23, 40 | 7.590427881 | 10.584694610 | 5.722e-6 |
| 1 | 22, 40 | 7.726098425 | 10.792065840 | 5.648e-6 |
| 1 | 0, 25 | 7.123804686 | 11.125903096 | 5.733e-6 |

All nine maximum witness chords occur at time 1. The largest chord-to-graph-length ratios were 0.7441092461, 0.7255614990 and 0.7086662755 at the three path times. The optimized pole paths were 10.6566337808, 10.8856724879 and 11.1259030965, while the maximum pole chord was only 7.1238046863.

The reported symmetric common-metric necessary-error estimates and the corresponding estimates assuming that path frame itself is the exact reference are **zero for all nine paths**. The difference among these upper-path estimates at different times is not a proof that the true intrinsic distances differ. A distance comparison would also require a lower bound, which this run did not compute.

There is no positive gap here to justify further directed refinement of this specific chord test. Continue the constructive physical/common-metric work using a distinct operation.

## 3. Retained physical definition, cost and source

The movie definition is unchanged: 'movie-0.npz', 10,678,495 bytes, SHA-256 **3dcc4cace97f5dbedb3de1b8c0ef5ca1b8f7537a1e13e759a54f86937c62bb0c**. The compact normal correction is 'normal-fields.npz', 1,136 bytes, SHA-256 **c4ec66d0bcade07d66e3c75d6c776a439f7b31307209a89d12852bad3c713024**.

New cost: **955,090 physical point queries**, with all six Cartesian jets retained; **three graphs, nine paths and 678 distinct path evaluations**. Zero coordinate PDE solves, shape fits, curvature scans or old endpoint-certificate computations were repeated. Identical optimizer queries were served from the local exact-argument cache. Scientific wall time **13.408721332 s**, including imports **13.904799601 s**.

Trigger '4fdbd25af4a94e68fa62ecdcff4f58949e3f6498'. [Entry](../scripts/r939_read_actual_long_paths_between_preserved_hard_cap_marks_of_the_explicit_corrected_spindle_sphere.py) blob 'd1d9f95211c622171fe597e3033199b1be8defd6'. [Configuration](../computations/registered-long-paths-between-common-hard-cap-marks-of-the-explicit-corrected-sphere-20261205.json) blob 'f5e33a520e3a29f9ad1d18ea1a82c1bc099895e4', SHA-256 '59ce218f41c836635a73746539ee7f56a7fdf055edf00a4e4d1540eec094cfab'. Workflow blob 'ed1dc8656ded1c3e2e4b975c8af6385b36db869d'.

Summary **15,831 bytes**, SHA-256 **a630a0880325847cb0cb19c9b00a1b09489ae31316b9ab64219946b14032448e**. Artifact **15923785852**, **152,192,038 bytes**, SHA-256 **e4f9de921833102e74149c3c81a279579e552b57744642cc3a2b4adafa366fed**.

The artifact carries the unchanged physical definition, all hard-mark jets and chord arrays, every graph edge's paid quadrature and six-jets, all predecessors and distances, every optimizer evaluation and gradient, and every selected path with its two refined readings. Recovering any paid path does not require rerunning a graph or optimizer.
