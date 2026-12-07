# The actual free annulus modulus preserves both hard metrics and passes the remaining spatial audit

**Status: verified finite numerical implementation audit.** The [parameterization lemma](../results/R940-a-free-annulus-modulus-preserves-both-hard-metrics-and-the-exact-moving-panel-seat.md) has an algebraic proof. The tests here use the retained complete physical and coordinate sphere; they do not assert a common metric on the remaining annuli.

The kernel is [the true axial map and hard-density chain](../scripts/r940_vary_the_true_hard_annulus_modulus_with_its_complete_polar_map_and_both_locked_metric_jets.py), commit 22e88f50b5971ce639f75c2315d9edfa89e85a69, blob 6c1446cfca4ae86ff82a5ba4563d2226d66fe356. Its derivatives include both the changing sphere map and the radial density at fixed sphere coordinate, with both loads in the transpose. Both endpoint control triples are re-locked to the actual material metric two-jets.

## Original complete-field test and its retained failure

Run [47892026718](https://github.com/Rogerhu12/math-research-public/actions/runs/47892026718), job 146884540392, uses source 9746eac3fd3f3653ab1ea59c5ba461c00f8b416d / 4453aa2a28d25d87412659f4d2802a9fb988db14 and trigger eba1f0437be318f6ad4c4e6a57a23a75ecc8702c. It restores the original tenth physical state and true $C^2$ harmonic map; neither original solve is repeated.

Each of three new modulus states checks all 540930 stations and 1081856 spherical faces. Hard metric error is at most $7.549516567451064\cdot10^{-15}$ throughout. All faces are positive and the computed degree is one.

| $\alpha=\log(c/c_0)$ | Actual $c$ | Minimum chart Jacobian | Full maximum absolute log error |
|---:|---:|---:|---:|
| -.18 | 10.04578960493047 | .021648330350881356 | .9312736377749494 |
| 0 | 12.026993741291347 | .020968047458784726 | .632243673559938 |
| .13 | 13.69668183865017 | .020102811618625104 | .840884892631421 |

These are kernel tests with fixed physical field, not accepted optimization updates. The independent complete parameter-chain audit passed its original adjoint threshold $2\cdot10^{-9}$ and best centered-difference threshold $2\cdot10^{-5}$. The script then failed the last spatial gate: step $3\cdot10^{-5}$ gives first-jet error $3.0476001511\cdot10^{-6}$, slightly above the original $3\cdot10^{-6}$ limit. This failure is retained.

Artifact 16093181008 has 548 bytes and SHA-256 2b50f5082afcb96dddd45a4afffa9ff50ac8ad44684c6ca4a318cb1cc1235a04. The [small receipt](../computations/20261207-retained-three-full-modulus-fields-and-the-original-spatial-difference-gate.json) preserves the completed full-field reports and unresolved gate. The source control flow and original stdout establish the parameter-chain passes; no unrecorded numerical audit value is inferred.

## Only the unresolved spatial refinement

The follow-up computes only new spatial steps $10^{-5}$ and $3\cdot10^{-6}$ on the same 193 actual stations, including both regular Cartesian poles. On local Taylor patches with the true source two-jets, the point map is evaluated independently and centered derivatives are compared with the analytic composition jets.

| Spatial step | First-jet relative error | Second-jet relative error |
|---:|---:|---:|
| $3\cdot10^{-4}$, original | .000304770538901 | .004950705315535 |
| $10^{-4}$, original | .000033862414460 | .000550077615235 |
| $3\cdot10^{-5}$, original | .000003047600151 | .000049506868103 |
| $10^{-5}$, new | .000000338621015 | .000005500775426 |
| $3\cdot10^{-6}$, new | .000000030476533 | .000000495153026 |

The source kernel, material sites, $\alpha=.11$ and original thresholds are unchanged. Both spatial gates now pass. No original full-field test, old spatial step or parameter-chain audit is repeated.

The [spatial-only source](../scripts/r940_refine_only_the_unresolved_spatial_difference_of_the_actual_free_modulus_coordinate_map.py) is 5a2ac4702f8533228acded5cb91501654b3973d8 / 42ead3ba898669fd4123cec0a2818d24dd5a1cda. Run [47894560085](https://github.com/Rogerhu12/math-research-public/actions/runs/47894560085), job 146893485374, trigger d89ec3d72c4807f7680b55e895250d0d2e50efc2, reports .232774285 seconds. Artifact 16091983490 has 820 bytes and SHA-256 34e0c7a1f1ce8cc701b4a2f1621fb8db30a2bf13439e729e364e81d5fae1faf9.

The actual modulus is now available to the complete physical/coordinate/radial/four-cap solve. Selecting a full common metric and then freezing it for the required refinement remain substantive open tasks.
