# Fourteen physical corrections and the unresolved unseen focal peak

The actual run is **48434065806**, job **148768046123**, triggered by
**742f2f0907c82f3306079bb11383c5201185a494**. Its scientific process took
78.720470763 seconds and completed normally. Normal process completion is not
completion of the topic.

## Exact input and representation

The input is the single previously chosen spectral cap member
**735bfcd22564cb4e3785e0faeac0af2fce83cdf75dac95e663265fd5688b2e66**,
together with the original short-world member
**63ec1ad346fa6e698728ba3aca266441604c005b64d1c3ec1f2403fa9928c8a3**.
No part of the 1,056-candidate extension search was repeated. The arbitrary-point
six-jet interface is source **61cb5a884e003584379db26b15f2c174ad3a1a9a**.
The new optimizer is
[r940_recover_the_whole_spectral_chiral_cap_by_pole_regular_cartesian_minimax.py](../scripts/r940_recover_the_whole_spectral_chiral_cap_by_pole_regular_cartesian_minimax.py),
blob **85bf65bcad41a9c362bc96333f6aa3398f8596dc**, with configuration
**8cdb772d5a67d80fb63e3265b0f9efd755124ce4**.

There are 385 actual Cartesian position directions. A degree-five clamped radial
spline in sin(t)^2 has 14 controls, its last three controls fixed to zero at
cos(t)=.55. Each remaining column is multiplied by sin(t)^m cos(mu) or
sin(t)^m sin(mu), with m at most 11. The parity of the Cartesian axis preserves
the inherited half turn. Thus the entire old hard core and its complete
position two-jet remain fixed; the polar fields are smooth in Cartesian polar
coordinates. This does not replace the old finite hard core by the independently
certified analytic negative band.

The relative metric price uses the **whole angular mean of the full 2 by 2
Gram tensor**, not one scalar metric entry. Its construction metric is allowed
to change with the physical candidate. The geometric price uses both actual
principal curvatures, centered diameter, normalized area and the true support
N·diag(1,1,.01)(X−rho N), rho=.284. All of these use the same position-defined
six-jet.

## Actual prices

Fourteen steps were accepted by the 73 by 154 working and 127 by 262 guard
grids. The first 3 were full steps, and later steps were repeatedly halved.
At the guard grid the focal price fell from 2.5970761303 to 1.5333320839.
However the independent 181 by 366 grid found the following:

| Quantity | Input | Actual last field |
| --- | ---: | ---: |
| Relative full-Gram spectral peak | .705406595697 | .750666083956 |
| Relative full-Gram RMS | .097418128738 | .106690065551 |
| rho times largest absolute principal curvature | 2.599142336164 | 1.899093103143 |
| Positive-flow support minimum | .0108600492531 | .0108600492531 |
| Twice the largest distance from the chosen origin | 2.836591074818 | 2.836591065896 |
| Minimum normalized area | .242644650414 | .232587053480 |

The last independent focal maximum is at
(cos(t),u)=(.6498373119694008,1.2845680518588167).
The guard maximum was instead at (.7633461158337024,2.6665886406916783).
The current sampled physical field therefore fails the focal requirement and
the full common-metric requirement. In particular the guard value 1.5334 is
not a global focal bound. The independent tensor peak also exceeds the chosen
construction ceiling .75. This is a measured grid discrepancy, not a strict
no-go for the class.

The full metric directional derivative error is 1.13530e−8 and the physical
normal-constraint derivative error is 1.81322e−9 at finite-difference step 2e−6.
Independent actual-position derivative checks are, in six-jet order,
[4.73960e−10,3.65697e−10,2.52432e−9,2.12840e−9,6.40563e−9,4.23302e−8].
These numerical checks support the implementation; they are not interval
bounds on the unsampled surface.

## Retained state and actual next problem

The last actual field is **actual-final-physical-spectral-cap.npz**,
2,314 bytes, SHA-256
**6c732c59828acc9cf0646b98767557c1828c67df3cf20e342e29b7ef692644c3**.
It has the same bytes as accepted-0059.npz. It stores the accumulated physical
coefficients, the precise basis parameters and both parent member identities.
It must be restored together with those two parent members.

Artifact **16347802434**, 191,017 bytes, has ZIP SHA-256
**5505ce75524e33cfbd3625782244ec4291040d92ee5530d5c127b7f8f6e2da3a**.
Every evaluated line-search candidate, including rejected candidates, has its
actual coefficients saved there. The history and source-identity receipt are
also retained there. No reproducible arrays have been copied into the repository.

The next correction must incorporate the previously unseen actual geometric
addresses and the guard-grid metric derivatives in its proposal, while
continuing this retained physical field. Merely reporting the working focal
price would conceal the remaining defect. A later change to the new, more
accurate negative-core position is a new physical input and must be priced
again in its entirety. None of these constructions is yet a fixed-g
time family or a complete normal-tube certificate.
