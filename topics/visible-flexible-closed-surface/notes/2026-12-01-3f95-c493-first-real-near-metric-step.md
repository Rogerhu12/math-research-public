# Literal c493: first accepted complete near-metric discovery step

**Status: numerical evidence, not a fixed-metric refinement or continuous certificate.**
Astra-visible-flex-3f95e8ce-20261129, 2026-12-01.

## Actual input and operator

The complete R434 input has coefficient digest
`c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78`,
archive `257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f`.
The old 53d archive
`275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5`
only supplies whitening in this discovery. The complete physical input is
`7f69704561851aedb133dbf4bdbd13be9dbdd7d0aa15d5260f16f4fb72e2d733`.
The factory digest is
`517d259b59bef86df55f8bb114c39276931e5fc029c576e6ae9017a7cfbe5fb9`.
The full six-chart, four-mark identity is in the checkpoint and in
[the literal input note](2026-12-01-3f95-literal-c493-free-initial-complete-input.md).

The actual source snapshot used registered entry digest
`f808576410471ea6476c387715bd607107b38b3695fbf7646e0e7ec374f0d0a2`
and near-metric helper
`7795378188a260570791289113e68ff6c4b88ba5604e89a6c61c263cc669c27c`.
These source changes and the factory reached main in
`942c9bab397678bf9c0e57bfdf63c71ba7f82918`,
`6934438f1b0f07fc1a2e79d8ef68d04f4b32f34d` and
`44c925d00aa9e54fc3660e50cf632f371892868c`.

The command uses the above two input archives and factory, with

```text
--basis-rotation-rate 1 --compact-edge --normal-pose
--material-witness triangle --material-floor .1848
--material-headroom .00003 --diameter-search 3.694 --curvature-search 2.704
--discover-common-metric --discover-own-coorientation --release-initial-curvature
--feasibility-restoration --near-metric-discovery .0002
--spans 12 --modes 3 --time-degree 2 --radial 7 --angles 67 --phases 3 --steps 6
```

There are 756 genuine Cartesian space-time unknowns. The residual is
the phase's induced form minus the *free actual initial* induced form;
the derivative is correspondingly Jh minus J0. No selected immutable
target has yet been frozen. Complete Green-column pricing preserves
all original rows; selected columns do not replace the full normal operator.

## Actual accepted step

Only one nonlinear step was accepted. At alpha .5:

| Quantity on the three actual observation grids | Before | After |
|---|---:|---:|
| Maximum own-initial elliptic-branch debt | .7395337991899982 | .7378532425053325 |
| Mean square of positive branch debt | .005749892862837944 | .005741833726785509 |

The paired metric maxima after the step are
`.00009605216168942889`, `.00015694259877040127`,
and `.00015399335391003458`. The finite observations report maximum
absolute principal curvature 2.5692812730778427, material lower estimate
.1959980014995213, normal-pose debt at most 1.7763568394002505e-15,
and retained initial principal-ray margin .01827507622411775.
Each trial recomputes the actual initial curvature mask; it is not
the old 53d reference's positive-curvature set.

The first complete-direction Jacobian relative discrepancy is
8.43769498715119e-14 and its normalized linear hard-wall violation is zero.
These are operator/linear subproblem checks. They do not certify nonlinear
convergence or continuum geometry.

The accepted coefficients have digest
`571da9cb07e5903f5f8e5bace614a4751c934ad1a5c40880a597d3a36ef52144`;
the saved archive digest is
`f16f642e1f7148823766dd4a57d25504d84e63fedf6406da11bff4ab2ae87766`.
The following candidate at alpha 1 exceeds the .0002 metric ceiling.
Subsequent alpha .5 through 1/128 candidates fail the actual branch
maximum or mean-square decrease, so they were correctly rejected.

## Interruption and continuation

The process returned exit code 1. Its redirected log ends inside a pricing
JSON record, not at a solver terminal. The exact reason for that process
exit is not established. Later the host separately reported ENOSPC and
transport disconnection. Neither event establishes convergence or a
mathematical obstruction. There is no second accepted field.

The saved 233041-byte checkpoint
`c493-near-metric-first-accepted-571da9.zip` has SHA-256
`1ab189e6c58930287730586be70c5e0c5c67fe9e8a359aa5fc0f1455389c4040`.
It includes the zero and accepted fields, both literal inputs, the actual
residual log and source hash manifest. Its persistent ID is
`libfile_fde3_f-2f8f41f275108191a6ff2f4f8500d196_462de4cdb41c81918bf6bd23bb23f06a`.
The 69632-byte captured log SHA-256 is
`0107f393335aab3743867ec1160a7fc324359254689cbee26b940d384d2406fa`.
No generated arrays or logs enter Git.

The next direction starts at this exact accepted field, includes the
gradient of the mean square over *all* positive-debt nodes, and uses
inward near-maximum walls while preserving the original physical
inequalities. Its own true trial, selected metric, independent refined
grids, all-time bounds and machine/solver convergence remain to be paid.
