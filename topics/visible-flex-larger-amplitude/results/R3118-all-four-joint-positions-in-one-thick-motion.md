# R3118. All four fitted positions on one thick motion with a fixed joint metric

**Proved on the actual R3002 sphere.** With the single metric $g^*$, all four fourth-level positions at the stored $1/3,17/48,31/48,.972$ can be realized at their given times in a path continuous into spatial $C^2$, of embedded spheres on $[0,1]$. At all times reach is above $.3307>.1D_0^*$ and relative spectral error is below $196.4$ ppb. The initial diameter is below $3.306939$, and $\delta_{\rm mat}>.6628,\delta_E>.06450$. There are four closed neighborhoods as in R3110, each containing an open interval about its center, on which the same live time increments give a strict whole-sphere drop from above $.025$ to below $.0095$ ppb. This does not give a tolerance bound between them.

**Last insertion.** Use R3110 with the additional disjoint support at $e=.972$. Its field is the R3014 fourth position minus $Y_R(e)$, with the same cutoff and the same initial projection as at the other positive times. Here are upper bounds in millionths for the difference, obtained as in R3102, and lower bounds from the R2710 signed test at $k=3.02378$ on the new endpoint, before reversing disk scaling.

Chart | Change cells | Position | Differential columns | Hessian terms | Focal cells | Stretch | Margin
---|---:|---:|---:|---:|---:|---:|---:
Shoulder | 784 | .759 | 6.023, 35.212 | 870, 2364 | 1234 | .22387 | .00000840
Disk | 520 | .015 | .864, .505 | 2486, 7590 | 815 | .81784 | .000747

The original embedding budget of R3102 covers these changes. Use $p=.000036$ on both charts and $q=.00324,.01008$ respectively by quadrature for the differential and addition for the Hessian. By R2159 and R2506 the differential on B-unit directions has squared length below $26\cdot10^{-9}$. Thus R3014 and the variance argument of R3102 leave the frozen segment metric above $.999999g_B$. Take $r=.000161$ for the differential in the varying segment metric. The new variance is within the $200$ ppb allowance of R3102, and the changed position is within the same $.12$ ppb live allowance. The positive support changes neither endpoint of the full path.

**Small shoulder margin.** Use the actual endpoint bounds $25,150$ on the two derivative orders checked in the curvature test. Even after undoing disk scaling and adding the differences, the segment bounds $30,180$ of R3010 suffice. Consequently the half second derivative bound $kp^2+rq+270r^2$ is below $.00000754$ on the shoulder and $.00000864$ on the disk. These are below the new endpoint margins even after division of the disk margin by $(17/16)^2$. The original endpoint has nonnegative margins by R3006. Apply R3010 to interpolate through the segment with stretch above $.20$ and to pay the live jet change by increasing $k$ by $.00010$. This proves the all-time reach claim. Finally R3014 supplies the same $1/35$ and $1/166$ bounds as at the third insertion, so R3110 with jet threshold $3.8\cdot10^{-13}$ proves the stated neighborhood comparison.

[Run 49043718471 source](https://github.com/Rogerhu12/math-research-public/commit/c5c35870d86509967c104a9527e084a6eed7ac68), part 5

[Run 49031574024 source](https://github.com/Rogerhu12/math-research-public/commit/c644edca7bd8c1e6fdac824c0376eb15487bb289), parts 8–9. Report SHA-256 in order

```
8800cb35154539824a11ce5b86dc0a85f9377fbe37f7bcdc36de3166902dbe6f
07361c1f798bfa3be6ab5d42f625097128a28de8e11c6b967cc628057daf1ea5
9b4a7d1f1d78e2cea8938d0b29acac9566306930fbe3c3d70ba1fe22a632c210
```
