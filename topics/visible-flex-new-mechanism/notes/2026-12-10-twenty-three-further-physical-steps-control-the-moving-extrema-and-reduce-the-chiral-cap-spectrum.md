# Twenty-three further physical steps on the actual chiral cap

The actual continuation starts from the previous 24-step state `5e97f8534cd26f750818ee164c2105050030f6a552c9f38f19b7664fcb478f61`, keeping the single-position shoulder `6047883fbb4a351256aacd25f6f429eca1841bfe4a18a35b98bded1aa2ecc91b` and original body `63ec1ad346fa6e698728ba3aca266441604c005b64d1c3ec1f2403fa9928c8a3`. It does not repeat the preceding 14 or 24 physical optimization steps.

Source `r940_continue_the_attained_chiral_cap_by_retaining_true_between_grid_physical_extrema.py`, blob **74be9fc1063bc39b1466c3b75726b5aa83c1c50a**, searches on the actual position two-jet and retains every newly located material address for subsequent true constraint derivatives. The initial search raises the previously sampled focal maximum to **1.29929853855**, at (t,u)=(pi/4,1.85525292034), confirming why only transferring the old grid bound would have been invalid.

## Actual optimization outcome

The run accepts eight geometry steps followed by fifteen metric steps. The latter compare both complete generalized metric eigenvalues against the angular mean of the actual full Gram matrix. The dependence of that comparison matrix on every physical coefficient is included.

| Actual stage | Working metric peak | Guard metric peak | Located focal ratio at radius .284 |
| --- | ---: | ---: | ---: |
| Restored 24-step parent | .404825336359 | .405737261578 | 1.29929853855 |
| After eight new geometry steps | .493873273594 | .494922344011 | .971858545491 |
| After all 23 new steps | .325447934774 | .325843861277 | .975785063892 |
| Independent final grid and extrema search | **.326118624014** | — | **.980872732367** |

Geometry repair temporarily increases metric error. The final working RMS is .108389119281, compared with .112862553006 initially. The independent 239-by-494 metric grid has RMS .108392017055 and generalized spectrum [.674092797161,1.326118624014]. None is close to one ppm.

The search at acceptance of the final step finds focal .974984567738, below the implementation's .975 reserve. Subsequent rejected-candidate searches add more addresses; repricing the unchanged accepted endpoint then gives .975785063892. The final independent search uses 466,504 actual material addresses and finds .980872732367 at
(t,u)=(.948352714774465,3.049346583433544), equivalently y=.583022226988659.
It also gives centered diameter bound 2.83899494429 and weighted inner support .0106487463311. The last working bank contains 11,255 retained off-grid addresses, and the independent bank another 109.

These finite geometric diagnostics lie below the actual local focal threshold 1, although above the extra .975 search reserve. No whole-domain curvature maximum, global normal tube, or fixed-g family follows from the finite searches. The ideal Gauss–Codazzi shoulder's geometry certificate must not be substituted for the finite 6047883f position. That position currently has its own complete Gram certificate; its actual second jet still has to enter any whole physical proof.

The actual derivative checks are 7.433e-9 for the full metric, 1.942e-9 for physical constraints, and 1.060e-9 for the dense-bank derivative. The next attempted step accepts no candidate in the specified finite trust/line-search list. This is not a no-go result.

## Actual saved continuation object

Final member **actual-final-dense-physical-spectral-cap.npz**, 3,684 bytes:
`2e7b42d1f840cd83f41448782c699876dcb2958ec6c8fe678da4f4bd5d694534`.
It is also `dense-accepted-0074.npz`. Restoration exposed an output-name collision: the independent scan was passed the working-grid configuration and overwrote `retained-extrema-173-1090.npz`. Thus the working bank's 11,255 addresses were counted during the run but were **not persisted**; no `retained-extrema-257-1438.npz` exists. The surviving file contains the independent bank's actual 109 addresses, 4,459 bytes, SHA-256 `a62a50500c0a77a37b45bc4bad6000986e807d5f801448b7efc56d011df79138`. Its last-priced coefficients and original parent are checked against the actual returned state. The artifact also preserves `whole-dense-physical-contact-exchange.json`, including the actual worst focal address from every saved trial. The continuation restores only these real saved addresses and trial maxima. Subsequent work and independent banks use their own grid identity in their filenames.

The first attempted nested run **48452080447/J148830580515** failed while restoring the nonexistent second contact member and executed **zero scientific continuation**. Source **b1e8281c0cca5328a1dca38f537a70626bd4efc7** corrects restoration and output naming, preserving the actual 2e7b42d1 surface and all 23 accepted steps. This paragraph supersedes the earlier persistence claim, including its historical HANDOFF copy.

Native run **48442688105**, job **148798221730**, trigger `e8a6e6756c419453e527f7168456bda671c3770a`; configuration blob `e98a3593e95a80d16129cb7a73e7035f147844f2`. Wall time **2929.070652889 seconds**.
Artifact **16356062153**, 424,913 bytes, ZIP SHA-256
`2c2ce22f0da0fbd09e250c5dfcaca0271ff7b566948dabce74457c9cc452aba4`.
All actual candidates, progress, the surviving independent addresses and the recorded trial maxima remain in native output, not in git. The overwritten working address list is not claimed as a saved input.

## Admissible construction budget for the next actual field

The [whole-shoulder result](../results/R940-a-new-entire-negative-shoulder-exhausts-the-protected-circular-characteristic-interval-and-retains-strict-normal-geometry.md), read at blob `2fe0aed878c1cda4802caf6eadc29d299a510faa`, gives the **fixed nominal waist** quarter-phase material half-chord difference greater than **.8591146804**. Hence an initial diameter bound 2.86 still leaves .0011146804 above .3 D0. Radius .286 pays D0/10 for that budget. This numerical budget cannot be applied to the larger eight-control waist class, whose weaker registered witness has a different permitted diameter.

The prepared nested scalar fields increase radial count 14 to 23 and angular frequency 11 to 19, with exactly nested spline knots and unchanged pole/protected two-jets. They give 1,180 genuine Cartesian coefficients. The streaming complete-metric derivative source a5b257e6 avoids allocating a full grid-by-variable tensor while retaining the entire angular mean derivative. The actual transfer must pass its six-jet identity check and then reprice all metric, focal, support and diameter quantities at the new radius. It does not transfer either a finite-grid price or an ideal-core certificate. The work continues on this actual endpoint.

## The actual nested 1180-field return: 23 new steps and a failed independent focal test

Native **48454583201/J148839167799**, trigger **0210d587b53605cdbc7ceb047f525c0b01ec4051**, source **35496bbdd01fd582bf6bef1e77294a3cc03c3e7e**, finished after **10542.353946508 seconds**. It restores the literal **2e7b42d1** parent, the 109 surviving contact addresses and 110 saved trial maxima. The 385-to-1180 exact knot-space inclusion changes the six actual position jets by at most **5.33e-15** in its separate transfer check. No old physical steps are rerun.

The subsequent optimization accepts **23 new work/guard steps** and then finds no accepted step 24. The actual saved endpoint is
`actual-final-dense-physical-spectral-cap.npz`, **7,243 bytes**,
SHA-256 **207113291072215507dd03c5efefb1d19b51cda6ce6df1e5550d29f3db23d356**.
This is a true new physical field, with 23 radial functions, degree five and frequency 19. It is a **repair input**, not a new geometry-approved parent.

| Price on the actual new field | Value |
| --- | ---: |
| Work full relative Gram peak | .2924933858580603 |
| Guard full relative Gram peak | .29259978408490706 |
| Independent full relative Gram peak | **.29282807645023956** |
| Independent generalized spectrum | [.7071719235497604, 1.2927113522957894] |
| Centered diameter price | 2.83913219929665 |
| Weighted support price | .01062874627914218 |
| Work located focal ratio at radius .286 | **.9900715226065758** |
| Independent located focal ratio at radius .286 | **1.0118952388417122** |
| Independent whole metric-grid focal ratio | **.9950160753066368** |

The terminal work scan contains **367,218** feet, including **17,112** retained contacts. It locates its largest focal ratio at
(t,u)=(.7733123067330713,2.2882237659825546),
or (y,u)=(.7156009221589251,2.2882237659825546).
The independent scan contains **594,431** feet, including **349** retained contacts, and locates the larger ratio at
(t,u)=(.8514779723669682,1.8552272337958136),
or (y,u)=(.6588720537763644,1.8552272337958136).
The complete independent metric grid also exposes
(y,u)=(.6591843818487306,4.996366062071731).
These actual newly discovered addresses belong to the next repair bank. The independent local search stopped with a remaining coordinate step .0039918585 after 43,928 evaluations; it is not a certified global maximum.

The independent focal value exceeds **1**, as well as the construction reserve .99. Therefore this run cannot supply the required radius-.286 tube. The retained last geometry-accepted finite baseline is still **2e7b42d1**; its old geometric observations are not transferred to 20711329. The new metric improvement is reported only with this failed geometric test. The successor restores 20711329 and every persisted work/independent contact and saved trial extremum, repairs geometry first and reprices both metric signs. It must not repeat these 23 steps or start from the older coefficients under a new name.

Artifact **16369415163**, **1,228,831 bytes**, ZIP SHA-256
`b931868684170011cabccf264e914bf88654faed4fc3857459284bc52e879e8d`,
preserves the actual final state, all new candidates, separate contact-bank files, report and source/runtime identities. The two banks now use their own grid identity, avoiding the previous overwritten-contact filename. No continuum reach, common-g cap, or complete time family follows from this finite return.
