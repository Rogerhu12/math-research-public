# A full S=.36, λ=.40 initial field meeting all native boundary conditions

At unaccepted local Newton iteration 6 the weighted terminal maximum was 7.729379e-5 at terminal row 46, and the inlet maximum was 2.645299e-6 at row 0. Holding the 48 original parameters fixed, two least-squares terminal Newton corrections of the full 48-by-145 endpoint Jacobian gave terminal residual 1.268535e-17. The sup change of the terminal state was 2.747985e-8. The other endpoint uses the original exact initial value at the same controls. Each correction is multiplied by the quintic `u^3 (10 - 15 u + 6 u^2)` on a normalized radial width .02, going from zero in the interior to one at the endpoint. Its first and second derivatives vanish at both ends of the ramp. This describes the nodal initial guess. Its actual native Hermite interpolation and RMS use the original flow.

The resulting complete 1,717-by-145 field has inlet residual 8.272e-25 and weighted terminal residual 1.269e-17. The resulting physical terminal residual is 2.54e-19. The native grid, parameter vector and all 47 control scales are bitwise equal to the unaccepted source. The field is identical at all nodes from 129 through 1664 inclusive (zero based).

| changed original cells | count | original max five-point RMS | new max five-point RMS |
|---|---:|---:|---:|
| 0 through 128 | 129 | 3.058496e-5 | 4.300829e-4 |
| 1664 through 1715 | 52 | 1.042669e-3 | 1.042701e-3 |

All changed cells were evaluated by the actual SciPy collocation, spline, and five-point RMS functions with the original model and its true additive delta. All evaluations returned inside the finite model's domain. Unchanged cell 1606 at normalized coordinate .944375 has RMS 3.230503e-3, strictly larger than both columns of the table. Every other untouched cell retains its original nodal states, original endpoint slopes, Hermite polynomial and five-point evaluation. Hence the global maximum of the original RMS is unchanged. The left-end local maximum grew by a factor of 14.1. Its global RMS remains far above the original 2e-7 requirement.

The input state SHA256 is `7b32c0f67e38555f438caa415daa4da112ef30edab41923a21435f152094338e`, the right-only state is `299e792ea52abc04dd17eb7275ecd2e1c4f8bdb09ffe039d803dd2d7bd8bbdf4`, and the two-endpoint initial field is `a1376950db6a938a34512db0c9f0b8b5fb4e8c0aa89cf0f4b51eb84d47985175`. The scalar JSON binds the two actual transformations. To reproduce, run `scripts/geometry_f9f458c8_narrow_terminal_ramp.py INPUTS STATE6 RIGHT_OUT --side terminal --widths .02 --reference-cells 1606`, then run the same program using its right-only state, `--side inlet --widths .02 --reference-cells 1606`. No native solves or convergence gates were changed.
