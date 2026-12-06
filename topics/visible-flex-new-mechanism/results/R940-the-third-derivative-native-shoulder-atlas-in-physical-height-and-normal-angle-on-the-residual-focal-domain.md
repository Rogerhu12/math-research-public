# The corrected native shoulder in true height and normal angle

For the initial diameter-bounded spindle, the native lower shoulder is given by a Cartesian biquintic in its original material stations. Each target rectangle specifies actual physical height and horizontal normal angle. In the stationary support calculation, differentiating the constrained value three times removes the third derivatives of the inverse chart. The inverse Jacobian and original polynomial derivatives suffice. The source kernel uses both directional contractions of the original Cartesian cells and interval arithmetic on all four independent third derivatives of the physical support. See [the stationary-support identity](R940-four-third-derivatives-of-a-physical-height-support-come-from-one-stationary-constrained-native-jet.md).

Run 47610071532, job 145957480921, applied this to the active part of the 360-by-3072 physical atlas. The 147,456 original material subcells supplied 2,807,627 candidate incidences. The inverse criterion removed 26,504 impossible incidences. The minimum accepted lower bound on the native inverse-chart Jacobian was 0.10010853359638. All 976,896 targeted cells received the support, its six physical second-order traces, center values and four signed third-derivative bounds. The 129,024 physical cells outside this target keep their previous enclosures.

The following entries are the 10th percentile, median and 90th percentile of the new full interval width divided by the corresponding original full width on the targeted cells. Numerically negligible original widths were excluded from these descriptive ratios.

| Component | 10% | Median | 90% |
|---|---:|---:|---:|
| $h$ | .292743 | .432422 | .707136 |
| $h_z$ | .420196 | .632246 | .997000 |
| $h_{zz}$ | .002074 | .004460 | .483759 |
| $h_{\phi}$ | .298172 | .524875 | .778367 |
| $h_{z\phi}$ | .011838 | .017375 | .978900 |
| $h+h_{\phi\phi}$ | .007081 | .010699 | .985668 |

The actual original-to-physical data are enclosed by directed intervals. No new sign conclusion for the final corrected surface follows from the width table alone. The last complete-domain check had 848,778 unresolved final focal cells, all on one determinant sign. The center and signed derivative arrays permit that check to restrict each query to its true height and angle.

Artifact 15971611545 contains the full center, range and third-derivative tables. It is 193,627,271 bytes with SHA-256 `714a4b907b240845dfd481be1992ebeccc3f05941b8b7f93b24cf6b8dbea18b5`. The source blob is `9936cf90479f62b2db5a1a6dce2ec0305e750999`, the configuration SHA-256 is `854c6d0743e631607a2b2a22c49b224261bb309bcb0855538945d8df9db40a86`, and the calculation took 202.412532 seconds (202.578040 seconds including imports).
