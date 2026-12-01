# Literal parent frames without an all-time parent cache

The implementation `3f95_root_complete_spacetime_time_sliced_grid.py` now permits `VISIBLE_COMPLETE_RECOMPUTE_BASE=1`. Its parent six-jets are recomputed with exactly the original chart vectors, angular vectors and literal time, retaining at most one complete parent time slice per grid. Linear Jacobian and adjoint evaluations do not request unused parent jets. Every physical sample, variable, target, whitened residual and original numerical acceptance condition remains present.

Before the execution environment became unavailable again, the complete physical fixture ran on 1188 unknowns, 47064 points and six actual times. The old and recomputed base, metric, gamma, intrinsic curvature, axes and diagonal arrays are exactly equal. The measured residual-detail difference is 2.888314587501384e-16, summary difference zero, Jacobian difference 1.0842021724855044e-19, adjoint relative difference 2.4745793774833456e-16, adjoint pairing difference 1.3877787807814457e-17, and all contact-score difference 4.440892098500626e-16. Maximum RSS was 109304 KiB. This is an operator check, not a continuous-domain surface certificate.

The exact tested source SHA-256 is `8ad143d5c4851eddc90e68c98f522df187b270d25258e6a4d675c33226e0b9f6`. During executor unavailability, its text was independently reconstructed from the prior published source and checked against that complete SHA before publication at `871753ebb47725cef1c6f30e563c42766a9017b0`. No untested replacement was represented as the executed fixture.

```bash
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 \
VISIBLE_COMPLETE_RECOMPUTE_BASE=1 \
VISIBLE_COMPLETE_LINEAR_CACHE="$actual_local_cache" \
python scripts/3f95_root_complete_spacetime_time_sliced_grid.py --out "$actual_output"
```

The previous R434 whole-time attempt retained 37152 coefficients and 5444130 complete material/time points but was terminated by signal 9 after the first grid's 406 exact block-assembly rows. It had not reached CG or accepted a new field. Its parent identity, original zero correction and complete log remain distinct from any future compatible-shoulder run. Recomputing these parent arrays avoids about 784 MB of that attempt's all-time base storage; it changes no physical input.
