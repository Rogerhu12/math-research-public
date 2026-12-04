# Finite 25-control full-turn cap diagnostic and independent 48-mode check

**Floating-point observation, 2026-12-05.** This keeps a particular plane waist, its computed whole negative material development, and its own altered oscillator positive side together. The positive side differs from the Gaussian-and-sphere metric of R395. Positive feedback here is a finite-dimensional numerical solve. It does not give the actual complete R393 response.

The [self-contained Node source](2026-12-05-a95a6ced-25-control-full-turn-projected-chart-diagnostic.mjs) is at commit `a08ab5ef92e9e330b186032a3c089c6e2fe93acf` and content blob `fec2283a6cec1eb1ecc3b895695aa37c1aec2547`. It uses no package or data file. The code fixes a curvature amplitude .15, $H=.32$, a shift of the oscillator potential, seven sine coefficients in the normal-angle clock, five localized radial potential multipliers and twelve additional true-plateau-preserving angular controls. The full continuum angular formulas are in its source comment. For each tested angular resolution, the negative material evolution and cap calculation start from those same 25 coefficients.

```sh
f=topics/visible-flex-exact-nearby/notes/2026-12-05-a95a6ced-25-control-full-turn-projected-chart-diagnostic.mjs
node "$f" --task physical --nodes 1024 --layers 900 --modes 48 --res 500 --pole 8 --end .00005 --steps 3
node "$f" --task chart --nodes 512 --layers 650 --modes 36 --res 420 --pole 8 --end .00005 --steps 3 --iters 8 --angles 1536
```

Both entries were run with these arguments in the JavaScript evaluator, using the source stored in that Git blob. In the independent 48-mode physical check, the root mixed sine-row discrepancy across $n=2,4,\ldots,96$ had coefficient $\ell^2$ norm 0.000174786563517, largest coefficient 0.0000576172001819, omitted-mean $C$ discrepancy -0.0000112644208292, and $\ell^2$ norm 0.0000933727897857 on the twelve additional rows $74,\ldots,96$. For example $M_{74}=-0.000044583417889$ and $M_{96}=-0.000044322137887$. The reported cap length 1.6372931301 and sampled peak curvature 7.5348184421 are diagnostics for this computation.

The second command instead computes a finite directional boundary correction for the angle in R393, rounding the old pole below physical radius .002. It samples 1536 points per quarter. The sampled $\|P_{\ge4}\Delta T_\gamma\|_\infty$ was .00028674153 before correction, .00007795693 after one iteration, and 0.0000976532526566 after eight iterations. At that last iteration the coefficient $\ell^2$ mixed error was 0.000158478696798 and the sampled mixed-row sup was 0.000530912976110. The two low directional coefficients were 0.0000398644892233 and -0.0000722176956549 in the source's signed convention. The positive curvature convention of R393/R396 reverses the signs of all signed second-form entries if converting the physical source data from its outward convention; neither sign convention produces the identity of the complete mixed row from these numbers.

The extra modes and the directional residual both remain nonzero. No uniform tail, controlled passage to the cutoff rim, exact finite-dimensional zero, or weak-star mixed-row convergence follows. In particular this is not a verification of R395(6) or of the R396 one-sided low-mode condition.
