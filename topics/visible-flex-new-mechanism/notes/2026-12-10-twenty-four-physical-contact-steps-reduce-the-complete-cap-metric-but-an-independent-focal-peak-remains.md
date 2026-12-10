# Twenty-four physical contact-exchange steps and the remaining between-grid focal peak

The new run continues one literal world. It joins the refined single-position shoulder to the already attained fourteen-step outer coefficient field; neither the old seed search nor those fourteen steps is repeated.

## Exact input and output

The refined hard shoulder member is `angular-primitive-single-position-chiral-shoulder.npz`, SHA-256 `6047883fbb4a351256aacd25f6f429eca1841bfe4a18a35b98bded1aa2ecc91b`. The original polar body member is `63ec1ad346fa6e698728ba3aca266441604c005b64d1c3ec1f2403fa9928c8a3`. The incoming 385 physical coefficients are the fourteen-step member `6c732c59828acc9cf0646b98767557c1828c67df3cf20e342e29b7ef692644c3`. The spectral extension parameters remain [.55,.985,7,1], with 54 angular modes. The exact protected position on the whole shoulder is unchanged by the outer correction.

Source `r940_continue_the_refined_chiral_cap_with_dense_physical_contacts_and_all_guard_metric_derivatives.py` has blob `9fd1c28219cd5d34098c2a5d9d36b4db55fb523b`; configuration blob is `129a2203fe3f4f89d97de47b756b41fb4faaec50`. Native run `48436409888`, job `148776288165`, trigger `78bf799a2e2df96fc360dfe047875d353f5873a4`, completed in 1636.187093654 seconds. Artifact `16351446662` is 184202 bytes, ZIP SHA-256 `fa5d433e46e5b0f7417811f8f1ea3248e8b671609567e264541d0a665f3f69fb`.

The actual final member is `actual-final-dense-physical-spectral-cap.npz`, 3395 bytes, SHA-256 **`5e97f8534cd26f750818ee164c2105050030f6a552c9f38f19b7664fcb478f61`**. It is byte-identical to `dense-accepted-0052.npz`. The artifact includes all candidate coefficient arrays, accepted checkpoints and progress history.

## What changed

The same pole-regular quintic radial/Fourier Cartesian directions remain in use. Both complete working and guard generalized metric derivatives enter the linear program. The metric reference at each meridian station is the full angular mean two-by-two Gram matrix, with its derivative included. This is an attempt to construct a radial intrinsic metric; it is not a fixed-metric time family.

The geometry bank uses 178717 actual points, including every new radial spline break, the spectral joins, the old radial breaks, and offsets on both sides of every true waist angular break. It controls both signed principal curvatures, the same anisotropic normal support, the diameter proxy and normalized area. The nominal geometric target is rho=.284 with rho times both principal curvature magnitudes at most .982, support at least .01 and diameter proxy at most 2.839. The .755 metric ceiling is a temporary construction ceiling, not the README tolerance.

A centered finite difference checks the full metric derivative to 7.285e-9 and the geometry derivative to 1.502e-9; the independent dense-bank geometry derivative differs by at most 2.830e-9. These are numerical derivative checks, not interval bounds.

All 24 steps were accepted by the declared working/guard tests. Twelve reduced the dense focal objective until its sampled target passed; twelve then reduced the complete metric minimax while maintaining the sampled geometry.

| Same working quantity | Initial actual world | Final actual world |
| --- | ---: | ---: |
| Complete relative Gram peak, working grid | .750631733313 | .404825336359 |
| Complete relative Gram peak, guard grid | .750260526541 | .405737261578 |
| Dense focal ratio | 2.038646992452 | .981994022924 |
| Dense anisotropic support minimum | .010654330996 | .010654250260 |
| Dense diameter proxy | 2.836666139399 | 2.838998541521 |
| Dense normalized area minimum | .232550936233 | .241844393639 |

The working metric RMS increases from .106689294637 to .112862553006. The minimized peak therefore improved without a corresponding RMS improvement.

## Independent geometry still rejects the final world

The independent 197-by-402 material grid gives complete Gram peak **.405812290839**, spectrum [.595430971763,1.405812290839], and sampled focal ratio 1.162875790763. The separate 329211-foot physical bank gives focal ratio **1.276631555290**, while its support, diameter proxy and normalized area are .010654250191, 2.838999827188 and .241542781921.

Its worst reported focal address is
```
(t,u)=(.7853981633974483,4.996187202612554)
(y,u)=(.7071067811865476,4.996187202612554).
```
The last working geometry peak is only .981994022924, at the same radial spline break but a different angular address. The independent material grid also finds a peak near the half-turn mate. This is a real between-grid discrepancy; the final array must not be reported as geometrically feasible merely because the construction bank passes.

No continuous normal-pipe certificate, one-ppm full cap, fixed-g time connection or frozen refinement is claimed. Continue the exact 5e97f853 state. The next correction must retain the discovered addresses and search actual between-grid physical extrema, rather than repeat these 24 updates or treat the changed refined shoulder as the old input.
