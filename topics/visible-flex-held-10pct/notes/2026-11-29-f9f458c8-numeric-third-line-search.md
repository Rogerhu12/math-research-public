# The original λ = 0.512 line search accepts the fourth M48 Newton assignment

The retained third Jacobian produced a full nonlinear Newton assignment at the fourteenth trial, `α = 2^-13 = 0.0001220703125`. Each of the thirteen preceding trials violated the original Frenet domain during the complete nodal RHS evaluation. The negative margins reported at the first failing eight-node batch for exponents 0 through 12 were

```text
-0.13489376544062637  -0.11228295153915806  -0.0046619416224106675
-0.05757959403698667  -0.02274536603979563  -0.00259929422431729
-0.0008848038463938041  -0.00003078803814850152  -0.000324913041477396
-0.0002996859976707462  -0.00018779181678950407  -0.0002582994778578564
-0.0000816017097375213
```

At exponent 13 all 1,717 nodal values, all 1,716 Hermite midpoint values and both sets of all 1,716 off-midpoint domain evaluations returned. The original boundary residual and the trial solve against the same complete Jacobian also returned. The original strict affine-invariant test accepted the assignment.

| Quantity | Before assignment | After assignment |
| --- | ---: | ---: |
| Squared Newton direction norm against the third Jacobian | 79277677551.66035 | 79254247496.86215 |
| Maximum absolute equation residual | 0.01301648335550806 | 0.013115318603895145 |
| Maximum normalized Lobatto RMS over all intervals | 0.6861225666429959 | 0.6860485414221666 |

The strict upper cost was 79273806571.31116. The observed cost decrease was 0.02955441622635148%. The trial linear solve used all 1,715 pairs and two iterative refinements. Its final normwise backward error was 1.4274205379198064e-23 and its componentwise error was 1.0. The worst RMS interval remains index 243, `[0.119375,0.12]`. The original BVP tolerance is `2e-7`. The highest strictly accepted BVP remains λ = 0.256.

| Full binary record | SHA-256 |
| --- | --- |
| Original accepted trial field (x, y, p, pscale) | `f21b2bb9fe9449e36d73b9068608a5b2d8cdb2472779d288c69882f90b7ba71a` |
| Trial decision JSON | `dac6ec570ccfbdebfc232a4611f0d1b65cbbe4b24c63777f6708cadd5c654367` |
| Fresh trial residual vector | `113931b714b9e0f31716a9a8239d9b8de254c07cfdd5c233d7fa2db02250b0d9` |
| Trial linear solve archive | `cfcc2c078c55986f9fc3aefd5d62ee717bb974b1e939ec4e3a8e42c97e9e52cd` |
| Trial's complete interval-RMS vector | `e0450d85152a05646bf2a31a11b44dc9eb840ca88f2de194fbdb2fb99e269cde` |

For reproduction, `resume_f9f458c8_trials.py CANDIDATE_JSON QR_DIRECTORY LINE_SEARCH_DIRECTORY` consumes the saved pre-J3 direction. Each trial starts its own process. Individual RHS files cover the original eight-node physical batches with checksummed inputs. The original Python owner exited 0 after storing the accepted full field. For the measured RMS, call SciPy's `collocation_fun`, `create_spline`, and `estimate_rms_residuals` on that field and its four matching RHS arrays as in the companion base-state RMS script.

Since the accepted α is below one, the next step requires a fresh full Jacobian. The new ordinary-disk stage was started from these literal 1,717 nodes with all 145 field components and all 48 controls. The original solver returned its first initial-domain nodal RHS at this state, with maximum absolute component 24.724124899108514. The design, angular count (1,536), original boundary/metric gates and adaptive mesh ceiling (6,000) are unchanged.
