# R475. The actual fixed 53d metric forces curvature blowup from its prescribed rotational shoulders

**Proved for the rotational Cauchy data, not for every realization of 53d.** An isometric C² immersion of the fixed R434–R436 metric agreeing in position and first jet with either exact R436 rotational shoulder at its outer circle cannot extend through the adjacent complete flat material annulus. This holds for either height sign. Thus the numerical class retaining those exact shoulders has no C² limit which is an exact realization of the fixed metric on the complete surface.

This uses the already registered [noncharacteristic C² Cauchy uniqueness theorem](../notes/2026-12-01-3f95-fixed-rotational-cauchy-data-on-fitted-waist.md). The new calculation pays the literal 53d quantitative test explicitly left open there. No 31aa bound is substituted for this input.

## Directed test on the actual reference

Let v=(r−1.02)/.1. On the flat material strip the fixed metric is E(v)dv²+G(v)du². With ds=√E dv and f=√G set

$$W=1-f_s^2=1-\frac{G_v^2}{4EG}.$$

The binary64 R436 cap radius corresponds exactly to

$$v_c=\frac{1379227385882213}{2814749767106560}.$$

Reference coefficient SHA-256: `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`. Reference archive: `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`. The existing consumer uses 8192 meridian integral panels, exact polynomial derivatives and 512 closed radial cells covering [v_c,1]. Its strict outward bounds, rounded conservatively here, are:

| Sheet | W(v_c) lower | W(1) upper | Whole-strip E lower | G lower | G_v lower | Whole-strip K upper |
|---|---:|---:|---:|---:|---:|---:|
| Upper | .00014347580680 | −.00005778683451 | .01000113720 | 1.14276228820 | .21381090383 | −.00033033990 |
| Lower | .00014344490915 | −.00005774997891 | .01000114065 | 1.14276230628 | .21381098646 | −.00033042749 |

End curvatures are in [−.000349697766,−.000349669852] and [−.000349847451,−.000349819426]. These are directed intervals, with the stated entire-strip coverage. They are not discrete sign samples.

## Consequence of the fixed Cauchy data

The rotational identity W_v=K G_v shows that W strictly decreases. It has exactly one zero v_* in (v_c,1), and the whole-strip bounds for K and G_v make that zero simple. Wherever W>0, the rotational immersion has nonzero latitude normal curvature. Local C² uniqueness therefore propagates agreement with the prescribed rotational data from v_c throughout [v_c,v_*). If agreement stopped at an interior point, continuity of the jets and the same local uniqueness theorem would extend it.

The two absolute rotational principal curvatures are

$$|\kappa_u|=\frac{\sqrt W}{f},\qquad |\kappa_s|=\frac{|K|f}{\sqrt W}.$$

As v approaches v_*, the second quantity diverges, since f and |K| are bounded away from zero by the displayed intervals. A C² immersion near the compact circle v=v_* has bounded continuous principal curvatures. This contradicts continuation across that circle. Neither embedding nor any proposed reach radius is needed. Reversing the normal or the shoulder height sign leaves the contradiction unchanged.

## Scope for subsequent work

The finite-error R436 fields, R474 and its accepted numerical successors retain their measured errors and separately proved geometry. This theorem does not invalidate those finite-error constructions. It excludes using the fixed-shoulder class as an exact C² convergence problem without changing its physical Cauchy data. The complete six-chart problem may change those traces; a discovery problem may instead select a different complete metric. Neither is excluded by this calculation.

There is no claimed positive lower bound on C⁰ relative-Gram error. In particular this proof alone does not exclude an isolated approximate field below 1 ppm. It also does not prove impossibility of all 53d realizations or of the user's full problem. A sequence lacking a controlled C² limit cannot use small finite Gram observations to contradict this theorem.

## Reproduction

From the topic directory with the original R436 archive:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u scripts/3f95_strong_waist_rich_fixed_circular_cauchy.py R436/positions/metric.npz --arc 8192 --cells 512 --cap 1379227385882213/2814749767106560 --tube 7389/20000
```

The old consumer's tube argument is only for its additional finite-curvature test. The negative end discriminant and the whole-strip signs prove the present conclusion independently of that radius. Consumer SHA-256 `ccae4ecfeed01af24ed002e59232726628c5c07b7185c5a3857c392c4084a8d7`; actual small receipt SHA-256 `2c7d48c183d21a9c2f3d860e6c586d283a826618bda2db29d2fa05673b829d5d`. The source was run before the 08:57 executor replacement; these numerical values and its hash were read back before that loss. No generated interval array is stored in Git.
