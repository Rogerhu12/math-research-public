# Actual two-branch D3 registration screen of the earlier R349 closure

Public Actions run 46281813367, job 141405478618, executed the physical phase screen with literal incoming field `eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36` and the original R21 receiver. Its 1,638 observations span seven genuine closing cuts, 13 proved cap placements, nine physical bridge lengths and both material half-sector registrations. The screened report SHA256 is `efa1b0b7413f7e6f0766f1bc2a09a79ef259056184ef1606544418f51dc9d60c`, the corresponding early-cap report SHA256 `df538051c83b5fa9e9db618a78a8133e28361197593caa2adffdab06922a8b15`, and the physical registration program commit 8354d6cda8de9d4f945d0621187827630f8a0640.

## Registration and physical traces

For $\delta=0$ or $\pi/3$, use $Y_\delta(s,u)=R_{-\delta}Y(s,u+\delta)$ on the genuine native receiver. A fixed material reindexing and rotation of the entire retained part preserve its certified geometry and its radial target metric. A native physical derivative evaluated at $u+\delta$ in the associated rotating cylindrical basis already has exactly the desired components at $u$ after the ambient rotation. All nine actual derivatives follow this rule. The native Fourier coefficients live in an implicit angle $\psi$, so the source is evaluated by inverting $u+\delta=\psi-e(s)\sin(3\psi)/3$. Merely flipping odd *native* Fourier coefficients would neglect this angular chart. R317 describes its low-axis donor by a half-sector shift in the original material frame. On the active C3 receiver, the two signs of a half-sector shift differ by one full period accompanied by the same rotation.

The job inspected all 182 distinct right trace tables, one per cut, scale, translation and registration. The six original physical Cartesian jets supplied separately by `CommonCutSource.point` were converted explicitly to the old ambient frame, rotated by the exact registration, and returned to the new cylindrical frame. The largest six-component disagreement was 9.64e-16. From the independently sampled original mixed and second-radial traces, fourth-order angular differencing and two-step extrapolation separately checked the other three analytic entries. Maximum discrepancies were 3.473e-13 for $X_{suu}$, 2.003e-12 for $X_{ssu}$ and 8.543e-9 for $X_{ssuu}$. These comparisons validate the numerical evaluation. The bridge input itself uses the analytic native mixed derivatives.

## What the actual seed comparison showed

Each table entry reports the best geometry-penalized direct Hermite seed of that registration at the given receiving depth. The displayed peak is relative Gram and K is the largest observed principal-curvature modulus. Different best length or placement can occur at a given depth.

| Cut | Phase 0 peak | Phase 0 K | Phase $\pi/3$ peak | Phase $\pi/3$ K |
|---:|---:|---:|---:|---:|
| 1.12 | .62825047 | 15.1514 | .70616398 | 23.0214 |
| 1.25 | .52732725 | 13.2043 | .39596352 | 17.1225 |
| 1.40 | .47914131 | 11.6951 | .47202711 | 13.7705 |
| 1.55 | .46478627 | 9.7672 | .43650257 | 10.7249 |
| 1.70 | .35379501 | 8.1617 | .33659064 | 8.4110 |
| 1.80 | .30920353 | 8.3089 | .30097451 | 8.3767 |
| 1.84 | .34380953 | 7.8713 | .33730465 | 7.9577 |

At 1.80, both registrations were measured at scale 1.045, height −.125 and length .65. The two true donor input radii at the fixed material symmetry directions were 1.063790075255133 and 1.131414532903526, with heights .7264863669949516 and .7795796430923754. In phase zero the corresponding receiver radii were .8486826747045217 and .8477115861136724, heights 1.6600727663275463 and 1.656314797776915; the half-sector option reverses both pairs. Its small radial difference at the late port explains the modest seed-level phase benefit. The earlier receiver seeds had substantially larger curvature, while the complete retained caps at all those depths already passed their own directed estimates. These seed observations do not rule out a different low-curvature interpolating bridge at any earlier cut.

## Same job's placed solve

The dynamic solver selected the 1.80, phase-zero seed and jointly adjusted cap scale and height before freezing the metric. Its accepted dynamic common-grid peaks were .07224781 then .01379751. It froze scale 1.0075423411771625, height −.12955505907606274, length .65 and target `65eafe1e0bb0d1049422a0219ba2fba53a950d412f4b20541a958663e8877b48`. At 48/22 the accepted field `a1ac90e128bb518cce5f8f70163e001ef2fdeac4f6461dd6487724929f5fd3c2` had common-grid peak .007873240451717063, K 8.77953677, W .14002414 and mixed 3.75257944. The final 96/30 restoration field `e4b5b9291c9d825f24f366251fa1ce06407e0504054e105a40c5d73ce9852eb9` had training/common peaks .00658503939/.00658534252 and W values .13995049044/.13995749879. Its common K was 8.44447488, norm 1.82956481, mixed 3.75255525. Both W values were below the stage’s .14 design buffer. No 96/30 field satisfied every requested design buffer on both grids, and the final solve exited 1. The reported fields remain valid numerical observations of the stated fixed target. This run did not certify the bridge’s continuous relative Gram, curvature and support bounds, or global reach.

Reproduce the phase portion with `python scripts/3f95_short_arc_registrations.py --manifest "$TMP/fine/manifest.json" --work "$TMP/source" --early "$TMP/early-cap.json" --out "$TMP/registration.json"` after regenerating the recorded donor and the actual earlier-cap report.