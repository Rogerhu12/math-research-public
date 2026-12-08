# One genuine jointly selected hard-and-soft step on the actual nine-step sphere

The new calculation accepted **one complete nonlinear step**, at factor (1/32), from the retained nine-global-step parent. Both independent whole-sphere objectives decrease, and every original physical, hard-metric, mesh, global-chart and finite-focal gate passes. This produces a separate **26 joint + 10 global** physical branch. It does not solve the common-metric problem.

## Exact provenance and parent

Native run [47979718485](https://github.com/Rogerhu12/math-research-public/actions/runs/47979718485), job 147185780657, trigger `e5060a3a559cccbbc9125b15f18a75d8b54cb79c`, completed its scientific calculation in **414.210765853 s**. The outer receipt is 414781669341 ns, including import; these durations are not additive.

The new source is `scripts/r940_choose_six_true_hard_shapes_and_the_soft_sphere_together_but_accept_only_the_complete_nonlinear_field.py`, commit `c0fd664a5eee9e1c3f5a08ad5c25de9517f69062`, blob `d146719f845b38720dd62317cfba33c18e38593b`. The triggering configuration SHA256 is `a643d474ce59494e7a5b275fad0678fa7c060409837f93e93c77888a78e72334`; the host is commit `68d1e8b9e3869bbda9a5f7a98fdd3346df31222d`, blob `7e736f456a49913575ad8fbd1f44d4a4c17ca911`.

The input is the [actual nine-step global sphere](2026-12-08-four-more-actual-finer-pressure-steps-retain-the-nine-step-global-sphere.md), artifact 16128645964. Its complete original-material six jets, both material scatters, both saved global gradients and all 13268 metric / 10088 geometry work stations are restored. No old accepted step, parent Poisson solve, or independent six-parameter hard LP is replayed.

## The change in the actual direction problem

Previously the hard target was selected separately and the free physical correction followed. Here the six actual hard derivative columns and all 279 free physical columns enter **one** checked cone, together with the diameter: 286 active parameters. The four cap and two waist parameter boxes and their actual step bounds remain explicit constraints. Q, density and modulus stay fixed.

The six columns are evaluated in the same fixed, reversible material coordinate two-jet as the free columns. A new complete-field centered nonlinear check gives relative six-jet errors **1.4013306354416256e-8** and **6.96367994187432e-8** at the two specified probe sizes. The full material load contraction independently checks the joint pressure pullback.

The tangent cone is only a direction proposal. If its hard increment is `dk` and its free physical field is `V`, the actual trial is

```text
F(alpha) = F_parent + H(k_parent + alpha*dk) - H(k_parent) + alpha*V.
```

The finite-focal theorem is then evaluated on the **actual complete six-jet difference** `F(alpha)-F_parent`, with positive majorizers selected from that difference. No linearized hard displacement is used in place of the finite hard field. All true global objectives and global chart checks use this new physical surface.

The original coordinate-transform audit prints its inherited frozen-hard flag during parent initialization. The six derivative columns are released afterward in this new source; that initialization flag must not be read as the final active-parameter specification.

## Both numerical proposals and all six actual finite target attempts

One unreserved pilot and one reserved cone returned `AlmostSolved` and passed the unchanged raw constraint gate. Their raw solver vectors are saved separately; saving a vector does not itself qualify it.

The full nonlinear target and the four following factors (1/2,1/4,1/8,1/16) did not pass the original independent Darboux boundary-solve gate. At factors 1 and 1/2 the reported height Hessian also left the negative branch; at 1/4, 1/8 and 1/16 the independent residuals were respectively about (1.013e-9,2.707e-10,1.245e-10), above the unchanged (1e-10) tolerance. Those are numerical / branch failures of these proposed hard targets, not accepted surfaces or a general obstruction.

At **1/32**, the true hard solve and every subsequent original acceptance gate pass. The accepted actual parameters, in the source's explicit ordering, are:

| Parameter | Accepted value |
| --- | ---: |
| closed waist alpha | -0.004997256782146004 |
| closed waist beta | 0.00015072503809977246 |
| cap aspect | 0.9062149508796332 |
| cap height | 0.009663937582432844 |
| cap cos4 | -0.0019562731257721363 |
| cap cos6 | -0.0009133446106474178 |

The successful nonlinear target changes all six values and was chosen together with the free physical field.

**Exact counting convention.** There are four small new nonlinear derivative probes and six finite target attempts: ten non-base target attempts in total. Five return successfully, namely the four probes and the accepted finite target. The other five fail the original cap gate before a complete candidate is available. The native field `actual_new_hard_kernel_evaluations=5` counts **successful returns only** because the counter is incremented after the target call. It is not the number of attempts. The successor will name both counts explicitly. Before every new target call, the source checks the previous eight saved target parameter vectors and skips any match; none of those old eight targets is re-solved.

## Complete accepted field

| Quantity | Actual nine-step parent | Accepted joint hard-and-soft child |
| --- | ---: | ---: |
| finer global objective 1 | 0.4800473036431282 | 0.4786813859771515 |
| finer global objective 2 | 0.49080557567184124 | 0.4894169099043307 |
| initial-diameter epigraph | 9.430063071468101 | 9.430492622707169 |
| working static normal radius | 0.9440063071468102 | 0.944049262270717 |
| maximum absolute actual curvature | 1.0592247591375374 | 1.0591641125502838 |

The new full physical focal minimum is **0.00009690649269992659**; the proved inner finite-focal minimum is **0.0000968944462982459**. The point-diameter and inside-ball bounds are 9.430318703335447 and 9.430374104937366. Minimum capsule support is 0.0783889501213486. The maximum original physical inequality violation is zero, hard relative metric error is **3.5083047578154947e-14**, and all original complete physical and Q faces remain positive. Both freshly computed global charts pass their original orientation and degree conditions.

The old Q/radial metric is still only a diagnostic on this branch. Its log peak is **0.6948374372234296**, with Gram error 0.9295588871552565; neither number is an optimized common-metric error. The inherited modulus is 12.660214087770626.

## Durable exact continuation files

Artifact **16132109177**, **269169468 bytes**, SHA256

```text
51c905a246640adea3243d754eb729562e0e562bb21d26cd9f5541211ab807f4
```

contains the actual accepted complete field, its parameters, both updated world loads including their full material maps, every raw cone vector, the successful true nonlinear target offset and the complete trial receipts. In particular, use the artifact-qualified members:

- `16132109177/complete-actual-hard-offset-pressure-sphere-with-finite-focal-reserves.npz`
- `16132109177/latest-actual-hard-offset-physical-coefficients.npz`
- `16132109177/latest-actual-hard-offset-world-load-0.npz`
- `16132109177/latest-actual-hard-offset-world-load-1.npz`

The earlier branch with 26 joint + 2 global steps and the independently running fixed-hard continuation are different physical parents. Do not combine their step counts or their coefficients.

The current result remains finite and sampled. It does not provide a fixed common g, a continuous changed global uniformizer or normal-tube certificate, or the required completed macroscopic family. Continue from this actual child; reduce the local six-parameter proposal trust in light of the actual cap gate instead of forcing the useful free physical direction to shrink by the same large hard proposal.
