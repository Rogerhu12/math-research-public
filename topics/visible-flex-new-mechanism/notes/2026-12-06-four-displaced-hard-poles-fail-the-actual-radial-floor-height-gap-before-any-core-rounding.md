# Four displaced hard poles fail the chosen vertical-core construction before rounding

Run **47652568243**, job **146091688489**, reads four new physical core inputs with the smaller hard disk translated in the horizontal plane and the actual static opening left fixed. The parameters \(q=.8352,H=2.0048,R=.47\) and the reflected radial floor with raise \((.55,.50,.16)\) remain those of the smaller reference. Only the unchanged quarter image is restored from an existing artifact.

These are new free-core inputs, not another rigid-placement search on the old initial metric. They also do not prove that a noncoaxial initial body is impossible.

## Actual core gate

For each translated upper core boundary \(\Gamma(u)+d\), the proposed vertical wall joins its true height to the floor value \(f(|\Gamma_h(u)+d|)\). The difference must be positive at every angle. All four inputs have a genuinely negative value on the new angular layout:

| Displaced pole \(d\) | Minimum sampled upper-minus-floor core height |
|---|---:|
| \((.14,0,0)\) | −.04918464907306053 |
| \((.29,0,0)\) | −.09727246209342022 |
| \((0,.14,0)\) | −.028095228220349044 |
| \((0,.29,0)\) | −.07451531195512540 |

The selected straight polar interpolation from the fixed inner circle to this boundary also has a negative polar angular derivative in each case. That is a restriction of this attempted parameterization: the original unshifted nonround core was constructed using a nested planar map, and simple polar interpolation is not an authorized substitute for that map. The negative outer height gap is independent of this parameterization issue and already rejects these particular vertical-wall / radial-floor inputs.

Accordingly the driver does not offset an invalid core, build candidate normal fans from it, fit a metric, or repeat a full global-ball check. The artifact contains the actually computed core jets and the failed gate data. The source's later finite-geometric branches were not entered and are not evidence of a successful complete body.

The separate result on noncoaxial marked motion shows why these small offsets are not intrinsically excluded by the amplitude requirement: for the stated domain of displacements, the true hard marked quotient remains \(2q^2\). This does not repair the failed core gap, and it still requires the initial diameter target \(D_0\le4.6503936\). A genuinely different core floor or a different initial orientation is needed.

## Receipt

- [Source](../scripts/r940_construct_the_actual_noncoaxial_initial_core_and_both_true_normal_fans_for_a_displaced_hard_pole.py): commit fa7d0f6624132075c988cb15d40e940da91ff5a3, blob f6a22f764a6b5bfc6b65fe66a7c60458607b077a; SHA256 7fc4828f4c60107dfb5949121a2ece4413fde44db13642f2afa6c2844eae7377.
- [Input](../computations/20261206-four-actual-noncoaxial-initial-cores-with-a-displaced-hard-pole.json): commit f2942cd0bc37c04d1d447d586d3d059f74db3642, blob 5e5b7bd3de221ab625111294eee8b569abe57cf6.
- [Workflow](../../../.github/workflows/r940-four-new-noncoaxial-cores-and-their-actual-lower-normal-fans.yml): commit e7fdae957d125c6abc415f1e17ca26c4d755b510; unique trigger 5541041af6b83f6fa01f788ed80c487895ddbe3b.
- Artifact **15988383544**, **5,847,130 bytes**, SHA256 **1ed4ebb47f538f6139e99795a4d43581edb631a07b28c163705da6f8e7c1ba30**.
- Scientific-driver time 1.780290112 seconds, including restoration. No geometric samples from the prior core-yaw candidates were rerun.
