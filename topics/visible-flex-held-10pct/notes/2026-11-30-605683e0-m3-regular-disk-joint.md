# A true threefold regular disk coupled to the physical 73-state prefix

The design fixes the physical odd support sum `G=.0023908762500000004` and the chart amplitude `.012`. The compact shoulder metric starts with `delta=.0645` and its radius uses the additive design unknown. The new disk uses `R=.3, W=.04, w=W*x*(15−24*x²+10*x⁴), x=r/R`. Its outward rim slope and next two derivatives equal `W,−7W/R,56W/R²`. The 24 zero-field disk Dirichlet slopes come from the regular solution of `(w H_m′)′=m²w′H_m/r`; the source and rigorous series enclosures are in `scripts/resume_605683e0/q20/threefold_cap_jacobi.py`, run 46410257627, artifact 15373279582. The actual nonlinear disk recomputes all slopes, mean corrections and both radial derivatives at each physical vector requested by the original outer loop.

The initializer combines the accepted 73-state prefix from run 46403442768, artifact 15370539386, and the complete threefold disk at that exact 24-component request from run 46408797555, artifact 15372358764. The first initializer used a different cap interior in its prefix solve. Its physical rim `H3=−2.98018263556791e−6` serves as the initial outer center. The actual joint computation resolves the new complete disk boundary, produces new prefix fields and evaluates the final disk again at the physical spline end. The joint run is 46410833304, job 141820995983, source commit `d8e92e3c2227eb456e8e38751a6852fc1807021c`.

| actual quantity | original finite return |
|---|---:|
| true returned physical `delta` | .06906940543198851 |
| prefix modes, radial nodes, angular nodes | 24, 661, 768 |
| original inner RMS | 1.9894541305176838e−7 |
| original weighted outer BC at successive solves | 4.913386695748976e−5, 1.4681748952464687e−9 |
| physical prefix BC, prefix metric FFT sum | 2.936349790492937e−11, 1.2402736171464342e−9 |
| disk modes, radial Jacobi terms | 36, 30 |
| final projected disk residual, sampled full Darboux residual | 5.671275592132148e−18, 3.390124292401708e−11 |
| minimum disk A, horizontal discriminant | .9995111094942147, .9642631292408751 |
| largest sampled absolute disk principal curvature | 1.9998923157351347 |
| true 74×24 disk derivative linear solve residual | 6.860195924703471e−15 |
| extra 12 disk modes, maximal rim slope and second derivative | 7.681269307926699e−15, 1.4782164588951426e−12 |

The genuine physical endpoint has `H3=−7.551643892660086e−7, H6=−1.9061858687968221e−10, H9=1.7166907691824822e−14`. The source central coefficients begin `.002390808798416047,−.00000802752583030077,6.74530787907265e−8`. On the 1536-angle readback the mean height first and second derivative mismatches are `7.532196394377522e−11` and `−1.75892789222587e−9`; the corresponding maxima over the represented nonmean harmonics are `2.936349790492937e−11` and `6.854939581153092e−10`. The cut metric and differentiated metric Fourier sums are `1.290455242489882e−11` and `6.790839565196113e−11`. The original prefix mean convention uses 1168 angles.

Artifact 15373699727, ZIP `4efdcb00a5e3286f20bd21adefd126e70c4c2c21a81b0ffecaf44336ab4ac3a4`, contains the full raw field `f10812355f0a6a1c2d522c62545ceb53ce910e25cc6a3dc25e8885eb13ca9b93`, physical spline `799e7ba310da6457f76121a2322c8dbb0e0c994474b9b5ca12219c832a2c13c9`, actual outer checks, final returned disk response and original physical input files. The final disk artifact 15375295329, ZIP `7b16af334ab7173c8d02d158b63f043d1a6a5f42aa95a29cad78b0889dc28dcb`, contains the entire polar harmonic/Jacobi field `dda92f5fe2e040a8b315e19b67edb8f1c06408f13eb6e89a1e15c0b2665df22e`. The two independent raw and spline endpoint height vectors differ in the last binary places. The full final response binds the spline vector. Run 46412308423 reads these original archives without rerunning the equations.

Reproduce with `.github/workflows/held10-605683e0-m3-regular-joint.yml` at the joint run commit. Its two numerical entry files are `reach10_m3_disk_joint.py` and `reach10_m3_disk_provider.py` under `scripts/resume_605683e0/g_branch/`. This is a finite, small-amplitude joint design. Full Cartesian development and seam control, fixed-metric refinement, a fixed open holding region, the reach and support budgets throughout a closed nonrigid family remain further obligations.
