# Complete physical PCG with recoverable recurrence state

The complete six-chart solve now saves the actual conjugate-gradient state `(x,r,p,rho,iteration)` every 60 iterations and at termination. A checkpoint is accepted only when the literal parent/reference identity, coefficient field, every radial/angular/time basis, whitening arrays, physical tangent arrays, weights, coordinate scaling, right-hand side, preconditioner factors, source digests and requested tolerance match. The raw and material-projected systems have distinct identities. Each save is an atomic replacement with file and directory `fsync`. Generated arrays remain outside Git.

Convergence is checked by a fresh application of the same complete physical normal operator. A saved recurrence with significant recomputed residual drift keeps its actual saved iterate and restarts its search direction; it is never counted as already converged. The normal tolerance remains 2e-9. Caches can use the task-specific `VISIBLE_COMPLETE_LINEAR_CACHE` directory; recurrence states always remain beside the actual field output.

On the original six-chart cooriented physical seed, the first actual fixture has 1188 Cartesian unknowns and 22880 material/time points, with nonzero coefficient identity `ed262f98f9fa829e5a54542d45bea6e2a853a1b133a990803c92965e6f0803c7`. The real solve was interrupted after iteration 11, restored from its actual iteration-7 state and continued to iteration 24. Both the restored/uninterrupted difference and the difference from the original SciPy CG implementation are exactly zero in the stored doubles. Its true relative residual is 0.053580828183338564; this fixture verifies the recurrence, not convergence or a geometric theorem.

A separate nonzero physical fixture `7160b1f62e801917e4429ad7b3595a8510f68f7f89b5e1e66c45515f79ad22f6` reconstructs all exact meridian normal blocks twice. Both the unconstrained and material-projected systems resume their own 60-step records; the final physical directions agree exactly. Their true residuals are 0.0004514871281166618 and 0.00042099712251656855. Again these are deliberately finite verification runs, not tolerance claims.

```bash
OPENBLAS_NUM_THREADS=1 python scripts/3f95_root_complete_spacetime_checkpointed_cg.py \
  --fixture --out "$actual_fixture"
```

The rich fixed-metric driver now accepts `--time-sliced`, using the previously checked identical full-grid time-sliced operators together with these durable states. The next physical input is the actual R434 archive `257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f`, coefficients `c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78`, and its own reference archive `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`, metric `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d`. They are distinct from both 796a and 04b6. Every actual future accepted field and independent observation must retain these literal identities; no acceptance is asserted here.

Source SHA-256:

- `3f95_root_complete_spacetime_checkpointed_cg.py`: `233660ec35686344ae98bd0fdb7d1cb5aff1b134ca3182e4e0fde2da110be215`
- `3f95_root_rolled_streamed_spacetime.py`: `92e53ff5215dea70d7d83f4e36265ad3b2af46ceb1e5b3ebac994ce00d09fde9`
- `3f95_root_complete_spacetime_block_preconditioner.py`: `2f4f020436780d2a4357bedbb7c71dd8d984f6715a913bc50155f34aac87ddef`
- `3f95_strong_waist_r410_full_spacetime.py`: `b03248363b371a936effdbb2319e16cdf5ea272ff7a29a26fc797ff316850400`
