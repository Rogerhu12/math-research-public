# Actual thick-reference rational closure and weak shoulder readings

The two workflows used checkout 5680a0f3b690567da289a53271d22842d8d82483. Their numerical findings do not meet the topic completion criteria. The [previous returns](2026-12-02-short-corridors-harmonic-flow-and-wide-helical-cap-returns.md) identify the fixed physical parent states.

## Cubic rational rotations on the original thick reference

[Run 46870681027](https://github.com/Rogerhu12/math-research-public/actions/runs/46870681027) used the exact rational midpoints of the H106 meridian and mixed-ray boxes. This defines an explicit thick reference, not an assertion that the midpoint is the exact spectral root in the box. The [configuration](../computations/run-r935-thick-pade-20261202.json) identifies the original static artifact and fixed fields.

For each of the three rays, the code solves the four physical displacement coefficients, fits 14 load/ambient-rotation gauge parameters on 18 material probes of the first grid only, then freezes that reference, ray, gauge and all 36 probes on the grids (256,7,192), (384,8,256), (576,9,384). Each probe on each grid has measured rank three. The remaining 18 probes are held out from the fit. From w1 through w4 the degree-three denominator is obtained pointwise, and the predicted fifth and sixth fields are differentiated and substituted into the original rotation equation.

| Group / job | radial fifth work at finest grid | max of the fourth position-Gram coefficients, finest | held-out relative fifth residual RMS | held-out relative sixth residual RMS | exclusive new science ns |
|---|---:|---:|---:|---:|---:|
| 0 / 143423714961 | −65.32750737700997 | 4.30262629647062e−8 | .7521840121912879 | .7486956653911833 | 16462473813 |
| 1 / 143423715218 | −66.38893665289403 | 4.31305001156846e−8 | .7207799388933854 | .7157224520193353 | 11979768887 |
| 2 / 143423714383 | 25.447800221937584 | 6.676398284779664e−8 | .2162968292122799 | .2917331157450752 | 15019059660 |

For example, group 2's fourth position-Gram error improves 3.64189317405927e−6 → 4.93146765127479e−7 → 6.676398284779664e−8, while its held-out fifth/sixth relative residuals remain about .216297/.291733. The absolute finest group 2 predicted residual maxima are 16095.529792297719 and 247786.64999142895. Thus lower-field numerical refinement is effective, but the particular rational closure prediction is not close to closed. It is not an exact six-jet and cannot invoke the [finite rational-closure theorem](../results/R935-rational-closure-from-a-finite-Cayley-jet-and-the-H120-degree-one-pole-obstruction.md). A bounded numerical gauge search is not an exclusion of every gauge, higher degree or initial metric.

The execution timers explicitly subtract output/checkpoint writing. The previous static reference's old cost is retained in the configuration and is not counted again. Group-specific summaries and official archives are:

| Group | summary bytes / SHA256 | artifact / ZIP bytes / SHA256 |
|---|---|---|
| 0 | 118555 / a0689a64a4853cd30ff1151278bbe1f07dfb5f441699aee19b9af1d3d6468222 | 15595869629 / 35472 / 6cf18dfd281da7692b0518fc35f04bbd0a74e538656b394faf2b72060fbf52ee |
| 1 | 118599 / 81e6a5ea10d079c20fd33ab3e05d977480b001c8dfd02211d6278221bbe2c610 | 15597104280 / 35553 / b19d47aec62bd6cc9391e71503a57591c11c7e58e67bb607c48c405fa17062b7 |
| 2 | 119222 / c713188e5b70ba8e4d2b6f6d995cb388f9ebe00b5a66564d1830dd1764e16e8b | 15597789628 / 35850 / 63859aa855784dc5c61d7a1a56123ed50b7875e5f2f5daac34cf2201aca56682 |

## The saved cone violates the old sharp shoulder's sampled necessary bound

[Run 46870681144](https://github.com/Rogerhu12/math-research-public/actions/runs/46870681144), job 143423714229, reads the actual three wide-helical-cap NPZ states. It performs no new pole, cone, ring or outer Cauchy evolution. It evaluates the weak Codazzi necessary condition already derived in the preceding note. The necessary principal-curvature ceiling B=10/2.060 follows from the strict initial pole-pair diameter lower bound.

The worst angular-window slack for the original sharp shoulder is:

| Material time | n=128 | n=192 | n=256 |
|---|---:|---:|---:|
| 0 | .2361235518892471 | .23612355188924694 | .23612355188924705 |
| .625 | .007856084969320734 | .00785166869313876 | .007863839206045525 |
| .75 | −.009153385689851426 | −.00899140986532064 | −.009076671039330297 |
| 1 | −.03214524196686055 | −.031939854597940506 | −.03200443154262579 |

At time 1 the same actual conical boundary permits at most K=.571206815474513 / .5747237199608896 / .5748031637383775 under the pointwise Gauss/curvature condition, before any outer continuation. This independent diagnostic identifies a mismatch at the entrance to the old turn. These are floating readings of the stored cone and sampled angular integrals; a strict nonexistence statement would additionally require error bounds on the physical cone derivatives and angular integration. The unstable outer Cauchy march supplies neither of those bounds.

The only fully reached far-end state in this artifact is the undeformed one. Its necessary pair-distance slack is negative, as expected for the reference. At every nonzero sampled time the far-end reading is absent, and it remains absent in the report; no invented far seam is used in the short-ring test.

The new [four-parameter initial reference](../results/R938-a-four-parameter-closed-reference-with-slow-common-curvature-onset.md) reduces |K| below .535 throughout a full entrance interval, preserves both endpoint two-jets and both radial curvature moments exactly, and has uniform initial reach≥.235 and D<2.31. The actual full boundary solve still has to satisfy all three Gram conditions and thickness at every time.

The new stored-state reduction took **1445897062 ns** including actual main/output. Its inner 1428462363 ns is an overlapping scope, not an additional cost. Source SHA256 45837f71696dac576d8d9011e72e201f8f1a92cadb72392da383aa136d807a6f. Summary: 420656 bytes, SHA256 b0f6ee3cf6ae650d5631ba048d12324ae837c55f84baed4d2014711f8ac499cf. Artifact 15598835110: 35004 bytes, ZIP SHA256 72242254f44bdcf0ddceafe5d5681265b0720ac121d74e516e233eae13563579. The archive contains all three distinct B targets and detailed interval readings. It is not copied into git.
