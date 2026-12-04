# Six poses of the wide polar disk and the first uncompleted curvature step

Run 47392943258, job 145250878284, completed six new physical and material measurements on the rotational metric chosen in run 47389762604. Each row uses the same lower hard shoulder and reference metric. The moving polar disk has radius parameter 1.14 and shape parameter .996801455 to the displayed precision. The positive and negative ordered normal balls use the sampled diameter of that row divided by ten.

| Seed | Polar rotation vector | Sampled diameter | Peak absolute principal curvature | Largest relative metric error | Negative-side penetration |
|---|---|---:|---:|---:|---:|
|0|(0, 0, 0)|3.01015242|3.68022393|0.27373061|0.00000000|
|1|(0, 0, 0.17)|3.01015242|5.18053829|0.89208274|0.02890532|
|2|(0.032, -0.024, 0.105)|3.00932869|5.17846446|0.65187196|0.03454843|
|3|(0.062, 0.013, -0.16)|3.00854161|6.26320492|0.93754409|0.05704340|
|4|(0.047, 0.057, 0.24)|3.00893016|7.23721443|1.80962115|0.06593051|
|5|(-0.021, 0.079, -0.07)|3.00739571|5.47816220|0.96880451|0.03595878|

The largest positive-side penetration on this first grid was below $2\times 10^{-16}$. The zero seed had the smallest sampled curvature and material error. All six passed the global invertibility test for the deformation of the origin ball. These measurements cover the configured sites and directions. The earlier independent meshes of the zero seed detected smaller positive penetrations that this first grid missed.

The first branch solved one new linear program. Its unscaled solution reached the chart test, where the exact comparison mixed a NumPy padding integer and a Python rational. The integer product in the comparison overflowed before the first trial. No trial amplitude, accepted step, held-out final body, or ray trace completed. The six seed measurements were saved. The numerical LP solution was held in memory when the process stopped.

The body and marking identities were replayed from run 47389762604. The three protected physical height limits were .32650000000000007 for the shoulder cutoff, 1.2853432688180322 for the moving cutoff ceiling, and at least 1.28984326881802 for the rigid polar disk. The follow-up restores the six measurements, uses Python rationals throughout the chart comparison, saves every subsequent raw linear solution before the checks, and changes the first direction's weights and trust limits. Both zero and tilted physical seeds remain available.

The official run took 75.541753382 seconds, including 74.631380614 seconds on the inner clock. The 11,351-byte summary has SHA-256 `8e4ad91f1023e46fbd90eb9fdc4212fa713b53f3d9c296013db419ac7524fc17`. The 8,274-byte artifact 15871571649 has ZIP SHA-256 `321b65307c3e8fe29c042fb01191bd4dbfda7eb90d4a5b8dd996850be5feb16b`. The workflow commit was `2cee247e4b418b9e14534ac56571ba67adbd2899` and the configuration SHA-256 was `d71a9cae751e7b5c9a021862efef19e93aa896a8511fa04fa57f936d33d7d898`.
