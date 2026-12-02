# Actual M40/M48 original roots and recovery of their physical charts

Run46868944660, source `547a29701c344ebc34261192582b99e1ac2b9059`, completed the genuine original nonlinear solves and fresh final F/J for both M40 and M48. The fixed external input is the actual a253 field and its original 32 physical heights, extended by zeros only in the new input coefficients. Every one of the 1153 internal states has the genuinely larger dimension. The new high-mode internal states are not zero.

The fixed metric is `25b778686096cf8417a479edb23b968cc88d16c6c73f7599170d08bec1d34931`, the source field is `a253c500ea999435c495987a3dfaebac133f944fa29f3475a798a2bca2e9233f`, and the lower native root is `1f5c50c85f206582d8dce1f786fab56d63e5b6993cec020d21753cb76e668e8a`. These runs retain depth 8 and the original RK16 physical quadrature. They do not themselves solve a higher-order annulus.

## Paid original systems

| Order | Original job | Original shooting residual | Cut residual | Far residual |
|---|---|---:|---:|---:|
| M40 | 143417668567 | 3.20499114603951e−11 | 7.006492321624085e−46 | 3.317887980953395e−45 |
| M48 | 143417668987 | 3.20499114603951e−11 | 2.6727647100921956e−51 | 3.317887980953395e−45 |

The original-domain guards are 0.9964839542007945 and 1 for both. A separate read-only pass consumed all 1152 original F/J records and every stage's original binary input, reconstructed the full residual blocks, and verified the input payload token and original parser identity.

M40 root `be208fe79927cc629b28c2449f6662c635fb6fd5f8e03b4fa74e3ec68f4640b3`, final original input `ca5abd4920720e862be74e7060ba06597714e975a06a05f21d48cbaafa388f1d`, final original F/J `287eda719a5d7a2a9dd1988956ad9948dd714ca92fe2f20687d873492561a2ff`. Its data are artifact15598860360, ZIP `c8b4c75687b6c2ea53965a19652ee739989f65ef31d09c30e8fa9652694da769`.

M48 root `bee657e38ac55f3065a5de4c06d2975ed5623e1c9c424105f079f8fee522c927`, input `8a2e79c6d8dc6389eebcb7afbe74078d69b0a68e1ab21ab23e641305c1d8babd`, final original F/J `b55fa26803c42368b793fb93ff4821b02bc0d43b359b7e2aaca16395ca4f1935`. Its data are artifact15598607328, ZIP `98e773f3da7d13531aaf56688bd98a2d90ca089424ef1e5e04f1a63489b4419c`.

## Why the subsequent chart failed, and the exact recovery

Both subsequent chart stages stopped at the original strict assertion that the stored node-zero height equal the prescribed boundary height word for word. The separate stored physical height array already agreed word for word with the original prescribed height reconstruction. Only the node-zero height words differed: five words for M40, twelve for M48. Their maximum absolute differences were respectively 1.1677046969890595e−85 and 4.4544399146616346e−91. The original cut normalization is retained in the table above; an unnormalized small number alone is not used for acceptance.

The original stage program evaluates its transfer from state `Y[i+1]` and subtracts `Y[i]` linearly. Consequently node-zero height is absent from every original nonlinear stage input, while the cut and far equations are affine. Replacing just that height by its original prescribed value leaves every original nonlinear input and every derivative row identical. All other state words, including node-zero momentum, are preserved. The original root, history, and complete input/output files remain separately available.

The recovery reads and verifies the full original input and F/J again after this explicit affine projection. For both actual data sets the shooting and far block maxima remain exactly as in the table, and the cut residual becomes zero. The reconstructed physical factory must reproduce the original full static template and first original input byte for byte. The original M40 template is `5e8971cbd7907c17cb8e3a00d3fe0b7fa61875f84f1614edfa5845ecbc748103`; M48 is `fecae941b075da43fa6965b3f5f2cf3325d4e44074313008f522d0668743d070`. Both now agree with the independently reconstructed physical templates. Gzip metadata container identity is tracked separately from its invariant binary physical template.

The recovery workflow performs this binding, binary128 chart reconstruction, and complete physical cut evaluation. It does not rerun an original Newton solve. Its downstream high-annulus reader independently checks both the archived and canonical roots against the original stream, the affine projection, every original derivative record, and the completed physical identities before using the returned anchor.

## Complete internal-state comparison

The following maxima are normalized by the same original per-node state scale. The common scale words and 32 prescribed cut words were checked at every order and their hashes are in the [actual replay receipt](../scripts/resume_980f70e5/parameters/fixed-angular/paid-high-original-rows.json).

| Actual order comparison | Shared height | Shared momentum | Newly represented height | Newly represented momentum |
|---|---:|---:|---:|---:|
| 32 → 40 | 1.0945739680970982e−14 | 3.956518121605162e−9 | 5.620051223087261e−16 | 9.912951680235919e−9 |
| 40 → 48 | 2.8172818040163017e−20 | 4.209755590652385e−13 | 1.7072449572365006e−16 | 3.034936985312663e−9 |

In the second row, the largest newly represented momentum is at node91 and physical frequency88. The small shared-state difference does not bound the new tail. This is an actual finite original state comparison, not yet a physical-response or infinite-angle convergence result.

The [earlier full M40 zero-extension probe](2026-12-02-980f70e5-angular-zero-lift.md) and its original receipts are also preserved. That initial guess already had a scaled residual below the old 1e−9 threshold while every new internal coefficient was still zero. The implemented driver therefore required a genuine new Newton correction and a fresh complete higher-order F/J before accepting the higher-order experiment. The paid nonzero states above are its actual result.

The replay receipt SHA-256 is `6dac567fe070d844ac4c7bddbd58e8ec740bfd9e06c8e7685b4e3580ce029d60`. The recovery is [native_angular_chart_recovery.py](../scripts/resume_980f70e5/native_angular_chart_recovery.py); the independent original-data reader is [native_angular_paid_replay.py](../scripts/resume_980f70e5/native_angular_paid_replay.py). The required high-order physical matrices, high-order annulus, new-U feedback, and all final geometric and refinement gates remain pending their own actual calculations.
