# Five complete Cartesian annuli on the larger shoulder and the nonround polar disk

The larger relieved waist and both negative shoulders are retained. The receiving nonround disk has $S=.94$, $h=.47$, actual cut $\alpha$ and pole height $H$. Each new annulus is a positive physical radius $R$ over height and world longitude. The previous two fitted interior meridians have been released. Both spatial and material coordinates of the present position vary on the full angular annulus.

At each boundary we transform the given Cartesian position and its five derivatives from $(s,u)$ to $(z,\phi)$ using the measured two-dimensional Jacobian. In computing each physical Hessian we subtract the two contributions from the Hessians of the coordinate change. The boundary functions prescribe $\log R$, its physical height slope and height acceleration. Compactly supported radial Hermite corrections impose these three functions on both ends of one position. The degree-one angular lift also matches the two radial derivatives of the true longitude. A piecewise cubic radial density, integrated once in material distance at fixed physical longitude, matches the two physical height rates and has total integral one. The code additionally evaluates the Jacobian after composition with the actual angular lift. Each candidate has a positive radial reference given by the quintic Hermite interpolant of its logarithm with both hard metric two-jets.

## All five finite objects

The following values are from the independently shifted, larger material layout. $g_{\rm err}$ is the largest absolute relative metric eigenvalue error. The shape operator is computed again in physical coordinates, after evaluating the actual material location there. Negative and positive rolling-ball values are physical penetrations, including the reflected whole annulus and both sampled hard pieces.

| Index | $\alpha$ | $H$ | $L$ | $g_{\rm err}$ | Peak absolute curvature | Minimum chart Jacobian | Maximum sampled norm | Inward / outward penetration |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.46 | 1.46 | 1.8 | 1.5337666 | 33.4549377 | 0.3278225 | 1.6544506 | 0.33798235 / 0.14470938 |
| 1 | 0.56 | 1.45 | 1.73 | 0.8859367 | 15.1595638 | 0.3826443 | 1.6565859 | 0.21511869 / 0.05327945 |
| 2 | 0.69 | 1.45 | 1.64 | 0.8688245 | 6.2365130 | 0.3873115 | 1.6597078 | 0.08083999 / 0.00000203 |
| 3 | 0.69 | 1.49 | 1.74 | 0.8765619 | 19.4780123 | 0.3854410 | 1.6556316 | 0.27028119 / 0.11205767 |
| 4 | 0.72 | 1.455 | 1.69 | 0.8910688 | 9.3790018 | 0.3817861 | 1.6579244 | 0.12335571 / 0.04034194 |

On the third Cartesian annulus the greatest measured curvature is 6.23651305 at material $(x,u)=(0.306666667,0.421719194)$, corresponding to physical $(t,\phi)=(0.345301620,0.285040078)$. Its greatest relative metric error is 0.86882453 at $(x,u)=(0.64000000,4.7123890)$. The true test radius is $.339$, so its measured curvature exceeds $1/.339$ and its inward normal ball is penetrated. The maximum sampled norm was below $1.660$ for every design. The two independent finite layouts give the complete measured positions and derivatives for continuing from these physical surfaces.

The maximum over the five annuli of the absolute seam discrepancy, ordered as $X,X_s,X_u,X_{ss},X_{su},X_{uu}$, was

| Boundary comparison | Six maximum absolute coordinate differences |
|---|---|
| 16384 original native shoulder labels | 1.1241e-15, 1.4433e-14, 2.6181e-12, 4.8234e-12, 3.2461e-10, 7.8301e-8 |
| 393 independent original material shoulder labels | 2.5563e-13, 5.0328e-10, 1.0851e-9, 4.2894e-7, 4.7060e-6, 7.9996e-6 |
| 2048 actual disk source labels | 2.3315e-15, 8.7153e-14, 1.8402e-13, 5.5614e-11, 1.1377e-10, 2.3806e-10 |

The finite shoulder input interpolates the archived native two-jet. The underlying exact hard shoulder comes from the separate regular Cauchy theorem. The independent $X_{uu}$ discrepancy is retained. Full-domain curvature and material-metric bounds for a successful completion are open.

## Recoverable records

Each definition plus the pinned hard shoulder determines the entire continuous C² position, its material map, and the proposed positive reference. The source is [the physical height graph](../scripts/r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder.py). The five definitions and larger-grid files are listed below. The archive also contains all five smaller grids.

| Definition SHA-256 | Independent six-jet layout name | Bytes | Layout SHA-256 |
|---|---|---:|---|
| `9f4543221370cc5c611ad4b8d7dc99cc8e3e7c9ffcc5e1d75185557834df576f` | `complete-height-graph-00-layout-1.npz` | 9281834 | `7e26a11ad6d27586b552a1cb39438a043d8b22e0403d16745c6d80fdf2f4618f` |
| `41a7e4687af2c574f9f47c0410ce96ab6dc4033497aa89f5a4b5787ccd29a7a3` | `complete-height-graph-01-layout-1.npz` | 9284540 | `98615b15b27080751f5a7c16e5f97e14da93914f0e6d1a0ed2957de050765311` |
| `faf46203846914b0d3e6ffc0cae0ab4410a15df6b3d251826e2471fe48f351bc` | `complete-height-graph-02-layout-1.npz` | 9289552 | `0ec872ead825a471649d8608cb361988d1cdac59c6dc951300c93a455f65c453` |
| `eb80e4fbc67ece0fa19420a4302a7c816e2aff7d8f8fedce15097bb14d4ff01c` | `complete-height-graph-03-layout-1.npz` | 9295093 | `6cf8bf105b7c462f0949d7b5ffeecc1803648dfec82e95ca715e0233f49bd7d5` |
| `97e56e6d61e6bf3e119ff3db331a036811d6d7f954faa13426678301a60e2ac1` | `complete-height-graph-04-layout-1.npz` | 9298833 | `4a463c9bf4759371a36c6b1cebcda67cf02d709fbaf9415fa905104cd0d63133` |

Run [47383540162](https://github.com/Rogerhu12/math-research-public/actions/runs/47383540162), job `145217705376`, attempt 1, completed at trigger `e018da95ff89a4a3c150760bf35ea82acc3943b2`. The core, entry, configuration and workflow blobs are `ba0c4f00152c67b632cb667865223cab5ff39011`, `8e93148591480664ffd646b04b17545768cb3d30`, `dd5bebb49393fa118648145920683de5edfa98ed`, and `138cf4735ca5f27015af0da0a6d0bd61f5a571e7`. The inner time was 38381994434 ns and the outer time including imports was 38751663652 ns. The summary has 21377 bytes and SHA-256 `00cf12e2d13930fcf16708a81b9f08a7d64709cb69b278519a95ca5a0f77be7d`. Artifact `15863629686` has 71190118 bytes and SHA-256 `4cc5f1f8a3b38e46c623df56c79f5c909f5793f59ec7308076b7b3f8aabff628`.
