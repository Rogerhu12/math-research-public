# Extension 202 — measured held paths, low-amplitude tangents and source continuation

Session: Mech-q151-4f20805d-20261202.

## Handheld calculations

The original run 47496293428 used the physical models and material coordinates already registered for each thickness. The source and raw arrays remain separately identified for each fixture.

| Case | Actually accepted chronological nodes | Last measured opening force per pad | Upper / lower torque | Next work |
| --- | --- | ---: | ---: | --- |
| H150, 0.6 mm, compliant pads, synchronous ends | Natural A through 25°, six nodes | 0.9911144061 N | +0.0095060105 / +0.0091411071 N·m | Complete the independent readings at the accepted 25° field, then continue from its actual predecessor |
| H150, 0.8 mm, fixed gap, free lower end | Natural A through 40°, nine nodes | 11.75496947 N | +0.2996010778 / 0 N·m | Continue the saved, unaccepted 45° iterate whose parent is the accepted 40° field |

At 0.6 mm / 25°, shell energy is 0.00106039473 J and total potential is 0.00205344800 J. The latest independent shape reading is at 20°, not 25°. At 0.8 mm / 40°, shell energy is 0.05614230723 J and total potential is 0.05644925019 J. The latter field has amplitude magnitude ratio 1.312206; its best family phase is approximately −12.115°, with material-area RMS 1.40115 mm, while the prescribed −40° reference gives 4.16121 mm. Its opening force, resultant magnitude and integrated scalar normal pressure are distinct: approximately 11.75497, 11.99934 and 12.01515 N per pad.

The formal accepted-prefix records retain each actual endpoint, predecessor, field and travel hashes, saved shell-gradient identity, stationarity residual, torque decomposition, independently read surfaces and the per-node stability status. They do not turn an unfinished next candidate into an accepted node. Neither prefix completes a full circle or a released-hand history.

- [0.6 mm compliant / synchronous source](../results/contact_H060_soft_sync_188_accepted_first_return_prefix_4f20805d.json), SHA-256 `750735f470cab287b34fe566345c9781d03827fbb8827501a81bb69350b63328`.
- [0.8 mm fixed / free source](../results/contact_H080_fixed_free_188_accepted_first_return_prefix_4f20805d.json), SHA-256 `6bc40ac25e0782a7d2cf54fc3a812c8eb8088cb113b40b1bb04b07b0d0dda244`.

The 0.8 mm source job finished its numerical archive but failed to publish its small files. This batch publishes the exact original run manifest and 15 JSON members, 147249 bytes in total, from original commit `3e913066e1ffcea1988aa4987a8d6193235c904f`. They retain their original paths and contents. The existing chronological receiver can therefore reproduce the formal result from a cold checkout. Its archive is 15932648131, 238855 bytes, SHA-256 `2a66be674dd8d3a61c61475a10703f5e95a8abf8c03c50bd9b07cc2b3608952d`. The 0.6 mm original archive is 15932518645, 162209 bytes, SHA-256 `abfe6535f32fed3527e70740eca1c976671037e32bf216875ee5ce1227d61bdb`.

The shared continuation verifies the complete receiving physical model, six or seven pole control rows, its own 633 or 632 shell directions, and its own zero or two spring coordinates. It restores only matching inner quadrature weights after comparing material nodes, support and raw hashes; each receiver keeps its own exterior band and pad centers. The original physical source is unchanged. The last accepted field must replay with its own saved high-source shell gradient before any new control is advanced.

## H150 / 0.4 mm, compliant pads, free lower end, 270°

The same 2435-dimensional allowed space has now been re-equilibrated with 4096 angular integration points. The original 2048-source field has residual 3.79006033e−5 on this source; the corrected 4096 field has residual 1.24009773e−7, and the independent G3 / 4096 reading has 1.94809775e−6.

The corrected field gives about 2.20132818 N opening force and 2.20132818 mm travel per pad, shell energy 0.03752535146 J and total potential 0.04239942 J. Between the two re-equilibrated 2048 and 4096 fields, membrane energy changes by 0.00007938%, bending energy by 0.00001855%, shell energy by 0.00001631%, total potential by 0.00001739%, amplitude by 0.00001402%, and each opening force by 0.00001441%, using the absolute 4096 value as denominator. These individual angular-source comparisons pass 2%.

The [original 4096 field receipt](../results/contact_H040_soft_free_out270_2435_measured_source_4096_4f20805d.json), SHA-256 `a82955ba5450630c340266f7583bb6f362d5aee5b0dae403c2f33de8855037ec`, still lists G5 / 8192, independent surface evaluation at this corrected field, and its deformed spectrum as pending. The new continuation restores the accepted field and completed G3 / 4096 result, then evaluates those remaining quantities. Older 2048 surfaces and tangents are not substituted for this field.

## Positive-amplitude states at fixed 30° phase

The new formal records read existing complete source tangents. They perform no new equilibrium solve or natural-reference integration.

| Body and wall | Actual C, mm | Lowest generalized eigenvalue, G3 | Lowest generalized eigenvalue, G5 |
| --- | ---: | ---: | ---: |
| H150, 0.2 mm | 4.345230824944547 | 0.0014627077052631879 | 0.0014627077061373623 |
| H150, 0.8 mm | 4.3303747736524505 | 0.022449618763518482 | 0.022449618771692846 |
| D150, 0.6 mm | 3.5822162030600944 | 0.01859583529665739 | 0.018595835303870316 |

For every row, both complete 3002-direction fixed-phase tangents allow amplitude variation and contain no eigenvalue below or within the original sign-resolution band. This is a finite-space statement about each actual positive-amplitude field. The nonzero orthogonal-harmonic reaction permits first-order descent if the phase constraint is released. The already received H150 / 0.4 mm result remains unchanged.

The [H150 / 0.8 mm result](../results/source_receipts/H080_actual_low30_fixed_phase_inertia_4f20805d.json) has SHA-256 `4d058e06f03dedb44905c68c4356dd5e4e615618b6cac5b9f818229b23cc7d3e`. The [H150 / 0.2 mm and D150 / 0.6 mm results](../results/source_receipts/H020_D060_verified_low30_fixed_phase_inertias_4f20805d.json) have SHA-256 `0da4830bf3f4677eef175df799b2bdfd6806915de69aff079c353f2f481f7ef4`. Their receivers bind actual 25° predecessors, 30° fields, complete G3/G5 source coverage, original physical matrices and complete spectrum payload hashes. The root independently read all required small source files and exactly reproduced both formal JSON bodies.

## Remaining amplitude work

The 60° calculation retains the actual accepted affine minimum and its two original differentiated sources. The unresolved last material chord is first examined as a physical displacement and six-jet direction, after all retained bulk angular harmonics and material columns have been accounted for. Native-reference matrix cancellation alone is not treated as proof of physical dependence. Only a direction distinguished at the sampled precision proceeds to one actual source virtual work and Hessian action; the original fixed-amplitude and free-amplitude Schur responses are reported separately. This job creates no new equilibrium or full Hessian and does not certify an unrestricted minimum or a critical thickness.

The 30° archive reader checks the original 4656 physical coordinates, 4648 fixed-C/S directions, the 48-ring K81/M9 material source, original negative middle and every literal G3/G5 predecessor. Original archive 15932604429 belongs to run 47494052375 / job 145593060932; it is 3250660471 bytes with SHA-256 `34ae6182f743f6d0011a835202d51cbe8425ac4d06eeab873b63a1e75c37dee1`. Only its existing numerical bytes are read. A qualified saddle is reported only if the original connected trace and both source tangents satisfy the registered conditions. The high-amplitude continuation has also returned its original archive, 15933811817 from run 47498768423 / job 145607815044: 1806130317 bytes, SHA-256 `bc6876889d58f1edbb412ef3160af10a8407d8c55f39b56a4dae5cf38cf7e985`. The one worker reads the two original archives sequentially, removes the first archive before downloading the second, and preserves each source readback separately. Energy, membrane and bending differences are calculated only when both original endpoints qualify and share the actual middle. The original 30° family bending energy supplies an explicitly angle-specific reference; no new spatial convergence or critical thickness is assigned.

## Original M11 startup records

Both independently launched M11 continuations in run 47520434089 stopped early. The saddle is job 145675398411. Its original archive 15933915605 is 518437120 bytes, SHA-256 `495e6cc4f8252710eb20eec63f69823b05a2f61b4cd61a917f9a890a98ed0765`. A separate archive-only reader records the actual error, identity, completed source indexes and progress hashes against the previously received M11 originals. It does not run another shell evaluation or assume a cause before reading the failure. The minimum is job 145675398430, archive 15933573124, 1136051090 bytes, SHA-256 `b590352ce7f671cd7615b849b683db9fa2fa8255b6131fb41a4ebb5aeb4deeb5`. The same diagnostic worker reads its original stop separately. The independently running 1.01-side calculation is unchanged.

## Reproduce and restore original diagnostics

Run the normal restoration steps first, from the engineering directory:

```sh
python scripts/restore_completed_optimizer_diagnostics_4f20805d.py
python scripts/restore_archived_run_manifests_4f20805d.py
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H060_soft_sync_188_accepted_first_return_prefix_4f20805d.json results/contact_H060_soft_sync_188_accepted_first_return_prefix_4f20805d.json
node scripts/receive_contact_remaining_639_chronological_prefix_4f20805d.mjs . parameters/contact_H080_fixed_free_188_accepted_first_return_prefix_4f20805d.json results/contact_H080_fixed_free_188_accepted_first_return_prefix_4f20805d.json
node scripts/receive_contact_H040_soft_free_out270_2435_measured_source_4096_4f20805d.mjs . parameters/contact_H040_soft_free_out270_2435_measured_source_4096_4f20805d.json results/contact_H040_soft_free_out270_2435_measured_source_4096_4f20805d.json
node scripts/receive_H080_actual_low30_fixed_phase_inertia_4f20805d.mjs
node scripts/receive_H020_D060_verified_low30_fixed_phase_inertia_4f20805d.mjs
```

The exact calculation commands and parameter hashes are in the batch input receipt and `parameters/extension_jobs_4f20805d.json`. Large arrays are retained in the original numerical archives; only scripts, parameters, hashes and small records are committed.

To retain space for further calculations, 36 completed block-index files and seven superseded held Ritz summaries are registered in the two existing recovery catalogs and removed from the ordinary checkout. Each is recoverable from immutable commit `d8a003822ce441b7847ffc0341f9052dd4730c49` using its original Git object ID, byte count and SHA-256. The 43 original bodies total 1567410 bytes. The catalogs and restoration change yield a net reduction of 1547273 bytes. The existing 65 and 50 catalog records remain unchanged. The selected originals are not targets of existing symbolic links and have no direct Markdown links in the checked engineering documents.

The restoration code probes all required immutable donor commits in one local operation when Git supports `--no-lazy-fetch`; otherwise it fetches the verified donors explicitly. Missing donors are fetched together with the original transfer retry routine. Every restored body still passes all three original identity checks. This is a retrieval change; its actual CI timing is to be measured in this batch, and no speedup is presumed.

The actual rules refresh is run 47435091859, attempt 23, job 145675100670. Both repositories completed real main pulls; the public pull finished at 2026-12-05T12:34:47.487902+00:00 and the private pull at 2026-12-05T12:34:51.556834+00:00. The root and public topic README identities match the rules already read. Other old jobs listed under that rerun retained their original execution times.

All changes remain in this engineering directory. The report's accepted sections and all 20 existing images are preserved. The six requested questions remain subject to their individual convergence checks; this batch does not accept incomplete circles, unresolved source axes or unconverged critical thicknesses.
