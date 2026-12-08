# Six accepted updates of the full regular torus

The [analytic starting family](../results/R940-a-regular-changing-curvature-spine-gives-a-thick-torus-through-every-time-with-directed-material-and-image-displacements.md) has a continuous reach and displacement proof. This calculation changes the initial world shape, all later shapes and both material coordinates. It evaluates every one of the 1596 pairs on the 57 held times from zero through 0.70. For each material point it uses the largest absolute logarithm of the two eigenvalues of the relative Gram matrix. The pointwise pair gives the necessary error floor $\\tanh(\\tfrac12 \\max|\\log\\lambda|)$ for any common SPD tensor with these labels.

| Held quantity | Starting surface | Sixth accepted surface |
|---|---:|---:|
| Maximum relative log spectrum | 1.13918468666 | 0.83868504380 |
| Necessary relative common-metric error | 0.515059830 | 0.396376398 |
| Marked chord change divided by two | 2.98647508 | 2.91171734 |
| Initial diameter | 9.42697439 | 9.46316214 |
| Terminal diameter | 12.90854786 | 13.19824843 |
| Maximum absolute principal curvature | 1.00000000 | 1.05256079 |
| Minimum material-coordinate Jacobian determinant | 1.00000000 | 0.83251005 |

The accepted fractions were $1,.42,.26,.15,.018,.003$. The three sampled rolling-ball deficits at radius $0.95$ on the final state equal zero to within $1.4\\times10^{-15}$. The last maximum curvature is at the initial time and is only $0.0000707851$ below the imposed limit $1/0.95$. The smaller model used 29 times and $96\\times32$ stations. Every trial was then accepted or rejected on 57 times and $192\\times48$ stations with all relative eigenvalues and all physical gates reevaluated. The exact number of rejected fractions for every step is recorded there.

The accumulated physical change is $X\\mapsto X+\\sum_i c_i\\psi_i(X)$ with both arguments $(s,u)$ displaced by their smooth periodic coordinate map. At nonzero coefficients the first variation includes the actual world Hessian, native mixed second derivative, and both derivatives of the material displacement. A centered difference in a nonzero displaced state confirmed the logarithmic derivative to $3.86\\times10^{-10}$ and the physical focal derivative to $1.94\\times10^{-12}$. These are finite physical tests of the revised surfaces. The continuous tube theorem belongs to the unmodified input, and common metric error remains orders of magnitude above one ppm.

[Full scientific source](../scripts/r940_continue_the_whole_regular_unwinding_torus_by_relative_spectral_exchange_in_world_and_material_coordinates.py). Native run 47971680880, job 147159038259, artifact 16129161184, 24,294,445 bytes, SHA-256 `e3c57b238833edbf82f1078ad2c7301846d9c5c7556feea7d7eac9bd1ac889ed`. The archive contains all seven coefficient vectors including the initial zero vector, every material parameter, all 57 full closed $96\\times32$ arrays of $X,X_s,X_u,X_{ss},X_{su},X_{uu}$, and every attempted and accepted step.
