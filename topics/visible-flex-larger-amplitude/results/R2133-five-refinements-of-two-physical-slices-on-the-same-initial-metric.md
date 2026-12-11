# R2133. Five refinements of two physical slices on the same initial metric

Extend R2113 using exactly the same reference, displacement spaces, knot bias, six-step solver, phases and independent test offsets. The new levels have $(112,72,48)$ and $(140,90,58)$ radial and angular cells. Reuse the three earlier positions directly for the physical curvature test of R2125.

Each entry below gives a maximum on the shifted five-subcell grid after the last step. Errors are relative spectral norms in ppm. Curvatures are the largest absolute principal curvature.

| Spatial level | Terminal peak | Terminal curvature | Peak at $t=.40625$ | Curvature at $t=.40625$ |
|---:|---:|---:|---:|---:|
| 1 | .316081 | 2.98979 | .317095 | 2.86599 |
| 2 | .121544 | 2.99522 | .150232 | 2.86959 |
| 3 | .055034 | 3.00194 | .116658 | 2.86892 |
| 4 | .026052 | 3.00653 | .084907 | 2.86926 |
| 5 | .025691 | 3.00948 | .070086 | 2.86953 |

The two new spaces have 27071 and 40721 coefficients. On level 5 the RMS errors are .009255 and .019288 ppm respectively. The terminal peak is on the band near $(x,q)=(1.06436,1.52322)$, away from the earlier join. The intermediate peak is on the cap near $(y,q)=(.55213,.87865)$. At these two phases the largest displacements over the test grid are below .0000143 and .0000223. The largest Frobenius changes of the position derivative in the original initial metric are below .000496 and .000969. On the first level both displacements exceed the R2121 threshold. On the last four levels the sampled changes and curvatures satisfy its numerical tests, without a between-grid certificate.

Thus both peak sequences decrease five times if measured from the initial uncorrected slice. The endpoint improvement from level 4 to 5 is small. Neither these two sequences nor the sampled curvature bounds show that a whole movie approaches machine precision.

## Reproduction

Restore [deeper_seam.py](../notes/r2133-158.json), [physical_jets.py](../notes/r2125-156.json), [seam_sweep.py](../notes/r2113-154.json) and [angular_panels.py](../notes/r2101-151.json) with the R1839 loader. Use the R2101 software and input together with sweep.npz from R2113. Run deeper_seam.py. Run 48835911478, job 150162491818, artifact 16551478854. All 24 new steps and all six earlier physical checks completed. The SHA-256 values of the untracked outputs are

* seam_geometry.json `59bd1a1a09bc1f19078e2e90640e2dd9b44ebc434e90ed7e7c5f7e02ccde955c`
* deeper.json `110465b383fbb23cfd756bb9b918c6b8a3b9293270b70cc942b2446c50811de0`
* deeper.npz `1274f158e6bec02da6595a6eb8447bf49eccde5f0ca5173fd7dfbba93f344288`
