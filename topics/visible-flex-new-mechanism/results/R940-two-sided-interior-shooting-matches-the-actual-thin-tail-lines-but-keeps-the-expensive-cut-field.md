# R940 — Interior two-sided shooting matches the actual thin-tail directions numerically, but preserves the costly outer field

The actual 89-step physical profile and its ten height corrections were
continued from their recorded coefficients. Run
**48337819899 / J148423621672** now finds a numerically matched
regular-polar profile for the actual infinite Morse-tail cut directions.
This resolves the previously retained numerical two-line residual.
It does not resolve the finite-amplitude cost or prove an interval root.

## Actual derivative and correction

The two solutions are propagated independently from the regular pole
and the actual outer cut to an interior radius, using the same balanced
(V,Z) coordinates. The outer target is the floating-point midpoint of
each already directed infinite cut interval, with the rounding recorded
in the source.

At the starting profile, the two-row singular values were
7.9012275678 and .02801017072. Adding the actual height row gives
33.70860479, .07664253325 and .02759896231.
The actual height gradient projected onto the modal kernel has norm
.3221759037. Hence the height row has an independent first-order
direction; a small modal determinant is not being confused with a
height obstruction.

The modal directional derivative
(−1.3244271903,.4402366243) agrees with the centered difference
(−1.3244267985,.4402368260).
The height derivative5.8017630128 agrees with5.8017629678.

Ten accepted full-parent steps have fraction1/1024 and barely move the
residual. The source then retains.995 of that actual latest coefficient
vector, rather than replacing it with a remembered older state.
From the resulting physical profile, three full true-ODE corrections
are accepted. The last correction has:

\[
 h=2.549499999845964,\quad
 (\mathcal R_2,\mathcal R_3)
 =(-1.46827\,10^{-13},\,3.20161\,10^{-14}).
\]

The actual final 21 controls are:

    [0.1764023507745766, 0.14146341166875567, -0.12391707293534895,
    0.19893523410830657, -0.03334135879973434, 0.23628960628540172,
    -0.3554981909549584, 0.0025452588286976816, -0.2213432682019341,
    -0.5856487242511746, -0.5058442375452074, -0.44022447707093,
    -0.39147360265596204, -0.353610973153544, -0.3235887345239212,
    -0.299904837978043, -0.2821956498526817, -0.2713952970927397,
    -0.270577174188693, -0.28770088370505364, -0.22647527776758794]

## Independent matches and their limits

Independent integrations at three interior radii give:

| Matching radius | j=2 normalized determinant | j=3 normalized determinant |
| --- | ---: | ---: |
| .49 | −3.60101e−13 | −4.18249e−13 |
| .51 | −2.09610e−13 | −1.68282e−13 |
| .53 | −1.92152e−13 | −1.46647e−13 |

These are normalized projective residuals. They are not absolute
errors of the large forward p/f coordinate. A separate full forward
integration reaches

\[
 p_2/f_2=4.001261517247027,\qquad
 p_3/f_3=9.00757093653754,
\]

against targets4.001261700143436 and9.007573582022149.
The discrepancies are about1.83e−7 and2.65e−6. The directed tail-line
widths remain valid, but no interval existence theorem has yet enclosed
a root of the lid shooting equations around these decimal controls.

The independent profile samples have height2.5494999998447714,
maximum normal slope.9999487455114447, meridian curvature2.70372770638
and parallel curvature2.28683881847.
The sharper closure formula would give D<3.460865 with normal radius.35
if its continuous hypotheses are verified for this actual descendant.
The original reference's continuous certificate is not transferred.

## The actual field cost persists

The independently propagated full cut fields have:

| Quantity | j=2 | j=3 |
| --- | ---: | ---: |
| Full-field normalizer | 168293.287169 | 50276874.36448 |
| Radius attaining sampled maximum | .9978126519505 | .5013907267253 |
| Normalized cut height | −1 | .853309219152 |
| Normalized unit-meridian derivative price | 4.01003285479 | 7.70309266704 |
| Normalized angular derivative price | 2.00438428606 | 5.32623302689 |

Thus matching the actual infinite direction does not remove the short
tail's height-amplitude cost. The complete thin tail has meridian length
below.000263379, and a flat mode must remove its cut height within that
length. The previously proved derivative lower bound therefore still
applies. This result motivates the separately constructed wider head;
it is not a global impossibility statement for other physical profiles.

The new wide d1=3 reference has its own actual geometry and different
cut directions. Its certificate and its matching problem remain
distinct from this thinner matched descendant.

## Reproducibility

Trigger **00c626a4ca9c21562d47873ba5231283dbca8794**.
Source
scripts/r940_match_the_actual_flat_tail_by_two_sided_interior_polar_shooting.py,
blob **fb69b8aba53ece4fd62199bf216938d42397433d**.
Input
computations/20261209-two-sided-interior-polar-shooting-at-the-actual-infinite-tail-lines.json,
blob **716f362a9f7ac1d426ca59c25b5d425a7adf565d**,
SHA256 **5ad37eecc42cebe84d39579b880f7d204721247fd13a5ca95e84031c6ca974db**.
The source receipt checks every inherited actual-profile dependency.

Artifact **16303477851**, 747,905 bytes, SHA256
**c07f48ccdc388042e5f0c01ad1fee4cca5e8ebc4a63bfe1d6de0e47d56327c0f**.
Summary SHA256:
**f68716d4dd26f23fc827c0d82c4a8d05b4bd1f0c7435671f34a3f661f86d03ff**.
Actual profile/field NPZ:741,209 bytes, SHA256
**1c309755e90c60da12ca2309da5aa7b61a64ce89617c6f1524fe640d4f005dcc**.
Scientific runtime:1484.180412891 seconds.
