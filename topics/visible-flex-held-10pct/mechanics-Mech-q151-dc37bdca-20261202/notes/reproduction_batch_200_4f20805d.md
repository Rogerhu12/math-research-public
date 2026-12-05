# Extension200 — actual contact refinement and original branch records

Session: Mech-q151-4f20805d-20261202.

## H150/.2 compliant fingers, free lower pole, outgoing295 degrees

The original physical job is145640499000 in run47509241740, case `contact-H020-soft-free-out295-K36-actual-membrane-hotspots-1931`, source commit `a67ad02019847a91f1c1b1a1f20c3a6f91aff99d`. Its small results were published at `b6f7362e5894da1aacaba64b34f43fe69daa5640`. Artifact15931550500 contains948300 bytes with SHA-256 `f37729f91e043a794bc441f04d689f41a60016918d51ac5e8bb73d83a0b90db3`.

The receiver reads the original manifest, pressure summary, terminal, full spectrum, progress and embedded-field comparison. The root replay reproduced the20111-byte formal JSON exactly, SHA-256 `b8884895b84b4299220420feb963f720fcced217ed1995054f1207bf8ab0f426`.

The four local windows add72 displacement directions. There are1935 physical shell coordinates,1929 allowed shell coordinates and two finger spring travels, giving1931 admissible coordinates. All actual local fields are retained. The common native Schur metric is unresolved, so the existing local-reference inertia must not be promoted to material-space convergence.

| Quantity | Actual field |
| --- | ---: |
| Each finger opening force, N | .3009676265167929 |
| Upper pole torque, N m | −.00786075274149905 |
| Lower pole torque, N m | 0 |
| Membrane energy, J | .00009282485006826051 |
| Bending energy, J | .0036523296727442736 |
| Shell energy, J | .003745154522812534 |
| Contact penalty energy, J | .0000014466268787392422 |
| Both spring energies, J | .00009058151222326796 |
| Total potential, J | .003837182661914541 |
| Amplitude magnitude / initial amplitude | 1.2726441713368146 |
| Signed C / initial amplitude | .34606181240266476 |
| Common-grid middle absolute strain peak | .0006690179177214135 |
| Common-grid exterior absolute strain peak | .005033474817276524 |
| Common-grid interior absolute strain peak | .004635886918529544 |

The face peaks use the same48×512 evaluation grid as the preceding K36 field. Their material-space differences are25.6993%,46.2906%,39.1180%; upper torque differs3.31931%. Force and shell energy differ only.220072% and.123572%. Thus a small force change does not close the local strain calculation. The directG5×512 andG3×512 residuals are2.57057e−6 and2.58251e−6; theG5×256 residual is.02848455. The new job retains this actual x, both travels, all19 registered archive members and the original frame, changing the primary angular source to1024. It saves the first actual energy/gradient before any new iteration; independentG3×1024 andG5×2048 checks follow. The1 N/mm finger springs, penalty128 and held pose are unchanged.

## H150/.4 fixed phase30 degrees

Run47513089527/job145652604631 produced the existing low30 tangent, published at `d77afb768f0cd9b32e95bd286bb7e97d03d25b14`. The root read14 original files, including the90253-byte run manifest, both complete source indexes and spectral metadata. The formal receiver replay is exactly4204 bytes, SHA-256 `2f3132a5ea48961675ede33fbcdd50e8960275fbd37578a26996260b6f7ce904`.

The actual field has C=4.34336424193239 mm and x hash `1c8b92948590cc2d279497664761a5536d5dc0a460605b306a6eb3356cb58033`. G3 andG5 each have3002 admissible fixed-phase directions, no negative or unresolved eigenvalues at the original1e−7 sign threshold, and minimum eigenvalues .00577301203485777/.00577301203778835. Their original328/556 full source derivative blocks are complete. The stationary residuals are1.38935e−6.

This is a finite-space local minimum while phase is fixed and amplitude is free. The phase reaction2.4206252 N corresponds to torque .02102731384 N m; freeing phase therefore permits first-order descent. This result does not establish a converged critical thickness or replace a new material-space comparison. No eigensystem or accepted equilibrium was recomputed by the receiver.

The separate original H020 andD060 archives from the same run are read in their own temporary directories. Their sizes/hashes, actual25-to30 predecessors, fields, force payloads, physical dimensions, natural/current matrix ownership, complete source blocks,3002 raw eigenvalues and lowest physical modes are checked. No result from H040 is transferred to either shell. The reader evaluates no new integrals and performs no eigensolve.

## Recovered60-degree high-amplitude affine branch

The original run47498768423/job145607815055 completed numerical work but failed small-result publication. Run47516201494/job145662247342 read that original852260054-byte archive without a new physical calculation. Its9547-byte readback was published at `8909b40d0629df691b7889197ae0e0800328d404`. The formal4193-byte result has SHA-256 `5e1beb7c4ab0d7066cba5fbe05bd3fce4dce4b1a328062b3e38496faa170752a`, reproduced exactly by the root from its five registered source files.

At h=.0019089911941051888 mm, the measured connected minimum is near C=8.594315326515272 mm. G5 total/membrane/bending energies are4.211835121426261e−9/1.0536451456883567e−10/4.106470606857426e−9 J. The fixedC,S section has3736 positive directions, and relaxed radial stiffness is8.84966942152578e−7 N/mm. The residual reaction interval is[3.2351751670333397e−10,9.213934418942683e−10] N; its local linearized position scale is.001041161445425424 mm. These are finite-precision local estimates.

Two measured oriented continuation steps connect the root to the original middle field. The original affine chord coordinate .16821778205495375 is retained, and the additional independent chord remains unresolved. This result is restricted to that original affine material branch. Its3736-dimensional fixedC,S section uses the3744 common coordinates minus six rigid gauges and the two harmonic conditions; the3745th affine chord coefficient is held at the original value. Thus the original calculation also holds a ninth coefficient condition. The remaining chord norm was not numerically distinguished from projection error; this is not proof of strict dependence in the physical displacement space. The reader therefore does not classify the entire phase-only space, resolve all35 target directions, give the paired saddle energy or determine critical thickness. The paired barrier and critical thickness remain null in the formal result.

## H060 fixed fingers, lower pole free, independent80-degree continuation

The run198 job stopped at the original producer check before numerical restoration. Its1773-byte `failure_small.json` has SHA-256 `197eaec99ac666febbe45b602c7e60093b02ef61365bb625c57f2c6f397e0f03`; the error is `Wrong incomplete multi-branch producer`.

The new registration changes only `producer_solver_step` from an explanatory sentence to the literal `failure` recorded in the original run186 manifest. The physical plan, producer, five actual trial fields, raw payload hashes and cumulative4096-angle tile checkpoint are unchanged. No new state was accepted by the failed run198 job. The different chronological45-degree history continues from its own original40-degree parent.

## Reproduce

The immutable request SHA-256 is `80bfc6be7a246d176410c75abe7d596c9f9eb10a6cefb58d437fe98e5e3a5d7c`. The exact three commands and their parameter hashes are in `parameters/extension_jobs_4f20805d.json`. The existing restoration scripts must first materialize archived source receipts before invoking an individual entry.

```sh
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_H020_compliant_free_out295_K36_72_membrane_windows_1931_4f20805d.mjs
node scripts/receive_H040_actual_low30_fixed_phase_inertia_4f20805d.mjs
node scripts/receive_a60_actual_connected_minimum_with_original_chord_4f20805d.mjs
```

The three Actions jobs use `contact_H020_K36_membrane_actual_angular1024_4f20805d.py`, `receive_H020_D060_actual_low30_source_spectra_4f20805d.py` and the unchanged `contact_H060_fixed80_4197_shared_trials_4f20805d.py`. Only the first and third continue numerical work. Each retains its own actual starting field and original source contracts.

The report's accepted prefix and suffix, and all20 existing images, are preserved. Rules-refresh attempt22 performed both real partial-clone main pulls on2026-12-05 at12:04:40.664457 and12:04:43.304559 UTC; both root README hashes and the public topic README hash were unchanged. All output is restricted to the existing engineering directory. Large arrays remain in their original artifacts. Q0–Q4 are not yet finished.

## Preserve repeated metadata

The registered same-content plan replaces259 regular copies by direct relative links to28 retained regular targets. The root verified all287 source/target Git identities and read all27 distinct canonical bodies whole; the largest was31513 bytes. Every link resolves inside this engineering directory, no target is replaced, and the previously preserved incoming-link targets are excluded from the replacement set. The old copies total631026 bytes, links35118 bytes and the36585-byte plan has SHA-256 `af95ab0b80433855cca854661c41f6c6954f295f2d644ac3c7c7cf7b4421e785`. Net tracked reduction is559323 bytes. Original numerical content, paths and hashes remain recoverable; no unique record or array is removed.
