# Two original fixed-Jacobian iterations after the λ = 0.32 full step

The first full Newton step at λ = 0.32 left a complete next direction against the same original J1. The original Newton rule reuses the factor after `α=1`. Two more complete line searches returned before the next refresh.

| Local assignment | α | Trial cost | Strict upper cost | Maximum original equation residual | Maximum original Lobatto RMS |
| --- | ---: | ---: | ---: | ---: | ---: |
| First fixed-J follow-up | 1 | 294200.2736295704 | 681931.2777381199 | 3.013036888798099e-6 | 0.0004124649905598178 |
| Next full trial, merit rejection | 1 | 1232016.3097373105 | 176520.16417774223 | 3.837063319058602e-6 | — |
| Next accepted follow-up | 0.5 | 115546.13603629319 | 235360.21890365632 | 1.5086736007169177e-6 | 0.0008033795106979553 |

All three trials passed the original nodal, midpoint, both off-midpoint and boundary evaluations. The last accepted trial lowered the original Newton cost, while its interval RMS increased from the previous assignment. Its complete state has SHA-256 `e764bae007922787779a175c24d03eb0f0b677197775c04d3b49f8e5aa116b82`; the earlier full-step state with the lower RMS has SHA-256 `975834825890da3b51ede6045a3d8c7a059b92a6bf2869f44e7368ab2906a2ce`. Both remain available. The original tolerance is `2e-7` and λ = 0.32 remains an unaccepted design-stage BVP.

The controller returned normally with `fresh_J_required` because the last accepted α was 0.5. The numerical restart is `f9f458c8-M48-lambda320-J1-chords/iteration-02/trial-01/iterate.npz` relative to the ordinary execution root. A replay from the preceding complete first trial uses `resume_f9f458c8_chord.py CANDIDATE QR FIRST_ACCEPTED_TRIAL OUTPUT_DIRECTORY`. It tests the original fixed-J local stopping criterion and retains all full state, parameter and boundary components.
