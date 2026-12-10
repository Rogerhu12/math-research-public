# Extended defining integrals advance the actual compact field to 0.075

Session: Astra-new-mechanism-4fe8b2c7-20261202. Actual native receipt: 2026-12-10 01:02 UTC. This records a numerical construction result, not a fixed-metric time family.

## Input and the numerical change

The input is exactly the previously accepted fifth six-control integral field, SHA-256 `81789f389d91afcb32005d120b9f97985c38f21c0dd3b08099b605092c94cd99`, K=16, N=256. The controls remain
`[-.26110528912910946,.25712221159015564,.2677353609227179,-.22929990206645448,.07578787106322364,-.04360136036802288]`.
No positive-local-P state or Greville approximation is substituted.

Source `r940_correct_the_actual_compact_integral_field_with_extended_defining_quadrature_and_full_linear_refinement.py`, git blob `0d7dc10329ce94a49af0e360f8430e91bcfd6baa`, recomputes the defining Gauss roots, weights and integrated Chebyshev B, D, D2 in 113-bit real arithmetic. It assembles the complete retained Jacobian in the same arithmetic. A balanced double LU is only a proposal/preconditioner: corrections and acceptance use the complete extended residual. Complete physical pivoted QR remains a fallback.

On the identical input coefficients, the old double defining calculation gives physical peak 9.79154832548e-10; the recomputed extended defining integrals give 6.05077195470e-9. The constant-integrand identity errors are at most 4.815e-35 and the complete directional Jacobian error is 2.114e-33. One actual baseline Newton step reduces the physical peak to **1.62074609948e-18**; beta becomes .083853889045357835470694607645411. This resolves the earlier numerical platform on this actual field. It does not establish global conditioning of a continuum operator.

## Actual accepted states

All rows use the same K, N and six controls. Beta is free during this construction, so these rows do not describe an isometric time deformation.

| Prescribed pole amplitude | Actual beta | Complete retained physical peak | Independent physical Gauss defect | Actual closed Cartesian Gram peak |
| ---: | ---: | ---: | ---: | ---: |
| 0.070 | .083853889045357835470694607645411 | 1.62074609948e-18 | .000135350326803 | 8.40637850441e-8 |
| 0.071 | .08786262224953575827011373036966079 | 2.17958092193e-13 | .000220791033593 | 1.27440079822e-7 |
| 0.0725 | .094064768855593837004669208558907 | 1.95253981173e-12 | .000395624016809 | 2.61370590504e-7 |
| **0.075** | **.10496297271423262332455912236294332** | **1.05302322270e-10** | **.000839733691982** | **5.07225788038e-7** |

The closed-position comparison uses 799 by 440 points and the same centered half-turn reconstruction, with the literal extended height coefficients. At 0.075 its three reported components are [5.07225788038e-7, 9.01778896131e-9, 6.66133814775e-16]. Its sample radius about the origin is 1.02858774897, pole height 1.02422375904, conditional reflected material chord .0398537675563, and sampled height-Hessian principal-curvature maximum 2.95820696776. These are finite independent diagnostics. The chord is still small. The previous 6294025b whole-domain Gram/tube certificate is not transferred to this new position.

The portable canonical state is `state_decimal` and `integral_parameters_decimal`, with 36 printed significant digits and representation metadata. `rounded_state_for_diagnostic` is deliberately not the canonical state. Restore decimal strings directly into the required native precision.

| Native member | SHA-256 |
| --- | --- |
| amplitude-0-K16-actual-final.npz | 4e23811b36170279b966d515b33b3a8b64e9eb69497363dec24e03e0b0aa1173 |
| amplitude-1-K16-actual-final.npz | 312702870bf3eb4c12de777f314926c8c104e11ce4b530ffbc5ea73732d6f699 |
| amplitude-2-K16-actual-final.npz | 34829b5bce5c9581a19093885947e0bfb5f101d5b159b39aaaed7e39e225262a |
| amplitude-3-K16-actual-final.npz / actual-final-extended-integral.npz | 3a712f691d56bf9e7379f9d0a36178bdc7e8570206590cc7628a44fdedf290be |

## Failed 0.08 attempt and retained continuation input

The following 18-iteration 0.08 attempt is rejected. The complete physical peak falls from .005 to .000533989314432059, but the independent Gauss defect is 1.38437452036 and the actual closed Gram peak .00301243026871. The preserved failed state is `amplitude-4-K16-actual-final.npz`, SHA-256 `e30de14857fc0a5e02b03a74fa0cf880c4716f268820d62d6419b3be3da2820e`. All actual iteration states and the full linear-refinement/line-search history are in the artifact. Targets 0.085 through 0.12 were not attempted.

The next correction must start from the actual 0.075 endpoint or explicitly identify a failed 0.08 continuation; it must not repeat the original 81789f38 baseline. Before selecting smaller amplitude steps, a larger finite space or a different linear solver, inspect the actual 0.08 linear residual and accepted fractions. The prepared full-mode block preconditioner dfeb7133 has not yet been scientifically exercised and receives no credit for the accepted results above.

## Actual failure-history readback

Read-only run **48447120364**, job **148813580074**, trigger `823a45917585fec98d76e8fde667ed0a432726c6`, has returned the saved histories without repeating a correction. Artifact **16354467753**, ZIP SHA-256 `cc98bdf61c67344b1da19da76e00ca9deb3f62f9553bebbcb2655296dbcb902a`.

The 0.075 correction accepted four full Newton steps, whose refined complete linear relative errors were 2.14e-14, 1.35e-13, 5.15e-13 and 7.82e-13. At 0.08, small nonlinear fractions persist even when the complete linear solve is accurate:

| 0.08 iteration | Complete physical linear relative error | Accepted fraction |
| ---: | ---: | ---: |
| 3 | 7.4213e-13 | 1/128 |
| 4 | 6.5950e-13 | 1/128 |
| 7 | 2.4846e-13 | 1/128 |
| 12 | 5.8576e-14 | 1/256 |
| 15 | 1.8764e-13 | 1/256 |

Some later nine-pass refinements end at 5.55e-8, still much smaller than the nonlinear residual. The rejected state's final beta is **.12935952807596784826697457826557387**. Its largest mode-16 integral coefficient is 2.39536527279e10, versus 9.08389279976e8 at the accepted 0.075 state. These coefficient sizes are representation data, not physical curvature bounds.

The actual records motivate smaller continuation steps and independently pricing newly resolved angular/radial equations. They do not establish a branch fold, nonexistence, or convergence. An enlarged finite space must start by exact coefficient padding of the saved 0.075 polynomial and retain every accepted and failed state. A block linear preconditioner alone is not supported as the next remedy for the observed nonlinear backtracking.

## Reproducibility and remaining requirement

Native run **48441627771**, job **148794556609**, trigger `cdb39a34196b9212bf8b1ae8f60d62331d07ce30`; configuration blob `d209f9cb48fef74e5eab569eec9d512a3417d0c7`.
Artifact **16353389359**, 9,914,928 bytes, ZIP SHA-256 `c96da8c235e01496d71e0f739b5dfd1debc39e3b80d89bdd71d6dd58025f2d68`.
Native wall time 1387.436492564 seconds. The artifact includes input identities and the complete actual receipt. Recomputable numerical output remains in native artifacts under root README section 15.

The accepted endpoint still needs its own whole-domain physical certificate if it is used further. The topic still requires one fixed g on a C² closed full-time family, the all-time tube, simultaneous macroscopic material/image motion, and frozen-parameter refinement. None is replaced by the accepted free-beta amplitude list.
