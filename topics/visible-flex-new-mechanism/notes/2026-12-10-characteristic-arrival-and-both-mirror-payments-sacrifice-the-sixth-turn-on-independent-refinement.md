# The weak wave reaches the center, but a clearance too small for the working grid loses the extra covering

Run 48609575371. Continue the [six-sheet entrance](2026-12-10-a-real-shoulder-with-six-polar-sheets-ample-center-surplus-and-a-missing-short-mirror.md) by [changing the actual three bands and waist](../scripts/r940_propagate_a_six_sheet_waist_through_the_real_weak_circle_while_charging_the_short_axis_and_both_hulls.py) at [these settings](../computations/20261210-prolong-the-six-sheet-wave-and-move-the-weak-mirror-with-it.json). Use 32 Gauss nodes per segment in the circular comparison clock, integrating $\sqrt{J''/J}/\sqrt{(Ck)^2-J'^2}$ in meridional arclength. This is the material-angle form of the [forced circle clock](../results/R940-a-sharp-first-arrival-bound-and-a-two-cell-radial-profile-that-clears-the-forced-focus-on-both-retained-circular-arcs.md). At the weak mirror pay the entry maximum branch with the polar loss $2r(M-\arctan M)$, obtained by maximizing the affine turn bound over the final interval. The ordinary hull tests are still recomputed.

|angles|clock|full vertical winding|pole distance to segments|front focus|tail focus|entry margin|
|---:|---:|---:|---:|---:|---:|---:|
|512|0.8711206|2|0.01256087|0.96595341|0.96628651|0.03564852|
|768|0.8742751|6|0.00515303|0.96551271|0.96532159|0.01699249|
|1536|0.8742751|2|0.04622017|0.96492815|0.97836238|0.01678108|
|4096|0.8742751|2|0.03318060|0.96501529|0.98386848|0.01678602|

Controls fixed after 768. The clock exceeds π/2−.758, with maximum normalized circular rate .44359. The 4096-waist intercepts are 1.40977716 and .52477716, lengths .10913224,.08175391,.01171888. The two simultaneous mirror margins are .1645382 and .0181013, center margin 1.57309. But the [polar count](../results/R940-the-pole-uses-two-sheets-so-each-mirror-that-needs-an-interior-unit-crossing-costs-another-pair.md) again fails: the long mirror .330574 needs more than the .04035 entry alternative. Thus the six sheets seen at 768 are not retained; a passing ray dot product at finitely many nodes alone does not even force a passing segment index. Artifact 16436876376, six-travel-4096.npz SHA256 a4d6342146eac5fd2abc1e4722ec6e4171f7ad19897b7c6adb5bc6d5f4bcb78c.
