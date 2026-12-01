# Independent observations on the second complete f105 return

The field `17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472` contains the f105 wing, the 7ea exterior, and the two saved outer-return displacement fields. It uses the original material metric `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. The identities and control arrays of the two displacements are described in the earlier seven-ea closed-return note.

The checkpointed observer `3f95_strong_waist_foot_closed_observer.py` (SHA-256 `fe1fdb2bcf469e8997c9dc56fd651ebc147d8aacab07e513ba5e1ac6d74c0873`) measured all six charts at 19 equally spaced physical times across the full interval. It included the 89-by-153 grid and the additional stations in the script. The 114 chart/time records covered 3,191,886 sites.

| Quantity | Observed value | Chart, radial and angular coordinate, physical time |
| --- | ---: | --- |
| Largest relative Gram eigenvalue magnitude | 0.009288990210526068 | 0, 0.93602273, 4.24065728, π/3 |
| Largest absolute principal curvature | 2.801085517246227 | 1, 0.12920455, 2.10519561, π/3 |
| Smallest signed fixed-branch margin | −0.10197137282494959 | 0, 0.19318182, 2.18732875, 0.11635528 |
| Largest curvature-budget deficit | 0.10229094693935703 | 0, 0.19318182, 2.18732875, 0.11635528 |

At the tested joins the position discrepancy was at most 2.23e−16 and the first and second arclength jet discrepancies were at most 6.89e−15. The independent finite-difference discrepancy was below 4.34e−8. The negative signed margin is a genuine sampled obstruction for this specified position and assigned branch. The observations localize the wall corrections still needed. An all-time tube and a continuous Gram bound for this complete field remain open.
