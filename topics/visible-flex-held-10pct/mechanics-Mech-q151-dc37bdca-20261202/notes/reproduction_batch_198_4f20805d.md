# Extension 198 — continue measured H060 hand histories and recover completed source calculations

Session: Mech-q151-4f20805d-20261202. Relative paths refer to this engineering directory. H150, PA12 E=1300 MPa, nu=.38, the nonlinear-geometry/material-linear Koiter model and the2% adjacent-response gate are retained.

## Fixed waist, free lower end, from the natural A shell

The actual source is run47491015309, job145583539220, case `contact-H060-fixed-free-actual30-through-first-return-with-current-G5-products`, original publication `84a98c9e9e90456bf1342a8a86ced9def80b545e`. Artifact15930481378 is134083585 bytes, SHA-256 `6d85afaf89275e45da8329a1aece69f1f6a3f3fa4e4290552bbad9942f470b67`.

The actual chronology contains indices0 through8 (0 through40 degrees). At35/40 degrees the opening force per finger is3.148223198106478/4.104893951244734 N and the upper torque is.0784254880952868/.1120339218449352 N m. The lower pole is free. Membrane energies are.0012683894682959664/.0020956768149498007 J; bending energies.010877439540097449/.018315806608329488 J; total potentials.012186967778251501/.02047189603773779 J. These are ordinary stationary continuation fields, with projected residual maxima1.8679913759474948e-9/6.277240487396552e-6. Their complete spectra and new independent surface checks are not yet assessed.

The two-harmonic amplitude ratios are1.2931658075625836/1.3398118814325397. Their material-ring angles, computed as half atan2(S,C), are-7.575518237675345/-10.663853804835286 degrees. These angles characterize that ring's second harmonic; they are not whole-field fits to the isometric family and are not the driven pole angles.

The outstanding30-degree independent source readings are complete: G3-by512 and G5-by256 projected residual maxima are5.452619183411711e-7 and5.457895527001186e-7. Both registered response comparisons list no quantity above2%. The96-by512 common face envelope has middle/exterior/interior absolute strain maxima.0006836553127855684/.0023919195283113375/.002728922740609133. These source comparisons do not replace an adjacent displacement-space comparison.

The45-degree candidate remains unfinished. Its actual x is `a02b49ef099a6ce899d2eea4615b39182d023fdd7088f3810f01cff0b5de5630`; its stored full shell-gradient payload is `2a49d3b666e3ed9a14c4e703c6d085115ec215726ef77936086cf36ff4182516`. The full4125-row current search matrix is retained at that same x/control, with raw SHA-256 `a9ae085fa71be3e5e2f41a6432a59a4be0ec79cbc813d4f098663a0e88783901`. All33 row chunks match the original manifest; the original HVP calibration is3.7414983622391975e-14. This matrix is a search input, not an independently accepted stability result.

The new chronology job restores all8 accepted transitions and the actual45-degree candidate. It first supplies the outstanding35/40-degree independent source and common-face readings, then continues toward index144. It uses the same physical quadrature, contact rule, state coordinates, pose controls and numerical gates. The new disk allocation helper only divides measured spare disk/descriptor capacity among the original four sample arrays; G5-by512 is allocated first. Private memory views preserve payloads, shapes and strides, with the existing verified fallback. The old run actually read842905292039 compressed bytes in6380.929490467757 seconds. A performance improvement is not claimed before the new run reports its timings.

## Separate fixed-gap80-degree pressure refinement

This is a distinct actual80-degree field, not an accepted successor of the natural-A40-degree chronology. Its original source is run47491015309, job145583539183, case `contact-H060-fixed80-two-pressure-radii-4197-shared-G5-from-real-budget`, publication `41147aff6bf11e948d6bfad3e7e121b3476a42cb`. Artifact15930660868 is4844869 bytes, SHA-256 `f2f0d2a6d47d59eb2636c620faa03b76d8131360aa4d40473ba960dd625f1b7f`.

The4197-direction field still has a projected residual maximum.015515228266362929 N mm and is not stationary at2e-5. Its original x `bb966d2b3b70bb51aaa993ead2a30fdcd48925d0d60ce448490bc1c9efd5e48e` and all five true-rule trial fields are retained. The shared cumulative source checkpoint includes gradients, energies, area and both face extrema. Its signed NPZ metadata selects the first unconsumed tile. The original implementation checks all payload hashes, shapes and dtypes and continues with `range(done,len(schedule))`; a trial is selected only after its complete4096-angle source is available. The previous4436 phase-work tiles, reference frame and low-side search work are reused. No new equilibrium is claimed from a partial accumulator.

## Reproduce the measured H060 receipt

The registration `parameters/H060_measured_40_pending45_and_separate_80_trial_prefix_4f20805d_sources.json` binds both original manifests and15 small original member documents. The root read all17 whole JSON bodies, checked their original manifest identities and reproduced the16222-byte formal result exactly (SHA-256 `f81c2471eec5b97d0f9ababfe753953e5510caaf1993cd2da88780e0d7f6bcac`).

```sh
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_H060_measured_40_pending45_and_separate_80_trial_prefix_4f20805d.mjs parameters/H060_measured_40_pending45_and_separate_80_trial_prefix_4f20805d_sources.json . results/H060_measured_40_pending45_and_separate_80_trial_prefix_4f20805d.json
```

## Recover the original60-degree minimum search

Run47498768423 job145607815055 completed its numerical step and uploaded artifact15929937204, but its small-result publication failed. The archive has852260054 bytes and SHA-256 `ca82240ecc35732ec6afbed3389b666c0dbf5eb2828c0590a8dfa5ae520549b8`. The recovery job reads that original archive and performs no new equilibrium solves.

The reader preserves the actual h=.0019089911941051888 mm,3745-coordinate physical frame,3736 fixed-section directions and original affine chord. Every actual continuation edge must name the correct G3 predecessor and G3-to-G5 transfer. Each field and full-section index must identify its own original328/556 completed source blocks. A qualified positive-curvature minimum is reported only when the original archive supplies it and all checks pass. Otherwise the reader records the actual status and remaining cursors. A paired barrier is not inferred from a minimum alone.

## Restore the actual45-degree coupled-fold section

Original run47510675329, job145645002933, publication `183583c4d0281ad0394b90fbf668ca5866d2bdbd`, produced an AttributeError because the entry did not pass `reference_whitening_error`. Its actual `connected_fold.json` has no measured centers and no local critical thickness. This failure is not a new physical result.

The recovery reads artifact15930454197 (223242808 bytes, SHA-256 `4649181bcf49c15d5cf1db2e4f75e6477b6f99cef22119bb745fc744810668a5`). The original material registration has natural thickness.034 mm and measured complete whitening error3.596228400234286e-7. The fix passes that actual frame value to the original section solver; it does not assign zero or change a tolerance.

All220 original point members are restored at their original paths with byte-count and SHA256 checks. The actual center-G3-01 field retains328/328 complete tangent blocks and328/328 inner energy/gradient blocks; the original interior retains556/556 directional blocks. The physical contract remains `d2aa75384d9bf492a2ca480e5446243181047219f104e59c09706f2b1835b438`, formed from the original request, original entry and seed. The new execution entry is recorded separately. The source request remains SHA-256 `4202960857366e06d0f137b100e55aa2999de31a38a11c157c08fef87c818718`. The accepted connected well and saddle are reused.

The root checked11 complete original JSON bodies, including the78062-byte manifest,20734-byte material registration and48198-byte full-section index, plus18 bound input/operator files. This establishes the recovery inputs and narrow patch; the actual Python continuation has not run locally and its future numerical outcome is not presumed.

## Current coverage and publication preservation

At11:40:48 UTC all15 other refined grip histories were inside their actual numerical step; the H060 fixed/free continuation above is the sixteenth. The68 accepted nonzero5-degree transitions are distributed among the16 cases. No refined complete circle is yet available. The input receipt records each original run/job and latest received angle.

The output-alias helper now recognizes three exact H060 successor filenames under the existing signed history contract. It checks the original driver, plan, physical model, pointer and producer before considering an old role. A surface read may share a path only with the same operator/x/finger-travel identity. Every created relative link still requires an in-project regular canonical file and byte-for-byte equality, matching size and SHA256. Ineligible or unequal files use the original regular publication path. The numerical archive, arrays, manifest and collected file types are unchanged.

The21st actual public/private pulls completed at11:34:41.641334/11:34:45.828321 UTC,1800.843204/1802.208609 seconds after the previous pulls. Both root README objects and the public topic README are unchanged. The root independently checked the original result, manifest, artifact identity and actual job times. The other two rows returned for that workflow attempt retain their December4 execution intervals.

## Registered execution

The4 exact script/argument pairs are in `parameters/extension_jobs_4f20805d.json`, SHA-256 `cbbd9432235456e1ddccfba9cf602cf03b9b45b4847c3adf870e92300140ce7b`; `results/source_receipts/public_batch_198_inputs_4f20805d.json` binds their immutable source identities. Three jobs perform numerical continuation and one only reads a previously uploaded numerical archive. Numerical completion, convergence and any recovered local roots are determined by the returned original records. A finished job, a small gradient at one source rule or a positive finite-dimensional tangent alone is not a2% convergence result.
