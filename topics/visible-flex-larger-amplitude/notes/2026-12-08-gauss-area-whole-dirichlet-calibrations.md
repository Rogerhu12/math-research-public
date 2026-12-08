# Full Gauss-area Dirichlet calculations on the oblique spindle and the lower-curvature hard waist

The positive cap in R1418 is represented using the material angle as a function of normal longitude. These two cold calculations prescribe its normal rim curve and its intrinsic radial metric, solve the nonlinear disk equation for the potential, and measure the material angle returned at the rim. The shoulder positions, full rim frames and target angular clock are used for comparison after the solve. All generated nodal fields remain runtime data.

The pure entry is `circle_front/gauss_area_cold.js` under `computations/reverse_6b811939`. It takes, in order, the case, angular modes, radial collocation intervals, independent hard-source angular samples and radial steps, and physical-world radial intervals and angles. The nonlinear Dirichlet problem uses a graded radial grid, centered derivatives for its block radial Newton solve, and an angular Galerkin projection. The independent physical audit uses a single piecewise quintic interpolation of the calculated potential and Fourier differentiation of the actual recovered Cartesian positions. The endpoint rotation check tests strictly increasing longitude of the finite Hermite interpolant in floating point; it does not enclose the whole geometric normal curve. The positive shoulder metric is the continuous ODE with its original proper-length germ; Hermite samples of its radius and angle approximate this input.

```sh
node gauss_area_cold.js spindle 24 180 4096 0 384 256
node gauss_area_cold.js slow 24 160 2048 2458 640 256
```

Both calls completed in the V8 evaluator using the same CommonJS sources. The exact single-line JSON output, serialized by JSON.stringify with one final LF, had 2036 bytes and SHA-256 `0c205b00171b8543dbee7892c4b8f5f200b908100dd3a518edcbc4c575356105` for the spindle and 2185 bytes and SHA-256 `d55ae0a1bb34296594b49688c2b041f72d286cb380f1af78698fc6e75ee9078f` for the new shoulder. The longitude Hermite guard was added subsequently without changing the accepted interpolation arithmetic.

| Physical measurement | Exact R1244 spindle control | Lower-curvature hard input |
|---|---:|---:|
| Complete angle error on the retained Fourier trace | .00000423476 | .31256391 |
| Supremum of omitted angle trace | .00000304055 | .00101632 |
| Supremum of normalized disk equation on independent shifted grid | .000100868 | .13521934 |
| Shifted-grid RMS of the same equation | .0000106333 | .00704736 |
| Relative angular Gram error of the recovered Cartesian world | .00000434182 | .00029080547 |
| Relative mixed Gram error | .00000405196 | .00004124934 |
| Integrated position defect compared with independently differentiated position | .00000514009 | .00087778785 |
| Position gap after one common axial translation | .00000109521 | .15657926 |
| Unit radial, angular and normal discrepancies | .00000520307, .00000530795, .00000704162 | .11911220, .38582190, .38584273 |
| Actual physical curvature maximum on audited rings | 2.85656160 | 3.18981109 |
| Minimum signed support and twice the maximum centered radius on the cap samples | .00037430, 2.25592672 | .40819321, 2.70282971 |

The spindle is the known disk with parameters $a=27/40$ and $R=23/20$. Its analytic curvature maximum is 2.85662963. For the new shoulder the hard input has $r=.94899123239$, winding-one normal rim, $p=.24687691600$, $K=.02677950157$, hard Gram error $8.43\times10^{-10}$, and a protected quarter-phase window of total width 1.76900705. Its known material gap is .60831001. The returned first four even angular coefficients differ from the true rim by +.22390884, +.08343674, −.02067005 and −.02433546. The formal cap curvature calculator, which uses $l=(K+m^2)/n$ off a root, returns 3.22802133. The table uses the separately differentiated actual Cartesian world. The regular pole requires its Cartesian compatibility conditions in addition to the finite-ring tests. The cap and shoulder remain separated at the rim, so their geometric samples do not give a single closed sphere.

For an independent nonzero residual check use `makeModel` with $u_b=-.25$, $r_b=\sqrt{1-u_b^2}$, $K_b=1$, boundary coefficients `ib=[-.015,.018], qb=[-.035,.018]`, options `{J:2,N:2,localize:1}`, and parameter vector `[.08,0,.03,0,0]`. The angular and mixed physical Gram errors tend to .023201699 and .068940364. Keeping 128 angles and taking 32, 64, 128 and 256 radial intervals, the discrepancy between the exact R1418 defect integral and the independently differentiated Cartesian positions was respectively $1.1333\times10^{-6}$, $9.56\times10^{-8}$, $6.42\times10^{-9}$ and $4.14\times10^{-10}$. This check exercises the sign and normalization of the recovery formula away from a solution.
## Retained complete pure source

All files below are under `computations/reverse_6b811939/circle_front/`. They require only the already-retained hard-prefix/material/Fourier parents. The guard checks each Hermite segment's derivative quadratic, its interior vertex and the one-turn condition; it leaves healthy accepted interpolation arithmetic unchanged. The regular-pole compatibility, continuous error bounds and whole closed surface remain separate mathematical obligations.

| Source | UTF-8 bytes | Git blob |
| --- | ---: | --- |
| gauss_slow_waist.js | 2444 | `897de618e8606219102ee22ae6f585c7207e3558` |
| gauss_area_potential.js | 5467 | `3551b9d2d74b7de73fd026aead78b991beeeabe7` |
| gauss_area_fit.js | 3783 | `5e77c1424bcf8b186e36ad7600685308f7bbd95a` |
| gauss_area_dirichlet.js | 4529 | `e16d823f52a6a656e5de50697ba49a8f9c6dd5ed` |
| gauss_area_check.js | 2301 | `787d4d6a07edfe1020b8917f4a878687f4bb1e4e` |
| gauss_area_world.js | 4526 | `63b517ae9830025739b6327ff5e3f7f4281cf030` |
| gauss_area_design.js | 2201 | `5b3f9f3f5b2a177c1e80fbb4abdfc84f62753a51` |
| gauss_area_control.js | 2633 | `f1ddb52a244cc7950cc8813d7b85d5c13307ec68` |
| spindle_polar.js | 1820 | `2d4aa15b9e60db1f3b8f9b519fbf54fb2545de6b` |
| gauss_area_cold.js | 1409 | `1eb98850e06026f95c2ad3f2a8952cb7e98c3f40` |

The10:12UTC V8 replacement happened after both complete cold returns above. They were not running when that replacement occurred. Other in-progress full-control trials were interrupted and must retain their separate incomplete status; no such trial is represented by these two finished receipts.
