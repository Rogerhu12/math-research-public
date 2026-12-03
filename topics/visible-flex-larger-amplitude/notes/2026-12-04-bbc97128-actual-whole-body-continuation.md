# Actual whole-body first run and checkpoint continuation

Session: Astra-larger-bbc97128-20261204. Source commit: `6bda2ef9e816917a9b0bb143206e9fbb9f4c6c20`. None of the following surfaces meets the topic completion conditions.

## Actual weak body with a true cylindrical polar disk

Public [Actions 47192585677](https://github.com/Rogerhu12/math-research-public/actions/runs/47192585677), job144561826241, completed with Python3.12.16, NumPy2.5.5 and SciPy1.18.1. The actual artifact15768404408 is41927B, ZIP SHA256 `3ff52ad8dbbe3f053554b61aa21071989e5560c2eda5daca858b54d16dfafe7c`. Its checkpoint files are the warm starts of the next computations; they are not copied into git.

|Actual checkpoint|Material lower bound|Independent angular-clock spectral error|Sample diameter|Status|
|---|---:|---:|---:|---|
|baseline|.2549059341|.00372074738|2.53274528|new cap and fitted whole body|
|amplitude.42|.4200000000|.00662839724|2.56203273|changing-metric design|
|amplitude.512, denser audit|.5120000000|.0130038741122|2.56471183238|fails ppm, thickness and this material/D witness|

The final denser evaluation gives material/Dsample=.19963256438, sample principal curvature4.75258775 and its product with Dsample12.18901804. The sampled ordered-normal-chord radius .2163887348704 gives only an upper bound for reach; divided by Dsample this is about.08437. The measured support .2530752352 is not by itself a reach certificate. All six true cap/shoulder2jet residuals are at most2.83e-13; continuity of the seam did not solve the global metric error.

Reproducible manifest SHA256 values:

|File within artifact|Bytes|SHA256|
|---|---:|---|
|00-baseline.json|19563|e4440268d574e6a9ddc3f5d38249b2079a4cbf0d5e6ecd1db5d58f1f17db8253|
|amplitude.42.json|21135|7956481be6ed02fde0082cd871d63ad214f7a1b94ba11570ebc1428ef7ca14da|
|amplitude.512.json|21290|91f2f5cd0fa6aa62b59f9d8be2e05dd4e45f1d44f28a09a5da2ae80a0c9d3c64|
|final-audit.json|742|4281dcfa9da6daab8511af8e4ea3bf8292fa251bc1d062df08d967e2f99739de|

The near-constant curvature peak across the six amplitude stages suggests a collar contribution. The old logs did not contain its location, so no location is asserted from them. The new audit adds49 independent stations inside the actual lifting collar and prints both the maximum's material position and the maximum outside the collar. The continued source uses a wider collarW=.38 and a radius continuation which stays unchanged near the actual rim, then saturates with scale.08. Its function and first two derivatives agree at the start of saturation, preserving the actual C²2jet. These are changes to the full surface input, not precision refinement of the old map.

The next workflow resumes the actual .42 and .512 files. It usesK22/J30, respectively55/75 steps, target amplitudes.420/.520,20 extra training collar stations, and a separate192-angle final audit. No new fit of the126MB original trial is needed.

## Five actual labels: code failure and direct continuation

[Actions 47192586492](https://github.com/Rogerhu12/math-research-public/actions/runs/47192586492), job144561832754, failed before the first optimization step. At the regular opposite pole some coordinate blocks have no active spline coefficient. Concatenation with empty Python lists changed the index dtype to floating point. The shared sparse kernel now explicitly concatenates `np.intp` arrays, including empty arrays.

The new five-label source keeps the actual two full-E(3) bounds, with h,p and the two transverse radii evaluated on the same surface:

```
delta5² >= (3/4) ((|a|-|b|)² + min(4h²,p²)).
```

The amplitude residual therefore uses the smaller of the two actual vector lengths, instead of separately forcing h and p when the transverse radius difference already pays part of the material displacement. This is still a soft optimization goal: every output reports the exact rational weighted squared bound for the actual written coefficients.

The free whole sphere now has three starting arms: a milder independent seed, transfer of the actual weak baseline, and transfer of the actual .42 checkpoint. The transfer retains both old shoulders and the true cap while removing the central reflection constraint. The saved cap includes its full width/saturation parameters, all lifting evaluations use that actual width, and both training and independent audits sample the true collar. The independent northern quadratic pole is evaluated by its Cartesian curvature limit.

These calculations choose a new metric together with the shape. Increasing K/J in these design solves is not a demonstration of fixed-g convergence.

## Actual cap calculation recovered through the runner

The weak-body runner downloaded and checked cap artifact15766285222 against SHA256 `9cee927d5353620a787fd727a55e7878d803dad6497fe742c209abe114d36c7a`, then printed the actual JSON. For R=.6,y0=2.5,P=C-.8nC, quarter-phase, the65+pole and257+pole finite weighted full-E3 lower bounds are respectively.42998688582310424 and.43582918911277113. These improve the earlier180-step local floating scan. The3073+pole geometry gives necessary diameter at least1.59619149944, cap-curvature necessary diameter at most2.25013417378, sampled pair reach upper.2253437924162 and opposite-ball upper.2252383689886. These are finite witnesses and necessary constraints for a future whole bridge, not a closed construction.

## Synchronization

During the execution-environment outage the actual repository head `be30379ee20c82f5bb3795f7d67c6441cc160ccc` was read through GitHub. Root/topic README blob IDs remain the already read b9484a599d60e395cafa7258690df32bca330fc2 / ae89a2f979b9505f32f3c8fe44a30b97d63e249e. The last terminal pull remains16eb9a99. Source changes, actual receipts and resumable input identifiers are published now under root rules8/17; no terminal pull is claimed.
